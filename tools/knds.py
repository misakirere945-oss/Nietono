"""Nietono / KNDS draft host tools. Inventory/validation/reference execution, not an NDS engine.

Newly written code, MIT. Does not execute KAG/TJS, DLLs, or adapter code.
"""
import argparse
import copy
import hashlib
import json
import math
import re
import sys
import unicodedata
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
VERSION = '0.1.0-draft.1'
KNOWN_KAG = set(('r l p cm ct er wait waitclick s jump call return link endlink '
                 'button image layopt freeimage backlay copylay trans wt move wm '
                 'playbgm stopbgm fadeinbgm fadeoutbgm playse stopse ws '
                 'macro endmacro if elsif else endif eval emb iscript endscript '
                 'loadplugin font resetfont ruby delay current position title '
                 'nowait endnowait quake wq stopquake animstart animstop wa').split())
DYNAMIC = {'macro', 'endmacro', 'eval', 'emb', 'iscript', 'endscript',
           'loadplugin', 'if', 'elsif', 'else', 'endif'}

class ContractError(ValueError):
    pass

def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def duplicate_free(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ContractError('Duplicate JSON key: ' + k)
        out[k] = v
    return out

def read_json(path):
    def finite_float(s):
        value=float(s)
        if not math.isfinite(value): raise ContractError('Nonfinite number: '+s)
        return value
    return json.loads(Path(path).read_text(encoding='utf-8-sig'),
                      object_pairs_hook=duplicate_free,
                      parse_float=finite_float,
                      parse_constant=lambda s: (_ for _ in ()).throw(ContractError('Nonfinite: ' + s)))

def resolve_inside(root, name, *, must_exist=True):
    if not isinstance(name, str) or not name or '\\' in name:
        raise ContractError('Paths must be nonempty relative POSIX paths: ' + str(name))
    if any(ord(c) < 32 for c in name) or ':' in name:
        raise ContractError('Unsupported path character: ' + name)
    rel = PurePosixPath(name)
    if rel.is_absolute() or '..' in rel.parts or str(rel) != name:
        raise ContractError('Non-canonical or escaping path: ' + name)
    root = Path(root).resolve(); path = (root / name).resolve()
    if not path.is_relative_to(root):
        raise ContractError('Symlink escapes project: ' + name)
    if must_exist and not path.exists():
        raise ContractError('Missing path: ' + name)
    return path

def schema_errors(obj, name):
    try:
        from jsonschema import Draft202012Validator
    except ImportError as e:
        raise ContractError('Install dependencies: python -m pip install -r requirements.txt') from e
    schema = read_json(ROOT / 'schemas' / (name + '.schema.json'))
    Draft202012Validator.check_schema(schema)
    return ['%s: %s' % ('/'.join(map(str, e.absolute_path)) or name, e.message)
            for e in sorted(Draft202012Validator(schema).iter_errors(obj), key=lambda e: str(e.path))]

def decode_source(data, encoding='auto'):
    if encoding == 'auto':
        if data.startswith((b'\xff\xfe', b'\xfe\xff')):
            encoding = 'utf-16'
        elif data.startswith(b'\xef\xbb\xbf'):
            encoding = 'utf-8-sig'
        else:
            # No statistical guessing between CP932 and GB encodings.
            encoding = 'utf-8'
    try:
        return data.decode(encoding), encoding
    except UnicodeError as e:
        raise ContractError('Source encoding unresolved; specify --encoding explicitly') from e

def lex_kag(text):
    """Inventory lexer: quote-aware tags; never expands macros or executes TJS."""
    records = []; i = 0; line = 1; col = 1; at_bol = True; in_tjs = False
    def consume(s):
        nonlocal line, col, at_bol
        if '\n' in s:
            line += s.count('\n'); col = len(s.rsplit('\n', 1)[1]) + 1
            at_bol = not s.rsplit('\n', 1)[1].strip()
        else:
            col += len(s)
            if s.strip(): at_bol = False
    while i < len(text):
        if in_tjs:
            m = re.search(r'(?m)^[ \t]*@endscript[ \t]*(?:\r?$)|^[ \t]*\[endscript\][ \t]*(?:\r?$)', text[i:])
            if not m: raise ContractError('Unclosed iscript block at end of file')
            chunk = text[i:i+m.start()]; consume(chunk); i += m.start(); in_tjs = False
            continue
        c = text[i]
        if at_bol and c == ';':
            end = text.find('\n', i); end = len(text) if end < 0 else end
            consume(text[i:end]); i = end; continue
        if text.startswith('[[', i):
            consume('[['); i += 2; continue
        command = c == '@' and at_bol
        if c != '[' and not command:
            consume(c); i += 1; continue
        start_line, start_col = line, col
        j = i + 1; quote = None; escaped = False
        while j < len(text):
            ch = text[j]
            if escaped: escaped = False
            elif ch == '\\' and quote: escaped = True
            elif quote:
                if ch == quote: quote = None
            elif ch in ('"', "'"): quote = ch
            elif (command and ch in '\r\n') or (not command and ch == ']'): break
            j += 1
        if quote or (not command and j == len(text)):
            raise ContractError(f'Unclosed tag/quote at {start_line}:{start_col}')
        end = j if command else j + 1
        body = text[i+1:j].strip(); match = re.match(r'^([A-Za-z_][\w:.-]*)(?:\s|$)', body)
        if not match: raise ContractError(f'Bad tag at {start_line}:{start_col}')
        name = match[1]
        records.append({'tag': name, 'attributes_raw': body[len(name):].strip(),
                        'line': start_line, 'column': start_col})
        consume(text[i:end]); i = end
        if name == 'iscript': in_tjs = True
    return records

def scan(source, encoding='auto'):
    source = Path(source).resolve()
    if not source.is_dir(): raise ContractError('Source directory does not exist')
    files = []; review = []; collisions = {}; archives = []; total = 0
    for p in sorted(source.rglob('*')):
        if not p.is_file(): continue
        rel = p.relative_to(source).as_posix(); resolve_inside(source, rel)
        key = unicodedata.normalize('NFC', rel).casefold()
        if key in collisions: raise ContractError('Case/Unicode path collision: ' + rel)
        collisions[key] = rel
        if p.suffix.lower() in ('.xp3', '.dll', '.tjs'):
            archives.append({'path': rel, 'bytes': p.stat().st_size, 'sha256': digest(p)})
            review.append({'file': rel, 'reason': 'archive/plugin/TJS requires an explicit adapter inventory'})
        if p.suffix.lower() != '.ks': continue
        text, enc = decode_source(p.read_bytes(), encoding)
        tags = lex_kag(text); total += len(tags)
        for t in tags:
            why = ('custom-tag' if t['tag'] not in KNOWN_KAG else
                   'TJS-or-macro' if t['tag'] in DYNAMIC else
                   'dynamic-attribute' if re.search(r'(?:^|\s)(?:cond\s*=|\w+\s*=\s*&|\w+\s*=\s*%)', t['attributes_raw']) else None)
            if why: review.append({'file': rel, **t, 'reason': why})
        files.append({'path': rel, 'encoding': enc, 'sha256': digest(p), 'tags': tags})
    if not files: review.append({'file': '.', 'reason': 'no readable KAG .ks input'})
    return {'tool_version': VERSION, 'stage': 'inventory-only', 'converted': False,
            'files': files, 'tag_count': total, 'external_inputs': archives,
            'adapter_review_required': review,
            'note': 'Known KAG names are recognized inventory, not implemented conversion support.'}

def validate_project(manifest, release=False):
    manifest = Path(manifest).resolve(); root = manifest.parent
    errors = []; warnings = []
    def need(condition, message):
        if not condition: errors.append(message)
    project = read_json(manifest); errors.extend(schema_errors(project, 'project'))
    if errors: return {'valid': False, 'release_ready': False, 'errors': errors, 'warnings': warnings}
    paths = {k: resolve_inside(root, project[k]) for k in ('ir', 'assets', 'acceptance')}
    docs = {k: read_json(p) for k, p in paths.items()}
    for k, doc in docs.items(): errors.extend(schema_errors(doc, k))
    if errors: return {'valid': False, 'release_ready': False, 'errors': errors, 'warnings': warnings}
    source = resolve_inside(root, project['source']['root'])
    x,y,w,h = project['profile']['viewport']; need(w>0 and h>0 and x+w<=256 and y+h<=192, 'Viewport outside 256x192 LCD')
    mem = project['profile']['heap_budget_bytes'] + project['profile']['reserve_bytes']
    limit = 4*1024**2 if project['profile']['id']=='ntr-baseline' else 16*1024**2
    need(mem <= limit, 'Configured memory plus reserve exceeds physical profile ceiling')
    warnings.append('A configured budget is not a measured runtime peak or hardware performance result.')
    assets = {}; names = {}; asset_paths = set()
    for a in docs['assets']['assets']:
        need(a['id'] not in assets, 'Duplicate asset id: '+a['id']); assets[a['id']] = a
        key = unicodedata.normalize('NFC', a['path']).casefold()
        need(key not in names, 'Duplicate/case-folded asset path: '+a['path']); names[key] = a['path']
        p = resolve_inside(root, a['path']); need(p.is_file(), 'Asset is not a regular file: '+a['path'])
        if not p.is_file(): continue
        asset_paths.add(a['path'])
        need(p.stat().st_size==a['bytes'], 'Asset byte count mismatch: '+a['id'])
        need(digest(p)==a['sha256'], 'Asset SHA256 mismatch: '+a['id'])
        if a['format']=='rgb555-le':
            need(a['kind'] in ('image','ui') and 'width' in a and 'height' in a, 'RGB555 requires image dimensions: '+a['id'])
            if 'width' in a and 'height' in a:
                need(a['width']*a['height']*2==p.stat().st_size, 'RGB555 size mismatch: '+a['id'])
                raw=p.read_bytes(); need(all(b&128 for b in raw[1::2]), 'RGB555 opaque bit unset: '+a['id'])
        else: warnings.append('Opaque asset needs a codec-specific verifier before release: '+a['id'])
    scenes = {}; event_ids = set(); ops = set(); edges = {}; source_cache = {}
    for scene in docs['ir']['scenes']:
        sid=scene['id']; need(sid not in scenes, 'Duplicate scene id: '+sid); scenes[sid]=scene; edges[sid]=set()
    need(docs['ir']['entry'] in scenes, 'IR entry scene does not exist')
    for sid,scene in scenes.items():
        for e in scene['events']:
            need(e['id'] not in event_ids, 'Duplicate event id: '+e['id']); event_ids.add(e['id']); ops.add(e['op'])
            loc=e['source']; p=resolve_inside(source,loc['file']);
            if p not in source_cache: source_cache[p]=decode_source(p.read_bytes(),project['source']['encoding'])[0].splitlines()
            lines=source_cache[p]; need(loc['line']<=len(lines), 'Source line beyond EOF: '+e['id'])
            if loc['line']<=len(lines): need(loc['column']<=len(lines[loc['line']-1])+1, 'Source column beyond EOL: '+e['id'])
            a=e['args']
            targets=[a['target']] if e['op'] in ('branch','jump','call') else [v['target'] for v in a['options']] if e['op']=='choice' else []
            for target in targets: need(target in scenes, 'Unknown branch target: '+target); edges[sid].add(target)
            if e['op']=='layer': need(a['asset'] in assets, 'Missing layer asset: '+a['asset'])
    reachable=set(); pending=[docs['ir']['entry']]
    while pending:
        sid=pending.pop()
        if sid in reachable: continue
        reachable.add(sid); pending.extend(edges.get(sid,set())-reachable)
    for sid in scenes.keys()-reachable: warnings.append('Scene not graph-reachable from entry: '+sid)
    # Reachability follows declared edges, not TJS condition satisfiability.
    required={'ir.'+op+'.1' for op in ops}; runtime=project['runtime']
    if release:
        need(runtime['status']=='integrated','Release blocked: runtime is not integrated')
        need(required <= set(runtime['capabilities']), 'Release blocked: runtime lacks required IR capabilities')
        need(project['adapter']['status']=='verified','Release blocked: adapter is not verified')
        if 'artifact' in runtime and 'sha256' in runtime:
            artifact=resolve_inside(root,runtime['artifact']); need(digest(artifact)==runtime['sha256'],'Runtime artifact digest mismatch')
        else: errors.append('Release blocked: runtime artifact and digest missing')
        required_tests={'flow.paths','render.keyframes','ui.transitions','save.resume','audio.sync','performance'}
        tests=docs['acceptance']['tests']; need(len({t['id'] for t in tests})==len(tests),'Duplicate acceptance test id')
        passed={t['id'] for t in tests if t['status']=='passed' and t['profile']==project['profile']['id']}
        need(required_tests <= passed,'Release blocked: required acceptance checks not passed')
        need(not docs['acceptance']['unresolved'],'Release blocked: unresolved compatibility issues')
        for t in tests:
            if t['status']!='passed': continue
            need('evidence' in t,'Passed test missing evidence: '+t['id'])
            if 'evidence' in t: resolve_inside(root,t['evidence'])
            if t['kind'] in ('emulator','hardware'): need(t.get('artifact_sha256')==runtime.get('sha256') and 'sha256' in runtime,'Evidence refers to another runtime artifact: '+t['id'])
            if t['id'] in ('render.keyframes','ui.transitions','save.resume','audio.sync'): need(t['kind']!='host','Visual/runtime checks require emulator or hardware evidence: '+t['id'])
            if t['id']=='performance': need(t['kind']=='hardware','Performance certification requires hardware evidence')
        for p in root.rglob('*'):
            if p.is_file() and ('save' in p.relative_to(root).parts or p.suffix.lower() in ('.sav','.csav')): errors.append('Release blocked: personal save file in project: '+p.relative_to(root).as_posix())
        for a in assets.values(): need(a['format']!='opaque','Release blocked: opaque asset has no integrated codec verifier: '+a['id'])
        warnings.append('Evidence declarations and file hashes cannot prove authenticity; maintainer review is still required.')
    return {'tool_version':VERSION,'stage':'release-contract' if release else 'preflight',
            'valid':not errors,'release_ready':bool(release and not errors),'errors':errors,'warnings':warnings,
            'scenes':len(scenes),'events':len(event_ids),'assets':len(assets),
            'required_capabilities':sorted(required),'graph_reachable_scenes':sorted(reachable)}

def simulate(manifest, choices, max_steps=10000):
    check=validate_project(manifest)
    if not check['valid']: raise ContractError('Preflight failed: '+'; '.join(check['errors']))
    project=read_json(manifest); root=Path(manifest).resolve().parent
    ir=read_json(resolve_inside(root,project['ir'])); scenes={s['id']:s['events'] for s in ir['scenes']}
    state={'story':{},'global':{},'temp':{},'unlocks':[], 'front':{},'back':{},'clock_us':0}
    sid=ir['entry']; pc=0; stack=[]; trace=[]; choice_iter=iter(choices)
    for step in range(max_steps):
        if pc>=len(scenes[sid]): raise ContractError('Scene falls off end without transfer: '+sid)
        e=scenes[sid][pc]; pc+=1; op=e['op']; a=e['args']; record={'event':e['id'],'scene':sid,'op':op,'clock_us':state['clock_us']}
        if op=='text': record['text']=a['text']; record['speaker']=a.get('speaker','')
        elif op=='wait': state['clock_us']+=a['duration_us']
        elif op=='set': state[a['scope']][a['key']]=a['value']
        elif op=='branch':
            if a['key'] not in state[a['scope']]: raise ContractError('Read of uninitialized variable: '+a['key'])
            value=state[a['scope']][a['key']]
            if type(value) is type(a['equals']) and value==a['equals']: sid=a['target']; pc=0
        elif op=='jump': sid=a['target']; pc=0
        elif op=='call':
            if len(stack)>=64: raise ContractError('Call stack limit')
            stack.append((sid,pc)); sid=a['target']; pc=0
        elif op=='return':
            if not stack: raise ContractError('Return without call')
            sid,pc=stack.pop()
        elif op=='choice':
            try: index=next(choice_iter)
            except StopIteration as ex: raise ContractError('Choice input required; no automatic default') from ex
            if not 0<=index<len(a['options']): raise ContractError('Choice index outside range')
            record['choice']=index; sid=a['options'][index]['target']; pc=0
        elif op=='layer': state[a['page']][a['id']]=copy.deepcopy(a)
        elif op=='clear': state[a['page']].pop(a['id'],None)
        elif op=='present': state['front']=copy.deepcopy(state['back']); state['clock_us']+=a['transition_us']
        elif op=='unlock':
            if a['item'] not in state['unlocks']: state['unlocks'].append(a['item'])
        elif op=='end':
            if stack: raise ContractError('End reached with pending calls')
            trace.append(record)
            try: next(choice_iter)
            except StopIteration: return {'kind':'reference-flow-only','rendered':False,'trace':trace,'state':state}
            raise ContractError('Unused choice inputs')
        else: raise ContractError('Reference executor has no handler: '+op)
        trace.append(record)
    raise ContractError('Step limit exceeded; possible loop')

def emit(value, out=None):
    text=json.dumps(value,ensure_ascii=False,indent=2)+'\n'
    if out:
        p=Path(out); p.parent.mkdir(parents=True,exist_ok=True); p.write_text(text,encoding='utf-8')
    print(text,end='')

def main(argv=None):
    # JSON output is UTF-8 on every host, including redirected Windows consoles.
    # Embedded callers may supply StringIO or another stream without reconfigure.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='cmd',required=True)
    sub.add_parser('doctor')
    p=sub.add_parser('scan'); p.add_argument('source'); p.add_argument('--encoding',default='auto',choices=['auto','utf-8','utf-8-sig','utf-16','cp932','gb18030']); p.add_argument('--out')
    p=sub.add_parser('validate'); p.add_argument('project'); p.add_argument('--release',action='store_true'); p.add_argument('--out')
    p=sub.add_parser('simulate'); p.add_argument('project'); p.add_argument('--choices',default=''); p.add_argument('--out')
    args=parser.parse_args(argv)
    try:
        if args.cmd=='doctor': emit({'project':'Nietono','direct_upstream':'NDS CPyMO','tool_version':VERSION,'python':sys.version.split()[0],'runtime_included':False,'supports':['scan','validate','simulate'],'not_implemented':['KRKR conversion','NDS IR runtime','XP3 extraction','TJS execution','NDS rendering']}); return 0
        if args.cmd=='scan':
            result=scan(args.source,args.encoding); emit(result,args.out); return 2 if result['adapter_review_required'] else 0
        if args.cmd=='validate':
            result=validate_project(args.project,args.release); emit(result,args.out); return 0 if result['valid'] else 4 if args.release else 2
        if args.cmd=='simulate':
            choices=[] if not args.choices else [int(s) for s in args.choices.split(',')]
            emit(simulate(args.project,choices),args.out); return 0
    except (ContractError,OSError,ValueError,KeyError) as e:
        emit({'valid':False,'error':str(e)},getattr(args,'out',None)); return 3

if __name__=='__main__':
    raise SystemExit(main())

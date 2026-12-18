import copy,importlib.util,json,os,subprocess,sys,tempfile,unittest
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import knds

class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.p=Path(self.temp.name)/'project'
        shutil.copytree(ROOT/'examples/minimal',self.p);self.file=self.p/'project.json'
    def tearDown(self):self.temp.cleanup()
    def edit(self,name,fn):
        p=self.p/name;obj=knds.read_json(p);fn(obj);p.write_text(json.dumps(obj,ensure_ascii=False),encoding='utf-8')
    def result(self):return knds.validate_project(self.file)
    def test_valid_preflight_is_not_release(self):
        r=self.result();self.assertTrue(r['valid']);self.assertFalse(r['release_ready'])
    def test_release_is_blocked_without_backend_or_tests(self):
        r=knds.validate_project(self.file,True);self.assertFalse(r['valid']);self.assertTrue(any('runtime is not integrated' in e for e in r['errors']))
    def test_asset_corruption(self):
        p=self.p/'assets/checker.rgb555';p.write_bytes(p.read_bytes()+b'x');self.assertFalse(self.result()['valid'])
    def test_asset_path_escape(self):
        self.edit('assets.json',lambda a:a['assets'][0].update(path='../outside'));self.assertRaises(knds.ContractError,self.result)
    def test_unknown_project_fields(self):
        self.edit('project.json',lambda a:a.update(guess=True));self.assertFalse(self.result()['valid'])
    def test_unknown_ir_operation(self):
        self.edit('ir.json',lambda a:a['scenes'][0]['events'][0].update(op='execute_tjs'));self.assertFalse(self.result()['valid'])
    def test_missing_ir_argument(self):
        self.edit('ir.json',lambda a:a['scenes'][0]['events'][0]['args'].pop('opacity'));self.assertFalse(self.result()['valid'])
    def test_bad_jump_target(self):
        self.edit('ir.json',lambda a:a['scenes'][1]['events'][-1]['args'].update(target='absent'));self.assertFalse(self.result()['valid'])
    def test_duplicate_event(self):
        self.edit('ir.json',lambda a:a['scenes'][1]['events'][0].update(id='start.text'));self.assertFalse(self.result()['valid'])
    def test_case_colliding_asset_path(self):
        def change(a):
            b=copy.deepcopy(a['assets'][0]);b['id']='other';b['path']='assets/CHECKER.rgb555';a['assets'].append(b)
        if not (self.p/'assets/CHECKER.rgb555').exists():shutil.copyfile(self.p/'assets/checker.rgb555',self.p/'assets/CHECKER.rgb555')
        self.edit('assets.json',change);self.assertFalse(self.result()['valid'])
    def test_symlink_escape(self):
        if os.name=='nt':self.skipTest('Symlink privilege is not guaranteed')
        outside=Path(self.temp.name)/'outside';outside.write_text('x');(self.p/'assets/link').symlink_to(outside)
        self.assertRaises(knds.ContractError,knds.resolve_inside,self.p,'assets/link')
    def test_viewport_overflow(self):
        self.edit('project.json',lambda a:a['profile'].update(viewport=[0,24,256,192]));self.assertFalse(self.result()['valid'])
    def test_ntr_memory_ceiling(self):
        self.edit('project.json',lambda a:a['profile'].update(heap_budget_bytes=4*1024**2));self.assertFalse(self.result()['valid'])
    def test_source_mapping_eof(self):
        self.edit('ir.json',lambda a:a['scenes'][0]['events'][0]['source'].update(line=999));self.assertFalse(self.result()['valid'])
    def test_both_routes_preserved(self):
        left=knds.simulate(self.file,[0]);right=knds.simulate(self.file,[1]);self.assertEqual(left['state']['story']['route'],'left');self.assertEqual(right['state']['story']['route'],'right');self.assertEqual(left['state']['unlocks'],['demo.completed'])
    def test_no_silent_default_choice(self):self.assertRaises(knds.ContractError,knds.simulate,self.file,[])
    def test_bad_choice_rejected(self):self.assertRaises(knds.ContractError,knds.simulate,self.file,[2])
    def test_unused_choices_rejected(self):self.assertRaises(knds.ContractError,knds.simulate,self.file,[0,1])
    def test_layer_committed_once_without_aliasing(self):
        r=knds.simulate(self.file,[0]);self.assertEqual(r['state']['front']['background']['opacity'],255);self.assertEqual(r['state']['clock_us'],250000)
        r['state']['back']['background']['opacity']=0;self.assertEqual(r['state']['front']['background']['opacity'],255)
    def test_literal_newline_not_runtime_escape(self):
        self.edit('ir.json',lambda a:a['scenes'][0]['events'][3]['args'].update(text='第一行\n第二行'))
        r=knds.simulate(self.file,[0]);self.assertEqual(next(t['text'] for t in r['trace'] if t['op']=='text'),'第一行\n第二行')
    def test_cli_unicode_with_legacy_console_encoding(self):
        text='第一行\n第二行'
        self.edit('ir.json',lambda a:a['scenes'][0]['events'][3]['args'].update(text=text))
        env=dict(os.environ,PYTHONIOENCODING='cp1252',PYTHONUTF8='0')
        out=self.p/'trace.json'
        r=subprocess.run([sys.executable,str(ROOT/'tools/knds.py'),'simulate',str(self.file),'--choices','0','--out',str(out)],env=env,capture_output=True)
        self.assertEqual(r.returncode,0,r.stderr.decode('utf-8',errors='replace'))
        result=json.loads(r.stdout.decode('utf-8'))
        self.assertEqual(next(t['text'] for t in result['trace'] if t['op']=='text'),text)
        self.assertEqual(result,knds.read_json(out))
    def test_duplicate_json_keys_rejected(self):
        p=self.p/'dup.json';p.write_text('{"a":1,"a":2}');self.assertRaises(knds.ContractError,knds.read_json,p)
    def test_nonfinite_numbers_rejected(self):
        p=self.p/'bad.json';p.write_text('{"a":NaN}');self.assertRaises(knds.ContractError,knds.read_json,p)
    def test_exponent_overflow_rejected(self):
        p=self.p/'bad.json';p.write_text('{"a":1e9999}');self.assertRaises(knds.ContractError,knds.read_json,p)
    def test_source_digest_stable(self):self.assertEqual(knds.digest(self.p/'source/first.ks'),knds.digest(ROOT/'examples/minimal/source/first.ks'))
    def test_pixel_opaque_bit_even_with_updated_hash(self):
        p=self.p/'assets/checker.rgb555';raw=bytearray(p.read_bytes());raw[1]&=127;p.write_bytes(raw)
        self.edit('assets.json',lambda a:a['assets'][0].update(sha256=knds.digest(p)))
        self.assertTrue(any('opaque bit' in e for e in self.result()['errors']))
    def test_layer_ids_one_and_ten_remain_distinct(self):
        def change(a):
            ev=a['scenes'][0]['events'];other=copy.deepcopy(ev[0]);other['id']='start.layer10';other['args']['id']='10';ev[0]['args']['id']='1';ev.insert(1,other)
        self.edit('ir.json',change);r=knds.simulate(self.file,[0]);self.assertEqual(set(r['state']['front']),{'1','10'})
    def test_call_return_preserves_continuation(self):
        def change(a):
            ev=a['scenes'][1]['events'];call=copy.deepcopy(ev[0]);call.update(id='left.call',op='call',args={'target':'sub'});ev.insert(1,call)
            ret=copy.deepcopy(call);ret.update(id='sub.return',op='return',args={});a['scenes'].append({'id':'sub','events':[ret]})
        self.edit('ir.json',change);r=knds.simulate(self.file,[0]);self.assertIn('left.text',[t['event'] for t in r['trace']])
    def test_return_without_call_rejected(self):
        self.edit('ir.json',lambda a:a['scenes'][0]['events'][0].update(op='return',args={}))
        self.assertRaises(knds.ContractError,knds.simulate,self.file,[0])
    def test_boolean_does_not_coerce_to_integer(self):
        def change(a):
            ev=a['scenes'][0]['events'];ev[2]['args']['value']=True
            branch=copy.deepcopy(ev[2]);branch.update(id='start.branch',op='branch',args={'scope':'story','key':'route','equals':1,'target':'right'});ev.insert(3,branch)
        self.edit('ir.json',change);self.assertEqual(knds.simulate(self.file,[0])['state']['story']['route'],'left')
    def test_uninitialized_variable_rejected(self):
        def change(a):a['scenes'][0]['events'][0].update(op='branch',args={'scope':'story','key':'absent','equals':0,'target':'left'})
        self.edit('ir.json',change);self.assertRaises(knds.ContractError,knds.simulate,self.file,[0])
    def test_reference_loop_limit(self):
        self.edit('ir.json',lambda a:a['scenes'][0]['events'][0].update(op='jump',args={'target':'start'}))
        self.assertRaises(knds.ContractError,knds.simulate,self.file,[],20)
    def test_cli_release_exit_code(self):
        r=subprocess.run([sys.executable,str(ROOT/'tools/knds.py'),'validate',str(self.file),'--release'],capture_output=True,text=True)
        self.assertEqual(r.returncode,4);self.assertFalse(json.loads(r.stdout)['release_ready'])
    def test_scene_fallthrough_is_error(self):
        self.edit('ir.json',lambda a:a['scenes'][3]['events'].pop())
        self.assertRaises(knds.ContractError,knds.simulate,self.file,[0])
    def test_schema_sources_regenerate_exactly(self):
        from make_schemas import schemas
        for name,s in schemas().items():
            saved=knds.read_json(ROOT/'schemas'/(name+'.schema.json'));saved.pop('$schema');saved.pop('title');self.assertEqual(saved,s)

class ScannerTests(unittest.TestCase):
    def test_quoted_closing_bracket(self):self.assertEqual(knds.lex_kag('[font face="a]b"]')[0]['attributes_raw'],'face="a]b"')
    def test_escaped_open_bracket_is_not_tag(self):self.assertEqual(knds.lex_kag('a[[b] c[r]')[0]['tag'],'r')
    def test_command_and_comments(self):self.assertEqual([r['tag'] for r in knds.lex_kag('; [bad]\n @wait time=10\ntext[r]')],['wait','r'])
    def test_tjs_body_is_not_kag(self):self.assertEqual([r['tag'] for r in knds.lex_kag('[iscript]\nvar x=[1,2,3];\n[endscript]\n[p]')],['iscript','endscript','p'])
    def test_unclosed_tjs_rejected(self):self.assertRaises(knds.ContractError,knds.lex_kag,'[iscript]\nvar x=1;')
    def test_unclosed_quote_rejected(self):self.assertRaises(knds.ContractError,knds.lex_kag,'[image storage="bad]')
    def test_utf16_bom(self):self.assertEqual(knds.decode_source('青子[p]'.encode('utf-16'))[0],'青子[p]')
    def test_no_encoding_guess(self):self.assertRaises(knds.ContractError,knds.decode_source,'あ'.encode('cp932'))
    def test_explicit_encoding(self):self.assertEqual(knds.decode_source('あ'.encode('cp932'),'cp932')[0],'あ')
    def test_custom_and_dynamic_reported(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'first.ks').write_text('[custom]\n[wait time=&f.t]\n[eval exp="f.x=1"]',encoding='utf-8')
            r=knds.scan(d);self.assertEqual(len(r['adapter_review_required']),3);self.assertFalse(r['converted'])
    def test_no_source_not_successful_port(self):
        with tempfile.TemporaryDirectory() as d:self.assertTrue(knds.scan(d)['adapter_review_required'])

if __name__=='__main__':unittest.main()

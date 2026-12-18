"""Build local JSON Schema contracts. Newly written reference code: MIT."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = '0.1.0-draft.1'
STR = {'type': 'string', 'minLength': 1}
ID = {'type': 'string', 'pattern': r'^[a-zA-Z0-9][a-zA-Z0-9_.:-]{0,127}$'}
SHA = {'type': 'string', 'pattern': '^[0-9a-f]{64}$'}
VAL = {'type': ['string', 'integer', 'boolean']}

def obj(props, required=None):
    return {'type': 'object', 'properties': props,
            'required': list(props) if required is None else required,
            'additionalProperties': False}

def array(items, minimum=0):
    return {'type': 'array', 'items': items, 'minItems': minimum}

def enum(*values):
    return {'enum': list(values)}

def integer(low=0, high=2**31-1):
    return {'type': 'integer', 'minimum': low, 'maximum': high}

SOURCE = obj({'file': STR, 'line': integer(1), 'column': integer(1)})
OP_ARGS = {
    'text': obj({'text': STR, 'speaker': {'type': 'string'}}, ['text']),
    'wait': obj({'duration_us': integer(0, 4294967295)}),
    'set': obj({'scope': enum('story', 'global', 'temp'), 'key': ID, 'value': VAL}),
    'branch': obj({'scope': enum('story', 'global', 'temp'), 'key': ID,
                   'equals': VAL, 'target': ID}),
    'jump': obj({'target': ID}),
    'call': obj({'target': ID}),
    'return': obj({}),
    'end': obj({}),
    'choice': obj({'options': array(obj({'text': STR, 'target': ID}), 1)}),
    'layer': obj({'id': ID, 'page': enum('front', 'back'), 'asset': ID,
                  'transform': {'type': 'array', 'items': {'type': 'number'},
                                'minItems': 6, 'maxItems': 6},
                  'opacity': integer(0, 255), 'visible': {'type': 'boolean'},
                  'blend': enum('normal')}),
    'clear': obj({'id': ID, 'page': enum('front', 'back')}),
    'present': obj({'transition_us': integer(0, 4294967295)}),
    'unlock': obj({'item': ID}),
}

def schemas():
    event = {'oneOf': [obj({'id': ID, 'op': {'const': name}, 'args': args,
                           'source': SOURCE}) for name, args in OP_ARGS.items()]}
    project = obj({
        'spec_version': {'const': VERSION},
        'game': obj({'id': ID, 'title': STR, 'content_version': STR}),
        'adapter': obj({'id': ID, 'version': STR, 'status': enum('example', 'experimental', 'verified')}),
        'source': obj({'root': STR, 'encoding': enum('utf-8', 'utf-8-sig', 'utf-16', 'cp932', 'gb18030')}),
        'profile': obj({'id': enum('ntr-baseline', 'twl-enhanced'),
                        'viewport': {'type': 'array', 'items': integer(), 'minItems': 4, 'maxItems': 4},
                        'fps': integer(1, 12), 'heap_budget_bytes': integer(1),
                        'reserve_bytes': integer(1)}),
        'runtime': obj({'id': ID, 'status': enum('not-integrated', 'integrated'),
                        'capabilities': {'type': 'array', 'items': ID, 'uniqueItems': True},
                        'artifact': STR, 'sha256': SHA}, ['id', 'status', 'capabilities']),
        'ir': STR, 'assets': STR, 'acceptance': STR,
    })
    ir = obj({'spec_version': {'const': VERSION}, 'entry': ID,
              'scenes': array(obj({'id': ID, 'events': array(event, 1)}), 1)})
    asset = obj({'id': ID, 'kind': enum('image', 'audio', 'clip', 'ui'), 'path': STR,
                  'sha256': SHA, 'bytes': integer(0), 'format': enum('rgb555-le', 'opaque'),
                  'width': integer(1, 2048), 'height': integer(1, 2048)},
                 ['id', 'kind', 'path', 'sha256', 'bytes', 'format'])
    assets = obj({'spec_version': {'const': VERSION}, 'assets': array(asset)})
    test = obj({'id': ID, 'kind': enum('host', 'emulator', 'hardware'),
                 'status': enum('not_run', 'passed', 'failed', 'blocked'),
                 'profile': enum('ntr-baseline', 'twl-enhanced'), 'artifact_sha256': SHA,
                 'evidence': STR, 'notes': {'type': 'string'}},
                ['id', 'kind', 'status', 'profile', 'notes'])
    acceptance = obj({'spec_version': {'const': VERSION}, 'tests': array(test),
                      'unresolved': array(STR)})
    return {'project': project, 'ir': ir, 'assets': assets, 'acceptance': acceptance}

def main():
    folder = ROOT / 'schemas'; folder.mkdir(exist_ok=True)
    for name, schema in schemas().items():
        schema = {'$schema': 'https://json-schema.org/draft/2020-12/schema',
                  'title': 'KNDS draft ' + name, **schema}
        (folder / (name + '.schema.json')).write_text(
            json.dumps(schema, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

if __name__ == '__main__':
    main()

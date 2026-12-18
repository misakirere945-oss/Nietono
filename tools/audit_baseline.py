"""Record selected local baseline evidence without copying engine implementations.

New independent tooling: MIT. Paths in the output are relative to named inputs.
"""
import argparse,hashlib,json,re
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument('--engine-root',required=True);p.add_argument('--legacy-tools-root',required=True);p.add_argument('--fix-root',required=True);p.add_argument('--out',required=True);a=p.parse_args()
    roots={'engine-v0.3.34':Path(a.engine_root),'legacy-tools':Path(a.legacy_tools_root),'fix-v0.3.35':Path(a.fix_root)}
    selected={
        'engine-v0.3.34':['cpymo-backends/nds/source/main.c','cpymo-backends/nds/source/mahoyo-direct-path.h','cpymo-backends/nds/source/mahoyo-cg34.h','cpymo-backends/nds/source/mahoyo-media34.h','cpymo-backends/nds/source/archive-mahoyo-nds.h','cpymo-backends/nds/source/config-mahoyo-nds.h','cpymo-backends/nds/source/rmenu-mahoyo-nds.h','cpymo-backends/nds/source/save-dir-nds.h','cpymo-backends/nds/source/nms-reader.h','cpymo-backends/nds/source/npl4-reader.h','cpymo-backends/nds/engine.nds'],
        'legacy-tools':['full_compile.py','full_scene.py','prologue_scene.py','nms_codec.py','xp3_reader.py'],
        'fix-v0.3.35':['build35.py','build-report.json']}
    patterns=['mahoyo_nds_full','NMS_UI_MODE','S_CG34_','m01s','scale=min(.25','def source_path','def corrected','parse_track','presentation_fps']
    rows=[]
    for group,names in selected.items():
        for name in names:
            f=roots[group]/name;raw=f.read_bytes();row={'baseline':group,'path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
            if f.suffix in ('.c','.h','.py','.json'):
                text=raw.decode('utf-8-sig');row['line_count']=len(text.splitlines());row['matches']=[{'pattern':s,'lines':[i for i,line in enumerate(text.splitlines(),1) if s in line]} for s in patterns if s in text]
            rows.append(row)
    report={'audit_date':'2026-12-18','scope':'Selected source and runtime hashes; static inspection, not full-game or hardware validation.','git_commit_known':False,'files':rows}
    out=Path(a.out);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'baseline files recorded')

if __name__=='__main__':main()

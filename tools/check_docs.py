"""Check local Markdown links and required entry points; MIT."""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
errors=[]
for p in ROOT.rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if target.startswith(('http:','https:','mailto:','#')):continue
        name=target.split('#',1)[0]
        if name and not (p.parent/name).exists():errors.append(str(p.relative_to(ROOT))+': '+target)
for name in ['README.md','AGENTS.md','STATUS.md','LICENSE','NOTICE.md','schemas/project.schema.json','examples/minimal/project.json']:
    if not (ROOT/name).is_file():errors.append('Missing '+name)
if errors:raise SystemExit('\n'.join(errors))
print('Local documentation links and entry points passed')

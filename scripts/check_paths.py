#!/usr/bin/env python3
"""Check that every repo path in backticks and every relative Markdown link resolves.
Exit 1 on any broken one.

Usage:
    python3 scripts/check_paths.py
"""
import os,re,glob,collections,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
files=[p for p in glob.glob('**/*',recursive=True)+glob.glob('.claude/**/*',recursive=True)+glob.glob('.cursor/**/*',recursive=True) if os.path.isfile(p) and p.endswith(('.md','.mdc','.html')) and not p.startswith(('.pmm-spec','node_modules/')) and (not p.startswith('initiatives/') or p=='initiatives/README.md')]
roots=('.claude','.cursor','templates','docs','artifact','claude-ai','chatgpt','initiatives','marketplace','scripts','examples','.claude-plugin')
bad=collections.defaultdict(set)
for f in sorted(set(files)):
    s=open(f,errors='ignore').read()
    cands=[(m,'bt') for m in re.findall(r'`([^`\s]+)`',s)]+[(m,'ln') for m in re.findall(r'\]\(([^)\s]+)\)',s)]
    for c,kind in cands:
        if c.startswith(('http','mailto','#','/')) or '<' in c or '[' in c or '*' in c or '{' in c: continue
        p=c.split('#')[0]
        if not p: continue
        if kind=='ln' and '.' not in p and '/' not in p: continue  # placeholder such as (link)
        top=p.split('/')[0]
        if kind=='bt' and not (top in roots or p in ('CLAUDE.md','README.md','NOTICE.md','LICENSE')): continue
        if kind=='bt' and p.startswith('initiatives/'): continue
        ok=os.path.exists(os.path.join(os.path.dirname(f),p)) if kind=='ln' else (os.path.exists(p) or os.path.exists(os.path.join(os.path.dirname(f),p)))  # a skill names its own files from its folder
        if kind=='ln' and not ok and not p.startswith('..') and os.path.exists(p): ok=False
        if not ok: bad[p].add(f)
for p,fs in sorted(bad.items()): print(p,'<-',', '.join(sorted(fs))[:200])
print('paths: %d files checked, %s'%(len(set(files)),'%d broken'%len(bad) if bad else 'all resolve'))
sys.exit(1 if bad else 0)

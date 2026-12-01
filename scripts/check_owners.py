#!/usr/bin/env python3
"""Check that each of the 46 templates has exactly one owner agent, and that the agent's
Outputs section agrees with its stage table. Exit 1 on any problem.

Usage:
    python3 scripts/check_owners.py
"""
import glob,re,os,collections,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
own=collections.defaultdict(list)
for f in glob.glob('.claude/agents/*.md'):
    slug=os.path.basename(f)[:-3]
    s=open(f).read()
    if '## Outputs\n' not in s: continue
    outs=s.split('## Outputs\n',1)[1].split('\n## ',1)[0]
    for line in outs.splitlines():
        m=re.search(r'`templates/[^/]+/([^`]+)\.md`',line)
        if m and 'Contribut' not in line: own[m.group(1)].append(slug)
# also check Stage table "Owns"
own2=collections.defaultdict(list)
names={}
for p in glob.glob('templates/*/*.md'):
    if p.endswith('README.md'): continue
    t=os.path.basename(p)[:-3]
    names[t]=open(p).readline().split('— ',1)[1].strip()
for f in glob.glob('.claude/agents/*.md'):
    slug=os.path.basename(f)[:-3]
    for m in re.finditer(r'\| (?:Owns|Owns the) ([^|;]+)',open(f).read()):
        for n in m.group(1).split(','):
            n=n.strip().replace('the ','',1) if n.strip().startswith('the ') else n.strip()
            n=n.split(';')[0].strip()
            for t,nm in names.items():
                if nm==n: own2[t].append(slug)
bad=[]
for t in sorted(names):
    if len(own[t])!=1: bad.append('BAD outputs %s %s'%(t,own[t]))
    if len(own2[t])!=1: bad.append('BAD stage-table %s %s'%(t,own2[t]))
    if own[t]!=own2[t]: bad.append('MISMATCH %s %s %s'%(t,own[t],own2[t]))
if len(names)!=46: bad.append('expected 46 templates, found %d'%len(names))
for b in bad: print(b)
print('owners: %d templates, %s'%(len(names),'%d problems'%len(bad) if bad else 'each has one owner'))
sys.exit(1 if bad else 0)

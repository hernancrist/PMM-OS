#!/usr/bin/env python3
"""Regenerate the Cursor mirror (.cursor/agents/*.md) from the canonical agents in .claude/agents/.

Usage:
    python3 scripts/regen_cursor.py
"""
import glob,re,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SPECIAL={'pmm-orchestrator','governance-check','pmm-publisher'}
OWNER={}
for f in glob.glob('.claude/agents/*.md'):
    s=open(f).read()
    if '## Outputs\n' in s:
        for line in s.split('## Outputs\n',1)[1].split('Make each output',1)[0].splitlines():
            m=re.search(r'`(templates/[^`]+)`',line)
            if m and 'Contribut' not in line: OWNER[m.group(1)]=re.search(r'You are the \*\*(.+?)\*\*',s).group(1)
for f in sorted(glob.glob('.claude/agents/*.md')):
    slug=os.path.basename(f)[:-3]
    s=open(f).read()
    desc=re.search(r'^description: "(.*)"$',s,re.M).group(1)
    cf='.cursor/agents/'+slug+'.md'
    if slug in SPECIAL:
        c=open(cf).read()
        c=re.sub(r'^description: ".*"$',lambda m:'description: "%s"'%desc,c,count=1,flags=re.M)
        c=c.replace('`stage <n>`','`task <n>`')
        open(cf,'w').write(c); continue
    title=re.search(r'You are the \*\*(.+?)\*\*',s).group(1)
    role=s.split('## Role\n\n',1)[1].split('\n\n',1)[0]
    role=role.replace('You are the **%s** for PMM OS.'%title,'You are the %s for PMM OS.'%(title if title.endswith(' Agent') else title+' agent'))
    resp=s.split('This agent:\n',1)[1].split('\n\n',1)[0]
    outs=s.split('## Outputs\n',1)[1].split('Make each output',1)[0]
    owned=[];contrib=[]
    for line in outs.splitlines():
        m=re.search(r'`(templates/[^`]+)`',line)
        if not m: continue
        (contrib if 'Contribut' in line else owned).append(m.group(1))
    parts=[]
    if owned: parts.append('Fill %s into `initiatives/<initiative-slug>/<stage-folder>/`.'%', '.join('`%s`'%o for o in owned))
    if not parts and not contrib: parts.append('Do the work in the full specification above; it makes no deliverable template of its own.')
    if contrib: parts.append('Contribute to %s (each owned by %s).'%(', '.join('`%s`'%o for o in contrib), ' / '.join(sorted(set(OWNER[o] for o in contrib)))))
    body=f'''---
name: {slug}
description: "{desc}"
model: inherit
---

# {title}

{role}

## Before Starting

Read these canonical files:
1. `.claude/agents/{slug}.md` — Full {title} specification
2. `.claude/skills/clear-output.md` — Output style (always on)
3. `.claude/skills/guided-questions.md` — Ask before you write (always on)
4. `docs/reference/document-format.md` — Standard document header

## Your Responsibilities

{resp}

## Output

{' '.join(parts)} Update `initiatives/<initiative-slug>/progress.yaml`. Nothing publishes without the PMM's approval and a Governance Check pass.
'''
    open(cf,'w').write(body)
print('ok')

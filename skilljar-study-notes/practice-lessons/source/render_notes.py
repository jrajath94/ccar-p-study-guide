import json, glob, re
from collections import defaultdict, Counter
T=json.load(open('/home/claude/work/topics.json'))
order=[u[0] for d in T['domains'] for u in d['units']]
titles={u[0]:u[1] for d in T['domains'] for u in d['units']}
doms=[(d['id'],d['title'],d.get('weight','')) for d in T['domains']]
L={o['id']:o for o in json.load(open('lessons_final.json'))}
R=[]
for f in sorted(glob.glob('merged/batch_*.json')): R+=json.load(open(f))
for r in R:
    if r.get('unit') not in titles: r['unit']=Counter(L[i]['unit'] for i in r['ids'] if i in L).most_common(1)[0][0]
    r['n']=len({re.sub(r'\s+',' ',L[i]['src']) for i in r['ids'] if i in L})
    r['srcs']=sorted({L[i]['src'] for i in r['ids'] if i in L})
json.dump(R,open('rules.json','w'),indent=0)
def cell(s): return str(s or '').replace('|','/').replace('\n',' ').strip()
def strip_if(rule):
    m=re.match(r'\s*If (.*?), choose (.*)$',rule,re.S)
    return (m.group(1),m.group(2)) if m else ('',rule)
by=defaultdict(list)
for r in R: by[r['unit']].append(r)
for u in by: by[u].sort(key=lambda r:-r['n'])
nq=len({re.sub(r'\s+',' ',o['src']) for o in L.values()})
out=['# CCAR-P practice lessons: revision notes\n','```{=html}\n<style>\nbody{font-size:10pt;line-height:1.45;max-width:980px}\ntable{font-size:8.6pt;line-height:1.32;margin:6px 0 10px}\nth,td{padding:3px 5px !important}\nh2{margin:18px 0 8px} h3{margin:14px 0 6px}\ntable td:last-child{text-align:center}\n</style>\n```\n',
'::: meta\nReader: Rajju, CCAR-P exam. Use: one pass after the 2-hour notes. Source: '+f'{nq} practice questions (11 uploaded exams, the question bank, the practice test). {len(L)} lessons, merged into {len(R)} atomic rules. "Seen" counts the questions that test a rule.\n:::\n',
'## How to read a stem\n','```mermaid\nflowchart TD\n  A[Read the last sentence] --> B[Name the ask: first step, best, cheapest, how many]\n  B --> C[Mark the binding constraint]\n  C --> D{Constraint type}\n  D -->|Cost or latency| E[Smallest change that meets the number]\n  D -->|Safety or compliance| F[Control in code or config, not in a prompt]\n  D -->|Quality| G[Measure with evals before you change the model]\n  E --> H[Remove options that break a constraint]\n  F --> H\n  G --> H\n  H --> I[Pick the option at the right layer]\n```\n',
'::: tip\n**How to use these notes.** Read the "If" column. Say the move before you read it. Read the trap only for rules you miss. A rule with a high "Seen" count is tested often.\n:::\n',
'## The most tested rules\n','| Unit | If the stem says | Choose | Seen |\n|------|----------------------------------------|----------------------------------------|---|']
top=sorted(R,key=lambda r:-r['n'])[:40]
for r in top:
    a,b=strip_if(r['rule']); out.append(f"| {r['unit']} | {cell(a)} | {cell(b)} | {r['n']} |")
out.append('')
for did,dt,w in doms:
    us=[u for u in order if u.startswith(did) and by.get(u)]
    if not us: continue
    cnt=sum(len(by[u]) for u in us)
    out.append(f'## {did} {dt}\n')
    out.append(f'::: meta\nWeight: {w}. {cnt} rules.\n:::\n')
    mm=['```markmap',f'# {did} {dt}']
    for u in us:
        mm.append(f'## {u} {titles[u]}')
        for r in by[u][:5]: mm.append(f"### {cell(r['concept'])}")
    mm.append('```\n'); out+=mm
    for u in us:
        out.append(f'### {u} {titles[u]}\n')
        out.append('| Concept | If the stem says, choose | Trap | Seen |\n|------------------|----------------------------------------------|------------------------------|---|')
        for r in by[u]:
            fact=f" Fact: {cell(r['fact']).rstrip('. ')}." if r.get('fact') else ''
            out.append(f"| **{cell(r['concept'])}** | {cell(r['rule'])}{fact} | {cell(r['trap'])} | {r['n']} |")
        out.append('')
open('/home/claude/sj/notes/ccarp-practice/practice-notes.md','w').write('\n'.join(out))
# 2h top block
two=['## What the practice questions test most\n','::: meta\n'+f'Source: {nq} practice questions, merged into {len(R)} rules. The full list is in the practice revision notes.'+'\n:::\n']
for did,dt,w in doms:
    rs=sorted([r for r in R if r['unit'].startswith(did)],key=lambda r:-r['n'])[:8]
    if not rs: continue
    two.append(f'### {did} {dt}\n\n| If the stem says | Choose | Trap |\n|------------------------------|------------------------------|------------------------------|')
    for r in rs:
        a,b=strip_if(r['rule']); two.append(f"| {cell(a)} | {cell(b)} | {cell(r['trap'])} |")
    two.append('')
open('/home/claude/sj/notes/ccarp-2h/07-practice.md','w').write('\n'.join(two))
print('rules',len(R),'questions',nq)

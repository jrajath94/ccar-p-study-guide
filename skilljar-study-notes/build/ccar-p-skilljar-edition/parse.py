import re, json
facts=[]; contra=[]
mod=None; incontra=False
for fn in ['/home/claude/sj/notes/gaps-m1.md','/home/claude/sj/notes/gaps-m2-m5.md']:
    for line in open(fn):
        m=re.match(r'^#{2,3} (M\d)\b',line)
        if m and 'contradiction' not in line.lower(): mod=m.group(1); incontra=False; continue
        if re.match(r'^#{2,3} .*[Cc]ontradiction',line): incontra=True; continue
        if not line.startswith('|') or re.match(r'^\|[-| ]+\|$',line.strip()) : continue
        cells=[c.strip() for c in line.strip().strip('|').split('|')]
        if cells[0].startswith('Missing fact') or cells[0].startswith('Old sheet'): continue
        if incontra:
            contra.append({'module':mod if 'm1' in fn else '', 'old':cells[0],'new':cells[1],'screen':cells[2] if len(cells)>2 else '','trust':cells[3] if len(cells)>3 else ''}); continue
        # find screen cell
        si=None
        for i,c in enumerate(cells[1:],1):
            if re.match(r'^(S\d|CERT|GLOSSARY|GLOSS|ALL|Q\d|Glossary|Cert|Course)',c): si=i;break
        if si is None:
            si=1 if len(cells)>=3 else None
        fact=' | '.join(cells[:si]) if si else cells[0]
        scr=cells[si] if si else ''
        why=' '.join(cells[si+1:]) if si else ' '.join(cells[1:])
        facts.append({'id':f'{mod}-{len([f for f in facts if f["module"]==mod])+1:03d}','module':mod,'fact':fact,'screen':scr,'why':why})
json.dump({'facts':facts,'contra':contra},open('facts.json','w'),indent=1)
from collections import Counter
print(len(facts),Counter(f['module'] for f in facts),len(contra))
print([f for f in facts if not re.match(r'^(S\d|CERT|GLOSS|Gloss)',f['screen'])][:8])

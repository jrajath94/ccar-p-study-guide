import json, re, html, pypdf
D=json.load(open('facts.json')); F=D['facts']
cur=open('/home/claude/work/out1/curriculum.html').read(); cs=open('cs/cheatsheet.html').read()
norm=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)))
nc, ns = norm(cur), norm(cs)
mc=[f['id'] for f in F if re.sub(r'\s+',' ',f['fact']) not in nc]
ms=[f['id'] for f in F if re.sub(r'\s+',' ',f['fact']) not in ns]
print('facts',len(F),'missing in curriculum',len(mc),mc[:5],'missing in cheatsheet',len(ms),ms[:5])
FIX=json.load(open('corrections.json'))
print('correction boxes', sum(1 for u,v in FIX.items() for x in v if re.sub(r'\s+',' ',x) not in nc), 'missing of', sum(len(v) for v in FIX.values()))
# old wrong text still present?
for bad in ['Low confidence or irreversible or costly','Foundry: Anthropic.','deploy managed files','Circuit breaker: Not in source','new agent workload that needs the quality bar, pick Opus']:
    print('cheatsheet still has', repr(bad), bad in ns)
# units/components
units=re.findall(r'<h2 id="u-[^"]+" class="unit-h">',cur); comps=re.findall(r'<h3 id="u-[^"]+-c\d+">',cur)
print('units',len(units),'components',len(comps),'part 11 blocks',cur.count('11. Skilljar course additions'))
# screens
tot={}
for m in ['m1','m2','m3','m4','m5']:
    t=open(f'/home/claude/sj/txt/ccarp-{m}.txt').read()
    tot[m.upper()]=sorted(set(re.findall(r'\bS(\d{2})\b',t)),key=int)
for m,scr in tot.items():
    have=set()
    for f in F:
        if f['module']==m: have|=set(re.findall(r'S(\d{2})',f['screen']))
    print(m,'screens in source',len(scr),'screens with new facts',len(have&set(scr)),'no new fact (old text already covers):',sorted(set(scr)-have,key=int))
# lint new text
BAN='delve leverage unlock robust seamless nuanced pivotal landscape realm tapestry underscore harness foster groundbreaking cutting-edge game-changing holistic multifaceted'.split()
new=' '.join(v for vs in FIX.values() for v in vs)+' '+open('/home/claude/work/build/skilljar_ed.py').read()+' '+open('cs/patch.py').read()+' '+' '.join(f['fact'] for f in F)
for ch,name in [('—','em dash'),('–','en dash')]: print(name, new.count(ch))
print('banned', [b for b in BAN if re.search(r'\b'+b+r'\b',new,re.I)])
prose=' '.join(v for vs in FIX.values() for v in vs)+' '.join(f['fact'] for f in F)
print('semicolons in prose', prose.count(';'), 'contractions', re.findall(r"\b\w+n't\b|\b\w+'(?:s|re|ll|ve|d)\b", prose)[:20])
for p in ['/home/claude/work/out1/curriculum.pdf','cs/cheatsheet.pdf']:
    t=' '.join((pg.extract_text() or '') for pg in pypdf.PdfReader(p).pages)
    print(p, 'pdf em/en dash', t.count('—'), t.count('–'), 'semicolons', t.count(';'))

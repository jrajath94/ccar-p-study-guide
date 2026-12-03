import json, re, math, os, sys
from collections import Counter, defaultdict
os.environ['CCAR_WORK']='/home/claude/work'
D=json.load(open('facts.json')); facts=D['facts']
T=json.load(open('/home/claude/work/topics.json'))
units={}
for d in T['domains']:
    for uid,title,_ in d['units']:
        u=json.load(open(f'/home/claude/work/units/{uid}.json'))
        parts=[title]*3+[u.get('task_statement','')]
        for c in u.get('components',[]):
            parts+= [c.get('name','')]*2+[c.get('first_principle',''),c.get('decision_rule',''),c.get('trap',''),c.get('exam_tie','')]+c.get('use_when',[])+c.get('steps',[])
        units[uid]=' '.join(parts)
STOP=set('the a an and or of to in for on is are be by with at as it its this that from not no when use one each can only than then into your you a b c d e s module screen exam old sheet skilljar course'.split())
def tok(s): return [w for w in re.findall(r'[a-z][a-z0-9_\-]+',s.lower()) if w not in STOP and len(w)>2]
docs={k:Counter(tok(v)) for k,v in units.items()}
N=len(docs); df=Counter()
for c in docs.values(): df.update(set(c))
idf={w:math.log((N+1)/(df[w]+1))+1 for w in df}
def vec(c): 
    v={w:n*idf.get(w,math.log(N+1)+1) for w,n in c.items()}; z=math.sqrt(sum(x*x for x in v.values())) or 1; return {w:x/z for w,x in v.items()}
UV={k:vec(c) for k,c in docs.items()}
def sim(a,b): return sum(x*b.get(w,0) for w,x in a.items())
PRI={'M1':['F','D1','D2','D3.7','D3.8','D5.4'],'M2':['D3','D4','F1','F3','D1.6','D1.1'],'M3':['D5','D4.2','D3.1','D2.2'],'M4':['D6','D5.4','D1.1','D1.6'],'M5':['D7','D3.7','D3.8']}
def ok(mod,uid): return any(uid==p or uid.startswith(p+'.') or (len(p)==1 and uid.startswith(p)) or (len(p)==2 and uid.split('.')[0]==p) for p in PRI[mod])
scr=defaultdict(list)
for f in facts: scr[(f['module'],f['screen'])].append(f)
SV={k:vec(Counter(tok(' '.join(x['fact']+' '+x['why'] for x in v)))) for k,v in scr.items()}
over=json.load(open('override.json')) if os.path.exists('override.json') else {}
for f in facts:
    fv=vec(Counter(tok(f['fact']+' '+f['why'])))
    sv=SV[(f['module'],f['screen'])]
    best=sorted(((0.6*sim(fv,UV[u])+0.4*sim(sv,UV[u]))*(1.0 if ok(f['module'],u) else 0.55),u) for u in UV)[::-1]
    f['unit']=best[0][1]; f['score']=round(best[0][0],3); f['alt']=best[1][1]
    k=f"{f['module']} {f['screen']}"
    if f['id'] in over: f['unit']=over[f['id']]
    elif k in over: f['unit']=over[k]
json.dump(D,open('facts.json','w'),indent=1)
# screen summary
for k,v in sorted(scr.items(), key=lambda kv:(kv[0][0], kv[0][1])):
    c=Counter(x['unit'] for x in v)
    print(k[0],k[1],len(v),dict(c.most_common(4)),'|',v[0]['fact'][:70])

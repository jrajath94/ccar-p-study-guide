import sys,re,glob,json
sys.path.insert(0,'/home/claude/sj')
from assemble import demote
B='/home/claude/sj/notes/'
cfg=json.load(open(sys.argv[1]))
outdir=B+cfg['out']+'/'
import os; os.makedirs(outdir,exist_ok=True)
for i,(d,name) in enumerate(cfg['mods'],1):
    cs=open(B+d+'/cheatsheet.md').read()
    cs=re.sub(r'^# .*\n','',cs,count=1)
    open(outdir+f'1{i:02d}-{d}.md','w').write(f'## {name}\n\n'+demote(cs,1))
traps='## All exam traps in one place\n\n'
for d,name in cfg['mods']:
    rows=[];hdr=None
    for p in sorted(glob.glob(B+d+'/part-*.md')):
        t=open(p).read()
        for m in re.finditer(r'^## Exam traps.*?(?=^## |\Z)',t,re.S|re.M):
            for l in m.group(0).split('\n'):
                if l.startswith('|'):
                    if hdr is None and not l.startswith('|---'): hdr=l; continue
                    if l.startswith('|---') or l==hdr: continue
                    rows.append(l)
    if rows:
        traps+=f'### {name}\n\n{hdr}\n|'+'---|'*(hdr.count('|')-1)+'\n'+'\n'.join(dict.fromkeys(rows))+'\n\n'
open(outdir+'900-traps.md','w').write(traps)
print('ok',len(traps))

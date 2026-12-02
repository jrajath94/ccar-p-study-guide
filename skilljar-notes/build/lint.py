import re,sys,glob
BAN="delve leverage unlock robust seamless nuanced pivotal landscape realm tapestry underscore harness foster groundbreaking cutting-edge game-changing holistic multifaceted".split()
for f in sys.argv[1:]:
    t=open(f).read(); issues=[]
    body=re.sub(r'```.*?```','',t,flags=re.S)
    for ch,n in [('—','em dash'),('–','en dash')]:
        if ch in t: issues.append(f'{n} x{t.count(ch)}')
    sc=len(re.findall(r';',body))
    if sc: issues.append(f'semicolon x{sc}')
    c=re.findall(r"\b\w+(?:n't|'re|'ll|'ve|'m|'d)\b|\b(?:it's|that's|let's|there's|what's)\b",body,re.I)
    if c: issues.append('contractions '+','.join(set(c))[:80])
    for b in BAN:
        if re.search(r'\b'+b+r'\b',body,re.I): issues.append('ban:'+b)
    if issues: print(f, issues)

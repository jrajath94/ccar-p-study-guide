import re,sys,glob,os
def demote(md,n=1):
    out=[];fence=False
    for l in md.split('\n'):
        if l.startswith('```'): fence=not fence
        if not fence and re.match(r'^#{1,5} ',l): l='#'*n+l
        out.append(l)
    return '\n'.join(out)
def section(path,title):
    """extract '## title' section up to next '## '"""
    t=open(path).read()
    m=re.search(r'^## '+re.escape(title)+r'.*?(?=^## |\Z)',t,re.S|re.M)
    return m.group(0) if m else ''
def lastpart(d): return sorted(glob.glob(d+'/part-*.md'))[-1]

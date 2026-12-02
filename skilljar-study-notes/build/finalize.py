import sys,shutil,os
from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject,DictionaryObject,TextStringObject
def clean_pdf(s,d):
    r=PdfReader(s); w=PdfWriter(); w.append(r)
    info=DictionaryObject({NameObject('/Author'):TextStringObject('Author')})
    w._info=w._add_object(info)
    with open(d,'wb') as fh: w.write(fh)
def run(src,dst,match=None):
    os.makedirs(dst,exist_ok=True)
    for f in sorted(os.listdir(src)):
        if match and not f.startswith(match): continue
        s=os.path.join(src,f); d=os.path.join(dst,f)
        if f.endswith('.pdf'): clean_pdf(s,d)
        elif f.endswith('.html'): shutil.copy(s,d)
if __name__=='__main__': run(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)

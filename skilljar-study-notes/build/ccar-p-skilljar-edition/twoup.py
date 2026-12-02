import sys, re
from pypdf import PdfReader, PdfWriter, Transformation, PageObject
def two_up(src, dst, sheet_w, sheet_h):
    r = PdfReader(src); w = PdfWriter()
    pw = float(r.pages[0].mediabox.width); ph = float(r.pages[0].mediabox.height)
    s = min((sheet_w/2)/pw, sheet_h/ph); off_y = (sheet_h - ph*s)/2
    pages = list(r.pages)
    for i in range(0, len(pages), 2):
        sh = PageObject.create_blank_page(width=sheet_w, height=sheet_h)
        for k, p in enumerate(pages[i:i+2]):
            off_x = k*sheet_w/2 + (sheet_w/2 - pw*s)/2
            sh.merge_transformed_page(p, Transformation().scale(s).translate(off_x, off_y))
        w.add_page(sh)
    for pg in w.pages: pg.compress_content_streams(level=9)
    w.metadata = None
    w.add_metadata({'/Author':'Author','/Title':'','/Creator':'','/Producer':'','/Subject':'','/Keywords':''})
    with open(dst,'wb') as f: w.write(f)
def clean(p):
    r = PdfReader(p); w = PdfWriter(clone_from=r); w.metadata=None
    w.add_metadata({'/Author':'Author','/Title':'','/Creator':'','/Producer':'','/Subject':'','/Keywords':''})
    with open(p,'wb') as f: w.write(f)
def fixprod(p):
    d=open(p,'rb').read()
    d=re.sub(rb'/Producer \((?:pypdf|PyPDF\d?)[^)]*\)', lambda m: b'/Producer ()' + b' '*(len(m.group(0))-12), d)
    open(p,'wb').write(d)
if __name__=='__main__':
    src=sys.argv[1]; base=sys.argv[2]
    clean(src); fixprod(src)
    two_up(src, base+'-2up-letter.pdf', 792, 612); fixprod(base+'-2up-letter.pdf')
    two_up(src, base+'-2up-a4.pdf', 841.89, 595.28); fixprod(base+'-2up-a4.pdf')

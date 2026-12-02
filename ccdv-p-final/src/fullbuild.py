"""Build the full CCDV-P cheatsheet. Usage: python3 fullbuild.py OUTDIR FONTDIR"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import fontface, clean_meta
from fullkit import CSS
from fullfront import p1, p2, p3, p4, recall, coverage, lasthour, LESSONS
from fulld1 import d1, d2, d3, d4
from fulld5 import d5, d6, d7, d8
from fullextra import ref1, ref2, snippets, practice_pages

HERE = os.path.dirname(os.path.abspath(__file__))


def twoup(src, dst, size):
    from pypdf import PdfReader, PdfWriter, Transformation, PageObject
    r = PdfReader(src)
    W, H = size
    w = PdfWriter()
    pages = list(r.pages)
    for i in range(0, len(pages), 2):
        sheet = PageObject.create_blank_page(width=W, height=H)
        for k, pg in enumerate(pages[i:i + 2]):
            pw, ph = float(pg.mediabox.width), float(pg.mediabox.height)
            s = min((W / 2) / pw, H / ph)
            tx = k * W / 2 + (W / 2 - pw * s) / 2
            ty = (H - ph * s) / 2
            sheet.merge_transformed_page(pg, Transformation().scale(s).translate(tx, ty))
        w.add_page(sheet)
    with open(dst, "wb") as f:
        w.write(f)


def main(out, fonts):
    body = (p1() + p2() + p3() + p4() + d1() + d2() + d3() + d4() + d5() + d6() + d7() + d8()
            + ref1() + ref2() + snippets() + practice_pages() + recall() + coverage(LESSONS) + lasthour())
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>CCDV-P Full Cheatsheet</title><style>'
            + fontface(fonts) + CSS + '</style></head><body>' + body + '</body></html>')
    hp = os.path.join(out, "ccdvp-full-cheatsheet.html")
    open(hp, "w").write(html)
    pp = os.path.join(out, "ccdvp-full-cheatsheet.pdf")
    subprocess.run(["node", os.path.join(HERE, "render_half.js"), hp, pp, "CCDV-P full cheatsheet"], check=True)
    for name, size in (("ccdvp-full-cheatsheet-2up-letter.pdf", (792, 612)), ("ccdvp-full-cheatsheet-2up-a4.pdf", (841.89, 595.28))):
        twoup(pp, os.path.join(out, name), size)
    for f in ("ccdvp-full-cheatsheet.pdf", "ccdvp-full-cheatsheet-2up-letter.pdf", "ccdvp-full-cheatsheet-2up-a4.pdf"):
        clean_meta(os.path.join(out, f))
    print("built")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

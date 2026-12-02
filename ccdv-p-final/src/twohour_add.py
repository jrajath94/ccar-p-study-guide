"""Addendum for the CCDV-P 2-hour set: exam guide content outside the Skilljar path.
Usage: python3 twohour_add.py OUTDIR FONTDIR ORIGINAL_2HOUR_PDF"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import fontface, clean_meta
import fullkit
from fullkit import CSS
from fullfront import p1, p3
from fulld1 import d1, d2, d3, d4
from fulld5 import d5, d6, d7, d8

HERE = os.path.dirname(os.path.abspath(__file__))
LETTER = "@page{size:8.5in 11in;margin:0.5in 0.5in 0.6in 0.5in}body{font-size:8.6pt}.tight td,.tight th{font-size:7.6pt}.map{font-size:7.6pt}.obj{font-size:8pt}.unit h3{font-size:10pt}.cn{font-size:8.8pt}.dh{font-size:12pt}h1{font-size:16pt}h2{font-size:11pt}.box h4{font-size:9.4pt}.ph{font-size:7.6pt}"


def intro():
    return ('<section class="page"><h1>Addendum: what the exam guide adds to the 2-hour set</h1>'
            '<div class="sub">Reader: the candidate, after the 2-hour pass. The 2-hour set covers the 8 Skilljar courses. '
            'The CCDV-P exam guide v1.0 also tests topics that the courses do not teach, or teach only in part. '
            'This addendum gives those topics from the Claude docs and from general engineering practice. Each block names its source.</div>'
            '<ol><li>Read the exam facts and weights.</li><li>Learn the stop and status table. It is official sample item 1.</li>'
            '<li>Read each domain block. Only blocks that the courses do not cover are here.</li>'
            '<li>For the full treatment, open the CCDV-P deep guide.</li></ol></section>')


def main(out, fonts, orig):
    fullkit.FILTER["gap_only"] = True
    body = intro() + p1() + p3() + d1() + d2() + d3() + d4() + d5() + d6() + d7() + d8()
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>CCDV-P 2-hour addendum</title><style>'
            + fontface(fonts) + CSS + LETTER + '</style></head><body>' + body + '</body></html>')
    hp = os.path.join(out, "devpro-2hour-exam-guide-addendum.html")
    open(hp, "w").write(html)
    ap = os.path.join(out, "devpro-2hour-exam-guide-addendum.pdf")
    subprocess.run(["node", os.path.join(HERE, "render_half.js"), hp, ap, "CCDV-P 2-hour addendum"], check=True)
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter()
    for f in (orig, ap):
        for pg in PdfReader(f).pages:
            w.add_page(pg)
    vp = os.path.join(out, "devpro-2hour-v2.pdf")
    with open(vp, "wb") as fh:
        w.write(fh)
    for f in (ap, vp):
        clean_meta(f)
    print("built addendum")


if __name__ == "__main__":
    main(*sys.argv[1:4])

"""Build the CCDV-P full cheatsheet, Skilljar edition.
Usage: python3 fullbuild2.py OUTDIR FONTDIR ORIGINAL_2HOUR_HTML DIAGRAMS_JSON"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import fontface, clean_meta
from fullkit import CSS, COL, box
from fullfront import p1, p2, p3, p4, recall, coverage, lasthour, LESSONS
from fulld1 import d1, d2, d3, d4
from fulld5 import d5, d6, d7, d8
from fullextra import ref1, ref2, snippets, practice_pages
from fullbuild import twoup
import skfacts
import twoorig
import atoms

HERE = os.path.dirname(os.path.abspath(__file__))

EXTRA_CSS = r"""
.fig{column-span:all;margin:2pt 0 4pt;padding:2pt 0;border-top:.4pt solid #d1d5db;border-bottom:.4pt solid #d1d5db;break-inside:avoid}
.fig svg{max-height:2.5in;width:100%;height:auto}
.fig .cap{font-size:5.9pt;color:#374151;margin-top:1pt}
.skl{break-inside:avoid-column;margin:0 0 3pt}
.skh{font-weight:800;font-size:6.6pt;color:var(--c);border-bottom:.5pt solid var(--c);margin:1pt 0 1pt}
.skl ul{padding-left:7pt}
.skl li{margin:0 0 .6pt;font-size:6.05pt;line-height:1.22}
.rul ol{padding-left:10pt}
.rul li{font-size:6pt;margin:0 0 .5pt}
.sk{column-count:2;column-gap:.13in;column-rule:.4pt solid #e5e7eb}
.skd{break-before:page}
.sk .box{break-inside:auto}
.sk .box h4{break-after:avoid}
.skd h2{color:var(--c)}
"""

FIGS = {"D1": ["D1", "D1ma"], "D2": ["D2", "D2mcp", "D2rag"], "D3": ["D3"], "D4": ["D4"], "D5": ["D5"],
        "D6": ["D6"], "D7": ["D7", "D7id"], "D8": ["D8"]}


def fig(svgs, key, cap, code="F"):
    s = re.sub(r'style="max-width:\s*[\d.]+px;?"', '', svgs[key], count=1)
    return f'<div class="fig">{s}<div class="cap"><b>Figure.</b> {cap}</div></div>'


def fix_page(svgs):
    from twohour_build import CAPS
    return ('<section class="page"><h2>Fix these first: where the sources differ</h2>'
            '<div class="sub">The full cheatsheet uses the exam guide, the Claude docs, and the Skilljar course. In the rows below they differ. '
            'For the exam, use the last column. Each row names the Skilljar course (C) and lesson (L).</div>'
            + skfacts.fixes_html()
            + '<div class="two">' + fig(svgs, "fixmodel", "Model and effort ladder (C8 L1, L2). The eval decides each step.")
            + fig(svgs, "fixhook", "Hook exit codes (C5 L1, L2). Only exit 2 blocks.") + "</div>"
            + "</section>")


def sk_numbers():
    return ('<section class="page"><h2>Skilljar numbers and names to memorize</h2>'
            '<div class="sub">Every row of the 8 course tables. Cover the Value column. Say the value. Check. Reread only the misses.</div>'
            '<div class="sk">' + skfacts.numbers_html() + "</div></section>")


def rules_pages(o):
    b = ['<section class="page"><h2>Skilljar decision rules by domain: the top practice rules</h2>'
         '<div class="sub">No official CCDV-P practice bank is in the source. These "If, then" rules from the 8 courses are the item shapes. Read the condition, say the action, then check.</div><div class="sk rul">']
    for d in skfacts.DOM_ORDER:
        r = o[d]["rules"]
        b.append(f'<div class="box"><h4 style="color:{COL[d]}">{d} {skfacts.DNAME[d]} · course {skfacts.DOM2C[d]}</h4>{r}</div>')
    b.append("</div></section>")
    return "".join(b)


def selftest_pages():
    h, n = skfacts.selftest_html()
    return (f'<section class="page"><h2>Skilljar self-test by domain ({n} items)</h2>'
            '<div class="sub">From the end of each course. Cover the answer column. Say the answer, then check.</div>'
            f'<div class="sk">{h}</div></section>')


def fact_pages(missing):
    per = skfacts.facts_html(missing)
    b = []
    for d in skfacts.DOM_ORDER:
        if not per[d]:
            continue
        c = skfacts.DOM2C[d]
        n = sum(1 for u in missing if u["c"] == c)
        b.append(f'<section class="skd" style="--c:{COL[d]}"><h2>Skilljar facts: {d} {skfacts.DNAME[d]} (course {c}, {n} facts)</h2>'
                 '<div class="sub">Every lesson fact that the units above do not state, in lesson order. Words are from the Skilljar notes.</div>'
                 f'<div class="sk">{per[d]}</div></section>')
    return "".join(b)


def main(out, fonts, orig_html, diag_json):
    svgs = json.load(open(diag_json))
    o = twoorig.extract(orig_html)
    from twohour_build import CAPS
    doms = []
    for code, fn in zip(skfacts.DOM_ORDER, (d1, d2, d3, d4, d5, d6, d7, d8)):
        h = fn()
        i = h.find('<div class="mm">')
        j = h.find("</div>", h.find("</svg>", i)) + 6
        h = h[:j] + "".join(fig(svgs, k, CAPS[k]) for k in FIGS[code]) + h[j:]
        doms.append(h)
    first = p1().replace("<h1>CCDV-P full cheatsheet</h1>", "<h1>CCDV-P full cheatsheet, Skilljar edition</h1>")
    head = first + fix_page(svgs) + p2() + p3() + p4() + sk_numbers()
    mid = "".join(doms) + rules_pages(o) + selftest_pages() + ref1() + ref2() + snippets() + practice_pages() + recall()
    base = head + mid
    # Skilljar atoms not yet stated in the base body
    tmp = os.path.join(out, "_base.html")
    open(tmp, "w").write("<html><body>" + base + "</body></html>")
    t = atoms.doc_text(tmp)
    os.remove(tmp)
    words = set(re.findall(r"[a-z0-9_./$%<>\-]+", t))
    all_u = skfacts.UNITS
    in_body = set()
    missing = []
    for u in all_u:
        ok, _, _ = atoms.covered(u, t, words)
        if ok:
            in_body.add(id(u))
        else:
            missing.append(u)
    cov3, tot = skfacts.coverage_html(all_u, in_body)
    cov = (f'<section class="page"><h2>Coverage check 3: every Skilljar lesson fact ({tot[0]} facts, 46 lessons)</h2>'
           '<div class="sub">Facts come from the Skilljar lesson notes, split into single statements. Stated in units: matched by words and exact numbers. '
           'The rest are on the Skilljar fact pages. Video-only content and widgets are Not in source.</div>' + cov3 + "</section>")
    body = base + fact_pages(missing) + coverage(LESSONS) + cov + lasthour()
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>CCDV-P Full Cheatsheet</title><style>'
            + fontface(fonts) + CSS + EXTRA_CSS + '</style></head><body>' + body + '</body></html>')
    hp = os.path.join(out, "ccdvp-full-cheatsheet.html")
    open(hp, "w").write(html)
    pp = os.path.join(out, "ccdvp-full-cheatsheet.pdf")
    subprocess.run(["node", os.path.join(HERE, "render_half.js"), hp, pp, "CCDV-P full cheatsheet, Skilljar edition"], check=True)
    for name, size in (("ccdvp-full-cheatsheet-2up-letter.pdf", (792, 612)), ("ccdvp-full-cheatsheet-2up-a4.pdf", (841.89, 595.28))):
        twoup(pp, os.path.join(out, name), size)
    for f in ("ccdvp-full-cheatsheet.pdf", "ccdvp-full-cheatsheet-2up-letter.pdf", "ccdvp-full-cheatsheet-2up-a4.pdf"):
        clean_meta(os.path.join(out, f))
    print("built", len(all_u), "facts,", len(in_body), "in units,", len(missing), "on fact pages")


if __name__ == "__main__":
    main(*sys.argv[1:5])

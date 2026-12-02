"""Build the CCDV-P curriculum book. Usage: python3 curbuild.py OUTDIR FONTDIR"""
import os, re, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import fontface, clean_meta
from fullbuild import twoup
import curkit
from curkit import CSS, SOURCES, NOTES
from curd1 import D1, D2
from curd3 import D3, D4, D5
from curd6 import D6, D7, D8

HERE = os.path.dirname(os.path.abspath(__file__))


def front(body):
    idx = []
    for m in re.finditer(r'<h2 class="dom">(.*?)</h2>|<h3 class="obj">(.*?)</h3>|<h4 class="topic">(.*?)</h4>', body):
        if m.group(1):
            idx.append(("d", m.group(1)))
        elif m.group(2):
            idx.append(("o", m.group(2)))
        else:
            idx.append(("t", m.group(3)))
    out, cur = [], None
    for k, t in idx:
        if k == "d":
            out.append(f"<li><b>{t}</b><ol>")
            cur = "d"
        elif k == "o":
            out.append(f"<li>{t}: ")
        else:
            out.append(f"{t}. ")
    html_idx = ""
    for k, t in idx:
        if k == "d":
            if html_idx:
                html_idx += "</li></ol></li>"
            html_idx += f"<li><b>{t}</b><ol>"
            first = True
        elif k == "o":
            if not first:
                html_idx += "</li>"
            html_idx += f"<li>{t}. "
            first = False
        else:
            html_idx += f"{t}, "
    html_idx += "</li></ol></li>"
    html_idx = html_idx.replace(", </li>", "</li>")
    ntopics = sum(1 for k, _ in idx if k == "t")
    facts = ('<table><tr><th>Item</th><th>Value</th></tr>'
             '<tr><td>Exam</td><td>Claude Certified Developer, Professional (CCDV-P). Exam guide v1.0, November 2026</td></tr>'
             '<tr><td>Items and time</td><td>70 items (60 scored, 10 unscored) in 120 minutes</td></tr>'
             '<tr><td>Pass mark</td><td>Scaled 720 on 100 to 1,000</td></tr>'
             '<tr><td>Weights</td><td>D1 17, D2 20, D3 12, D4 10, D5 12, D6 8, D7 11, D8 10 percent</td></tr>'
             '<tr><td>Sources</td><td>Exam guide, the 8 Skilljar developer courses (46 lessons), Claude docs read December 2, 2026, general engineering practice where marked</td></tr></table>')
    return ('<section class="page"><h1>Claude Certified Developer, Professional. Curriculum</h1>'
            '<p class="legend"><span class="fact">Key fact</span><span class="rule">Decision rule</span><span class="tip">Exam tip</span><span class="trap">Trap</span></p>'
            f'<p>Read the units in order. Each unit has the same ten parts. Colored text marks a key fact, a decision rule, an exam tip, or a trap. '
            f'This book has {ntopics} topic units across the 25 objectives of the exam guide. A superscript number points to the source list at the end. '
            'A statement marked Inference is a deduction from the sources. A value with no source says Not in source.</p>'
            '<h5>How to read each topic</h5><ol><li>Introduction and first principle: the core idea and the facts to memorize.</li>'
            '<li>Architecture: a schematic with numbered arrows.</li><li>How it works: the steps in order.</li><li>Pros and cons.</li>'
            '<li>Use when, do not use when.</li><li>Constraint families: the decision rule for cost, quota, quality, security, governance, and operations.</li>'
            '<li>Platforms and surfaces: Claude API, Claude Code, Managed Agents, cloud platforms.</li><li>Exam domain and task statement: how the item looks.</li>'
            '<li>Trap: the attractive wrong answer.</li><li>Not in source: what the sources do not say.</li></ol>'
            '<h5>Exam facts</h5>' + facts + '</section>'
            '<section class="page"><h5>Topic index</h5><ol class="idx">' + html_idx + '</ol></section>')


def sources():
    items = "".join(f"<li>{SOURCES[k]}</li>" for k in NOTES.used)
    return '<h2 class="dom">Sources</h2><p>Numbered in order of first use.</p><ol class="src">' + items + "</ol>"


def main(out, fonts):
    body = D1() + D2() + D3() + D4() + D5() + D6() + D7() + D8()
    body = front(body) + body + sources()
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>CCDV-P Curriculum</title><style>'
            + fontface(fonts) + CSS + '</style></head><body>' + body + '</body></html>')
    hp = os.path.join(out, "ccdvp-curriculum.html")
    open(hp, "w").write(html)
    pp = os.path.join(out, "ccdvp-curriculum.pdf")
    subprocess.run(["node", os.path.join(HERE, "render_half.js"), hp, pp, "CCDV-P curriculum"], check=True)
    for name, size in (("ccdvp-curriculum-2up.pdf", (841.89, 595.28)), ("ccdvp-curriculum-2up-letter.pdf", (792, 612))):
        twoup(pp, os.path.join(out, name), size)
    for f in ("ccdvp-curriculum.pdf", "ccdvp-curriculum-2up.pdf", "ccdvp-curriculum-2up-letter.pdf"):
        clean_meta(os.path.join(out, f))
    print("built", body.count('class="topic"'))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

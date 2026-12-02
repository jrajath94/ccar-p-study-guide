"""Build the CCDV-P deep guide and cheatsheet.

Usage: python3 build.py OUTDIR FONTDIR
"""
import base64
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from part0 import cover, howto, exam, bigpicture
from d1 import d1
from d2 import d2
from d3 import d3
from d4 import d4
from d5 import d5
from d6 import d6
from d7 import d7
from d8 import d8
from practice import practice, lastday, coverage
from cheat import cheatsheet
from audit import AUDIT


def aud(code, html):
    items = ''.join(f'<li>{x}</li>' for x in AUDIT[code])
    add = ('<h2>Lesson details added after the audit</h2><p>These details come from the Skilljar lessons. The December 2 audit found them thin in the first version of this guide. ' 
           '<span class="tg tg-S">Skilljar</span></p><ul>' + items + '</ul>')
    i = html.rfind('</section>')
    return html[:i] + add + html[i:]



def fontface(fontdir):
    spec = [("Plus Jakarta Sans", f"PlusJakartaSans-{w}.woff2", w, "normal") for w in (400, 500, 600, 700, 800)]
    spec.append(("Plus Jakarta Sans", "PlusJakartaSans-400i.woff2", 400, "italic"))
    spec += [("JetBrains Mono", f"JetBrainsMono-{w}.woff2", w, "normal") for w in (400, 600)]
    out = []
    for fam, f, w, st in spec:
        data = base64.b64encode(open(os.path.join(fontdir, f), "rb").read()).decode()
        out.append(f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{data}) format('woff2');"
                   f"font-weight:{w};font-style:{st};font-display:block}}")
    return "\n".join(out)


BASE_CSS = r"""
:root{--ink:#1d232b;--muted:#55606d;--line:#c9d1da;--accent:#1f4e79;--tint:#eef3f8;--tint2:#dce8f4;
--ok:#e6f2e8;--warn:#fbeee3;--stop:#f7e1e1;--paper:#ffffff}
*{box-sizing:border-box}
html,body{background:var(--paper);color:var(--ink);margin:0}
body{font-family:'Plus Jakarta Sans',sans-serif;font-size:10.3pt;line-height:1.5;font-weight:400}
p{text-align:justify;hyphens:auto;margin:0 0 7pt}
code,.cd{font-family:'JetBrains Mono',monospace;font-size:8.6pt}
code{background:var(--tint);padding:0 3px;border-radius:3px;word-break:break-word}
.cd{background:#f4f6f8;border:1px solid var(--line);border-radius:6px;padding:7pt 9pt;white-space:pre-wrap;margin:6pt 0 9pt;line-height:1.4}
h1{font-size:19pt;font-weight:800;margin:0 0 10pt;color:var(--ink);line-height:1.2}
h2{font-size:13.5pt;font-weight:700;margin:16pt 0 7pt;color:var(--accent);break-after:avoid}
h3{font-size:11pt;font-weight:700;margin:11pt 0 5pt;break-after:avoid}
ul,ol{margin:3pt 0 8pt 16pt;padding:0}
li{margin:0 0 3pt;text-align:justify}
.ch{break-before:page}
.kick{font-size:9pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:2pt}
.wt{display:inline-block;margin-left:10pt;font-size:10pt;font-weight:700;color:#fff;background:var(--accent);padding:1pt 7pt;border-radius:10pt;vertical-align:middle}
table.tb{width:100%;border-collapse:collapse;margin:5pt 0 10pt;font-size:9pt;line-height:1.4;break-inside:auto}
table.tb th{background:var(--tint2);text-align:left;font-weight:700;padding:4pt 6pt;border:1px solid var(--line)}
table.tb td{padding:4pt 6pt;border:1px solid var(--line);vertical-align:top;text-align:left}
table.tb tr{break-inside:avoid}
.doll{border:1px solid var(--line);border-radius:8px;margin:6pt 0 11pt;overflow:hidden;break-inside:avoid}
.dl{display:flex;border-top:1px solid var(--line)}
.dl:first-child{border-top:0}
.dlh{flex:0 0 78pt;padding:5pt 7pt;font-size:8.8pt;color:var(--accent);font-weight:600}
.dlh b{font-weight:800;margin-right:3pt}
.dlb{flex:1;padding:5pt 8pt;text-align:justify;font-size:9.6pt}
.dl0{background:var(--tint2)} .dl0 .dlb{font-weight:700}
.dl1{background:#f6f9fc} .dl2{background:#fff} .dl3{background:#fff} .dl4{background:var(--warn)}
.dsrc{font-size:8pt;color:var(--muted);padding:3pt 8pt;border-top:1px solid var(--line);background:#fafbfc}
.tg{display:inline-block;font-size:7.4pt;font-weight:700;padding:0 5pt;border-radius:8pt;margin:0 2pt;border:1px solid var(--line);line-height:1.5;vertical-align:1px}
.tg-S{background:#e6f2e8}.tg-D{background:#dce8f4}.tg-G{background:#f1f2f4}.tg-N{background:#f7e1e1}.tg-X{background:#fbeee3}
.nt{border:1px solid var(--line);border-radius:7px;padding:6pt 9pt;margin:6pt 0 10pt;font-size:9.5pt;text-align:justify;break-inside:avoid}
.ntl{font-weight:800;margin-right:4pt}
.nt-rem{background:var(--ok)} .nt-watch{background:var(--warn)} .nt-ex{background:var(--tint)} .nt-gap{background:#f1f2f4} .nt-why{background:#fff}
.blk{margin:8pt 0 10pt}
.bh{font-weight:800;font-size:10pt;margin-bottom:2pt}
figure{margin:8pt 0 12pt;break-inside:avoid;text-align:center}
figcaption{font-size:8.6pt;color:var(--muted);margin-top:3pt;text-align:center}
svg.dg{max-width:100%;height:auto}
.quiz .qi{border:1px solid var(--line);border-radius:7px;padding:6pt 9pt;margin:0 0 8pt;break-inside:avoid}
.qq{margin:0 0 3pt}
.qo{list-style:none;margin:0 0 4pt 4pt;font-size:9.5pt}
.qa{font-size:9.2pt;background:var(--tint);padding:3pt 6pt;border-radius:5px;margin:0}
.cover{height:9.3in;display:flex;flex-direction:column;justify-content:center}
.cv-k{font-size:11pt;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--accent)}
.cv-t{font-size:44pt;font-weight:800;line-height:1.05;margin:8pt 0}
.cv-s{font-size:14pt;color:var(--muted);margin-bottom:22pt}
.cv-tb td:first-child{width:22%;font-weight:700}
.toc{columns:2;column-gap:22pt;font-size:10pt}
.toc a{color:var(--ink);text-decoration:none}
.toc div{break-inside:avoid;margin:0 0 4pt}
a{color:var(--accent)}
"""


def toc():
    items = [("howto", "0 How to use this guide"), ("exam", "1 The exam in one page"), ("big", "2 The big picture"),
             ("d1", "3 D1 Agent architecture (17%)"), ("d2", "4 D2 Integration and reliability (20%)"),
             ("d3", "5 D3 Observability (12%)"), ("d4", "6 D4 Debugging and incidents (10%)"),
             ("d5", "7 D5 Evaluation engineering (12%)"), ("d6", "8 D6 Cost and latency (8%)"),
             ("d7", "9 D7 Guardrails and security (11%)"), ("d8", "10 D8 Fleet operations (10%)"),
             ("practice", "11 Practice set"), ("lastday", "12 The last hour"), ("coverage", "13 Objective coverage map")]
    body = "".join(f'<div><a href="#{i}">{t}</a></div>' for i, t in items)
    return f'<section class="ch" id="toc"><div class="kick">Contents</div><h1>Contents</h1><div class="toc">{body}</div></section>'


def page(title, css, body):
    return ("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            f"<title>{title}</title><style>{css}</style></head><body>{body}</body></html>")


def render(html_path, pdf_path, fmt="Letter", landscape=False, footer=True, margin="0.6in"):
    import subprocess
    js = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render.js")
    subprocess.run(["node", js, html_path, pdf_path, fmt, "1" if landscape else "0", "1" if footer else "0", margin], check=True)


def clean_meta(pdf_path, title=""):
    from pypdf import PdfReader, PdfWriter
    r = PdfReader(pdf_path)
    w = PdfWriter(clone_from=r)
    w._info = None
    w.add_metadata({"/Author": "Author", "/Title": title, "/Creator": "", "/Producer": "", "/Subject": "", "/Keywords": ""})
    with open(pdf_path, "wb") as f:
        w.write(f)


def main(outdir, fontdir):
    os.makedirs(outdir, exist_ok=True)
    css = fontface(fontdir) + BASE_CSS
    body = cover() + toc() + howto() + exam() + bigpicture() + aud('D1', d1()) + aud('D2', d2()) + aud('D3', d3()) + aud('D4', d4()) + aud('D5', d5()) + aud('D6', d6()) + aud('D7', d7()) + aud('D8', d8()) \
        + practice() + lastday() + coverage()
    gh = os.path.join(outdir, "ccdvp-deep-guide.html")
    open(gh, "w").write(page("CCDV-P Deep Guide", css, body))
    gp = os.path.join(outdir, "ccdvp-deep-guide.pdf")
    render(gh, gp)
    clean_meta(gp)

    ccss, cbody = cheatsheet()
    ch = os.path.join(outdir, "ccdvp-cheatsheet.html")
    open(ch, "w").write(page("CCDV-P Cheatsheet", fontface(fontdir) + ccss, cbody))
    for fmt, name in (("Letter", "ccdvp-cheatsheet.pdf"), ("A4", "ccdvp-cheatsheet-a4.pdf")):
        cp = os.path.join(outdir, name)
        render(ch, cp, fmt=fmt, landscape=True, footer=False, margin="0.3in")
        clean_meta(cp)
    print("built", outdir)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

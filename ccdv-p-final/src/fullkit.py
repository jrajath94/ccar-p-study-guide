"""Layout kit for the full CCDV-P cheatsheet (half-letter pages, printed 2-up)."""
import html as _h

COL = {"D1": "#1f4e79", "D2": "#7a4a14", "D3": "#2f6b4f", "D4": "#8a2f3a",
       "D5": "#5b3f7a", "D6": "#4c6a14", "D7": "#9a3412", "D8": "#2f5d73", "F": "#3d4652"}

CSS = r"""
@page{size:5.5in 8.5in;margin:0.26in 0.24in 0.34in 0.24in}
:root{--ink:#16191d;--mute:#55606d;--line:#cfd5dc;--ok:#2f6b2f;--bad:#a12d33;--cue:#1f4e79;--add:#5b3f7a}
*{box-sizing:border-box}
html,body{background:#fff;color:var(--ink);margin:0}
body{font-family:'Plus Jakarta Sans',sans-serif;font-size:6.45pt;line-height:1.26;-webkit-print-color-adjust:exact;print-color-adjust:exact}
b,.n{font-weight:800;color:#000}
code{font-family:'JetBrains Mono',monospace;font-size:.9em;color:#111827}
h1{font-size:12.5pt;font-weight:800;margin:0 0 2pt}
h2{font-size:8.4pt;font-weight:800;margin:4pt 0 2.5pt}
.sub{color:var(--mute);font-size:6.3pt;margin-bottom:3pt}
.page{break-after:page}
.page:last-child{break-after:auto}
table{border-collapse:collapse;width:100%}
th,td{border:.4pt solid var(--line);padding:1pt 2pt;vertical-align:top;text-align:left}
th{background:#eceff3;font-weight:800}
.tight td,.tight th{padding:.8pt 1.6pt;font-size:5.95pt;line-height:1.17}
.two{column-count:2;column-gap:.13in}
.two>*{break-inside:avoid}
.box{margin:0 0 3.5pt;break-inside:avoid}
.box h4{font-size:7.1pt;margin:0 0 1.5pt;padding-bottom:.8pt;border-bottom:.7pt solid #111827}
ol,ul{margin:0;padding-left:9pt}
li{margin:0 0 .9pt}
.k{font-weight:800;font-size:.84em;letter-spacing:.2pt;margin-right:1.5pt}
.ok{color:var(--ok)}.bad{color:var(--bad)}.cue{color:var(--cue)}.add{color:var(--add)}
.nis{color:#92400e;font-weight:700}
.tg{font-size:.76em;color:#4b5563;border:.5pt solid #9ca3af;border-radius:2px;padding:0 1.4px;margin-left:1.5px;vertical-align:.5px;white-space:nowrap}
svg{display:block;width:100%;height:auto}
.dom{column-count:2;column-gap:.13in;column-rule:.4pt solid #e5e7eb;break-before:page}
.dh{column-span:all;color:var(--c);font-size:9.4pt;font-weight:800;margin:0 0 3pt;padding-bottom:1.5pt;border-bottom:1.4pt solid var(--c)}
.dh span{display:inline-block;background:var(--c);color:#fff;padding:0 3pt;margin-right:2pt}
.dh em{font-style:normal;float:right;font-size:8pt}
.mm{column-span:all;margin:0 0 4pt}
.unit{margin:0 0 4pt}
.unit h3{font-size:7.6pt;font-weight:800;margin:2pt 0 .8pt;color:var(--c);break-after:avoid}
.uid{display:inline-block;background:var(--c);color:#fff;padding:0 2.2pt;font-size:7pt;margin-right:1.5pt}
.obj{font-size:6.1pt;color:#374151;margin-bottom:1.5pt;break-after:avoid}
.obj i{color:var(--c);font-style:normal;font-weight:800}
.map{margin:1pt 0 2pt;font-size:5.85pt;line-height:1.55;break-inside:avoid}
.chip{border:.5pt solid var(--c);padding:0 1.5pt;border-radius:2px;white-space:nowrap}
.ar{color:var(--c);font-weight:800}
.comp{margin:1.5pt 0 2pt}
.cn{font-weight:800;font-size:6.8pt;border-bottom:.5pt solid var(--c);margin-bottom:.8pt;break-after:avoid}
.rule,.trap,.tip,.extra{margin:.6pt 0}
.rule{color:#0f2e12}.rule .k{color:var(--ok)}
.trap{color:#450a0a}.trap .k{color:var(--bad)}
.tip{color:#172554}.tip .k{color:var(--cue)}
.extra{color:#2e1065}.extra .k{color:var(--add)}
.comp ul{list-style:none;padding-left:6pt}
.comp li{position:relative;margin:0 0 .5pt}
.comp li::before{content:'\2022';position:absolute;left:-5pt;color:var(--c)}
.pats{margin:1pt 0 1.5pt}
.ph{font-size:5.85pt;font-weight:800;color:var(--c);text-transform:uppercase;letter-spacing:.3pt}
.pat{margin:0 0 1pt;padding-left:5pt;text-indent:-5pt}
.pat .st{font-style:italic;color:#1f2937}
.pat .x{color:var(--bad)}
.recall td:first-child{width:46%}
.recall td{font-size:6pt}
.cov td,.cov th{font-size:5.9pt}
.legend span{display:inline-block;margin-right:5pt}
.sw{display:inline-block;width:6pt;height:6pt;vertical-align:-.5pt;margin-right:1.5pt}
"""


def e(s):
    return _h.escape(str(s), quote=False)


SRC = {"S": "Skilljar", "D": "Docs", "X": "Guide", "G": "General", "N": "Not in source"}


def tg(s):
    return "".join(f'<span class="tg">{SRC[c]}</span>' for c in s)


def chips(chains):
    out = []
    for ch in chains:
        out.append(' <span class="ar">&#8594;</span> '.join(f'<span class="chip">{x}</span>' for x in ch))
    return '<div class="map">' + "<br>".join(out) + "</div>"


FILTER = {"gap_only": False}


def comp(name, do=None, facts=(), trap=None, cue=None, add=None, src="S"):
    if FILTER["gap_only"] and src == "S":
        return ""
    b = [f'<div class="comp"><div class="cn">{name} {tg(src)}</div>']
    if do:
        b.append(f'<div class="rule"><span class="k">DO</span>{do}</div>')
    if facts:
        b.append("<ul>" + "".join(f"<li>{f}</li>" for f in facts) + "</ul>")
    if trap:
        b.append(f'<div class="trap"><span class="k">TRAP</span>{trap}</div>')
    if cue:
        b.append(f'<div class="tip"><span class="k">CUE</span>{cue}</div>')
    if add:
        b.append(f'<div class="extra"><span class="k">ADD</span>{add}</div>')
    b.append("</div>")
    return "".join(b)


def pats(items):
    b = ['<div class="pats"><div class="ph">Stem pattern &#8594; credited answer &#215; wrong options</div>']
    for st, right, wrong in items:
        w = " / ".join(wrong)
        b.append(f'<div class="pat"><span class="st">{st}</span> &#8594; <b>{right}</b> <span class="x">&#215; {w}</span></div>')
    b.append("</div>")
    return "".join(b)


def unit(uid, title, objective, body):
    return (f'<div class="unit"><h3><span class="uid">{uid}</span>{title}</h3>'
            f'<div class="obj"><i>Exam guide objective:</i> {objective}</div>{body}</div>')


def mindmap(code, color, items):
    """items: list of (label, topics). Root box left, objective boxes middle, topic text right."""
    n = len(items)
    rowh = 30
    h = n * rowh + 10
    W = 560
    out = [f'<svg viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{code} map">']
    cy = h / 2
    out.append(f'<rect x="4" y="{cy - 16}" width="64" height="32" rx="16" fill="{color}"/>')
    out.append(f'<text x="36" y="{cy + 4.5}" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="13" font-weight="800" fill="#fff">{code}</text>')
    for i, (lab, topics) in enumerate(items):
        y = 5 + i * rowh + rowh / 2
        out.append(f'<path d="M68 {cy} C 100 {cy}, 100 {y}, 124 {y}" fill="none" stroke="{color}" stroke-width="1.2"/>')
        out.append(f'<rect x="124" y="{y - 10}" width="186" height="20" rx="3" fill="#fff" stroke="{color}" stroke-width="1.1"/>')
        out.append(f'<text x="130" y="{y + 3.6}" font-family="Plus Jakarta Sans" font-size="9.2" font-weight="800" fill="#111">{e(lab)}</text>')
        out.append(f'<line x1="310" y1="{y}" x2="320" y2="{y}" stroke="{color}" stroke-width="1"/>')
        words = topics.split()
        lines, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 60 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        lines = lines[:2]
        for j, ln in enumerate(lines):
            yy = y + 3 - (len(lines) - 1) * 4.6 + j * 9.4
            out.append(f'<text x="324" y="{yy:.1f}" font-family="Plus Jakarta Sans" font-size="7.9" fill="#374151">{e(ln)}</text>')
    out.append("</svg>")
    return f'<div class="mm">{"".join(out)}</div>'


def domain(code, name, weight, items, units):
    from audit import AUDIT
    c = COL[code]
    units = list(units) + ([] if FILTER["gap_only"] else ['<div class="unit"><h3>Lesson details (audit additions)</h3>' + comp("From the Skilljar lessons", facts=AUDIT[code]) + "</div>"])
    return (f'<section class="dom" style="--c:{c}"><div class="dh"><span>{code}</span>{name}<em>{weight}</em></div>'
            + mindmap(code, c, items) + "".join(units) + "</section>")


def table(head, rows, cls="tight"):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'


def box(title, inner):
    return f'<div class="box"><h4>{title}</h4>{inner}</div>'

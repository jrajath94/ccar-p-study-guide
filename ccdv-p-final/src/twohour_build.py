"""CCDV-P 2-hour revision: one document that merges the Skilljar 2-hour set, the exam guide addendum,
the full cheatsheet units, and rendered mermaid diagrams.

Usage: python3 twohour_build.py OUTDIR FONTDIR ORIGINAL_2HOUR_HTML DIAGRAMS_JSON
"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import fontface, clean_meta
import fullkit
from fullkit import CSS, COL, box, table
from fullfront import p1, p2, p3, p4, recall, coverage, lasthour, LESSONS
from fulld1 import d1, d2, d3, d4
from fulld5 import d5, d6, d7, d8
from fullextra import ref1, ref2, snippets, practice_pages
import twoorig
from twoextra import EXTRA

HERE = os.path.dirname(os.path.abspath(__file__))

LETTER = r"""
@page{size:8.5in 11in;margin:0.45in 0.48in 0.55in 0.48in}
body{font-size:8.3pt;line-height:1.3}
ol,ul{padding-left:15pt}
h1{font-size:19pt}h2{font-size:11.5pt;margin:6pt 0 3pt}
.sub{font-size:8.2pt}
.tight td,.tight th{font-size:7.5pt;padding:1.2pt 2.4pt}
.map{font-size:7.6pt}.obj{font-size:7.9pt}.unit h3{font-size:10.2pt}.cn{font-size:8.7pt}
.dh{font-size:13pt}.dh em{font-size:10pt}.uid{font-size:9pt}.ph{font-size:7.4pt}
.box h4{font-size:9.4pt}
.dom{column-gap:.22in}
.two{column-gap:.22in}
.fig{column-span:all;margin:3pt 0 6pt;padding:4pt 0;border-top:.5pt solid #d1d5db;border-bottom:.5pt solid #d1d5db;break-inside:avoid}
.fig svg{max-height:3.6in;width:100%;height:auto}
.fig .cap{font-size:7.4pt;color:#374151;margin-top:2pt}
.fig .cap b{color:var(--c,#111)}
.tb{column-span:all;font-size:8pt;margin:0 0 5pt;padding:2pt 4pt;border:.6pt solid var(--c);color:#111}
.tb b{color:var(--c)}
.orig{column-span:all;break-before:auto;margin-top:6pt}
.orig h3{break-after:avoid;font-size:10pt;color:var(--c);margin:4pt 0 2pt;border-bottom:.8pt solid var(--c)}
.orig table{border-collapse:collapse;width:100%;font-size:7.4pt}
.orig td,.orig th{border:.4pt solid #cfd5dc;padding:1pt 2.4pt;vertical-align:top}
.orig th{background:#eceff3}
.orig .two ul{column-count:1}
.skl{break-inside:avoid-column;margin:0 0 4pt}
.skh{font-weight:800;font-size:8pt;color:var(--c);border-bottom:.5pt solid var(--c);margin:2pt 0 1pt}
.skl li{font-size:7.4pt;margin:0 0 .8pt}
.sk .box{break-inside:auto}
.orig ol,.orig ul{column-count:2;column-gap:.22in;font-size:7.6pt;padding-left:12pt}
.orig li{break-inside:avoid}
.plan td,.plan th{font-size:8pt}
.recall td{font-size:7.4pt}
pre{font-size:6.8pt!important}
"""

PLAN = [  # minutes, block, what
    ("0:00", 10, "Front", "Fix-these-first table, exam facts, how to answer, 12 master rules, agent loop, 4 failure origins, stop and status table"),
    ("0:10", 15, "D1 Agent architecture (17%)", "Shape choice, subagents, Managed Agents, durable state, context tools"),
    ("0:25", 18, "D2 Integration and grounding (20%)", "Status and stop handling, retries, throughput, MCP change control, RAG"),
    ("0:43", 11, "D3 Observability (12%)", "Three telemetry sources, control bands, trace sampling"),
    ("0:54", 9, "D4 Debugging and incidents (10%)", "Origin by replay, incident loop, Claude Tag, Cowork postmortem"),
    ("1:03", 11, "D5 Evaluation (12%)", "CI gates, tool evals, judge calibration, online quality"),
    ("1:14", 7, "D6 Cost and latency (8%)", "Model ladder, effort, caching, batch, streaming"),
    ("1:21", 10, "D7 Guardrails and security (11%)", "Control strength, hooks, trifecta, identity, audit"),
    ("1:31", 9, "D8 Fleet operations (10%)", "Worktrees, AI review in shadow mode, unattended runs, managed config"),
    ("1:40", 12, "Traps and pairs", "All exam traps per domain, confusion pairs, numbers to memorize"),
    ("1:52", 8, "Last pass", "Last hour page, then the recall grid if time is left"),
]

DOMS = [("D1", d1, ["D1", "D1ma", "D1ctx"]), ("D2", d2, ["D2", "D2mcp", "D2rag"]), ("D3", d3, ["D3", "D3trace"]),
        ("D4", d4, ["D4"]), ("D5", d5, ["D5"]), ("D6", d6, ["D6"]), ("D7", d7, ["D7", "D7id"]), ("D8", d8, ["D8"])]

CAPS = {
    "loop": "The agent loop. Claude asks for a tool. Your code checks, runs, and returns every result in one user message.",
    "origin": "Four failure origins. Find the layer that changes the outcome, then fix that layer only.",
    "D1": "Pick the shape by dependency first, then by risk. Approval for a risky action lives in code.",
    "D1ma": "Managed Agents run order. Open the stream before the kickoff event. Idle is not done until stop_reason.type says end_turn.",
    "D1ctx": "Each context problem has one tool. Match the pressure to the tool.",
    "D2": "Branch on the status first, then on stop_reason. One retry path for all errors is the root cause of many items.",
    "D2mcp": "Change management for Claude in the pipeline. Autonomy goes down as the environment tier goes up.",
    "D2rag": "Retrieval pipeline. The origin of a wrong grounded answer is the first stage that dropped the fact.",
    "D3": "Telemetry feeds control bands. The response grows with the band. Rates are from the course lesson.",
    "D3trace": "Trace analysis at scale. Keep every error, sample the successes, then compare groups to a baseline.",
    "D4": "Incident loop. Mitigate first with human approval, then root cause. Each incident leaves a permanent eval.",
    "D5": "Top: eval gate in CI. Each incident adds a task. Bottom: a judge gets gate authority only after it agrees with human labels.",
    "D6": "Start at the small model and climb only on eval failure. Then cache, batch, and stream.",
    "D7": "Top: break one leg of the trifecta in code. Bottom: match control strength to how strongly the rule must hold.",
    "D7id": "Workload identity federation. No long-lived key. The agent acts as itself.",
    "fixmodel": "Model and effort ladder (C8 L1, L2). The eval decides each step.",
    "fixhook": "Hook exit codes (C5 L1, L2). Only exit 2 blocks.",
    "D8": "Fleet delivery path. Claude reviews mechanics. A human code owner approves intent.",
}


def fig(svgs, key, code="F"):
    s = svgs[key]
    s = re.sub(r'<svg ', '<svg role="img" ', s, count=1)
    s = re.sub(r'style="max-width:\s*[\d.]+px;?"', '', s, count=1)
    return f'<div class="fig" style="--c:{COL.get(code, "#111")}">{s}<div class="cap"><b>Figure.</b> {CAPS[key]}</div></div>'


def cover():
    rows = [[f"<b>{t}</b>", f"{m} min", b, w] for t, m, b, w in PLAN]
    return ('<section class="page"><h1>CCDV-P in 2 hours</h1>'
            '<div class="sub">Claude Certified Developer, Professional. One revision document. It merges the Skilljar 2-hour set (8 courses, 46 lessons), '
            'the exam guide addendum, the full cheatsheet units, and the lesson details from the coverage audit. Sources: exam guide v1.0 (November 2026), '
            'Skilljar developer path, Claude docs read December 2, 2026.</div>'
            + box("The 2-hour plan (minutes follow the domain weights)", table(["Start", "Time", "Block", "What to fix in memory"], rows, cls="tight plan"))
            + box("How to use this document", "<ol>"
                  "<li>Set a timer for each block. Move on when it rings.</li>"
                  "<li>Read each domain figure first. Say the flow aloud without the page.</li>"
                  "<li>Read the DO line and the TRAP line of each unit. Read the bullets only for units you cannot explain.</li>"
                  "<li>Read the Skilljar decision rules for the domain. Each rule is one exam item shape.</li>"
                  "<li>Mark each unit you could not explain. Read those units again in the last pass.</li>"
                  "<li>After the 2 hours, use the recall grid and the 33 practice items as a self-test.</li></ol>")
            + box("Domain to Skilljar course map", table(["Exam domain", "Skilljar course in the 2-hour set"], [
                ["D1 Agent architecture", "2 Advanced Agent Architecture and Orchestration"],
                ["D2 Integration, reliability, grounding", "1 Production Integration, Reliability, and Knowledge Grounding"],
                ["D3 Observability", "3 Observability and Production Monitoring"],
                ["D4 Debugging, incidents", "6 Advanced Debugging and Incident Response"],
                ["D5 Evaluation", "4 Evaluation Engineering and Quality Assurance"],
                ["D6 Cost, latency", "8 Cost and Latency Optimization at Scale"],
                ["D7 Guardrails, security", "5 Runtime Guardrails and Production Security"],
                ["D8 Fleet operations", "7 Agent Fleet Operations for Software Delivery"]]))
            + "</section>")


def checkpoints(html):
    rows = re.findall(r'<tr>\s*(.*?)\s*</tr>', html, flags=re.S)
    keep, dropped = [], 0
    for r in rows:
        cells = re.findall(r'<td>(.*?)</td>', r, flags=re.S)
        if not cells:
            continue
        if "Not in source" in cells[-1]:
            dropped += 1
            continue
        keep.append(cells)
    if not keep:
        return ""
    note = f' {dropped} other checkpoint rows have no answer in the source and are left out.' if dropped else ""
    return ("<h3>Skilljar checkpoint answers</h3>" + table(["Lesson", "Question", "Answer"], keep)
            + (f'<div class="sub">{note.strip()}</div>' if note else ""))


def skilljar_block(code, o):
    c = o.get(code, {})
    b = [f'<div class="orig" style="--c:{COL[code]}">']
    b.append(f'<h3>Skilljar decision rules: course {c.get("course", "")}</h3>' + c.get("rules", ""))
    b.append(checkpoints(c.get("checkpoints", "")))
    if EXTRA.get(code):
        b.append("<h3>Also in the Skilljar 2-hour set</h3><ul>" + "".join(f"<li>{x}</li>" for x in EXTRA[code]) + "</ul>")
    b.append("</div>")
    return "".join(b)


def _dropdash(t):
    return re.sub(r'<tr[^>]*>\s*(<td>\s*(---)?\s*</td>\s*)+</tr>', '', t, flags=re.S)


def traps(o):
    b = ['<section class="page"><h2>All exam traps in one place (Skilljar 2-hour set)</h2>'
         '<div class="sub">Each row: the attractive wrong idea, the right idea, and the lesson screen. Cover the middle column and say the right idea.</div>']
    for code, _, _ in DOMS:
        t = _dropdash(o.get(code, {}).get("traps", ""))
        b.append(f'<div class="orig" style="--c:{COL[code]}"><h3>{code}: {o[code]["course"]}</h3>{t}</div>')
    b.append("</section>")
    return "".join(b)


def tb(code):
    for t, m, blk, w in PLAN:
        if blk.startswith(code + " "):
            return f'<div class="tb" style="--c:{COL[code]}"><b>Time box {t}, {m} minutes.</b> {w}.</div>'
    return ""


def main(out, fonts, orig_html, diag_json):
    import skfacts
    import atoms
    svgs = json.load(open(diag_json))
    o = twoorig.extract(orig_html)
    first = p1().replace("<h1>CCDV-P full cheatsheet</h1>", "<h1>Exam facts and master rules</h1>").replace(" Reader: the candidate, for the full revision pass. Print 2-up.", "")
    fixp = ('<section class="page"><h2>Fix these first: where the sources differ</h2>'
            '<div class="sub">The units use the exam guide, the Claude docs, and the Skilljar course. In these rows they differ. For the exam, use the last column. C is the Skilljar course, L the lesson.</div>'
            + skfacts.fixes_html() + '<div class="two">' + fig(svgs, "fixmodel") + fig(svgs, "fixhook") + "</div></section>")
    front = cover() + fixp + first + ('<section class="page"><h2>Two first principles in pictures</h2>' + fig(svgs, "loop") + fig(svgs, "origin") + "</section>") + p2() + p3()
    doms = []
    for code, fn, figs in DOMS:
        h = fn()
        i = h.find('<div class="mm">')
        j = h.find("</div>", h.find("</svg>", i)) + 6
        figs_html = tb(code) + h[i:j] + "".join(fig(svgs, k, code) for k in figs)
        h = h[:i] + figs_html + h[j:]
        k = h.rfind("</section>")
        h = h[:k] + skilljar_block(code, o) + h[k:]
        doms.append(h)
    sk_nums = ('<section class="page"><h2>Skilljar numbers and names to memorize</h2>'
               '<div class="sub">Every row of the 8 course tables. Cover the Value column. Say the value. Check.</div>'
               '<div class="two sk">' + skfacts.numbers_html() + "</div></section>")
    st_html, st_n = skfacts.selftest_html()
    st = (f'<section class="page"><h2>Skilljar self-test by domain ({st_n} items)</h2>'
          '<div class="sub">From the end of each course. Cover the answer column. Say the answer, then check.</div>'
          f'<div class="two sk">{st_html}</div></section>')
    back = traps(o) + p4() + sk_nums + st + lasthour() + ref1() + ref2() + snippets() + recall() + practice_pages()
    tmp = os.path.join(out, "_base2.html")
    open(tmp, "w").write("<html><body>" + front + "".join(doms) + back + "</body></html>")
    t = atoms.doc_text(tmp)
    os.remove(tmp)
    words = set(re.findall(r"[a-z0-9_./$%<>\-]+", t))
    in_body, missing = set(), []
    for u in skfacts.UNITS:
        ok, _, _ = atoms.covered(u, t, words)
        (in_body.add(id(u)) if ok else missing.append(u))
    per = skfacts.facts_html(missing)
    for n, (code, _, _) in enumerate(DOMS):
        if per[code]:
            c = skfacts.DOM2C[code]
            cnt = sum(1 for u in missing if u["c"] == c)
            blk = (f'<div class="orig" style="--c:{COL[code]}"><h3>Skilljar lesson facts not stated above ({cnt})</h3>'
                   '<div class="sub">Skim. Stop on a line you cannot explain.</div>'
                   f'<div class="two">{per[code]}</div></div>')
            h = doms[n]
            k = h.rfind("</section>")
            doms[n] = h[:k] + blk + h[k:]
    cov3, tot = skfacts.coverage_html(skfacts.UNITS, in_body)
    cov = (f'<section class="page"><h2>Coverage check 3: every Skilljar lesson fact ({tot[0]} facts, 46 lessons)</h2>'
           '<div class="sub">Facts come from the Skilljar lesson notes, split into single statements. The rest of the document states the first group. '
           'The second group is in the "Skilljar lesson facts" block of each domain.</div>' + cov3 + "</section>")
    body = front + "".join(doms) + back + coverage(LESSONS) + cov
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>CCDV-P in 2 hours</title><style>'
            + fontface(fonts) + CSS + LETTER + '</style></head><body>' + body + '</body></html>')
    hp = os.path.join(out, "ccdvp-2hour-revision.html")
    open(hp, "w").write(html)
    pp = os.path.join(out, "ccdvp-2hour-revision.pdf")
    subprocess.run(["node", os.path.join(HERE, "render_half.js"), hp, pp, "CCDV-P in 2 hours"], check=True)
    clean_meta(pp)
    print("built", pp, len(skfacts.UNITS), len(in_body), len(missing))


if __name__ == "__main__":
    main(*sys.argv[1:5])

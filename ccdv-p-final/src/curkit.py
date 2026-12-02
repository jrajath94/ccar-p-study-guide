"""Layout kit for the CCDV-P curriculum book (A5 pages, printed 2-up on A4)."""
import html as _h

SOURCES = {
    "X": "CCDV-P exam guide v1.0, November 2026",
    "S1": "Skilljar course 1, Production Integration, Reliability, and Knowledge Grounding",
    "S2": "Skilljar course 2, Advanced Agent Architecture and Orchestration",
    "S3": "Skilljar course 3, Observability and Production Monitoring",
    "S4": "Skilljar course 4, Evaluation Engineering and Quality Assurance",
    "S5": "Skilljar course 5, Runtime Guardrails and Production Security",
    "S6": "Skilljar course 6, Advanced Debugging and Incident Response",
    "S7": "Skilljar course 7, Agent Fleet Operations for Software Delivery",
    "S8": "Skilljar course 8, Cost and Latency Optimization at Scale",
    "DE": "Claude docs, API errors and SDK retries, read December 2, 2026",
    "DS": "Claude docs, stop reasons and refusals with fallbacks, read December 2, 2026",
    "DR": "Claude docs, rate limits, read December 2, 2026",
    "DB": "Claude docs, Message Batches API, read December 2, 2026",
    "DC": "Claude docs, context management: compaction and context editing, read December 2, 2026",
    "DT": "Claude docs, tool search tool, read December 2, 2026",
    "DP": "Claude docs, prompt caching and cache diagnostics, read December 2, 2026",
    "DY": "Claude docs, mid-conversation system messages, read December 2, 2026",
    "DW": "Claude docs, workload identity federation, read December 2, 2026",
    "DI": "Claude docs, prompt injection mitigations, read December 2, 2026",
    "DG": "Claude docs, define success and develop tests (grading), read December 2, 2026",
    "DM": "Claude docs, models overview and pricing, read December 2, 2026",
    "DH": "Claude docs, reduce hallucinations and citations, read December 2, 2026",
    "DEm": "Claude docs, embeddings, read December 2, 2026",
    "DX": "Claude docs, effort and adaptive thinking, read December 2, 2026",
    "DPT": "Claude docs, programmatic tool calling, read December 2, 2026",
    "DMC": "Claude docs, MCP connector, read December 2, 2026",
    "G": "General engineering practice. Not a Claude-specific source",
    "OW": "OWASP Top 10 for LLM Applications, 2025 edition (named in the exam guide). The OWASP document was not read",
    "NI": "NIST AI Risk Management Framework and NIST AI 600-1 (named in the exam guide). The NIST documents were not read",
}
ORDER = list(SOURCES.keys())

CSS = r"""
@page{size:148mm 210mm;margin:11mm 10mm 13mm 10mm}
:root{--ink:#1a1d21;--mute:#5a6470;--line:#cfd5dc;--fact:#1f4e9c;--rule:#2f6b2f;--tip:#5b3f7a;--trap:#a12d33}
*{box-sizing:border-box}
html,body{background:#fff;color:var(--ink);margin:0}
body{font-family:'Plus Jakarta Sans',sans-serif;font-size:8.3pt;line-height:1.42;-webkit-print-color-adjust:exact;print-color-adjust:exact}
p{margin:0 0 4pt;text-align:justify;hyphens:auto}
code{font-family:'JetBrains Mono',monospace;font-size:.88em}
h1{font-size:17pt;font-weight:800;line-height:1.15;margin:0 0 6pt}
h2.dom{font-size:13pt;font-weight:800;margin:0 0 4pt;break-before:page}
h3.obj{font-size:11pt;font-weight:800;margin:8pt 0 2pt;break-after:avoid}
.ts{font-size:8pt;color:var(--mute);margin:0 0 6pt}
h4.topic{font-size:11.5pt;font-weight:800;margin:14pt 0 4pt;padding-top:5pt;border-top:1pt solid #1a1d21;break-after:avoid}
h5{font-size:8.9pt;font-weight:800;margin:7pt 0 2pt;break-after:avoid}
h6{font-size:8.3pt;font-weight:800;margin:4pt 0 1pt;break-after:avoid}
ul,ol{margin:0 0 3pt;padding-left:12pt}
li{margin:0 0 1.6pt;text-align:justify}
.fp{font-weight:800;margin-bottom:3pt}
.fact{color:var(--fact)}
.rule{color:var(--rule)}
.tip{color:var(--tip)}
.trap{color:var(--trap)}
.nis li{color:var(--mute)}
sup{font-size:.68em;color:var(--mute)}
figure{margin:4pt 0 6pt;break-inside:avoid}
figcaption{font-size:7pt;color:var(--mute);margin-top:2pt;text-align:justify}
svg{display:block;width:100%;height:auto}
table{border-collapse:collapse;width:100%;margin:2pt 0 6pt}
th,td{border:.5pt solid var(--line);padding:2pt 3pt;text-align:left;vertical-align:top;font-size:7.6pt}
th{background:#eef1f4;font-weight:800}
.legend span{margin-right:8pt;font-weight:700}
.idx{font-size:7.6pt}
.idx li{margin:0 0 1pt;text-align:left}
.page{break-after:page}
.src li{font-size:7.4pt;text-align:left}
"""


def e(s):
    return _h.escape(str(s), quote=False)


class Notes:
    """Collects source keys in first-use order to number them."""

    def __init__(self):
        self.used = []

    def ref(self, keys):
        out = []
        for k in keys.split(","):
            k = k.strip()
            if not k:
                continue
            if k not in self.used:
                self.used.append(k)
            out.append(str(self.used.index(k) + 1))
        return "<sup>" + ",".join(out) + "</sup>" if out else ""


NOTES = Notes()

STYLE = {"claude": ("#ffffff", "#1a1d21", "2.2", ""), "you": ("#ffffff", "#1a1d21", "0.9", ""),
         "data": ("#ffffff", "#1a1d21", "1", "2 2.5"), "ctrl": ("#ffffff", "#1a1d21", "1", "7 2.5 2 2.5"),
         "cloud": ("#ffffff", "#1a1d21", "1", "8 4"), "human": ("#f4f6f8", "#1a1d21", "0.9", "")}


def wrap(t, n):
    words, lines, cur = t.split(), [], ""
    for w in words:
        if cur and len(cur) + len(w) + 1 > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def diagram(nodes, edges, caption):
    """nodes: list of (label, style). Laid out in a 3-column snake. edges: list of (from_index, to_index)."""
    W, bw, bh = 400, 104, 34
    cols = 3
    xs = [14, 148, 282]
    pos = []
    for i, _ in enumerate(nodes):
        r, c = divmod(i, cols)
        if r % 2 == 1:
            c = cols - 1 - c
        pos.append((xs[c], 10 + r * 62))
    H = pos[-1][1] + bh + 14 if pos else 60
    H = max(H, max(p[1] for p in pos) + bh + 14)
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="architecture">',
         '<defs><marker id="ah" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8z" fill="#1a1d21"/></marker></defs>']
    for i, (lab, st) in enumerate(nodes):
        x, y = pos[i]
        fill, stroke, sw, dash = STYLE[st]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
        ls = wrap(lab, 20)[:3]
        for j, ln in enumerate(ls):
            ty = y + bh / 2 + 3 - (len(ls) - 1) * 4.6 + j * 9.2
            o.append(f'<text x="{x + bw / 2}" y="{ty:.1f}" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="8" fill="#1a1d21">{e(ln)}</text>')
    for n, (a, b) in enumerate(edges, 1):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        cx1, cy1, cx2, cy2 = x1 + bw / 2, y1 + bh / 2, x2 + bw / 2, y2 + bh / 2
        # clip to box edges
        def clip(cx, cy, tx, ty):
            dx, dy = tx - cx, ty - cy
            if dx == 0 and dy == 0:
                return cx, cy
            sx = (bw / 2) / abs(dx) if dx else 1e9
            sy = (bh / 2) / abs(dy) if dy else 1e9
            s = min(sx, sy)
            return cx + dx * s, cy + dy * s
        sx_, sy_ = clip(cx1, cy1, cx2, cy2)
        ex_, ey_ = clip(cx2, cy2, cx1, cy1)
        off = 4 if a > b else 0
        o.append(f'<line x1="{sx_:.1f}" y1="{sy_ + off:.1f}" x2="{ex_:.1f}" y2="{ey_ + off:.1f}" stroke="#1a1d21" stroke-width="0.9" marker-end="url(#ah)"/>')
        mx, my = (sx_ + ex_) / 2, (sy_ + ey_) / 2 + off
        o.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="5.2" fill="#fff" stroke="#1a1d21" stroke-width="0.7"/>'
                 f'<text x="{mx:.1f}" y="{my + 2.6:.1f}" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="6.6" fill="#1a1d21">{n}</text>')
    o.append("</svg>")
    cap = (f"Schematic drawn from the sources. Arrows: {caption} Box line style: heavy line is a Claude service, thin line is your system, "
           "long dash is a cloud provider, dots are a data store, dash-dot is a control, gray fill is a person.")
    return f'<figure>{"".join(o)}<figcaption>{cap}</figcaption></figure>'


def T(title, fp, facts, nodes, edges, cap, how, pros, cons, use, nouse, fam, plat, exam, trap, nis):
    """One topic with ten parts. facts: list of (text, srckeys). Other lists hold plain strings or (text, srckeys)."""
    def li(items, cls=""):
        out = []
        for it in items:
            if isinstance(it, tuple):
                out.append(f'<li class="{cls}">{it[0]}{NOTES.ref(it[1])}</li>')
            else:
                out.append(f'<li class="{cls}">{it}</li>')
        return "".join(out)
    b = [f'<h4 class="topic">{title}</h4>']
    b.append('<h5>1. Introduction and first principle</h5>')
    b.append(f'<p class="fp">{fp}</p><ul>{li(facts, "fact")}</ul>')
    b.append('<h5>2. Architecture</h5>' + diagram(nodes, edges, cap))
    b.append(f'<h5>3. How it works</h5><ol>{li(how)}</ol>')
    b.append(f'<h5>4. Pros and cons</h5><h6>Pros</h6><ul>{li(pros)}</ul><h6>Cons</h6><ul>{li(cons)}</ul>')
    b.append(f'<h5>5. Use when, do not use when</h5><h6>Use when</h6><ul>{li(use)}</ul><h6>Do not use when</h6><ul>{li(nouse)}</ul>')
    b.append('<h5>6. Constraint families</h5>' + "".join(
        f'<h6>{k}</h6><p class="rule">{v[0] if isinstance(v, tuple) else v}{NOTES.ref(v[1]) if isinstance(v, tuple) else ""}</p>' for k, v in fam))
    if plat:
        b.append('<h5>7. Platforms and surfaces</h5>' + "".join(
            f'<h6>{k}</h6><p>{v[0] if isinstance(v, tuple) else v}{NOTES.ref(v[1]) if isinstance(v, tuple) else ""}</p>' for k, v in plat))
    else:
        b.append('<h5>7. Platforms and surfaces</h5><p>No platform difference for this topic is in the sources. Not in source.</p>')
    b.append(f'<h5>8. Exam domain and task statement</h5><ul>{li(exam, "tip")}</ul>')
    b.append(f'<h5>9. Trap</h5><p class="trap">{trap}</p>')
    b.append(f'<h5>10. Not in source</h5><ul class="nis">{li(nis)}</ul>')
    return "".join(b)


def objective(code, name, statement, topics):
    return (f'<h3 class="obj">{code} {name}</h3><p class="ts">Exam guide objective: {statement}</p>' + "".join(topics))


def domain(code, name, weight, objectives):
    return f'<h2 class="dom">{code} {name}. Weight {weight}</h2>' + "".join(objectives)

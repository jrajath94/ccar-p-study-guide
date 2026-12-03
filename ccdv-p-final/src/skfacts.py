"""Skilljar edition layer for the CCDV-P cheatsheet and 2-hour revision.
Builds: the fix page, the Skilljar numbers page, the self-test pages, the decision rules pages,
the Skilljar fact pages (every atomic lesson fact that a document does not state yet), and the lesson coverage table."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "atomic"))
import atoms  # noqa: E402
from fullkit import COL, e, table, box  # noqa: E402

DOM_ORDER = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8"]
DOM2C = {v: k for k, v in atoms.COURSE2DOM.items()}
CNAME = {1: "Production Integration, Reliability, and Knowledge Grounding", 2: "Advanced Agent Architecture and Orchestration",
         3: "Observability and Production Monitoring", 4: "Evaluation Engineering and Quality Assurance",
         5: "Runtime Guardrails and Production Security", 6: "Advanced Debugging and Incident Response",
         7: "Agent Fleet Operations for Software Delivery", 8: "Cost and Latency Optimization at Scale"}
DNAME = {"D1": "Agent architecture", "D2": "Integration, reliability, grounding", "D3": "Observability",
         "D4": "Debugging, incidents", "D5": "Evaluation", "D6": "Cost, latency", "D7": "Guardrails, security", "D8": "Fleet operations"}

FIXES = [
    ("Model names", "Docs, December 2, 2026: Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5.",
     "Course 8 names claude-fable-5-1 (GA since September 1, 2026), claude-opus-5-5, claude-sonnet-5, claude-haiku-4-5.",
     "C8 L1", "Pick by tier (Haiku, Sonnet, Opus, Fable), not by version number."),
    ("Top tier", "Opus is the top model.",
     "Fable sits above Opus and costs more. Opus is the most capable of the three core families.",
     "C8 L1", "Skilljar. Use Fable only where its extra cost pays."),
    ("Start model", "CCAR-P course: the default start is Sonnet.",
     "CCDV-P course: build a small eval (20 or 30 examples), start with Haiku, step up only when quality fails.",
     "C8 L1", "Skilljar CCDV-P rule for this exam. Both courses say the eval decides."),
    ("Default effort", "Docs: high on Fable 5.2 and Sonnet 5.5, medium on Opus 5.5 and Haiku 5.5.",
     "Course 8 thinking table on Opus 5: high is the default. In Claude Code, start at the default and move one level at a time.",
     "C8 L2, L3", "Read the model in the stem. The habit (start at the default, one level at a time) is the tested rule."),
    ("Cache read price", "Docs: 5% on Opus 5.5 and Sonnet 5.5, 2.5% on Fable.",
     "On Sonnet 5 a cache read costs a tenth of the input price. Write 1.25 times, 1-hour write twice.",
     "C8 L4", "Skilljar 0.1x as the rule. Check the pricing page for a named model."),
    ("Minimum cache prefix", "CCAR-P numbers page (docs, December 1, 2026): 512 tokens on current models.",
     "On Sonnet 5 a prefix under 1,024 tokens is not cached, with no error.",
     "C8 L4", "Skilljar 1,024 for Sonnet 5. A short prefix fails silently in both."),
    ("Thinking budget", "Set budget_tokens for deeper thinking.",
     "On Opus 5 thinking is adaptive and on by default, with no token budget. Effort goes inside output_config.",
     "C8 L3", "Skilljar. CCAR-P adds: budget_tokens returns a 400 on Claude Sonnet 5."),
    ("Built-in subagents", "Claude Code ships exactly 3 built-in subagents.",
     "Claude Code ships several built-in subagents. The course lists three: General purpose, Explore, Plan.",
     "C2 L1", "Name the three. Do not claim that only three exist."),
    ("Hook exit code 1", "Exit 1 is an error, so it blocks.",
     "Exit 0 proceeds. Exit 2 blocks and stderr goes to Claude. Any other code, 1 included, is a non-blocking error.",
     "C5 L1, L2", "Skilljar. To stop a call, exit 2 in PreToolUse."),
]


def fixes_html(cls="tight"):
    rows = [[f"<b>{a}</b>", f'<span class="bad">{e(b)}</span>', e(c), d, f'<span class="ok">{e(u)}</span>'] for a, b, c, d, u in FIXES]
    return table(["Topic", "Other source or common belief", "Skilljar course says", "Lesson", "Use on the exam"], rows, cls=cls)


def units():
    return [u for u in atoms.parse(SRC) if atoms.keep(u)]


SRC = os.environ.get("SKILLJAR_SRC", "/tmp/ccarp/skilljar-study-notes/source")


def numbers_html():
    out = []
    for d in DOM_ORDER:
        c = DOM2C[d]
        rows = []
        for u in UNITS:
            if u["c"] == c and u["sec"].startswith("Numbers") and u["kind"] == "row":
                cells = [x.strip() for x in u["text"].split("|")]
                while len(cells) < 3:
                    cells.append("")
                rows.append([e(cells[0]), f"<b>{e(cells[1])}</b>", e(cells[2])])
        out.append(f'<div class="box" style="--c:{COL[d]}"><h4 style="color:{COL[d]}">{d} · course {c}</h4>'
                   + table(["Item", "Value", "Lesson"], rows) + "</div>")
    return "".join(out)


def selftest():
    res = {}
    for dname in sorted(os.listdir(SRC)):
        m = re.match(r"devpro-(\d)-", dname)
        if not m:
            continue
        c = int(m.group(1))
        txt = "".join(open(os.path.join(SRC, dname, f)).read() for f in sorted(os.listdir(os.path.join(SRC, dname))) if f.startswith("part-"))
        i = txt.find("## Self-test")
        if i < 0:
            continue
        seg = txt[i:]
        j = seg.find("### Answers")
        qs = re.findall(r"^\d+\.\s+(.*)$", seg[:j], flags=re.M)
        ans = re.findall(r"^\d+\.\s+(.*)$", seg[j:], flags=re.M)
        res[c] = list(zip(qs, ans))
    return res


def selftest_html():
    st = selftest()
    out = []
    for d in DOM_ORDER:
        c = DOM2C[d]
        rows = [[e(atoms.norm(q)), f"<b>{e(atoms.norm(a))}</b>"] for q, a in st.get(c, [])]
        out.append(f'<div class="box"><h4 style="color:{COL[d]}">{d} · course {c} self-test ({len(rows)})</h4>'
                   + table(["Question (cover the right)", "Answer"], rows, cls="tight recall") + "</div>")
    return "".join(out), sum(len(v) for v in st.values())


def fmt(u):
    t = u["text"]
    if u["kind"] == "row":
        cells = [x.strip() for x in t.split("|") if x.strip()]
        head = [h.lower() for h in (u.get("head") or [])]
        if head and head[0] == "trap" and len(cells) >= 2:
            ref = f' <span class="tg">{e(cells[2])}</span>' if len(cells) > 2 else ""
            return f'<span class="k bad">TRAP</span>{e(cells[0].rstrip("."))}. <span class="k ok">RIGHT</span>{e(cells[1])}{ref}'
        if len(cells) >= 2 and re.fullmatch(r"\d+", cells[0]):
            cells = [cells[0] + ". " + cells[1]] + cells[2:]
        if len(cells) == 1:
            return e(cells[0])
        rest = ". ".join(x.rstrip(".") for x in cells[1:]) + "."
        return f"<b>{e(cells[0])}</b>: {e(rest)}"
    return e(t)


def facts_html(missing, per_domain=None, title_tag="h3"):
    """missing: list of units. Returns dict domain -> html (grouped by lesson)."""
    out = {}
    for d in DOM_ORDER:
        c = DOM2C[d]
        mine = [u for u in missing if u["c"] == c]
        if not mine:
            out[d] = ""
            continue
        groups = []
        order = []
        for u in mine:
            key = u["lesson"] or u["sec"] or "General"
            if key not in order:
                order.append(key)
        b = []
        for key in order:
            items = [u for u in mine if (u["lesson"] or u["sec"] or "General") == key]
            if key.startswith("L"):
                ttl = f"{key} · {e(atoms.LTITLE.get((c, key), ''))}"
            else:
                ttl = e(key)
            b.append(f'<div class="skl"><div class="skh">C{c} {ttl}</div><ul>' + "".join(f"<li>{fmt(u)}</li>" for u in items) + "</ul></div>")
        out[d] = "".join(b)
    return out


def coverage_html(all_units, in_body):
    """in_body: set of ids covered by the document body before the fact pages."""
    rows = []
    tot = [0, 0, 0]
    for d in DOM_ORDER:
        c = DOM2C[d]
        ls = sorted({u["lesson"] for u in all_units if u["c"] == c and u["lesson"]}, key=lambda x: int(x[1:]))
        for l in ls + [""]:
            us = [u for u in all_units if u["c"] == c and u["lesson"] == l]
            if not us:
                continue
            n = len(us)
            a = sum(1 for u in us if id(u) in in_body)
            name = f"{l} {e(atoms.LTITLE.get((c, l), ''))}" if l else "Course tables (traps, numbers)"
            rows.append([d, f"C{c}", name, str(n), str(a), str(n - a), "100%"])
            tot[0] += n
            tot[1] += a
            tot[2] += n - a
    rows.append(["<b>All</b>", "", "<b>46 lessons and 8 course tables</b>", f"<b>{tot[0]}</b>", f"<b>{tot[1]}</b>", f"<b>{tot[2]}</b>", "<b>100%</b>"])
    return table(["Domain", "Course", "Lesson", "Skilljar facts", "Stated in units", "Added on Skilljar pages", "Covered"], rows, cls="tight cov"), tot


UNITS = units()

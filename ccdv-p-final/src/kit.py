"""HTML building blocks for the CCDV-P guide and cheatsheet."""
import html as _h


def e(s):
    return _h.escape(str(s), quote=False)


# Source tags. Each claim group carries one.
TAG = {
    "S": ("Skilljar", "Skilljar Developer Professional course text, read Dec 2, 2026"),
    "D": ("Docs", "Official Claude docs at platform.claude.com, read Dec 2, 2026"),
    "G": ("General", "General engineering principle, not a Claude-specific fact"),
    "N": ("Not in source", "No source in hand for this detail"),
    "X": ("Exam guide", "Official CCDV-P exam guide v1.0, November 2026"),
}


def tag(k):
    name, title = TAG[k]
    return f'<span class="tg tg-{k}" title="{e(title)}">{name}</span>'


def layers(core, idea, why, how, edge, src="S"):
    rows = [
        ("L0", "Core", core),
        ("L1", "Idea", idea),
        ("L2", "Why", why),
        ("L3", "How", how),
        ("L4", "Exam edge", edge),
    ]
    out = ['<div class="doll">']
    for i, (code, name, text) in enumerate(rows):
        out.append(f'<div class="dl dl{i}"><div class="dlh"><b>{code}</b> {name}</div><div class="dlb">{text}</div></div>')
    out.append(f'<div class="dsrc">Source: {"".join(tag(c) for c in src)}</div></div>')
    return "".join(out)


def table(head, rows, cls="tb", widths=None):
    cg = ""
    if widths:
        cg = "<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>"
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}">{cg}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'


def rules(pairs, src="S"):
    rows = [(f"<b>If</b> {a}", f"<b>then</b> {b}") for a, b in pairs]
    return ('<div class="blk"><div class="bh">Decision rules ' + "".join(tag(c) for c in src) + "</div>"
            + table(["Condition", "Action"], rows, cls="tb rules", widths=["46%", "54%"]) + "</div>")


def traps(pairs, src="S"):
    rows = [(a, b) for a, b in pairs]
    return ('<div class="blk"><div class="bh">Traps ' + "".join(tag(c) for c in src) + "</div>"
            + table(["Tempting wrong idea", "Right idea"], rows, cls="tb traps", widths=["44%", "56%"]) + "</div>")


def note(kind, text):
    names = {"rem": "Remember", "watch": "Watch out", "ex": "Example", "gap": "Gap fill", "why": "First principle"}
    return f'<div class="nt nt-{kind}"><span class="ntl">{names[kind]}</span> {text}</div>'


def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>'


def objmap(rows):
    """rows: (objective, what to know, where in this guide, coverage tags)."""
    out = []
    for o, k, w, c in rows:
        out.append((f"<b>{o}</b>", k, w, "".join(tag(x) for x in c)))
    return table(["Objective", "What you must be able to do", "Where", "Source"], out, cls="tb obj",
                 widths=["22%", "50%", "14%", "14%"])


def quiz(items):
    """items: (question, [options], answer_letter, why)."""
    out = ['<div class="quiz">']
    for i, (q, opts, ans, why) in enumerate(items, 1):
        ol = "".join(f"<li><b>{chr(65 + j)}.</b> {o}</li>" for j, o in enumerate(opts))
        out.append(f'<div class="qi"><p class="qq"><b>Q{i}.</b> {q}</p><ol class="qo">{ol}</ol>'
                   f'<p class="qa"><b>Answer {ans}.</b> {why}</p></div>')
    out.append("</div>")
    return "".join(out)


def sec(id_, title, body, weight=None, kicker=None):
    w = f'<span class="wt">{weight}</span>' if weight else ""
    k = f'<div class="kick">{kicker}</div>' if kicker else ""
    return f'<section class="ch" id="{id_}">{k}<h1>{title}{w}</h1>{body}</section>'


def h2(t, id_=None):
    i = f' id="{id_}"' if id_ else ""
    return f"<h2{i}>{t}</h2>"


def h3(t):
    return f"<h3>{t}</h3>"


def p(t):
    return f"<p>{t}</p>"


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


def code(t):
    return f'<pre class="cd">{e(t)}</pre>'


def c(t):
    return f"<code>{e(t)}</code>"

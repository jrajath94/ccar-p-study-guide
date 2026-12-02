"""Small SVG helpers for flat, print-friendly diagrams."""
import html

INK = "#1d232b"
MUTED = "#55606d"
LINE = "#7a8796"
ACCENT = "#1f4e79"
FILL = {
    "base": "#eef3f8",
    "accent": "#dce8f4",
    "ok": "#e6f2e8",
    "warn": "#fbeee3",
    "stop": "#f7e1e1",
    "plain": "#ffffff",
    "gray": "#f1f2f4",
}
FONT = "Plus Jakarta Sans, sans-serif"


def esc(s):
    return html.escape(str(s), quote=True)


def wrap(text, width_chars):
    words = str(text).split()
    lines, cur = [], ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width_chars:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def box(x, y, w, h, text, kind="base", size=12, bold=False, r=8, title=None):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{FILL[kind]}" stroke="{LINE}" stroke-width="1"/>']
    chars = max(6, int(w / (size * 0.56)))
    lines = []
    if title:
        lines.append((title, True))
    for ln in wrap(text, chars):
        lines.append((ln, bold))
    lh = size * 1.3
    total = lh * len(lines)
    ty = y + h / 2 - total / 2 + size * 0.95
    for i, (ln, b) in enumerate(lines):
        weight = 700 if b else 500
        out.append(
            f'<text x="{x + w / 2}" y="{ty + i * lh:.1f}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="{size}" font-weight="{weight}" fill="{INK}">{esc(ln)}</text>'
        )
    return "".join(out)


def label(x, y, text, size=11, anchor="middle", color=MUTED, weight=600):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{esc(text)}</text>')


def arrow(x1, y1, x2, y2, color=LINE, dashed=False):
    d = ' stroke-dasharray="4 3"' if dashed else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.4"{d} '
            f'marker-end="url(#ah)"/>')


def svg(w, h, body, aria):
    defs = (f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker></defs>')
    return (f'<svg class="dg" viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg">{defs}{body}</svg>')


def flow_h(steps, w=680, bh=64, gap=22, kinds=None, size=11.5, aria="flow"):
    n = len(steps)
    bw = (w - gap * (n - 1) - 4) / n
    body = []
    for i, s in enumerate(steps):
        x = 2 + i * (bw + gap)
        k = kinds[i] if kinds else ("accent" if i in (0, n - 1) else "base")
        body.append(box(x, 2, bw, bh, s, k, size=size))
        if i < n - 1:
            body.append(arrow(x + bw + 2, 2 + bh / 2, x + bw + gap - 2, 2 + bh / 2))
    return svg(w, bh + 4, "".join(body), aria)


def flow_rows(steps, per_row=4, w=680, bh=58, gap=24, vgap=30, kinds=None, size=11.5, aria="flow"):
    """Left to right rows. The last box of a row links down to the first box of the next row."""
    rows = [steps[i:i + per_row] for i in range(0, len(steps), per_row)]
    bw = (w - gap * (per_row - 1) - 4) / per_row
    body = []
    idx = 0
    for r, row in enumerate(rows):
        y = 2 + r * (bh + vgap)
        for c, s in enumerate(row):
            x = 2 + c * (bw + gap)
            k = kinds[idx] if kinds else ("accent" if idx in (0, len(steps) - 1) else "base")
            body.append(box(x, y, bw, bh, s, k, size=size))
            if c < len(row) - 1:
                body.append(arrow(x + bw + 2, y + bh / 2, x + bw + gap - 2, y + bh / 2))
            idx += 1
        if r < len(rows) - 1:
            lx = 2 + (len(row) - 1) * (bw + gap) + bw / 2
            ny = y + bh + vgap
            body.append(f'<path d="M{lx},{y + bh} L{lx},{y + bh + vgap / 2} L{2 + bw / 2},{y + bh + vgap / 2} '
                        f'L{2 + bw / 2},{ny - 2}" fill="none" stroke="{LINE}" stroke-width="1.4" marker-end="url(#ah)"/>')
    h = len(rows) * bh + (len(rows) - 1) * vgap + 4
    return svg(w, h, "".join(body), aria)


def tree(root, branches, w=680, rh=50, bh=78, gap=14, size=11, aria="decision", root_kind="accent"):
    """branches: list of (edge_label, outcome, kind)."""
    n = len(branches)
    bw = (w - gap * (n - 1) - 4) / n
    body = [box(w / 2 - 190, 2, 380, rh, root, root_kind, size=12, bold=True)]
    top = rh + 2
    by = top + 56
    for i, (lab, out, kind) in enumerate(branches):
        x = 2 + i * (bw + gap)
        cx = x + bw / 2
        body.append(f'<path d="M{w / 2},{top} L{w / 2},{top + 14} L{cx},{top + 14} L{cx},{by - 2}" fill="none" '
                    f'stroke="{LINE}" stroke-width="1.3" marker-end="url(#ah)"/>')
        body.append(f'<rect x="{cx - bw / 2 + 4}" y="{top + 19}" width="{bw - 8}" height="17" fill="#ffffff"/>')
        body.append(label(cx, top + 32, lab, size=10.5, color=ACCENT, weight=700))
        body.append(box(x, by, bw, bh, out, kind, size=size))
    return svg(w, by + bh + 4, "".join(body), aria)


def bars(items, w=680, rowh=26, maxv=None, unit="%", aria="bar chart"):
    maxv = maxv or max(v for _, v in items)
    lw = 300
    body = []
    for i, (name, v) in enumerate(items):
        y = 4 + i * rowh
        bw = (w - lw - 60) * v / maxv
        body.append(label(lw - 8, y + 15, name, size=11.5, anchor="end", color=INK, weight=500))
        body.append(f'<rect x="{lw}" y="{y + 3}" width="{bw:.1f}" height="{rowh - 9}" fill="{ACCENT}"/>')
        body.append(label(lw + bw + 6, y + 15, f"{v}{unit}", size=11.5, anchor="start", color=INK, weight=700))
    return svg(w, len(items) * rowh + 8, "".join(body), aria)


def doll(layers, w=680, aria="nested layers"):
    """layers: outer to inner list of (name, note)."""
    n = len(layers)
    body = []
    h = 60 + n * 46
    for i, (name, note) in enumerate(layers):
        inset = i * 26
        x, y = 2 + inset, 2 + inset
        ww, hh = w - 4 - 2 * inset, h - 4 - 2 * inset
        kinds = ["gray", "base", "accent", "ok", "warn", "plain", "base"]
        body.append(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="14" fill="{FILL[kinds[i % len(kinds)]]}" '
                    f'stroke="{LINE}" stroke-width="1"/>')
        body.append(label(x + 12, y + 17, name, size=11.5, anchor="start", color=ACCENT, weight=700))
        body.append(label(x + ww - 12, y + 17, note, size=10.5, anchor="end", color=MUTED, weight=500))
    return svg(w, h, "".join(body), aria)


def raw(w, h, body, aria):
    return svg(w, h, body, aria)

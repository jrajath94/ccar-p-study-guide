"""Skilljar edition layer for the curriculum: corrections, per-unit Skilljar facts, module map, coverage index."""
import json, re, os
from common import esc

UPD = os.environ.get('SJ_DATA', '/home/claude/upd')
SJ = json.load(open(f'{UPD}/facts.json'))
FIX = json.load(open(f'{UPD}/corrections.json'))
MODS = {'M1': 'Claude Platform and Solution Design', 'M2': 'Enterprise Integration and Production',
        'M3': 'Responsible AI, Safety, and Risk', 'M4': 'Stakeholder Engagement, Lifecycle, and GTM',
        'M5': 'Team Enablement and Operational Productivity'}
SJ_CSS = """
.fix{background:#fbecec;border-radius:4px;padding:.45em .75em;margin:.5em 0 .8em;break-inside:avoid}
.fix h4{margin:.1em 0 .2em;color:var(--trap)}
.fix li{color:#5c0d10}
.sj{background:#eef3fb;border-radius:4px;padding:.45em .75em;margin:.8em 0}
.sj h3{margin:.2em 0 .3em;color:var(--fact)}
.sj li{margin:.15em 0 .3em}
.sj .why{display:block;color:var(--tip);font-size:.92em}
.sj .scr{color:var(--muted);font-size:.85em;white-space:nowrap}
table.sjt{border-collapse:collapse;width:100%;font-size:.9em;text-align:left;margin:.4em 0 .8em}
table.sjt th{background:#2b2b2b;color:#fff;font-weight:600;padding:.25em .4em}
table.sjt td{border-bottom:.5pt solid #d0d0d0;padding:.22em .4em;vertical-align:top}
"""


def clean_why(w):
    out = []
    for s in re.split(r'(?<=[.!?])\s+', w or ''):
        if re.search(r'\bold\b|old sheet|Partly covered|\bA\d+\b|Low exam value', s, re.I):
            continue
        out.append(s)
    return ' '.join(out).strip()


def facts_for(uid):
    return [f for f in SJ['facts'] if f['unit'] == uid]


def fix_box(uid):
    items = FIX.get(uid)
    if not items:
        return ''
    return ('<div class="fix"><h4>Skilljar correction. Read this first.</h4><ul>'
            + ''.join(f'<li>{esc(i)}</li>' for i in items) + '</ul></div>')


def additions(uid):
    fs = facts_for(uid)
    if not fs:
        return ''
    li = []
    for f in fs:
        w = clean_why(f['why'])
        li.append(f'<li><span class="c-fact">{esc(f["fact"])}</span> <span class="scr">({esc(f["module"])} {esc(f["screen"])})</span>'
                  + (f'<span class="why">Exam use: {esc(w)}</span>' if w else '') + '</li>')
    return (f'<div class="sj"><h3>11. Skilljar course additions</h3><p class="tag">{len(fs)} facts from the CCAR-P '
            f'Skilljar prep modules that the parts above do not state. Module and screen in brackets.</p><ol>'
            + ''.join(li) + '</ol></div>')


LIFECYCLE = """flowchart TB
  A[Business problem] --> M1[M1 Design the solution]
  M1 --> M2[M2 Prove it and run it]
  M2 --> M3[M3 Make it safe]
  M3 --> M4[M4 Agree and hand off]
  M4 --> M5[M5 Enable the team]
  M5 -.-> M2"""

REVIEW = """flowchart TD
  D[Decision ready] --> C{Low confidence}
  C -->|No| S2{Irreversible or high cost}
  S2 -->|No| G[Let it through, sample after]
  S2 -->|Yes| W[Weigh stakes. Gate if high enough]
  C -->|Yes| S{Irreversible or high cost}
  S -->|No| A[Post-action audit]
  S -->|Yes| P[Person approves before the action]"""


def front(units, mer):
    from collections import Counter, defaultdict
    a = ['<h2>Skilljar edition: what is new</h2>',
         '<p>This edition adds the five CCAR-P Skilljar prep modules to the curriculum. The prep modules were read screen by screen on December 2, 2026. '
         'Each unit now ends with part 11, Skilljar course additions. ' + f'{len(FIX)} units start with a red correction box' + '. '
         'Read the correction box first, because it changes an exam answer.</p>',
         '<h3>How to read this book</h3><ol>'
         '<li>Read the fixes in the table below.</li>'
         '<li>Read each unit from part 1 to part 11.</li>'
         '<li>Cover the fact in part 11 and say it from the exam-use line.</li>'
         '<li>Use the coverage index at the end to find any module screen.</li></ol>',
         '<h3>The five modules are one lifecycle</h3>',
         f'<div class="figure mermaid-box">{mer.get("SJ:life", {}).get("svg", "")}</div>',
         '<p>A question about one stage often has a wrong answer from another stage.</p>',
         '<h3>Fix these first</h3>',
         '<table class="sjt"><tr><th>Older text says</th><th>Skilljar says</th><th>Screen</th><th>Use on the exam</th></tr>']
    rows = [
        ('A person reviews first if confidence is low OR the action is irreversible OR costly.', 'A person reviews first only when confidence is low AND the action is irreversible or high cost. Confident, reversible, low-cost decisions go through.', 'M3 S15', 'Skilljar'),
        ('Reversible but high-cost errors: review after, with a tested undo.', 'Post-action audit fits only reversible, lower-cost decisions.', 'M3 S13', 'Skilljar'),
        ('Most workloads start on Opus.', '"The default starting point is still Sonnet." Move up to Opus only when an eval shows a gap.', 'M1 S21, S32', 'Skilljar'),
        ('Circuit breaker: Not in source.', 'A circuit breaker trips when the error rate on a dependency passes a threshold. It fails fast during a cooldown.', 'M2 S05', 'Skilljar'),
        ('Skills ship by .claude/skills/ or managed files.', 'Server-managed settings are a separate settings channel. They are not a Skills distribution path.', 'M5 S02', 'Skilljar'),
        ('Microsoft Foundry inference runs at Anthropic.', 'It depends on the hosting form. Azure-hosted models run in the partner Azure environment. Other models route to Anthropic.', 'M1 S28, M4 S14', 'Read the stem for the hosting form'),
        ('Workflow pattern names: Not in source.', 'The course names three patterns: augmented LLM, workflow, and agent.', 'M1 S11', 'Skilljar'),
        ('budget_tokens gives a 400 on one Haiku model.', 'budget_tokens is deprecated on the 4.6 generation and removed on Claude Sonnet 5 (400 error). Use adaptive thinking with effort.', 'M1 S21', 'Both can hold'),
        ('Model labels Sonnet 5.5 and Fable 5.1.', 'The course text names Claude Sonnet 5 and Claude Fable 5.', 'M1 S21', 'Pick by tier, not by version'),
        ('Cache reads cost 0.05x of input on one model.', 'The course uses 10% only as an "if, for example" case. It names no model.', 'M2 S05', 'Check the pricing page'),
        ('Claude resists prompt injection well.', 'Retrieved content and tool output are a second injection path. Screen them and gate tools in code.', 'M3 S07', 'Skilljar design rule'),
    ]
    a += [f'<tr><td>{esc(r[0])}</td><td>{esc(r[1])}</td><td>{esc(r[2])}</td><td>{esc(r[3])}</td></tr>' for r in rows]
    a.append('</table>')
    a.append('<h3>Human review routing (M3 S13 to S15)</h3>')
    a.append(f'<div class="figure mermaid-box">{mer.get("SJ:review", {}).get("svg", "")}</div>')
    a.append('<h3>Module map: where each module lands in this book</h3>'
             '<table class="sjt"><tr><th>Module</th><th>Facts</th><th>Units that hold them</th></tr>')
    for m, title in MODS.items():
        fs = [f for f in SJ['facts'] if f['module'] == m]
        c = Counter(f['unit'] for f in fs)
        a.append(f'<tr><td>{m} {esc(title)}</td><td>{len(fs)}</td><td>'
                 + ', '.join(f'{u} ({n})' for u, n in sorted(c.items())) + '</td></tr>')
    a.append('</table>')
    return ''.join(a)


def coverage_index():
    from collections import defaultdict, Counter
    by = defaultdict(list)
    for f in SJ['facts']:
        by[(f['module'], f['screen'])].append(f)
    def key(k):
        m, s = k
        n = re.search(r'S(\d+)', s)
        return (m, int(n.group(1)) if n else 999, s)
    a = ['<h2>Skilljar coverage index</h2>',
         f'<p>Every one of the {len(SJ["facts"])} Skilljar facts in this edition is in one unit. '
         'Find the module and screen, then open the unit.</p>',
         '<table class="sjt"><tr><th>Module</th><th>Screen</th><th>Facts</th><th>Unit</th></tr>']
    for k in sorted(by, key=key):
        c = Counter(f['unit'] for f in by[k])
        a.append(f'<tr><td>{k[0]}</td><td>{esc(k[1])}</td><td>{len(by[k])}</td><td>'
                 + ', '.join(f'{u} ({n})' for u, n in sorted(c.items())) + '</td></tr>')
    a.append('</table>')
    return ''.join(a)

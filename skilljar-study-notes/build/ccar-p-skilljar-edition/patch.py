import re, json, html
from collections import defaultdict
s = open('orig.html').read()
s = s.replace("url(course-m1/fonts/", "url('fonts/")
esc = lambda x: html.escape(str(x), quote=False)
n = 0
def rep(old, new, count=1):
    global s, n
    pat = r'\s+'.join(re.escape(p) for p in old.split(' '))
    s, c = re.subn(pat, lambda m: new, s, count=count)
    assert c >= 1, ('MISSING', old[:80])
    n += 1

# 1 review grid
rep('<h4>Human review grid (D5.3, inf)</h4> <table class="tight"><tr><th></th><th>Reversible</th><th>Irreversible</th></tr> <tr><td>High confidence, low cost of error</td><td>Auto, sample after</td><td>Approve before</td></tr> <tr><td>Low confidence or high cost of error</td><td>Review after, tested undo</td><td>Approve before, full context</td></tr></table>',
    '<h4>Human review grid (D5.3, Skilljar M3 S13 to S15)</h4> <table class="tight"><tr><th></th><th>Reversible and lower cost</th><th>Irreversible or high cost</th></tr> <tr><td>High confidence</td><td>Let it through, sample after</td><td>Weigh the stakes. Gate before the action if high enough</td></tr> <tr><td>Low confidence</td><td>Post-action audit, tested undo</td><td>Approve before, full context and flag reason</td></tr></table>')
# 2 ADD line OR rule
rep('Low confidence or irreversible or costly: person before action. High confidence and reversible: sample after action. (Inf for the grid)',
    'Rule (M3 S15): low confidence AND (irreversible or high cost) goes to a person before the action. Confident, reversible, low-cost decisions go through. Post-action audit fits only reversible, lower-cost decisions (M3 S13). When they disagree, cost and reversibility weigh more than confidence.')
# 3 master rule
rep('<li>Irreversible action: approval before it runs. Reversible action: review after, with a tested undo.</li>',
    '<li>Low confidence AND (irreversible or high cost): approval before it runs. Reversible, lower-cost action: audit after, with a tested undo (Skilljar M3 S13, S15).</li>')
# 4 confusion pair
rep('<b>After</b>: reversible actions with a tested undo and sampling.',
    '<b>After</b>: only reversible, lower-cost actions, with a tested undo and sampling (M3 S13).')
# 5 skills distribution
rep('Skills distribution in source: commit .claude/skills/ or deploy managed files. Rollout pattern detail: <span class="nis">Not in source</span>.',
    'Skills paths (M5 S02): org-provisioned Skill (everyone, no version pin), plugin (group targeting, versioned from a repo), project Skill in .claude/skills/ (versions with the repo), API Skill (container, version pin). Server-managed settings are not a Skills path. Rollout: one champion per department, then batches.')
# 6 circuit breaker
rep('Circuit breaker: <span class="nis">Not in source</span>. Stop calls when the error rate passes a limit and send traffic to a safe path. <span class="inf">inf</span>',
    'Circuit breaker (M2 S05): trips when the error rate on a dependency passes a threshold, then fails fast during a cooldown.')
# 7 Foundry processor
rep('<tr><td>Inference data processor</td><td>Anthropic</td><td>Anthropic</td><td>AWS</td><td>Google</td><td>Anthropic API via GC project</td><td>Anthropic</td></tr>',
    '<tr><td>Inference data processor</td><td>Anthropic</td><td>Anthropic</td><td>AWS</td><td>Google</td><td>Anthropic API via GC project</td><td>Hosting form decides (M4 S14): Azure-hosted model in partner Azure, other models at Anthropic</td></tr>')
rep('Google managed: Google. Foundry: Anthropic.</td>',
    'Google managed: Google. Foundry: depends on the hosting form. Azure-hosted models run in the partner Azure environment. Other models route to Anthropic (Skilljar M4 S14).</td>')
# 8 Opus default
rep('<li>The model selection matrix says that most workloads start with Claude Opus 5.5.</li>',
    '<li>The model selection matrix says that most workloads start with Claude Opus 5.5. <b>Exam: Skilljar M1 S21 says the default start is Sonnet.</b> Move up to Opus only when an eval shows a gap.</li>')
rep('If it names a new agent workload that needs the quality bar, pick Opus. Any move needs an eval.',
    'Skilljar does not single out agents. Pick Opus only when the stem says an eval shows Sonnet misses the bar. Any move needs an eval.')
# 9 pattern names
rep('The guide says workflow, agentic, augmented LLM. Unit files say official names are Not in source. Resolution: use the guide names,',
    'The guide says workflow, agentic, augmented LLM. Skilljar M1 S11 names augmented LLM, workflow, and agent. Resolution: use these names,')
# 10 front note
rep('Reader: the candidate, for one full revision pass on exam eve.</div>',
    'Reader: the candidate, for one full revision pass on exam eve. <b>Skilljar edition, December 2, 2026:</b> page 2 lists the fixes. The Skilljar pages before the recall grid add 635 facts from the 5 prep modules.</div>')

# Fix page
fix_rows = [
 ('Human review', 'Low confidence OR irreversible OR costly goes to a person.', 'Low confidence AND (irreversible or high cost) goes to a person first. Confident, reversible, low-cost decisions go through.', 'M3 S15'),
 ('Post-action audit', 'Reversible but high-cost: review after, tested undo.', 'Post-action audit fits only reversible, lower-cost decisions.', 'M3 S13'),
 ('Start model', 'Most workloads start on Opus. New agents need the Opus bar.', '"The default starting point is still Sonnet." Opus only when an eval shows a gap. Haiku only when an eval confirms the trade-off.', 'M1 S21, S32'),
 ('Circuit breaker', 'Not in source.', 'Trips when the error rate on a dependency passes a threshold. Fails fast during a cooldown.', 'M2 S05'),
 ('Skills paths', '.claude/skills/ or managed files.', 'Server-managed settings are a separate channel, not a Skills path.', 'M5 S02'),
 ('Foundry processor', 'Anthropic.', 'Depends on the hosting form. Azure-hosted: partner Azure. Other models: Anthropic.', 'M1 S28, M4 S14'),
 ('Pattern names', 'Not in source.', 'Augmented LLM, workflow, agent.', 'M1 S11'),
 ('budget_tokens', '400 on Haiku 5.5.', 'Deprecated on the 4.6 generation. Removed on Claude Sonnet 5 (400). Use adaptive thinking with effort. Both can hold.', 'M1 S21'),
 ('Model labels', 'Sonnet 5.5, Fable 5.1.', 'Course text: Claude Sonnet 5, Claude Fable 5. Pick by tier, not by version.', 'M1 S21'),
 ('Cache read rate', '0.05x on one model.', '10% only as an "if, for example" case, no model named. Check the pricing page.', 'M2 S05'),
 ('Injection', 'Claude resists injection well.', 'Retrieved content and tool output are a second path. Screen them and gate tools in code.', 'M3 S07'),
]
fixpage = ('<div class="page fixp"><h2>Fix these first: Skilljar changes an answer here</h2>'
  '<div class="sub">The older sheet and the Skilljar prep course disagree in the rows below. For the exam, use the Skilljar column. Each changed line in this sheet also cites the screen.</div>'
  '<table class="tight"><tr><th>Topic</th><th>Older sheet</th><th>Skilljar (use this)</th><th>Screen</th></tr>'
  + ''.join(f'<tr><td><b>{esc(a)}</b></td><td class="bad">{esc(b)}</td><td class="ok">{esc(c)}</td><td>{esc(d)}</td></tr>' for a,b,c,d in fix_rows)
  + '</table>'
  '<div class="two" style="margin-top:4pt"><div class="box"><h4>Review routing (M3 S13 to S15)</h4><table class="tight"><tr><th></th><th>Reversible, lower cost</th><th>Irreversible or high cost</th></tr>'
  '<tr><td>High confidence</td><td>Let it through, sample after</td><td>Weigh stakes. Gate if high enough</td></tr>'
  '<tr><td>Low confidence</td><td>Post-action audit</td><td>Approve before, full context</td></tr></table>'
  '<div class="mini">Route by stakes, not by volume. A queue of 400 items with output only turned reviews into rubber stamps (M3 S14).</div></div>'
  '<div class="box"><h4>Model ladder (M1 S21, S32)</h4><ol class="mini"><li>Start on Sonnet.</li><li>Build an eval set and a rollback rule first.</li><li>Eval shows a gap: raise effort, then move up to Opus.</li><li>Eval confirms Haiku holds: move that slice down.</li><li>Example: any document type under 0.85 rejects the Haiku move. Weak types stay on Sonnet through a classifier.</li></ol></div></div>'
  '</div>\n')
i = s.index('<div class="page">', 6613 + 10)
s = s[:i] + fixpage + s[i:]

# Skilljar additions pages
D = json.load(open('/home/claude/upd/facts.json'))
T = json.load(open('/home/claude/work/topics.json'))
titles = {u[0]: u[1] for d in T['domains'] for u in d['units']}
order = [u[0] for d in T['domains'] for u in d['units']]
MODS = [('M1','Claude Platform and Solution Design','#c4613f'),('M2','Enterprise Integration and Production','#5f7347'),
        ('M3','Responsible AI, Safety, and Risk','#a63d40'),('M4','Stakeholder Engagement, Lifecycle, and GTM','#3f6f6a'),
        ('M5','Team Enablement and Operational Productivity','#6b5b7b')]
sj = []
for m, t, c in MODS:
    fs = [f for f in D['facts'] if f['module'] == m]
    by = defaultdict(list)
    for f in fs: by[f['unit']].append(f)
    sj.append(f'<div class="dom" style="--c:{c}"><h2 class="dh"><span>{m}</span> Skilljar: {esc(t)} <em>{len(fs)} facts</em></h2>')
    for u in sorted(by, key=order.index):
        sj.append(f'<section class="unit"><h3><span class="uid">{u}</span> {esc(titles[u])}</h3><div class="comp"><ul>'
                  + ''.join(f'<li>{esc(f["fact"])} <span class="scr">{esc(f["screen"])}</span></li>' for f in by[u]) + '</ul></div></section>')
    sj.append('</div>\n')
css_add = '.fixp td{text-align:left;hyphens:none} .fixp td:last-child{white-space:nowrap} .scr{color:#6b7280;font-size:0.85em;white-space:nowrap} .ok{color:#1f3d12} .bad{color:#7a1d20}\n'
s = s.replace('</style>', css_add + '</style>', 1)
j = s.index('<div class="page">', s.index('<div class="dom" style="--c:#6b5b7b">'))
s = s[:j] + ''.join(sj) + s[j:]
# coverage check 2 note
s = s.replace('<div class="box"><h4>Exam eve: last pass</h4>',
  '<div class="box"><h4>Skilljar edition check (December 2, 2026)</h4><div class="mini">All 107 screen groups of the 5 prep modules were read. 635 facts that the older sheet did not state are on the Skilljar pages, grouped by module and unit. 11 corrections are on page 2 and in the cited lines.</div></div>\n<div class="box"><h4>Exam eve: last pass</h4>', 1)
s = s.replace('<ol class="mini"><li>Read the 14 master rules and the confusion pairs.</li>', '<ol class="mini"><li>Read the fix page (page 2).</li><li>Read the 14 master rules and the confusion pairs.</li>', 1)
open('cheatsheet.html', 'w').write(s)
print('replacements', n)

# ---- page numbers (needs a first render) ----
import os, subprocess, pypdf
def render():
    subprocess.run(['node','pdf.js',os.path.abspath('cheatsheet.html'),os.path.abspath('cheatsheet.pdf')],check=True)
render()
r = pypdf.PdfReader('cheatsheet.pdf')
txt = [(p.extract_text() or '') for p in r.pages]
sjstart = next(i for i,t in enumerate(txt) if 'Skilljar: Claude Platform' in t)
recall = next(i for i,t in enumerate(txt) if t.startswith('Recall grid'))
def main_page(uid):
    for i in range(8, sjstart):
        if re.search(re.escape(uid) + r'\s{2,}\S', txt[i]): return i+1
def sj_pages(uid):
    return [i+1 for i in range(sjstart, recall) if re.search(re.escape(uid) + r'\s{2,}\S', txt[i])]
k = s.index('Coverage check 1: all 38')
end = s.index('</table>', k)
seg = s[k:end]
def fixrow(m):
    uid = m.group(1); mp = main_page(uid); sp = sj_pages(uid)
    extra = (' + Skilljar p. ' + ', '.join(map(str, sp))) if sp else ''
    return f'<tr><td>{uid}</td><td>{m.group(2)}</td><td>{mp}</td><td>{m.group(4)}{extra}</td></tr>'
seg2 = re.sub(r'<tr><td>(D\d\.\d)</td><td>(.*?)</td><td>(\d+)</td><td>(.*?)</td></tr>', fixrow, seg)
s = s[:k] + seg2 + s[end:]
s = s.replace('page 2 lists the fixes. The Skilljar pages before the recall grid',
              f'page 2 lists the fixes. The Skilljar pages ({sjstart+1} to {recall})', 1)
open('cheatsheet.html','w').write(s)
render()
print('sj pages', sjstart+1, recall, 'D1.1 at', main_page('D1.1'))

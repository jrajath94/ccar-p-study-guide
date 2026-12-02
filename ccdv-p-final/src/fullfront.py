"""Full cheatsheet: front pages and back pages."""
from fullkit import COL, table, box


def p1():
    facts = table(["Item", "Value"], [
        ["Items", "<b>70</b>. 60 scored, 10 unscored. Each item says how many to pick."],
        ["Time", "<b>120</b> minutes. About 100 s per item."],
        ["Pass", "Scaled <b>720</b> on 100 to 1,000. Criterion-referenced."],
        ["Price", "<b>$175</b>. Pearson VUE, OnVUE or test center."],
        ["Valid", "<b>12</b> months. On-time renewal is free and not proctored."],
        ["Retake", "Wait 14, 30, 90 days. Max 4 attempts in 12 months."],
        ["Report", "Pass or fail, scaled score, percent per domain."],
        ["Reschedule", "OnVUE up to 1 h before. Center up to 48 h."],
    ])
    w = [("D2", 20, "Integration, reliability, grounding"), ("D1", 17, "Agent architecture"), ("D3", 12, "Observability"),
         ("D5", 12, "Evaluation"), ("D7", 11, "Guardrails, security"), ("D4", 10, "Debugging, incidents"),
         ("D8", 10, "Fleet operations"), ("D6", 8, "Cost, latency")]
    bars = "".join(
        f'<tr><td style="width:7%;border:0;color:{COL[c]};font-weight:800">{c}</td><td style="width:36%;border:0">{n}</td>'
        f'<td style="border:0"><span style="display:inline-block;height:6pt;width:{p * 3.4}%;background:{COL[c]};vertical-align:-1pt"></span> <b>{p}%</b> about {round(p * 0.6)} items</td></tr>'
        for c, p, n in w)
    how = ("<ol>"
           "<li>Read the last sentence first. Find the ask: first step, best fix, root cause, or how many to pick.</li>"
           "<li>Name the failure origin: model output, loop code, tool, or data.</li>"
           "<li>Mark the binding constraint: must hold, cost, latency, privacy, or audit.</li>"
           "<li>Remove each option that changes the wrong layer.</li>"
           "<li>If a rule must always hold, pick the control in code over words in a prompt.</li>"
           "<li>Prefer the smallest change that fixes the root cause.</li>"
           "<li>Reject: retry harder, bigger model, lower bar, prompt warning, log only.</li>"
           "<li>Two options both work: pick the one that adds a measure, an eval, or an owner.</li></ol>")
    rules = ("<ol>"
             "<li>Claude asks. Your code acts. Every control point lives in your code.</li>"
             "<li>Must hold means hook, permission, sandbox, or managed setting. Prompt, CLAUDE.md, and skills are advisory.</li>"
             "<li>Branch on the failure class. One retry path for all errors is the root cause.</li>"
             "<li>Delegate only when the middle work does not matter.</li>"
             "<li>Least autonomy that meets the goal. Let eval, cost, and incident data move you.</li>"
             "<li>Fix the tool definition before the model. Change one part, then rerun the eval.</li>"
             "<li>A judge or AI reviewer gets gate authority only after it agrees with humans.</li>"
             "<li>Private data plus untrusted input plus outbound channel: break one leg in code.</li>"
             "<li>Detection is deterministic. Claude acts only through gated routes. Production fails closed.</li>"
             "<li>Start at the small model and default effort. Cache the stable prefix. Batch what can wait.</li>"
             "<li>Mitigate first. Then root cause. Each incident leaves an eval behind.</li>"
             "<li>Agents act as themselves with short-lived credentials. A human code owner approves.</li></ol>")
    legend = ('<div class="legend"><span class="k ok">DO</span> decision rule &#183; <span class="k bad">TRAP</span> attractive wrong answer &#183; '
              '<span class="k cue">CUE</span> stem signal &#183; <span class="k add">ADD</span> gap closed from the docs &#183; '
              '<span class="tg">Skilljar</span><span class="tg">Docs</span><span class="tg">Guide</span><span class="tg">General</span> source of each block &#183; '
              '<b>bold</b> numbers to memorize. General means standard engineering, not in the Anthropic sources. Stem patterns are self-written, not exam items.</div>')
    return ('<section class="page"><h1>CCDV-P full cheatsheet</h1>'
            '<div class="sub">Claude Certified Developer, Professional. Exam guide v1.0 (November 2026), Skilljar developer path (8 courses, 46 lessons), and Claude docs read December 2, 2026. '
            'Reader: the candidate, for the full revision pass. Print 2-up.</div>'
            '<div class="two">' + box("Exam facts (guide)", facts) + box("How to answer", how) + "</div>"
            + box("Domain weights and estimated items (weight x 60 scored)", f'<table class="tight">{bars}</table>')
            + box("Legend", legend) + box("Twelve master rules", rules) + "</section>")


def p2():
    def b(code, title, txt):
        c = COL[code]
        return (f'<td style="border:.8pt solid {c};padding:2pt 3pt;width:25%"><b style="color:{c}">{code} {title}</b><br>{txt}</td>')
    row1 = "<tr>" + b("D1", "Pick the shape", "workflow, agent, subagents, Managed Agents") + b("D6", "Pick the model", "eval ladder, effort, batch or real time") + b("D7", "Set the gates", "hooks, managed settings, sandbox, WIF") + b("D8", "Set org config", "managed MCP, plugins, publishing") + "</tr>"
    row2 = "<tr>" + b("D1", "Build context", "caching, compaction, tool search, memory") + b("D2", "Call Claude", "branch on status and stop_reason, retries, fallback") + b("D2", "Ground it", "search or RAG, citations, I do not know") + b("D7", "Run tools", "Claude asks, code acts, allowlist outbound") + "</tr>"
    row3 = "<tr>" + b("D3", "Observe", "trace, spans, cache hit, stop mix, Compliance API") + b("D5", "Evaluate", "CI gate, behavior checks, calibrated judge") + b("D4", "Respond", "origin, mitigate, approve rollback, postmortem") + b("D8", "Scale delivery", "worktrees, AI review, schedules") + "</tr>"
    cmap = (f'<table style="border-collapse:separate;border-spacing:3pt;font-size:6.1pt"><tr><td colspan="4" style="border:0;font-weight:800">1. Before build</td></tr>{row1}'
            f'<tr><td colspan="4" style="border:0;font-weight:800">2. Request path (each box is a control point)</td></tr>{row2}'
            f'<tr><td colspan="4" style="border:0;font-weight:800">3. Run, measure, learn (feeds back to step 1)</td></tr>{row3}</table>')
    loop = table(["Step", "What happens", "Who"], [
        ["1", "Your code sends messages, tools, system", "Your code"],
        ["2", "Claude returns text or <code>tool_use</code> (stop_reason tool_use)", "Claude"],
        ["3", "Hooks and permissions check the call (PreToolUse)", "Your code"],
        ["4", "Your code runs every tool, returns every <code>tool_result</code> with its tool_use_id, all in one user message", "Your code"],
        ["5", "Loop until <code>end_turn</code>. Server tools (web search) run at Anthropic, no result sent", "Both"],
    ])
    origins = table(["Origin", "Evidence", "Fix"], [
        ["Model output", "Different or wrong answer, refusal, length stop", "Prompt, effort, model, branch on stop reason"],
        ["Loop code", "Dropped tool result, late stream, wrong retry class, lost context", "Fix the loop or context policy"],
        ["Tools", "Wrong tool, wrong format, tool error stops loop", "Description first, then schema and examples"],
        ["Data", "Wrong chunk, stale fact, poisoned document", "Fix the failed retrieval stage or source"],
    ])
    ctrl = table(["Strength", "Control", "Use"], [
        ["Advisory", "Prompt, CLAUDE.md, skill, output style", "Guidance, usually followed"],
        ["Gated", "Permission ask, approval in thread, human review", "Risky but reversible"],
        ["Enforced", "Hook exit 2, deny rule, sandbox, managed setting, branch protection", "Must hold, irreversible, unattended"],
    ])
    return ('<section class="page"><h2>Concept map: where every objective sits in one Claude system</h2>' + cmap
            + box("The agent loop (first principle 1)", loop) + box("Four failure origins (first principle 2)", origins)
            + box("Strength of controls (first principle 3)", ctrl) + "</section>")


def p3():
    sig = table(["Signal", "Meaning", "Action"], [
        ["429 <code>rate_limit_error</code>", "Rate limit, ramp, or spend cap", "Honor retry-after, jitter. No retry-after: spend cap, retry fails"],
        ["429 <code>ramp_limit_exceeded</code>", "Usage grew too fast", "Ramp slowly, smooth bursts"],
        ["529 <code>overloaded_error</code>", "API overloaded for all users", "Back off, consider fallback model or platform"],
        ["500 <code>api_error</code>", "Internal error", "Retry unless x-should-retry false. Keep request ID"],
        ["504, <code>timeout_error</code>", "Timed out", "Stream long requests"],
        ["400 <code>invalid_request_error</code>", "Bad request or own spend limit", "Fix request. No retry unchanged"],
        ["401, 403", "Credential or permission", "Fix credentials or scope"],
        ["413 <code>request_too_large</code>", "Over byte limit", "Shrink the request"],
        ["200 <code>end_turn</code>", "Natural finish", "Use it"],
        ["200 <code>max_tokens</code>", "Output budget hit", "Raise budget or continue. Cut tool_use: retry with more"],
        ["200 <code>tool_use</code>", "Claude calls tools", "Run every tool, return every result"],
        ["200 <code>pause_turn</code>", "Server tool loop limit (10)", "Send content back, same tools"],
        ["200 <code>refusal</code>", "Safety classifier", "Read stop_details.category, fallback, discard partial"],
        ["200 <code>model_context_window_exceeded</code>", "Window full", "Treat as truncated, compact or trim"],
        ["200 <code>stop_sequence</code>", "Your sequence fired", "Read stop_sequence"],
        ["Managed Agents idle", "<code>stop_reason.type</code>", "end_turn done, requires_action answer the tool"],
    ])
    diag = table(["Symptom", "Faulty layer", "Credited fix"], [
        ["Wrong tool or too many calls", "Tool description", "3 to 4 sentences, when not to use, merge overlaps"],
        ["Value in wrong format", "Schema", "Format in param description plus input_examples"],
        ["400 after parallel tool calls", "Loop code", "One tool_result per tool_use, one user message"],
        ["One tool error ends the run", "Loop code", "Return is_error: true"],
        ["Missing first events", "Loop code", "Open stream before kickoff"],
        ["Rule forgotten late in long run", "Context policy", "SessionStart compact matcher, directed /compact"],
        ["Cost per task jumps, volume flat", "Cache", "Hit rate, cache diagnostics, prefix change"],
        ["Same prompt now refused", "Model output", "stop_details.category, fallback, remove reasoning-extraction wording"],
        ["Confident answer, wrong source", "Retrieval", "Check stages from the left"],
        ["Subagent result lacks detail", "Orchestration", "Merge dependent steps in one thread"],
        ["Judge passes everything", "Eval", "Calibrate against human labels, randomize order"],
        ["Agent emailed data after reading a ticket", "Security", "Outbound allowlist or approval, scope data"],
        ["Release passed although hook crashed", "CI gate", "Fail closed in production"],
        ["Rate limit trips below average rate", "Throughput", "Bursts or ramp, queue and backpressure"],
        ["Merge conflicts across agents", "Fleet", "Split by file ownership, shared files in sequence"],
    ])
    return ('<section class="page"><h2>Stop and status handling (D2.1, sample item 1)</h2>' + sig
            + '<h2>Diagnosis table: symptom, faulty layer, credited fix (D4.1)</h2>' + diag + "</section>")


def p4():
    nums = table(["Number", "Fact"], [
        ["70 / 60 / 120 / 720", "Items, scored items, minutes, pass mark"],
        ["2 retries, 0.5 to 8 s", "SDK default retries and backoff range"],
        ["10", "pause_turn server tool iteration default"],
        ["50% / 100,000 / 256 MB", "Batch discount, max requests, max size"],
        ["1 h / 24 h / 29 days", "Most batches done, batch expiry, results kept"],
        ["10,000,000", "Input tokens a minute at 2M ITPM and 80% cache hit"],
        ["1,024 tokens", "Minimum cacheable prefix (course, Sonnet 5)"],
        ["0.1x / 1.25x / 2x", "Cache read, 5 min write, 1 h write (course)"],
        ["5 min", "Default cache life, renewed on each use"],
        ["4", "Max cache breakpoints (docs)"],
        ["3 to 5", "Tools loaded by tool search"],
        ["55k / 85% / 30 to 50", "Multi-server tool tokens, tool search saving, accuracy drop point"],
        ["20k", "Tokens above which you quote first"],
        ["1M / 128K", "Context window, max output (docs)"],
        ["$8/$40, $4/$20, $2/$10", "Fable 5.2, Opus 5.5, Sonnet 5.5 per MTok"],
        ["$0.10 / $0.50", "Haiku 5.5 from, per MTok"],
        ["14/30 to 26/30", "Tool eval: 6 thin tools vs 3 consolidated"],
        ["20 to 50", "Real tasks in an eval suite"],
        ["20 to 30", "Examples for a model choice eval"],
        ["19.9 s to 10.8 s", "Parallel tool calls latency"],
        ["$2.29 to $0.0667", "Programmatic tool calling cost (42 to 3 requests)"],
        ["606 to 47,905", "Input tokens, request 1 to request 37"],
        ["30 days, 720", "Band baseline window and readings"],
        ["4 a day", "Chance 1&#963; crossings"],
        ["4 of 5, 8 in a row", "Western Electric drift rules"],
        ["5 min, 1%", "Staging status wait and 5xx rollback line"],
        ["30 days / 6 years", "Shortest retention, activity feed and remote transcripts"],
        ["15 min / $5", "Claude Tag pairing code life, Team minimum purchase"],
        ["3 / 4 / 8", "Built-in subagents, Managed Agents primitives, building blocks"],
        ["about 30", "Claude Code hook events"],
        ["Exit 2", "Hook blocks"],
        ["5", "Max nits per review, rewind options"],
        ["Hourly / 7 days", "Fastest cloud schedule, loop life"],
        ["v2.1.198 / 2.1.193", "/agents wizard removed, example version floor"],
    ])
    pairs = table(["Pair", "The distinction"], [
        ["Refusal vs error", "Refusal is a 200 with stop_reason refusal"],
        ["Exit 1 vs exit 2", "Only exit 2 blocks"],
        ["PreToolUse vs PostToolUse", "Pre stops the call. Post is too late"],
        ["SessionStart compact vs PostCompact", "SessionStart re-injects. PostCompact logs"],
        ["-p vs --bare", "Only --bare skips CLAUDE.md, hooks, skills"],
        ["Caching vs compaction", "Caching cuts cost. Compaction shrinks the window"],
        ["Compliance API vs audit logs", "Content vs metadata only"],
        ["Analytics API vs Spend Limits API", "Reads usage vs sets caps"],
        ["Subagent vs parallel session", "Helper in one session vs full instance"],
        ["Verifier vs feedback loop", "Once at end vs all task long"],
        ["Code Review vs Action", "Findings only vs can push"],
        ["Streaming vs parallel tools", "Perceived TTFT vs total latency"],
        ["Effort vs model", "Work vs knowledge"],
        ["dontAsk vs bypass", "Denies prompts vs skips all checks"],
        ["Auto classifier", "Intent, not correctness"],
        ["WebFetch deny vs sandbox", "Only the sandbox stops shell egress"],
        ["Plugin vs managed settings", "Shared option vs mandatory rule"],
        ["Leading vs lagging", "Triage share, pass rate vs DORA, defects in prod"],
    ])
    return ('<section class="page"><div class="two">' + box("Numbers to memorize", nums) + box("Confusion pairs", pairs) + "</div></section>")


RECALL = [
    ("A refusal arrives as which HTTP status?", "200 with stop_reason refusal"),
    ("429 with no retry-after means?", "Spend cap. Retry will not help"),
    ("SDK default retries?", "2 retries, 0.5 to 8 s backoff"),
    ("Does the SDK retry a stream error?", "No"),
    ("pause_turn: what do you send?", "The assistant content back with the same tools"),
    ("reasoning_extraction refusal fix?", "Change the prompt. Adaptive thinking, display summarized"),
    ("Do cache reads count to ITPM?", "No"),
    ("Does max_tokens count to OTPM?", "No"),
    ("Are batches subject to the ramp limit?", "No"),
    ("Batch results kept how long?", "29 days. Not ZDR eligible"),
    ("Default MCP toolset state?", "All tools enabled. Set default off"),
    ("Why one MCP server per environment?", "Allowlist names server and tool, not arguments"),
    ("Production hook fails to run. Result?", "Release denied. Fail closed"),
    ("dontAsk does what?", "Denies anything that would prompt"),
    ("Web search needs a tool_result?", "No. Server tool"),
    ("allowed_domains format?", "Bare domains, subdomains included"),
    ("Embedding model from Anthropic?", "None. Docs point to Voyage AI as one provider"),
    ("Subagent returns what?", "Only its summary"),
    ("Most important subagent fix?", "Output format with sections"),
    ("Is idle done in Managed Agents?", "No. Check stop_reason.type"),
    ("Change instructions mid-session?", "system.message event, or role system message"),
    ("Who owns memory tool storage?", "You"),
    ("Does caching shrink the window?", "No"),
    ("Compaction edit name?", "compact_20260112"),
    ("Clear old tool results?", "clear_tool_uses_20250919"),
    ("Tool search setting?", "defer_loading: true, keep tool search loaded"),
    ("Audit logs hold content?", "No. Metadata only"),
    ("Shortest retention window?", "30 days"),
    ("Find cache miss cause?", "diagnostics.previous_message_id"),
    ("True input tokens?", "input + cache read + cache creation"),
    ("1&#963; action?", "Log only"),
    ("Drift rule counts as?", "2&#963;, diagnose read-only"),
    ("3&#963; action?", "PR or pre-approved runbook only"),
    ("Model in detection?", "No. Deterministic, unit tested"),
    ("Rollback after Claude finds the cause?", "Only after on-call approves in thread"),
    ("Who mentions a person in escalation?", "Only P1, when instructions say"),
    ("Who sends the customer reply?", "A support agent. Claude drafts"),
    ("--bare on eval runs?", "No. It skips the files under test"),
    ("Tool description length?", "At least 3 to 4 sentences"),
    ("Invalid input example result?", "400 error"),
    ("Judge biased to first answer?", "Randomize, re-measure, remove gate authority"),
    ("Everything passes the suite?", "Saturation warning. Add harder cases"),
    ("First model to try?", "Haiku. Step up on eval failure"),
    ("Opus 5 thinking budget?", "None. Adaptive. Use effort"),
    ("Minimum cacheable prefix?", "1,024 tokens (course, Sonnet 5)"),
    ("Programmatic tool calling fits when?", "Independent calls"),
    ("Tool input at content_block_start?", "Empty. Arrives in input_json_delta"),
    ("Which hook exit blocks?", "2"),
    ("Ask in a non-interactive run?", "Becomes deny"),
    ("updatedInput does what?", "Replaces the whole input"),
    ("Stop shell egress how?", "Sandbox domain allowlist"),
    ("Auto mode classifier checks?", "Intent, not correctness"),
    ("Sample item 3 fix?", "Recipient allowlist or approval plus scoped CRM"),
    ("WIF prefixes?", "svac_, fdis_, fdrl_"),
    ("Claude Tag after 401?", "No fallback credential"),
    ("Parallel sessions sharing files?", "Run in one session in order"),
    ("Who approves Claude-authored PRs?", "A human code owner"),
    ("AI review rollout?", "Shadow, calibrate, then gate"),
    ("Only flag that skips CLAUDE.md?", "--bare, needs ANTHROPIC_API_KEY"),
    ("Start repeat work with?", "Cloud scheduled task"),
    ("Routine after creator leaves?", "Keeps running"),
    ("Mandatory org rule goes where?", "Managed settings"),
]


def recall():
    half = (len(RECALL) + 1) // 2
    def t(rows):
        return table(["Question (cover the right)", "Answer"], rows, cls="tight recall")
    return ('<section class="page"><h2>Recall grid: cover the right column, say the answer, then check</h2>'
            f'<div class="two"><div>{t(RECALL[:half])}</div><div>{t(RECALL[half:])}</div></div></section>')


def coverage(lessons=None):
    rows = [["D1", "Multi-agent orchestration", "D1.1"], ["D1", "Durable execution and state", "D1.2"],
            ["D1", "Architecture selection at scale", "D1.3"], ["D1", "Context and memory architecture", "D1.4"],
            ["D2", "Reliability engineering", "D2.1, p3"], ["D2", "Scale and throughput", "D2.2"],
            ["D2", "Production MCP and change management", "D2.3"], ["D2", "Retrieval and grounding", "D2.4"],
            ["D3", "Telemetry and instrumentation", "D3.1"], ["D3", "Production monitoring and alerting", "D3.2"],
            ["D3", "Trace analysis at scale", "D3.3"], ["D4", "Complex failure diagnosis", "D4.1, p3"],
            ["D4", "Incident response and learning loops", "D4.2"], ["D5", "Evaluation system design", "D5.1"],
            ["D5", "LLM-as-judge engineering", "D5.2"], ["D5", "Online quality measurement", "D5.3"],
            ["D6", "Cost architecture at scale", "D6.1"], ["D6", "Latency engineering", "D6.2"],
            ["D7", "Runtime guardrail systems", "D7.1"], ["D7", "Threat defense and adversarial testing", "D7.2"],
            ["D7", "Identity, secrets, and audit", "D7.3"], ["D8", "Parallel agent orchestration", "D8.1"],
            ["D8", "Verification and AI code review", "D8.2"], ["D8", "Unattended and event-driven operations", "D8.3"],
            ["D8", "Organization-wide configuration", "D8.4"]]
    b = '<section class="page"><h2>Coverage check 1: all 25 exam guide objectives</h2>' + table(["Domain", "Objective", "Where"], rows, cls="tight cov")
    if lessons:
        b += '<h2>Coverage check 2: Skilljar developer path, 8 courses, 46 lessons, by lesson group</h2>' + table(["Course", "Lesson", "Where"], lessons, cls="tight cov")
    return b + "</section>"


def lasthour():
    steps = ("<ol><li>Read the 12 master rules aloud.</li><li>Cover and recite the recall grid. Mark misses.</li>"
             "<li>Reread the stop and status table.</li><li>Reread the diagnosis table.</li>"
             "<li>Reread every TRAP line in D2 and D1. They are 37% of the exam.</li>"
             "<li>Reread the three official sample items: branch by class, calibrate the judge, deterministic control on exfiltration.</li>"
             "<li>Stop studying 15 minutes before the start.</li></ol>")
    exam = ("<ol><li>Pass 1: answer every item you know in under 100 s. Flag the rest.</li>"
            "<li>Pass 2: return to flagged items. Remove options that change the wrong layer.</li>"
            "<li>Answer every item. Count the picks on multiple response items.</li></ol>")
    return '<section class="page"><h2>The last hour</h2>' + box("Before the exam", steps) + box("In the exam", exam) + "</section>"


LESSONS = [
    ["1 Integration", "Web search: trusted sites, allowed domains, join text blocks", "D2.4"],
    ["1 Integration", "CI/CD: Claude in pipeline, deploy as MCP tools, tiered autonomy, rehearsed rollback", "D2.3"],
    ["2 Agents", "Subagents: own window, descriptions shape prompts, delegate when steps do not matter", "D1.1"],
    ["2 Agents", "Tool use: Claude requests and code runs, specific descriptions, tool runner", "D1.3, D4.1, D5.1"],
    ["2 Agents", "Managed agents: agent, environment, session, events. Stream before kickoff", "D1.2"],
    ["2 Agents", "Context management: four patterns, compaction loses details, written memory", "D1.4"],
    ["2 Agents", "Skills at team scale: Git or plugins, evals before sharing, hooks back skills", "D1.4, D8.4"],
    ["2 Agents", "Plugins: read before install, package your .claude directory", "D1.4, D7.2"],
    ["3 Observability", "Visibility: Compliance API, OpenTelemetry, retention", "D3.1"],
    ["3 Observability", "Closing the loop: Stage 6, control bands, Claude Tag in incident channels", "D3.2, D4.2"],
    ["3 Observability", "Managing spend: member fee plus tokens, settings before caps, review increases", "D3.3"],
    ["4 Evals", "Eval gates in CI: config changes, incidents to evals, gate on pass rate", "D5.1"],
    ["4 Evals", "Tools Claude picks: descriptions, combine overlaps, measure, fix only the part at fault", "D5.1, D4.1"],
    ["5 Guardrails", "Hooks: fixed code at fixed points, exit codes, approval gates", "D7.1"],
    ["5 Guardrails", "Permissions and verification: six modes, auto classifier limits, verify unsupervised runs", "D7.1"],
    ["5 Guardrails", "MCP and connectors: maintained servers, three gates, read-only first", "D2.3, D7.1"],
    ["5 Guardrails", "Claude Tag: setup, identity, scopes, access, guests, PHI, costs, memory, rollout", "D7.3"],
    ["5 Guardrails", "Multiplayer agents: own identity and shared memory", "D7.3"],
    ["6 Debugging", "L1 On-call alert triage: cause and fix, rollback waits, draft PR", "D4.2"],
    ["6 Debugging", "L2 Escalation triage: severity and owner, P1 mention, drafts wait", "D4.2"],
    ["6 Debugging", "L3 Engineering postmortem: timeline, root cause apart, save as skill", "D4.2"],
    ["6 Debugging", "L4 Customer incident review: impact and duration, internal appendix, schedule", "D4.2"],
    ["7 Fleet", "Running many sessions: parallel sessions and subagents, feedback loop", "D8.1"],
    ["7 Fleet", "Pull requests and CI: Claude reviews PRs, Code Review and GitHub Action", "D8.2"],
    ["7 Fleet", "Scheduled and long work: cloud tasks, headless, steering long sessions", "D8.3"],
    ["7 Fleet", "Governance and routines: customizations, channel routines", "D8.4"],
    ["8 Cost", "Model and effort: cheapest model, 20 or 30 examples, effort, thinking", "D6.1"],
    ["8 Cost", "Tool-heavy cost: programmatic tool calling, prompt caching", "D6.1"],
    ["8 Cost", "Latency with tools: parallel tool calls, streaming tool calls", "D6.2"],
]

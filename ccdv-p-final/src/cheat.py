"""Two-page landscape cheatsheet."""

CSS = r"""
*{box-sizing:border-box}
html,body{background:#fff;color:#1d232b;margin:0}
body{font-family:'Plus Jakarta Sans',sans-serif;font-size:7.25pt;line-height:1.32}
code{font-family:'JetBrains Mono',monospace;font-size:6.6pt;background:#eef3f8;padding:0 2px;border-radius:2px}
.pg{columns:4;column-gap:9pt;column-fill:auto;height:7.45in;break-after:page}
.pg:last-child{break-after:auto}
.bx{break-inside:avoid;border:1px solid #c9d1da;border-radius:5px;padding:3.5pt 5pt;margin:0 0 5pt}
.bx h2{font-size:8.4pt;margin:0 0 2pt;color:#1f4e79;font-weight:800}
.bx h2 span{float:right;color:#fff;background:#1f4e79;border-radius:6pt;padding:0 4pt;font-size:7pt}
.bx ul{margin:0;padding-left:9pt}
.bx li{margin:0 0 1.3pt;text-align:left}
.top{background:#eef3f8}
.trap{background:#fbeee3}
table{width:100%;border-collapse:collapse;font-size:6.8pt}
td,th{border:1px solid #c9d1da;padding:1pt 3pt;text-align:left;vertical-align:top}
th{background:#dce8f4}
b{font-weight:700}
"""


def bx(title, items, weight=None, cls=""):
    w = f"<span>{weight}</span>" if weight else ""
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'<div class="bx {cls}"><h2>{title}{w}</h2><ul>{li}</ul></div>'


def cheatsheet():
    p1 = []
    p1.append('<div class="bx top"><h2>CCDV-P exam</h2><table>'
              '<tr><td>Items</td><td>70 (60 scored, 10 hidden unscored)</td></tr>'
              '<tr><td>Time</td><td>120 min, about 100 s per item</td></tr>'
              '<tr><td>Pass</td><td>720 scaled, 100 to 1,000</td></tr>'
              '<tr><td>Format</td><td>Scenario multiple choice and multiple response</td></tr>'
              '<tr><td>Weights</td><td>D2 20, D1 17, D3 12, D5 12, D7 11, D4 10, D8 10, D6 8</td></tr></table></div>')
    p1.append(bx("Ten rules", [
        "Claude asks. Your code acts.",
        "Must hold: hook, permission, sandbox, managed setting. Prompt and skill are advisory.",
        "Branch on failure class: rate limit, length, refusal, permanent.",
        "Least privilege. Read-only first. MCP default off.",
        "Production fails closed. Unattended: dontAsk denies prompts.",
        "Calibrate before you gate: judges and AI review.",
        "Every incident leaves an eval.",
        "Measure first: 20 to 50 real tasks, one change at a time.",
        "Cache stable prefix. Append changes at the end.",
        "Find the origin: model, loop code, tool, data.",
    ], cls="top"))
    p1.append(bx("Wrong-answer smell", [
        "Retry harder for every error", "Bigger model or bigger judge first", "Lower the bar",
        "Stronger prompt warning as the control", "Only log or only alert", "Agent approves or merges its own work",
    ], cls="trap"))
    p1.append(bx("D1 Agent architecture", [
        "Delegate when middle work does not matter. Dependent steps stay in main thread.",
        "Built-in subagents: General purpose, Explore, Plan. Only the summary returns.",
        "Subagent fixes: specific description, output format (top fix), Obstacles Encountered, least tools.",
        "Research tools: Glob, Grep, Read. Reviewer: Bash for git diff.",
        "Anti-patterns: expert persona, bug pipeline, test runner.",
        "Grader in its own context window with a rubric.",
        "Managed Agents: agent, environment, session, events. Open stream before <code>user.message</code>.",
        "Idle is not done: <code>stop_reason.type</code> <code>end_turn</code> or <code>requires_action</code>.",
        "Reconnect: new stream, list past events, skip seen ones.",
        "Long loop: Managed Agents. Full control: own loop. Tool runner is beta, 7 SDKs.",
    ], "17%"))
    p1.append(bx("D1 Context and memory", [
        "JIT context: load only what is needed.",
        "Compaction: <code>context_management</code>, <code>compact_20260112</code>. Can lose detail.",
        "Context editing: <code>clear_tool_uses_20250919</code>, <code>clear_thinking_20251015</code>.",
        "Caching cuts cost and latency. Does not shrink window.",
        "Memory tool: you own storage. Store durable facts, not live numbers.",
        "Tool search: <code>defer_loading: true</code>. Accuracy drops past 30 to 50 tools.",
        "New instruction mid-run: append <code>role: system</code> message. Cache stays.",
        "Skills: repo <code>.claude/skills</code>, plugin, enterprise managed (must). Subagents need <code>skills</code> field.",
        "Plugin: read hooks, agents, MCP first. Manifest optional, only <code>name</code> required.",
    ]))
    p1.append(bx("D2 How a request ended", [
        "429 rate limit: honor <code>retry-after</code>, backoff with jitter.",
        "429 <code>ramp_limit_exceeded</code>: grow traffic slowly.",
        "429 no retry-after: spend cap. Retries fail.",
        "529 overloaded: back off, fallback model or platform.",
        "500: retry unless <code>x-should-retry: false</code>. 400, 401, 403: fix, do not retry.",
        "200 <code>max_tokens</code>: raise budget or continue.",
        "200 <code>pause_turn</code>: send content back, same tools.",
        "200 <code>refusal</code>: <code>stop_details.category</code>, fallback, discard partial output.",
        "200 <code>model_context_window_exceeded</code>: truncated.",
        "SDK: 2 retries default, backoff 0.5 to 8 s, no retry inside a stream.",
    ], "20%"))
    p1.append(bx("D2 Throughput", [
        "Token bucket. Limits: RPM, ITPM, OTPM per model.",
        "Cache reads do not count toward ITPM. <code>max_tokens</code> does not count toward OTPM.",
        "Batch: 50% off, 100,000 requests or 256 MB, most within 1 h, expire 24 h, results 29 days, no ramp limits.",
        "Queue plus per-tenant quota plus workspace limits for isolation.",
        "Resilience: backoff with jitter, retry budget, circuit breaker, degrade, fallback, idempotent writes. Check platform parity.",
    ]))
    p1.append(bx("D2 MCP and CI/CD", [
        "MCP for third-party services. Tools for your systems. Skills for your process.",
        "<code>mcp_toolset</code> default all tools. <code>default_config</code> enabled False, then <code>configs</code>.",
        "Beta header <code>mcp-client-2025-11-20</code>.",
        "One MCP server per environment. Allowlist matches server and tool, not args.",
        "Order: read-only <code>claude -p</code>, writes as PRs, sandbox and scoped tokens, deploy tools via MCP, tiers, rehearsed rollback.",
        "Dev allow. Staging ask or allow from main. Prod: release manager via change ticket. Hook failure denies.",
        "Prod allowlist: <code>status</code>, <code>rollback</code>. Leading: triage share. Lagging: DORA.",
    ]))
    p1.append(bx("D2 Grounding", [
        "Web search: server tool <code>web_search_20260209</code>, no handler, bare <code>allowed_domains</code>, join all text blocks, billed per search.",
        "RAG stages: ingest, chunk, embed, retrieve, rerank, generate. Debug left to right.",
        "Agentic search for varied questions and exact terms. RAG for big stable corpus and volume.",
        "Allow I do not know. Quote first on docs over 20k tokens. Cite or retract.",
        "Citations: <code>cited_text</code> is free of output tokens. No Anthropic embedding model.",
    ]))

    p2 = []
    p2.append(bx("D3 Observability", [
        "What was said: Compliance API. Who and when: audit logs (metadata). Health: OpenTelemetry.",
        "Content never to Claude: inference hooks.",
        "Retention: default forever. Min custom 30 days. No zero option. Org wide.",
        "Activity feed 6 years. HIPAA readiness: local transcripts 30 days.",
        "Cowork export: metadata only by default. <code>otlpContentCapture</code> turns content on.",
        "Metadata has emails and folder paths. Filter in collector.",
        "Trace: tokens, true input total (add cache read and creation), cache hit rate, stop reason mix, tool spans, request ID.",
        "Cache misses: cache diagnostics, <code>previous_message_id</code>.",
        "Cohorts beat single traces at scale.",
    ], "12%"))
    p2.append(bx("D3 Control bands", [
        "Baseline: 30 days of hourly readings (720).",
        "1σ log only (about 4 a day by chance). 2σ diagnose read-only. 3σ PR or pre-approved runbook.",
        "Drift rules count as 2σ: 4 of last 5 above 1σ, 8 in a row above mean.",
        "Detection is deterministic. No model.",
        "Confidence gate: deterministic check or adversarial agent.",
        "After model updates: compare refusal rate, length, cost per task, judge score.",
    ]))
    p2.append(bx("D4 Debugging and incidents", [
        "Freeze inputs. Rerun. Swap one part. The part that flips the outcome is the origin.",
        "Wrong tool: description. Wrong format: schema and <code>input_examples</code>.",
        "API rejects parallel call: return a result for every tool_use.",
        "Tool error: <code>is_error: true</code>, keep loop.",
        "Rollback only after on-call approves in thread. Permissions decide who runs it. Fix as draft PR.",
        "Only P1 mentions a person. Claude drafts customer replies, an agent sends.",
        "Postmortem: timeline from evidence, root cause apart from factors, blameless.",
        "Customer review: how many and how long. Suspect deploys in internal appendix.",
        "Mitigate first. Then postmortem, eval, monitoring.",
    ], "10%"))
    p2.append(bx("D5 Evals", [
        "Suite of 20 to 50 real tasks. Run on schedule and on CLAUDE.md, skill, hook changes.",
        "Eval = prompt + checks. <code>from</code> commit, <code>may_change</code>, check from a copy.",
        "Never <code>--bare</code> in eval runs.",
        "Test behavior, not names. Policy script missed free text.",
        "Tool def: name, description (3 to 4 sentences, when not), input_schema, input_examples (must validate, else 400).",
        "Combine overlapping tools. Thin 6 tools 14/30, consolidated 3 tools 26/30.",
        "Judge: human-labeled set, agreement, swap order, rubric, thinking on, re-measure on drift. Gate only when calibrated.",
        "Validity: saturation, contamination, coverage gaps.",
        "Online: sample traffic, A/B one change, metric per task type.",
    ], "12%"))
    p2.append(bx("D6 Cost and latency", [
        "Eval 20 to 30 examples. Haiku, then Sonnet, then Opus, Fable only where worth it.",
        "Effort: low, medium, high, xhigh, max. Default first, one level at a time. Effort is not knowledge.",
        "Opus 5: adaptive thinking, no budget. Effort in <code>output_config</code>. <code>display: summarized</code>.",
        "Skip thinking for classification and extraction.",
        "Cache on last tool. Read 0.1x, write 1.25x, 1 h write 2x (Sonnet 5, course). Min 1,024 tokens. Any tool change loses cache.",
        "Programmatic tool calling for independent lookups: 42 req 1.12M tokens to 3 req 28k.",
        "TTFT vs total. Stream for perceived speed. Show tool name at <code>content_block_start</code>, input empty then.",
        "Parallel tools: all results in one user message. 19.9 s to 10.8 s.",
    ], "8%"))
    p2.append(bx("D7 Guardrails", [
        "Exit 2 blocks. Exit 1 does not. PreToolUse stops. PostToolUse is too late.",
        "<code>permissionDecision</code>: allow, deny, ask, defer (-p). <code>updatedInput</code> replaces whole input.",
        "After compact: SessionStart with compact matcher.",
        "Ask in CI becomes deny. Gate from a record the agent cannot write.",
        "<code>allowManagedHooksOnly</code>: put gates in managed file.",
        "Sandbox domain allowlist stops shell egress. WebFetch deny does not.",
        "Modes: manual, accept edits, plan, auto, dontAsk, bypass (VM only).",
        "Auto classifier checks intent, not correctness. Stop hook runs tests.",
        "Unattended run: read diff, /code-review, cold second opinion.",
        "Connectors: org, role, member gates. Old roles Always allow. Read-only first.",
    ], "11%"))
    p2.append(bx("D7 Threats and identity", [
        "Private data + untrusted input + outbound channel = exfiltration path. Break one leg in code.",
        "Untrusted content only in tool_result, labeled, JSON-encoded. Screen tool output with a small model.",
        "OWASP 2025: injection, disclosure, supply chain, poisoning, output handling, excessive agency, prompt leakage, vector weaknesses, misinformation, unbounded consumption.",
        "NIST AI RMF: Govern, Map, Measure, Manage. GenAI profile AI 600-1.",
        "WIF: OIDC JWT to short-lived token. <code>svac_</code>, <code>fdis_</code>, <code>fdrl_</code>. One workspace per token.",
        "Agent acts under own identity. Claude Tag: service accounts, no fallback after 401 or 403, narrowest scope wins.",
        "Claude Tag: pairing code 15 min, Owner only, fund on Team, no per-user cap, not HIPAA eligible.",
    ]))
    p2.append(bx("D8 Fleet operations", [
        "One worktree per task. Start 2 to 3 sessions. Shared files: one session in order.",
        "Feedback loop: one command, non-zero on failure. Show output to claim done.",
        "Bug proof: failing test committed first, agent cannot edit it.",
        "REVIEW.md: Bugs, Security, Compliance. Nits max 5. Human code owner approves.",
        "Managed Code Review: findings only. GitHub Action can push. /code-review --fix locally.",
        "AI review: shadow mode, calibrate, then gate.",
        "Spectrum: cloud task, -p, --bare (needs API key), Agent SDK.",
        "Cloud tasks: research preview, max hourly, fresh clone, push to claude/ branch.",
        "Goal: evaluator reads transcript only. Fixed loop: 7 days max.",
        "Governance: loosening free, tightening careful. Skills need code execution.",
    ], "10%"))
    p2.append(bx("Numbers", [
        "Web search <code>web_search_20260209</code>. Code exec <code>code_execution_20260120</code>. Agent toolset <code>agent_toolset_20260401</code>.",
        "Zod 3.25.0. Claude Code version floor example 2.1.193.",
        "Status waits 5 min. Rollback on 5xx over 1%.",
        "Pairing code 15 min. Claude Tag DM limit 7 days, $50, or 50 sessions.",
    ], cls="top"))

    body = '<div class="pg">' + "".join(p1) + '</div><div class="pg">' + "".join(p2) + "</div>"
    return CSS, body

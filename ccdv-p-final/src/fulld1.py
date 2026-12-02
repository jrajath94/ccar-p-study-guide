"""Full cheatsheet: domains D1 to D4."""
from fullkit import comp, pats, unit, domain, chips, table


def d1():
    u = []
    u.append(unit("D1.1", "Multi-agent orchestration",
        "Pick supervisor and worker, parallel dispatch, or one thread. Set context isolation. Place human approval.",
        chips([["Steps depend on each other", "One thread"], ["Middle work does not matter", "Subagent", "Summary only returns"],
               ["Independent tasks", "Parallel dispatch"], ["Risky action", "Approval gate in code"]])
        + comp("Subagents and context isolation",
            do="Delegate when the intermediate work does not matter. Keep it in the main thread when each step needs the last.",
            facts=["A subagent has its own context window, a custom system prompt, and a task. Only its <b>summary</b> returns.",
                   "Claude Code ships <b>3</b> built-in subagents: General purpose, Explore, Plan.",
                   "Custom subagents are markdown files in <code>.claude/agents/</code> with name, description, tools, model, optional skills.",
                   "The full subagent transcript goes to a separate file.",
                   "The <code>/agents</code> wizard was removed in Claude Code v2.1.198."],
            trap="A sequential bug pipeline (reproduce, debug, fix) in three subagents. Each handoff loses detail.",
            cue="The scenario says a later step needed a detail from an earlier step. Merge the steps into one thread.")
        + comp("Design a subagent that stops on time",
            do="Give it a specific description, a fixed output format, an Obstacles Encountered section, and the least tools.",
            facts=["The course calls the <b>output format</b> the most important fix. Sections give natural stop points.",
                   "Research tools: Glob, Grep, Read. Reviewer: Bash for git diff, no Edit or Write. Changer: Edit and Write.",
                   "Anti-patterns: expert persona (adds nothing), test runner (hides output, performed worst)."],
            trap="Give every subagent every tool. Least tools for the role.")
        + comp("Orchestration patterns", src="XS",
            do="Pick by dependency first, then by risk. Put human approval in code: permission policy, hook, or human-in-the-loop event.",
            facts=["Course incident example: a coordinator delegates to 3 specialists. A permission policy holds the Slack draft until a human approves.",
                   "Grader runs in its own context window with a rubric (Managed Agents outcomes).",
                   "Runaway worker fix: output format with sections, max turns, narrow task."],
            trap="The grader is the same agent that checks its own work. It shares the worker's bias.")
        + pats([("a later agent guesses a value the earlier agent saw", "Structured output contract with that field, or one thread", ["Bigger model", "Longer prompt"]),
                ("worker sends a message to a customer alone", "Approval gate in code before the send tool", ["Prompt rule to ask first", "Log the send"]),
                ("reviewer in the same thread passes its own code", "Review in a fresh context window", ["Ask it to review harder"])])))
    u.append(unit("D1.2", "Durable execution and state",
        "Keep a long agent alive through drops, restarts, and model changes. Use sessions, event history, checkpoints, and memory.",
        chips([["Create agent once", "Environment", "Session", "Open stream", "Send user.message"],
               ["session.status_idle", "Read stop_reason.type", "requires_action = answer tool"]])
        + comp("Managed Agents primitives", src="SD",
            do="Open the stream first, then send the <code>user.message</code> event. A late stream misses earlier events.",
            facts=["<b>4</b> primitives: agent, environment, session, events.",
                   "<b>8</b> building blocks in the course: agents, sessions, environments, tools, MCP, memory, outcomes, multi-agent coordination.",
                   "Environment: cloud, limited networking, <code>allowed_hosts</code> list.",
                   "Events to read: <code>agent.message</code>, <code>agent.tool_use</code>, <code>session.status_idle</code>.",
                   "Managed Agents are on by default for every API account."],
            trap="<code>session.status_idle</code> means done. Read <code>stop_reason.type</code>. <code>requires_action</code> waits for your answer.",
            cue="The session looks finished but nothing happened. A tool call waits for your answer.")
        + comp("Survive drops, restarts, and model changes", src="SD",
            facts=["Reconnect: open a new stream, list past events from server history, skip events already seen.",
                   "Across sessions: memory tool or written memory. You own the memory tool storage.",
                   "Claude Code: <code>claude --resume</code> with the session_id. Each user prompt makes a checkpoint. Rewind returns to it.",
                   "Change instructions mid-session: send a <code>system.message</code> event. The agent's own system field cannot change in a session.",
                   "Model change: pin the model ID, run the regression eval, roll out in steps. Model IDs are pinned snapshots."])
        + pats([("client drops and reconnects mid-run", "New stream plus server event history, skip seen events", ["Restart the session", "Resend the first message"]),
                ("first events are missing from the log", "Open the stream before the kickoff event", ["Add retries", "Raise max_tokens"])])))
    u.append(unit("D1.3", "Architecture selection at scale",
        "Move between workflow and agent patterns from cost, reliability, and quality data. Pick the loop runtime.",
        chips([["Known stable steps", "Workflow in code"], ["Steps vary by input", "Agent loop"],
               ["Long loop", "Managed Agents"], ["Full control", "Manual loop or tool runner"]])
        + comp("Least autonomy that meets the goal", src="SXG",
            do="Measure cost per task, eval success rate, and incident rate. Let the data move a step up or down.",
            facts=["Move a step from agent to workflow when it is stable and high volume.",
                   "Move from workflow to agent when exceptions pile up in code.",
                   "Autonomy costs tokens, latency, and predictability. It buys flexibility on open problems."],
            trap="Use Managed Agents for every loop. Use them for long loops. Write the loop for full control.")
        + comp("Tool runner (beta)",
            facts=["Removes loop boilerplate: no while loop, no stop reason code.",
                   "<b>7</b> SDK languages: TypeScript, Python, Ruby, C#, Go, Java, PHP.",
                   "TypeScript helper <code>betaZodTool()</code> needs Zod <b>3.25.0</b> or later."])
        + pats([("high-volume step with fixed steps runs as an agent and costs too much", "Move that step to a coded workflow", ["Bigger model", "More effort"]),
                ("coded workflow drowns in special cases", "Agent loop for that step, gated by an eval", ["Add more if branches"])])))
    u.append(unit("D1.4", "Context and memory architecture",
        "Choose compaction, context editing, caching, memory, mid-conversation changes, and tool search.",
        chips([["Window near limit", "Compaction"], ["Old tool results clutter", "Context editing"],
               ["Stable prefix cost", "Prompt caching"], ["Facts across sessions", "Memory tool"],
               ["Large tool catalog", "Tool search, defer_loading"], ["New instruction mid-run", "role: system message"]])
        + comp("Each tool fixes one failure", src="SD",
            facts=["Compaction: <code>context_management</code> edit <code>compact_20260112</code>, beta <code>compact-2026-01-12</code>. It is a summary and can lose details.",
                   "Context editing: <code>clear_tool_uses_20250919</code> clears oldest tool results. <code>clear_thinking_20251015</code> manages thinking. Beta <code>context-management-2025-06-27</code>.",
                   "Docs: compaction is the primary strategy. Editing is for fine control.",
                   "Caching lowers cost and latency. It does <b>not</b> shrink the window.",
                   "Memory tool: Claude reads and writes a memory directory. You build the storage. Anthropic injects the instruction.",
                   "Context window: up to <b>1M</b> tokens on current flagship models."],
            trap="Memory tool data sits at Anthropic. You own and build the backend.")
        + comp("Tool search and cache-safe changes", src="D",
            do="Set <code>defer_loading: true</code> on rare tools. Keep at least one tool, normally tool search, loaded.",
            facts=["Claude searches and loads only the <b>3 to 5</b> tools it needs.",
                   "Multi-server setup can use about <b>55k</b> tokens of tool definitions. Tool search typically cuts that by over <b>85</b> percent.",
                   "Tool pick accuracy drops past <b>30 to 50</b> tools.",
                   "Prefix order: tools, system, messages. A tool edit loses the whole cache.",
                   "Cache-safe: append a <code>role: system</code> message, or <code>tool_addition</code> and <code>tool_removal</code> blocks (beta)."],
            trap="Edit the top-level system field for a new instruction. It breaks the cache.")
        + comp("Skills and plugins as reusable patterns",
            facts=["Share a skill 3 ways: repo commit to <code>.claude/skills</code>, plugin in a marketplace, enterprise managed settings.",
                   "Managed settings are highest priority. Keyword: must. Linux path <code>/etc/claude-code/.claude/skills/</code>.",
                   "Subagents do not inherit invoked skills. List the skill in the subagent skills field.",
                   "Plugin manifest <code>.claude-plugin/plugin.json</code> is optional. Only name is required.",
                   "Plugin hooks, agents, MCP servers run with your privileges. Read them first."],
            trap="A skill alone enforces a policy. Skills are advisory. Add a hook and a PR check.")
        + pats([("cost per task climbs with each turn, window fine", "Cache the stable prefix", ["Compaction", "Bigger window"]),
                ("agent forgets a rule late in a long run", "Re-inject with SessionStart compact matcher, or directed /compact", ["PostCompact hook", "Longer system prompt"]),
                ("60 tools, picks get worse", "Tool search with deferred loading", ["Longer descriptions only", "Bigger model"])])))
    items = [("D1.1 Multi-agent orchestration", "Subagents, context isolation, supervisor and worker, parallel dispatch, approval"),
             ("D1.2 Durable execution", "Managed Agents primitives, event history, resume, checkpoints, memory"),
             ("D1.3 Architecture selection", "Workflow or agent from data, loop runtime, tool runner"),
             ("D1.4 Context and memory", "Compaction, context editing, caching, memory tool, tool search, skills")]
    return domain("D1", "Advanced agent architecture and orchestration", "17%", items, u)


def d2():
    u = []
    u.append(unit("D2.1", "Reliability engineering",
        "Design retry and backoff, circuit breakers, graceful degradation, and model, region, and platform fallback. Tell rate limits, refusals, and context stops apart. Respect feature parity.",
        chips([["429, 529, 5xx", "Back off, jitter, retry-after"], ["max_tokens", "Raise budget or continue"],
               ["refusal", "Safety path or fallback model"], ["400, 401, 403", "Fix request, no retry"]])
        + comp("Branch on how the request ended", src="XD",
            do="Read HTTP status and <code>error.type</code> first. Then read <code>stop_reason</code> on a 200. Route each value to its own handler.",
            facts=["A refusal and a length stop are HTTP <b>200</b> successes.",
                   "429 with no <code>retry-after</code>: suspect the spend cap. It keeps failing until access resumes.",
                   "429 <code>ramp_limit_exceeded</code>: usage grew too fast, even under ITPM and OTPM.",
                   "529 <code>overloaded_error</code>: API overloaded for all users.",
                   "500: retry unless <code>x-should-retry</code> is false. Keep the request ID.",
                   "<code>pause_turn</code>: server tool loop hit its limit (default <b>10</b>). Send content back with the same tools."],
            trap="One retry path for all failures. Official sample item 1.")
        + comp("SDK retry facts", src="D",
            facts=["Retries up to <b>2</b> times by default (3 attempts). <code>max_retries</code> changes it. 0 turns it off.",
                   "Retries connection errors, timeouts, 408, 409, 429, 500 and above, unless <code>x-should-retry</code> says no.",
                   "Waits for <code>retry-after</code>. Otherwise backoff from <b>0.5 to 8</b> s.",
                   "No retry for an error inside a stream (error event after HTTP 200)."])
        + comp("Refusals and fallback", src="D",
            facts=["<code>stop_details.category</code>: cyber, bio, frontier_llm, reasoning_extraction, general_harms.",
                   "Server-side <code>fallbacks: \"default\"</code> (beta) on Claude API or Google Cloud (Anthropic managed).",
                   "SDK middleware or manual retry. Fallback credit avoids paying the prompt cache twice.",
                   "<code>reasoning_extraction</code> has no fallback. Change the prompt. Use adaptive thinking with <code>display: summarized</code>."],
            trap="A refusal is an HTTP error. It is a 200 with <code>stop_reason: refusal</code>. Discard partial output.")
        + comp("Resilience patterns", src="XG",
            facts=["Backoff with jitter. Retry budget: cap attempts, count retries.",
                   "Circuit breaker: open on a run of 529 or 5xx, fail fast, half-open with probes.",
                   "Graceful degradation: cheaper model, cached answer, or a clear message.",
                   "Idempotency key on tools that write.",
                   "Parity: web search not on every cloud. Automatic caching returns 400 on Bedrock <code>bedrock-runtime</code>."],
            trap="Fail over to any platform. Check feature parity first.")
        + pats([("cost spikes after model update, one retry loop for all errors", "Branch on stop condition per class", ["Retry harder", "Bigger model"]),
                ("outage on one provider", "Platform fallback after a parity check", ["Wait it out", "Raise retries to 20"])])))
    u.append(unit("D2.2", "Scale and throughput",
        "Find the binding limit: requests, token throughput, or batch economics. Design queues, backpressure, batch pipelines, and tenant quotas.",
        chips([["Burst trips limit", "Queue and backpressure"], ["ITPM binds, prefix repeats", "Cache"],
               ["Can wait 24 h", "Batch, 50% off"], ["Noisy tenant", "Per-tenant quota, workspace limits"]])
        + comp("Rate limits", src="D",
            facts=["RPM, ITPM, OTPM per model class. <b>Token bucket</b> with continuous refill.",
                   "60 RPM can act like 1 request per second. Bursts trip limits early.",
                   "Cache-aware ITPM: only <code>input_tokens</code> and <code>cache_creation_input_tokens</code> count. Reads do not.",
                   "2,000,000 ITPM at 80% cache hit gives about <b>10,000,000</b> input tokens a minute.",
                   "OTPM counts real output. <code>max_tokens</code> does not count.",
                   "Batches are not subject to the ramp limit."])
        + comp("Message Batches API", src="D",
            facts=["<b>50</b> percent of standard prices.", "Up to <b>100,000</b> requests or <b>256 MB</b>.",
                   "Most finish within <b>1 hour</b>. Expire after <b>24 hours</b>.", "Results kept <b>29 days</b>. Not ZDR eligible."],
            cue="The item says cost dominates and nobody waits. Pick batch.")
        + pats([("429 under the average rate", "Bursts or ramp limit, smooth traffic", ["Buy a higher tier first"]),
                ("one tenant starves others", "Per-tenant quotas in the queue and workspace limits", ["Global retry raise"])])))
    u.append(unit("D2.3", "Production MCP and change management",
        "Run remote MCP with auth. Version tools and schemas. Test migrations. Keep config parity. Version prompts. Roll out in steps with rollback.",
        chips([["Provider MCP server", "All tools off", "Enable needed tools"], ["One server per environment", "Allowlist by name"],
               ["Read-only steps", "Gated writes as PRs", "Sandboxed jobs", "MCP deploy tools", "Tiers", "Rehearsed rollback"]])
        + comp("MCP in production", src="SD",
            do="Set <code>default_config</code> enabled false, then enable each needed tool in <code>configs</code>.",
            facts=["API: <code>mcp_servers</code> (type, url, name, optional authorization_token) plus an <code>mcp_toolset</code> in tools. Beta <code>mcp-client-2025-11-20</code>.",
                   "Claude Code: servers in <code>.mcp.json</code>.",
                   "Tools: your systems. Skills: your procedures. MCP: third-party services, provider maintained.",
                   "Allowlist names server and tool, not arguments. So use deploy-dev, deploy-staging, deploy-prod.",
                   "Token in an env var, for example <code>Bearer ${DEPLOY_PROD_TOKEN}</code>.",
                   "<code>allowManagedMcpServersOnly</code>: platform-owned allowlist. <code>--bare</code> in CI gives the same setup."],
            trap="One MCP server for all environments. The allowlist cannot tell staging from production.")
        + comp("CI/CD gates per environment",
            facts=["Dev: release, status, rollback. Hook allows.",
                   "Staging: hook asks, or allows from the pipeline on main.",
                   "Production: status and rollback only. Release denied unless the hook allows. Hook failure denies.",
                   "Staging example: status waits <b>5</b> minutes, roll back if any endpoint is over <b>1</b> percent 5xx.",
                   "<code>--permission-mode dontAsk</code> denies anything that would prompt.",
                   "Leading: share of failures triaged without paging. Lagging: DORA."],
            trap="A failed production hook lets the release through. Production fails closed.")
        + comp("Model migration and prompt versioning", src="SDG",
            facts=["Pin the model ID. Prompts, skills, CLAUDE.md, hooks in version control.",
                   "Eval suite before merge, gate on pass rate. Small traffic share first. One-command rollback.",
                   "After a model change, start effort again at the default."])
        + pats([("agent may deploy to production in CI", "Status and rollback only, hook-gated release, fail closed", ["Prompt rule", "Same server all envs"]),
                ("new model ships next week", "Pin ID, regression eval, staged rollout, rollback path", ["Switch all traffic at once"])])))
    u.append(unit("D2.4", "Retrieval and grounding",
        "Choose agentic search or RAG. Chunk, embed, use hybrid search and reranking. Cite sources. Declare uncertainty. Diagnose failures by stage.",
        chips([["Ingest", "Chunk", "Embed", "Retrieve", "Rerank", "Generate"], ["First stage that drops the fact", "Origin"]])
        + comp("Agentic search or RAG", src="XG",
            facts=["Agentic search: questions vary, corpus changes, exact terms matter. More tokens per answer.",
                   "RAG: large stable corpus, high volume, tight latency. Chunk quality limits answers.",
                   "Hybrid (keyword plus vector): queries mix exact terms and meaning.",
                   "Reranking: top-k has the answer but not at the top.",
                   "Anthropic has no own embedding model. Docs point to Voyage AI as one provider."])
        + comp("Diagnose by stage", src="G",
            facts=["Fact not in index: ingest or chunk.", "Fact split over chunks: chunk size and overlap.",
                   "In index, not in top-k: retrieval or embedding. Try hybrid.", "In top-k but low: add a reranker.",
                   "In context, answer wrong: generation. Quote first, cite, allow I do not know."])
        + comp("Grounding from the docs", src="SD",
            facts=["Allow Claude to say I do not know.",
                   "Over <b>20k</b> tokens: word-for-word quotes first, then answer from quotes.",
                   "Citations: <code>citations.enabled=true</code> per document. <code>cited_text</code> does not count toward output tokens.",
                   "Web search: server tool <code>web_search_20260209</code>. No handler. <code>allowed_domains</code> as bare domains.",
                   "Dynamic filtering on by default on Claude 4.6 and later. Each search billed on top of tokens."],
            trap="Write a handler for web search. Server tool, one entry, no tool_result.")
        + pats([("right document exists, answer still wrong", "Check stages from the left, fix the first that drops the fact", ["Bigger model", "Longer prompt"]),
                ("exact part numbers missed by vector search", "Hybrid keyword plus vector", ["More chunks"])])))
    items = [("D2.1 Reliability", "Failure classes, SDK retries, refusals, fallback, circuit breaker, parity"),
             ("D2.2 Scale and throughput", "Token bucket, cache-aware ITPM, ramp limit, batch, tenant quotas"),
             ("D2.3 MCP and change", "Scoped MCP, server per env, CI gates, fail closed, model migration"),
             ("D2.4 Retrieval and grounding", "Agentic search or RAG, hybrid, rerank, stage diagnosis, citations")]
    return domain("D2", "Production integration, reliability, and grounding", "20%", items, u)


def d3():
    u = []
    u.append(unit("D3.1", "Telemetry and instrumentation",
        "Trace agent loops and tool calls. Track token, cost, and cache metrics. Trace grounding and reasoning. Configure content capture under privacy rules such as ZDR.",
        chips([["What was said", "Compliance API"], ["Who did what", "Audit logs"], ["How it runs", "OpenTelemetry"]],)
        + comp("Three records",
            facts=["Compliance API: conversation content, files, activity feed, audit events. Chat, Cowork, Claude Code.",
                   "Audit logs: <b>metadata only</b>. No prompts, no completions.",
                   "OTel: usage and performance. Content only where opted in.",
                   "Gaps before recording starts cannot be filled later. A record nobody reviews is not a control."],
            trap="Audit logs show what was said. Use the Compliance API.")
        + comp("Content capture and retention",
            facts=["Cowork export, current versions: metadata only. Policy <code>otlpContentCapture</code> turns content on.",
                   "Metadata always has member emails and connected folder paths. Filter in the collector.",
                   "Shortest custom retention window: <b>30 days</b>. No zero option in this setting.",
                   "Activity feed events: <b>6 years</b>. Remote session transcripts: 6 years unless deleted.",
                   "HIPAA readiness: local transcripts 30 days from capture."],
            add="ZDR on the API is an arrangement with Anthropic. Under ZDR keep content out of your own traces. Capture hashes, counts, IDs.")
        + comp("What to instrument", src="SDG",
            facts=["One user task is one trace. Each model call and tool call is a span.",
                   "True input = <code>input_tokens + cache_read_input_tokens + cache_creation_input_tokens</code>.",
                   "Cache miss cause: <code>diagnostics.previous_message_id</code> says where requests diverged (model, system, tools, messages).",
                   "Stop reason mix per route. Tool spans: name, latency, is_error.",
                   "Grounding trace: citations or chunk IDs. Reasoning trace: summarized thinking. Agent identity on each action.",
                   "Hook decisions go to OTel with timestamp and allow or block verdict."])
        + pats([("cost per task jumps, volume flat", "Cache hit rate and cache diagnostics first", ["Switch model", "Lower effort"]),
                ("must know exactly what a member shared", "Compliance API", ["Audit logs", "OTel"])])))
    u.append(unit("D3.2", "Production monitoring and alerting",
        "Define SLIs and SLOs. Design alerts and dashboards. Detect quality drift, regressions, and odd usage, also after a model update.",
        chips([["1&#963;", "Log only"], ["2&#963; or drift rule", "Diagnose read-only"], ["3&#963;", "PR or pre-approved runbook"]])
        + comp("Control bands",
            facts=["Baseline: mean of last <b>30 days</b> hourly readings (<b>720</b>). Sigma is the standard deviation.",
                   "Chance alone trips 1&#963; about <b>4</b> times a day.",
                   "Tiers in version-controlled <code>bands.yaml</code>. Detection script is unit tested. <b>No model in detection.</b>",
                   "Western Electric: 4 of last 5 above 1&#963;, or 8 in a row above mean. Drift counts as 2&#963;.",
                   "Example: 5xx 1.9% vs mean 0.2%, tier 3&#963;, rollback in 2 minutes, eval left behind.",
                   "Confidence gate: deterministic check or adversarial reviewing agent."],
            trap="3&#963; lets Claude act freely. PR or pre-approved runbook only.")
        + comp("SLIs, SLOs, drift", src="XG",
            facts=["SLI: measured health, for example share of requests with end_turn under 8 s.",
                   "SLO: target over a window. Error budget = 1 minus SLO.",
                   "Drift: judge score, refusal rate, output length trends.",
                   "After a model update compare stop reason mix, length, refusal rate, cost per task, judge scores."],
            cue="Alert fires on noise often. Tune the band from dismissals, not more pages.")
        + pats([("one reading above 1&#963;", "Log only", ["Page on-call", "Roll back"]),
                ("8 readings in a row above mean", "Drift, treat as 2&#963;, diagnose read-only", ["Ignore", "Auto rollback"])])))
    u.append(unit("D3.3", "Trace analysis at scale",
        "Sample, aggregate, and group failures into cohorts to find systemic causes.",
        chips([["Keep all errors", "Sample successes", "Tag traces", "Group failures", "Compare to baseline"]])
        + comp("Cohorts find the cause", src="XG",
            facts=["Tag each trace: model, prompt version, tool versions, tenant, route.",
                   "A systemic cause spreads thin. Each trace looks like noise. Grouping shows it."],
            cue="One option reads more single traces, one groups by a shared attribute. Pick the cohort.")
        + comp("Managing spend",
            facts=["Bill: per-member fee plus pooled token use. Consumption drives it.",
                   "Self-serve Enterprise: prepaid credits. Usage pauses when they run out.",
                   "Analytics API reads usage. <b>Spend Limits API</b> sets per-member caps.",
                   "Scheduled Cowork tasks consume until deleted. Review monthly, weekly in rollout."],
            trap="Analytics API sets caps. Spend Limits API does.")
        + pats([("failures rise 3% with no clear trace", "Group failures by tool version, tenant, prompt version", ["Read 50 more traces"])])))
    items = [("D3.1 Telemetry", "Compliance API, audit logs, OTel, retention, ZDR, spans, cache diagnostics"),
             ("D3.2 Monitoring and alerting", "Sigma bands, drift rules, SLI and SLO, model update checks"),
             ("D3.3 Trace analysis", "Sample, tag, cohort, baseline, spend controls")]
    return domain("D3", "Observability and production monitoring", "12%", items, u)


def d4():
    u = []
    u.append(unit("D4.1", "Complex failure diagnosis",
        "Isolate the origin among model output, loop code, tools, and data in multi-turn, multi-agent, non-deterministic failures. Treat refusals and retrieval failures as classes.",
        chips([["Replay trace", "Freeze inputs", "Swap one part", "Part that flips outcome = origin"]])
        + comp("Four origins", src="XSG",
            facts=["Model output: different or wrong answer, refusal, length stop.",
                   "Agent loop code (the guide calls it the agent harness): dropped tool result, late stream, wrong retry class, lost context.",
                   "Tools: wrong tool, wrong input format, tool error stops the loop.",
                   "Data: wrong chunk, stale fact, poisoned document."],
            trap="One rerun proves the fix. Runs are non-deterministic. Measure pass rate over many runs.")
        + comp("Symptom to first check",
            facts=["Wrong tool or too many calls: tool description.",
                   "Passes 0142, needs MEG-2026-0142: schema format plus <code>input_examples</code>.",
                   "400 after parallel calls: loop read only the first tool_use. Return one result per call.",
                   "One tool error stops the run: return it with <code>is_error: true</code>.",
                   "Idle but nothing done: <code>requires_action</code>.",
                   "Late constraint lost: compaction. SessionStart compact matcher.",
                   "Same prompt refused now: <code>stop_details.category</code>, fallback, reasoning wording."])
        + comp("Multi-agent failures", src="GS",
            facts=["Handoff loss: structured output contract, or one thread.",
                   "Echo loop: max turns, goal condition, loop detection.",
                   "Grader passes all: own context, rubric, calibrate.",
                   "Injected instruction followed: deterministic control on the tool."])
        + pats([("agent picks the wrong tool after the list grows", "Fix descriptions, merge overlaps, then eval", ["Bigger model", "Prompt rule"]),
                ("fix looked good on one rerun", "Pass rate over many runs on an eval", ["Ship it"])])))
    u.append(unit("D4.2", "Incident response and learning loops",
        "Choose triage, mitigation, rollback, and communication. Turn the incident into evals, monitoring, and postmortem findings.",
        chips([["Alert", "Claude diagnoses in thread", "Human approves rollback", "Draft PR"], ["Mitigate", "Root cause", "Eval", "Monitor", "Postmortem"]])
        + comp("On-call with Claude Tag",
            facts=["Invite with <code>/invite @Claude</code>. Ask what it can access. Send the standing job and runbook once.",
                   "Channel permissions decide if Claude runs the rollback or writes it out.",
                   "After the fix, Claude opens a <b>draft PR</b>, not a merge.",
                   "Dashboard routine posts only when something changed."],
            trap="Claude rolls back once it finds the cause. Only after the on-call engineer approves in the thread.")
        + comp("Escalation triage",
            facts=["Claude sets severity and owner in the thread. Matches earlier tickets.",
                   "Only a <b>P1</b> mentions a person, and only when instructions say so.",
                   "Claude drafts the customer reply. An agent sends it from the support tool.",
                   "Respond automatically off: replies only when tagged."])
        + comp("Postmortems",
            facts=["Inputs in one folder: template, runbook, logs, screenshots.",
                   "Timeline from evidence. Root cause apart from contributing factors. Owners. Blameless.",
                   "Customer review: count of customers and duration. Suspect deploys in an internal appendix.",
                   "Plugins optional: <code>/incident-response</code>, <code>/runbook</code>, <code>/status-report</code>."],
            do="Mitigate first when users are hurt. Each production incident gets an eval.")
        + pats([("users hurt now, cause unknown", "Mitigate first: rollback or feature off", ["Root-cause first"]),
                ("incident fixed", "Add eval, monitoring check, blameless postmortem", ["Close the ticket"])])))
    items = [("D4.1 Failure diagnosis", "Four origins, swap isolation, symptom table, multi-agent failures"),
             ("D4.2 Incident response", "Claude Tag on-call, escalation triage, mitigate first, postmortem, eval")]
    return domain("D4", "Advanced debugging and incident response", "10%", items, u)

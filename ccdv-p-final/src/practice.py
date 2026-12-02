from kit import *


Q = [
    # D2
    ("A nightly job summarizes 80,000 support tickets. Nobody reads the output before 9am. Cost is the top concern. What do you use?",
     ["Real-time Messages API with streaming", "Message Batches API", "A larger max_tokens on each request", "Priority Tier"],
     "B", "Work that can wait up to 24 hours goes to the Batches API at 50 percent of standard prices. A batch holds up to 100,000 requests. Streaming fixes perceived latency, not cost."),
    ("Your service gets 429 errors right after a launch, while average ITPM is well under the limit. The error code is ramp_limit_exceeded. What is the best fix?",
     ["Raise max_tokens", "Ramp traffic up gradually and smooth bursts", "Retry at once with no delay", "Switch every request to a larger model"],
     "B", "A ramp limit caps how fast usage grows, even under ITPM and OTPM. Grow slowly. Immediate retries add to the burst."),
    ("A request returns HTTP 200 with stop_reason refusal and category reasoning_extraction. The system prompt asks for a scratchpad tag before each answer. What do you do?",
     ["Retry on the same model", "Send it to a server-side fallback model", "Remove the request for visible reasoning and use adaptive thinking with display summarized", "Raise effort to max"],
     "C", "This category comes from prompts that ask for reasoning in the output. It has no recommended fallback. Change the prompt."),
    ("A 429 arrives with no retry-after header and keeps failing for hours. What is the likely cause?",
     ["Ramp limit", "Monthly spend cap", "Overload (529)", "A bad request body"],
     "B", "A spend-cap 429 has no retry-after and keeps failing until access resumes. Retries cannot fix it."),
    ("You run deploy tools through MCP for dev, staging, and production. The allowlist must allow release in dev but not in production. How do you set up the servers?",
     ["One server with an environment argument", "One server per environment", "One server and a prompt rule", "No MCP, a shell script with credentials"],
     "B", "Allowlist rules match server and tool names, not arguments. Separate servers let the allowlist tell environments apart."),
    ("An internal Q&A agent answers from a large, stable policy corpus at high volume with tight latency. Answers sometimes cite the wrong policy. The right policy is in the index but ranks 9th of 10. What do you add first?",
     ["A bigger generation model", "A reranker", "More chunk overlap", "A higher temperature"],
     "B", "The fact is retrieved but ranked low. That is a ranking stage failure. A reranker fixes precision at the top."),
    # D1
    ("A bug fix flow uses three subagents: reproduce, debug, fix. Fixes often miss the real cause. What is the best change?",
     ["Add an expert persona to each subagent", "Give each subagent every tool", "Do the three steps in the main thread", "Add a fourth subagent to review"],
     "C", "Each step depends on the last. Handoffs lose detail. Keep dependent steps in the main thread."),
    ("A Managed Agents client misses the first agent message in every session. What is wrong?",
     ["The environment uses limited networking", "The client sends user.message before it opens the stream", "The agent is not reusable", "The session has no title"],
     "B", "The stream delivers only events after it opens. Open it first, then send the kickoff."),
    ("A long agent must add a new instruction at turn 40 without a cache miss on the 50k token prefix. What do you do?",
     ["Edit the top-level system field", "Append a mid-conversation system message", "Add the instruction inside a tool result", "Start a new conversation"],
     "B", "A role system message at that point keeps the cached prefix the same. Editing the system field changes the prefix. Instructions inside tool results may be treated as untrusted."),
    ("An agent has 400 tools from five MCP servers. Tool pick accuracy is poor and each request carries a large definition load. What helps most?",
     ["The tool search tool with defer_loading on most tools", "Longer tool descriptions", "Higher effort", "Prompt caching only"],
     "A", "Tool search loads only the few tools needed. Docs say accuracy drops past 30 to 50 tools. Caching cuts cost but not the accuracy problem."),
    # D3
    ("Legal asks what an employee said to Claude in March. Which record answers it?",
     ["Audit logs", "OpenTelemetry export", "Compliance API", "Analytics API"],
     "C", "Audit logs hold metadata only. Telemetry is not the content record. The Compliance API holds conversation content."),
    ("The CI failure rate reads above 2 sigma for one hour. What may Claude do?",
     ["Nothing, log only", "Diagnose with read-only tools", "Open a PR or run a pre-approved runbook", "Merge a fix directly"],
     "B", "2 sigma means diagnose, read-only. 3 sigma allows a PR or a pre-approved runbook. Never a direct merge."),
    ("Eight hourly readings in a row sit just above the mean. None crosses 2 sigma. How does the course treat this?",
     ["Ignore it", "As 2 sigma (drift rule)", "As 3 sigma", "As a page to the on-call engineer"],
     "B", "Western Electric drift rules count as 2 sigma."),
    ("Thousands of traces fail at a low rate across many tenants. Single traces look random. What is the best next step?",
     ["Read more single traces", "Group failures by model, prompt version, tool version, and tenant, then compare rates", "Raise the sampling rate of successes only", "Switch models"],
     "B", "Failure-cohort analysis shows a shared cause that single traces hide."),
    # D4
    ("Claude Tag finds the cause of a paging alert and a rollback would fix it. What happens next in the course design?",
     ["Claude rolls back at once", "Claude waits for the on-call engineer to approve in the thread", "Claude merges a fix", "Claude pages the CTO"],
     "B", "Rollback only after approval in the thread. Channel permissions decide if Claude runs the step or writes it out."),
    ("A postmortem draft names one engineer as the cause. What is the better structure?",
     ["Keep it, it is accurate", "Separate root cause from contributing factors, in blameless language", "Remove the timeline", "Put suspect deploys in the customer doc"],
     "B", "Blameless tone and a real causal chain. One scapegoat line hides the system cause."),
    ("A production incident is fixed. What must also happen so it does not recur?",
     ["Nothing more", "The owning team adds an eval for it", "Lower the alert band", "Remove the failing test"],
     "B", "Each production incident becomes a regression eval."),
    # D5
    ("An eval runner adds --bare to make runs faster. What is the problem?",
     ["None", "It skips CLAUDE.md, skills, and hooks, which the suite tests", "It doubles cost", "It disables tests"],
     "B", "The suite tests configuration. --bare skips that configuration."),
    ("An LLM judge passes every release candidate. On a human-labeled set it agrees 54 percent of the time and prefers the first answer shown. What first?",
     ["Use a bigger judge model", "Lower the pass bar", "Randomize order, re-measure against human labels, and remove gate authority until agreement is good", "Switch to absolute scores"],
     "C", "Control the position bias and calibrate before trusting the gate. This mirrors official sample item 2."),
    ("Claude passes 0142 where your tool needs MEG-2026-0142. Which parts do you change?",
     ["The description only", "The schema parameter description and input_examples", "The model", "The tool name"],
     "B", "A wrong format is a schema problem. Give the format and valid examples."),
    ("Your eval suite now passes 100 percent on every model. What does this signal?",
     ["Quality is solved", "The suite is saturated and needs harder cases", "Lower the threshold", "Stop running it"],
     "B", "Saturated cases stop telling good from bad. Add new cases from monitoring."),
    # D6
    ("Cache hit rate fell to zero after a deploy. Costs doubled. What finds the cause fastest?",
     ["Raise ttl to 1h", "Cache diagnostics with previous_message_id", "Switch to Haiku", "Disable caching"],
     "B", "Cache diagnostics says where two requests diverged: model, system, tools, or messages. A timestamp in the system prompt is a common cause."),
    ("An agent makes 41 independent lookups to answer one question. Input tokens are over 1 million. What cut cost most in the course?",
     ["Higher effort", "Programmatic tool calling", "Streaming", "A larger model"],
     "B", "42 requests and 1,124,799 tokens became 3 requests and 28,486 tokens."),
    ("A support UI shows a spinner for 8 seconds before anything appears. Total time is fine. What do you add?",
     ["Batch API", "Streaming with a status line from content_block_start", "Higher effort", "More tools"],
     "B", "Streaming cuts perceived latency. Show the tool name at block start. The input arrives later in deltas."),
    # D7
    ("A support agent reads tickets, can read the CRM, and can send email. A hidden ticket instruction exfiltrated a record. A prompt rule exists. What closes the path?",
     ["Stronger prompt warning", "Recipient allowlist or approval on email, and CRM scope to the ticket's account", "Lower effort", "Log all emails"],
     "B", "Deterministic controls outside the model break the risky mix. This mirrors official sample item 3."),
    ("A PreToolUse hook exits with code 1 on a dangerous command. What happens?",
     ["The call is blocked", "The call runs, the error is logged", "Claude stops the session", "The user is asked"],
     "B", "Only exit 2 blocks. Other codes are non-blocking."),
    ("A CI job runs Claude Code with a hook that returns ask for staging releases. What happens in the pipeline?",
     ["It waits for a human", "The call is denied", "The call is allowed", "The job crashes"],
     "B", "A non-interactive run cannot answer an ask. It becomes a deny. Use a rule with a recorded approval, such as the merge to main."),
    ("You must stop shell commands from reaching arbitrary hosts. You already deny WebFetch. What else is required?",
     ["Nothing", "Sandbox domain allowlist", "A CLAUDE.md rule", "Auto mode"],
     "B", "A WebFetch deny does not stop shell egress. The sandbox domain allowlist does."),
    ("CI uses a static API key stored as a secret. Security wants no long-lived keys. What do you adopt?",
     ["Rotate the key monthly", "Workload Identity Federation with the CI OIDC issuer", "Put the key in CLAUDE.md", "Share one key across all jobs"],
     "B", "WIF exchanges a short-lived OIDC token for a short-lived Anthropic token bound to a service account."),
    # D8
    ("Two features touch the same three files. You want speed. What does the course say?",
     ["Run them in two parallel worktrees", "Run them in one session, one after another", "Run four sessions", "Use a subagent for each"],
     "B", "Tasks that share files run in one session in order. Parallel sessions collide."),
    ("CI machines must all start Claude Code with the same setup and no local CLAUDE.md surprises. Which flag?",
     ["-p", "--bare with ANTHROPIC_API_KEY", "--resume", "--worktree"],
     "B", "--bare skips auto-discovery. Plain -p still loads CLAUDE.md and hooks."),
    ("You plan to block merges on AI review findings next week. Review has never been measured. What first?",
     ["Turn on blocking now", "Run AI review in shadow mode and calibrate against human review", "Let Claude approve PRs", "Remove human review"],
     "B", "Gate authority only after calibration. A human code owner still approves."),
    ("A goal says: make the code clean. The evaluator never confirms it. Why?",
     ["Goals are disabled", "The evaluator reads only the transcript, and clean is not checkable there", "Effort is too low", "Worktree missing"],
     "B", "Use a condition that shows in output, such as all tests in src/billing pass and zero type errors."),
]


def practice():
    b = [p("These items are self-written for practice. They are not exam items. Each one maps to a rule in this guide. "
           "Cover the answer, pick, then check. Reread the L4 row of each miss.")]
    b.append(quiz(Q))
    return sec("practice", "Practice set: 33 scenario items", "".join(b), kicker="Chapter 11")


def lastday():
    b = []
    b.append(h2("The ten rules that answer most items"))
    b.append(ol([
        "Claude asks. Your code acts. Controls live in code.",
        "Must hold means hook, permission, sandbox, or managed setting. Prompts and skills are advisory.",
        "Branch on the failure class. Rate limit, length stop, refusal, and permanent error each get their own path.",
        "Least privilege: least tools, read-only first, default off for MCP tools, scoped tokens.",
        "Production fails closed. Unattended runs deny anything that would prompt.",
        "Calibrate before you gate: LLM judges and AI code review both.",
        "Every incident leaves an eval behind.",
        "Measure before you change models or effort: 20 to 50 real tasks, one change at a time.",
        "Cache the stable prefix, append changes at the end, and check cache diagnostics when cost jumps.",
        "Find the origin first: model, loop code, tool, or data.",
    ]))
    b.append(h2("Exam-day method"))
    b.append(ol([
        "Read the last sentence of the item first. Find what it asks: best, first, or most directly.",
        "Name the domain and the failure class.",
        "Strike options that retry harder, buy a bigger model, lower a bar, add a prompt warning, or only log.",
        "Among the rest, pick the smallest deterministic change at the root cause.",
        "For multiple response items, count the picks the item asks for.",
        "Flag and move on after about 100 seconds. Unscored items are hidden, so give each item a fair try.",
    ]))
    return sec("lastday", "The last hour", "".join(b), kicker="Chapter 12")


def coverage():
    rows = [
        ("D1", "Multi-agent orchestration", "1.1, 1.2", "Strong", "XS"),
        ("D1", "Durable execution and state", "1.3", "Strong", "SD"),
        ("D1", "Architecture selection at scale", "1.4", "Medium", "SG"),
        ("D1", "Context and memory architecture", "1.5, 1.6", "Strong", "SD"),
        ("D2", "Reliability engineering", "2.1, 2.2", "Strong (docs) and General", "DG"),
        ("D2", "Scale and throughput", "2.3", "Strong (docs)", "DG"),
        ("D2", "Production MCP and change management", "2.4, 2.5", "Strong", "SDG"),
        ("D2", "Retrieval and grounding", "2.6, 2.7", "Medium. RAG internals are General.", "SDG"),
        ("D3", "Telemetry and instrumentation", "3.1, 3.2", "Strong", "SD"),
        ("D3", "Monitoring and alerting", "3.3, 3.4", "Strong (bands). SLOs are General.", "SG"),
        ("D3", "Trace analysis at scale", "3.5", "General only", "G"),
        ("D4", "Complex failure diagnosis", "4.1, 4.2", "Medium", "SDG"),
        ("D4", "Incident response and learning", "4.3 to 4.5", "Strong", "S"),
        ("D5", "Evaluation system design", "5.1, 5.2, 5.4", "Strong", "SD"),
        ("D5", "LLM-as-judge engineering", "5.3", "Medium. Docs plus General.", "DG"),
        ("D5", "Online quality measurement", "5.5", "General only", "G"),
        ("D6", "Cost architecture at scale", "6.1 to 6.4", "Strong", "SD"),
        ("D6", "Latency engineering", "6.5", "Strong", "SD"),
        ("D7", "Runtime guardrail systems", "7.1 to 7.4", "Strong", "S"),
        ("D7", "Threat defense and adversarial testing", "7.5, 7.6", "Medium. Docs plus General.", "DG"),
        ("D7", "Identity, secrets, and audit", "7.7, 7.8", "Strong", "SD"),
        ("D8", "Parallel agent orchestration", "8.1, 8.2", "Strong", "S"),
        ("D8", "Verification and AI code review", "8.3, 8.4", "Strong. Shadow mode is General.", "SG"),
        ("D8", "Unattended and event-driven operations", "8.5, 8.6", "Strong", "S"),
        ("D8", "Organization-wide configuration", "8.7, 8.8", "Strong", "S"),
    ]
    out = [(d, o, w, cov, "".join(tag(x) for x in t)) for d, o, w, cov, t in rows]
    b = [p("Every objective in the exam guide, where this guide covers it, and how strong the source is. "
           "Medium or General rows are where the Skilljar path is thin. Spend extra time there.")]
    b.append(table(["Domain", "Objective", "Section", "Coverage", "Source"], out, widths=["9%", "37%", "13%", "26%", "15%"]))
    b.append(p("Note: the exam guide counts 25 objective headings across 8 domains. This table lists all 25."))
    return sec("coverage", "Objective coverage map", "".join(b), kicker="Chapter 13")

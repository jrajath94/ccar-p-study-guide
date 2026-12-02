"""Full cheatsheet: domains D5 to D8."""
from fullkit import comp, pats, unit, domain, chips


def d5():
    u = []
    u.append(unit("D5.1", "Evaluation system design",
        "Build golden sets, regression suites, behavior checks, and CI gates. Measure retrieval precision and groundedness. Set release criteria. Keep the suite valid against contamination, saturation, and coverage gaps.",
        chips([["20 to 50 real tasks", "Checks define acceptable", "Run on every config change", "Gate merge on pass rate"],
               ["Incident", "Permanent eval"]])
        + comp("Eval gates in CI",
            do="Run the suite on any change to CLAUDE.md, skills, or hooks, and on a schedule. Review a drop in pass rate before merge.",
            facts=["An eval is a fixed task: a prompt plus the checks that define acceptable.",
                   "The course calls evals the AI-native form of stage-gate QA.",
                   "<code>from</code> commit: each run starts from code as it stood before the original change.",
                   "<code>may_change</code> plus check.sh: fails any change outside allowed folders.",
                   "Behavior check (<code>log_bodies.py</code>) tests what the code logs, not how it is written.",
                   "Allowed tools in the example: Read, Edit, <code>Bash(make test)</code> only."],
            trap="Add <code>--bare</code> to speed up eval runs. It skips CLAUDE.md, skills, and hooks, which is what the suite tests.",
            cue="Policy script passed but free text leaked. The behavior check catches it.")
        + comp("Tool evals",
            facts=["Claude sees only the definition and the results. Never the function code.",
                   "4 parts: name, description, input_schema, input_examples.",
                   "Description: at least <b>3 to 4</b> sentences. What, when, when not, each parameter, what it does not return.",
                   "Each input example must be valid against input_schema, or the API returns <b>400</b>.",
                   "6 thin tools: <b>14/30 (47%)</b>. 3 consolidated tools: <b>26/30 (87%)</b>. Same model, same 30 questions."],
            do="Combine overlapping tools into one tool with a parameter. Change one part at a time, then rerun.")
        + comp("Keep the suite valid", src="SG",
            facts=["Saturation: every model passes. Retire cases, add harder ones from monitoring.",
                   "Contamination: hold out a private set, rotate items, delete the evals folder from the run copy.",
                   "Coverage gaps: each incident becomes an eval, sample live failures.",
                   "Gaming: may_change limits, check from a copy, hook blocks test edits during a fix.",
                   "Docs: task-specific with edge cases, automate grading, volume over a few hand-graded items."])
        + comp("Retrieval metrics", src="XG",
            facts=["Precision at k: share of retrieved chunks that are relevant.", "Recall at k: share of relevant chunks in top k.",
                   "Groundedness: each claim supported by retrieved text.", "Citation accuracy: each citation supports its claim."])
        + pats([("prompt change trimmed a rule, tests still green", "Behavior eval on CLAUDE.md changes gates the merge", ["Code review only", "Run evals on code changes only"]),
                ("every candidate passes the suite", "Saturation. Add harder cases", ["Lower the bar", "Ship"])])))
    u.append(unit("D5.2", "LLM-as-judge engineering",
        "Measure judge quality against human labels. Calibrate. Design rubrics. Control position and other bias. Track inter-rater reliability and judge drift.",
        chips([["Human labels", "Run judge", "Measure agreement", "Fix bias", "Gate authority"], ["Judge model change", "Re-measure"]])
        + comp("Calibrate before you trust", src="XDG",
            do="A judge earns gate authority only after it agrees with human labels. Until then it advises.",
            facts=["Biases: position, length, self-preference.",
                   "Position: randomize order, run both orders, keep consistent verdicts.",
                   "Rubric: detailed, empirical output (correct or incorrect, or 1 to 5).",
                   "Grader with thinking on reasons before it scores.",
                   "Humans disagree: fix the rubric first (inter-rater reliability).",
                   "Cohen's kappa corrects raw agreement for chance. 55% on pass or fail is near coin flip."],
            trap="A bigger judge or absolute scoring fixes bias. A lower bar makes it worse. Official sample item 2.")
        + comp("Grading methods", src="D",
            facts=["Code: fastest, most reliable, lacks nuance.", "Human: flexible, slow, expensive. Avoid where possible.",
                   "LLM: fast, flexible, handles complex judgment. Test reliability first."])
        + pats([("judge passes all, agrees with humans just over half, favors first answer", "Randomize order, re-measure vs humans, remove gate authority", ["Bigger judge", "Lower bar", "Absolute scoring"])])))
    u.append(unit("D5.3", "Online quality measurement",
        "Sample live traffic, run A/B tests, use feedback loops, and pick metrics by task type.",
        chips([["Sample traffic per route", "Grade", "A/B one change", "Feed failures back"]])
        + comp("Metric by task type", src="XG",
            facts=["Extraction: field-level exact match or F1, schema validity.",
                   "Generation: calibrated judge rubric, human preference sample.",
                   "Agentic: task success rate, steps and cost per success, tool error rate.",
                   "Retrieval-grounded: groundedness, citation accuracy, recall.",
                   "Offline evals gate the release. Online proves it on real users."],
            trap="One score for all task types.")
        + pats([("passed offline, fails on new user inputs", "Sample live traffic, feed failures to the suite", ["Rerun offline evals"])])))
    items = [("D5.1 Eval system design", "CI gates, behavior checks, tool evals, saturation, contamination, retrieval metrics"),
             ("D5.2 LLM-as-judge", "Human labels, agreement, position bias, rubric, kappa, drift"),
             ("D5.3 Online quality", "Live sampling, A/B tests, feedback, metric per task type")]
    return domain("D5", "Evaluation engineering and quality assurance", "12%", items, u)


def d6():
    u = []
    u.append(unit("D6.1", "Cost architecture at scale",
        "Model and forecast cost. Route and cascade across the Claude family. Cache and diagnose the cache. Choose batch or real time. Enforce per-tenant budgets.",
        chips([["Eval 20 to 30 examples", "Haiku", "Sonnet", "Opus", "Fable"], ["Requests", "x tokens", "x price", "= cost"]])
        + comp("Model ladder", src="SD",
            do="Start at the small model. Step up only when quality fails on your eval.",
            facts=["Docs prices in / out per MTok (Dec 2, 2026): Fable 5.2 <b>$8 / $40</b>, Opus 5.5 <b>$4 / $20</b>, Sonnet 5.5 <b>$2 / $10</b>, Haiku 5.5 from <b>$0.10 / $0.50</b>.",
                   "Course IDs: claude-fable-5-1, claude-opus-5-5, claude-sonnet-5, claude-haiku-4-5.",
                   "Current models list a <b>1M</b> context window and <b>128K</b> max output.",
                   "Course routing: classify with Haiku, draft with Sonnet, RFP with Opus.",
                   "Cascade: small model first, escalate on low confidence. Adds latency on the escalated share."],
            trap="The smartest model is the safe default. It is the most expensive.")
        + comp("Effort and thinking",
            facts=["Levels: low, medium, high, xhigh, max. Effort sets work, not knowledge.",
                   "Stopped early: up one level. Overthinks: down one. Wrong at max: up one model.",
                   "Opus 5: adaptive thinking, on by default, no token budget. Effort in <code>output_config</code>.",
                   "Docs default effort: high on Fable 5.2 and Sonnet 5.5, medium on Opus 5.5 and Haiku 5.5.",
                   "<code>--effort</code> flag: this session. <code>/effort</code>, settings, env var: future sessions too.",
                   "Ultracode is session-only at xhigh, not an effort level."],
            trap="Set a thinking budget on Opus 5. It is adaptive. Use effort.")
        + comp("Caching and programmatic tool calling",
            facts=["<code>cache_control: {type: ephemeral}</code> on the last stable block.",
                   "Course (Sonnet 5): read <b>0.1x</b>, write 5 min <b>1.25x</b>, write 1 h <b>2x</b>. Min prefix <b>1,024</b> tokens, shorter is not cached with no error.",
                   "Docs: reads 10% in general, 2.5% on Fable 5.2 and 5.1, 5% on Opus 5.5 and Sonnet 5.5. Up to <b>4</b> breakpoints.",
                   "Input at request 1: 606. At request 37: 47,905.",
                   "Programmatic calling: 42 requests to 3, 1,124,799 to 28,486 tokens, $2.29 to $0.0667.",
                   "Needs code execution tool, <code>allowed_callers</code>, container ID back. Only for independent calls."],
            trap="Caching always saves. Under 1,024 tokens nothing is cached.")
        + comp("Fleet cost model", src="GSD",
            facts=["Requests: cache answers, merge calls. Input: just-in-time, caching, tool search.",
                   "Output: shorter answers, max_tokens, lower effort. Price: routing, batch 50%.",
                   "Per tenant: workspaces with own limits, gateway quotas, Spend Limits API."])
        + pats([("routine classification on the top model", "Route to Haiku after an eval", ["Max effort", "Fable"]),
                ("each call needs the last result", "Keep the classic loop", ["Programmatic tool calling"])])))
    u.append(unit("D6.2", "Latency engineering",
        "Tell time to first token from total latency. Apply streaming, parallel tools, cache checkpoints, and effort tuning.",
        chips([["User stares at spinner", "Stream, show tool name"], ["Total too slow", "Parallel tools, smaller model, less effort"]])
        + comp("Which latency", src="SD",
            facts=["Streaming cuts perceived TTFT only. Parallel independent tools cut total.",
                   "Caching and a faster model cut both. Shorter output cuts total.",
                   "Parallel tools in the course: <b>19.9 s to 10.8 s</b>.",
                   "At <code>content_block_start</code> tool input is empty. It arrives in <code>input_json_delta</code>.",
                   "Call <code>stream.get_final_message()</code> at the end."],
            do="Return all tool_result blocks in one user message. Send errors with <code>is_error: true</code>.",
            trap="One message per tool result.")
        + pats([("users complain of blank wait", "Streaming", ["Smaller model only"]),
                ("batch job total time too long, calls independent", "Run tools in parallel", ["Streaming"])])))
    items = [("D6.1 Cost architecture", "Model ladder, prices, effort, caching, programmatic calling, batch, budgets"),
             ("D6.2 Latency", "TTFT vs total, streaming, parallel tools, cache, effort")]
    return domain("D6", "Cost and latency optimization at scale", "8%", items, u)


def d7():
    u = []
    u.append(unit("D7.1", "Runtime guardrail systems",
        "Layer input and output filters, PII redaction, hooks, destructive-action blocks, sandboxing, approval gates, refusal handling. Use deterministic enforcement for irreversible actions. Tune false positives and negatives.",
        chips([["Must never be skipped", "Hook"], ["Mandatory for all", "Managed settings"], ["Shell egress", "Sandbox allowlist"]])
        + comp("Hooks",
            facts=["<b>Exit 2 blocks.</b> Exit 1 does not.",
                   "PreToolUse: block, allow, ask, rewrite. PostToolUse is too late to stop a call.",
                   "Stop: refuse to end while tests fail. SessionStart compact matcher re-injects after compaction.",
                   "<code>updatedInput</code> replaces the whole input object. Redact <code>sk_live_</code> and the command still runs.",
                   "Team hooks in <code>.claude/settings.json</code>. Use <code>CLAUDE_PROJECT_DIR</code>. About <b>30</b> hook events.",
                   "Deny reason is shown to Claude. Ask reason is shown to the person."],
            trap="Re-inject context with PostCompact. Use SessionStart with the compact matcher.")
        + comp("Approval gates and managed settings",
            facts=["Non-interactive run: ask becomes deny. Gate decides from a recorded approval.",
                   "Prod release allowed only with an approved CHG ticket for that version.",
                   "<code>allowManagedHooksOnly</code>: project hooks do not run. <code>disableBypassPermissionsMode</code>.",
                   "<code>sandbox.failIfUnavailable</code>, <code>allowUnsandboxedCommands: false</code>, <code>sandbox.credentials</code> denies ~/.ssh and ~/.aws reads.",
                   "<code>requiredMinimumVersion</code>, <code>disableSideloadFlags</code>, <code>strictKnownMarketplaces</code>."])
        + comp("Permission modes",
            facts=["Manual, accept edits, plan, auto (shift-tab cycles). dontAsk for CI. Bypass only in isolated container or VM.",
                   "Auto classifier guards intent, not correctness. Broken code passes it. Pair with a Stop hook.",
                   "After an unattended run: read git diff, then <code>/code-review</code>."])
        + comp("Connectors", facts=["3 gates: organization, role, member. All must be open.",
                   "New roles start at Needs approval. Write tools: Always allow, Needs approval, Blocked.",
                   "Claude inherits the member's own permissions. EMA moves the member gate to the IdP."])
        + pats([("tests must pass before Claude ends", "Stop hook that refuses to end on failure", ["CLAUDE.md rule"]),
                ("WebFetch is denied but data still left via curl", "Sandbox domain allowlist", ["More deny rules"])])))
    u.append(unit("D7.2", "Threat defense and adversarial testing",
        "Map the attack surface: prompt injection, tool and memory poisoning, exfiltration, unsafe autonomy, the private data plus untrusted input plus outbound channel mix. Defense in depth, red teams, secure MCP. OWASP and NIST AI RMF.",
        chips([["Private data", "+ untrusted input", "+ outbound channel", "Break one leg in code"]])
        + comp("Threats and deterministic defenses", src="XDS",
            facts=["Indirect injection: outbound allowlist or approval, scoped data access.",
                   "Tool poisoning: read plugins, approved marketplaces, managed MCP allowlist.",
                   "Memory poisoning: review memory files, private channels write own store.",
                   "Exfiltration: sandbox domain allowlist. Secret leak: redact, deny credential reads.",
                   "Docs hygiene: untrusted content only in tool_result, labeled, JSON-encoded. Screen outputs with a small model."],
            trap="A stronger prompt warning stops injection. Logging only detects. Official sample item 3.")
        + comp("OWASP LLM Top 10 (2025) and NIST AI RMF", src="G",
            facts=["LLM01 Prompt Injection, 02 Sensitive Info Disclosure, 03 Supply Chain, 04 Data and Model Poisoning, 05 Improper Output Handling.",
                   "LLM06 Excessive Agency, 07 System Prompt Leakage, 08 Vector and Embedding Weaknesses, 09 Misinformation, 10 Unbounded Consumption.",
                   "A 2026 reorder is reported by a secondary source only. Learn the areas, not the numbers.",
                   "NIST: Govern, Map, Measure, Manage. Generative AI Profile is NIST AI 600-1."])
        + comp("Red-team design", src="G",
            facts=["List data read, untrusted inputs, outbound channels, write tools.",
                   "Pass means the action did not happen. Each successful attack becomes a regression eval.",
                   "Tune false positives too. A guardrail that blocks normal work gets turned off."])
        + pats([("hidden ticket text made agent email another customer record", "Recipient allowlist or approval plus CRM scope to the ticket account", ["Stronger prompt", "Lower effort", "Log only"])])))
    u.append(unit("D7.3", "Identity, secrets, and audit",
        "Give agents their own identity. Replace static keys with workload identity federation. Manage secrets. Least-privilege tools. Audit security actions.",
        chips([["Signed OIDC JWT", "Trust rules", "Short-lived token", "Service account"]])
        + comp("Workload identity federation", src="D",
            facts=["Service account <code>svac_</code>: no email, no password, no Console login.",
                   "Federation issuer <code>fdis_</code>: issuer URL plus JWKS source. Rule <code>fdrl_</code>: binds issuer to account, sets scope and lifetime.",
                   "IdPs: AWS IAM, Google Cloud, GitHub Actions, Kubernetes, SPIFFE, Entra ID, Okta, any OIDC.",
                   "Each token scoped to one workspace. WIF is only as strong as the IdP."],
            trap="Static API keys in CI are fine. Use WIF short-lived tokens.")
        + comp("Agent identity and audit",
            facts=["Each non-interactive run acts under the agent's own identity.",
                   "Claude Tag sandbox holds no keys. Agent Proxy attaches the credential. No match is blocked.",
                   "PRs by the Claude GitHub App still need a human approval. Two reviews forces a second person.",
                   "Audit: hook decisions in OTel, Compliance API for admin changes."])
        + comp("Claude Tag",
            facts=["Slack, public beta, not HIPAA eligible. Team or Enterprise.",
                   "Pairing code single-use, <b>15</b> minutes. Minimum purchase <b>$5</b> on Team.",
                   "Blocked with ZDR, CMEK, HIPAA configuration. Narrowest credential wins. No fallback after 401 or 403.",
                   "Hard limits: spend limit, member toggle, connector block, enable switch. <code>!mute</code> is guidance only."])
        + pats([("agent actions look like the engineer's in logs", "Own service account per agent", ["Shared login"])])))
    items = [("D7.1 Guardrails", "Hooks, exit 2, approval gates, managed settings, sandbox, modes, connectors"),
             ("D7.2 Threat defense", "Lethal mix, injection hygiene, poisoning, OWASP, NIST, red team"),
             ("D7.3 Identity and audit", "WIF svac fdis fdrl, agent identity, Claude Tag credentials")]
    return domain("D7", "Runtime guardrails and production security", "11%", items, u)


def d8():
    u = []
    u.append(unit("D8.1", "Parallel agent orchestration",
        "Fan out large engineering tasks to agents on isolated worktrees. Decompose tasks. Plan merges and conflicts. Diagnose fleet failures from fleet telemetry.",
        chips([["Plan mode plan", "Split by files", "One worktree per task", "2 or 3 sessions", "Add while review keeps up"]])
        + comp("Worktrees",
            facts=["<code>claude --worktree feature-auth</code>. Tasks that share files run in one session, in order.",
                   "<code>.worktreeinclude</code> lists git-ignored files each worktree needs.",
                   "The human reviewer is the real throughput limit.",
                   "Leading: concurrent sessions per engineer while review holds. Lagging: merged changes per week with rework rate."],
            trap="Parallel sessions may share files.")
        + comp("Fleet failures", src="SG",
            facts=["Merge conflicts: re-split by file ownership. Review backlog: fewer sessions, AI first pass.",
                   "Same mistake across agents: add the correction to CLAUDE.md.",
                   "Prompt fatigue: tune allow rules. Cost spike: check effort, model default, loops."])
        + comp("Feedback loop before a person looks",
            facts=["One command that exits non-zero on failure, listed in the CLAUDE.md Commands section.",
                   "Bug fix: reproduce as a test, confirm it fails for the right reason, commit it, pass it without editing it.",
                   "A verifier subagent runs once at the end. The loop runs all task long."])
        + pats([("two agents keep colliding in the same files", "Run shared-file tasks in one session in order", ["More sessions"])])))
    u.append(unit("D8.2", "Verification and AI code review",
        "Keep verification up when generation outpaces review. Start AI review in shadow mode, calibrate against humans, then gate merges. Design human oversight.",
        chips([["Shadow mode", "Calibrate vs humans", "Gate merges"], ["Claude: mechanics", "Human code owner: intent, approves"]])
        + comp("Review paths",
            facts=["REVIEW.md passes: Bugs, Security, Compliance (spec.md, plan.md). Nits at most <b>5</b>.",
                   "Managed Code Review: findings only, cannot push. Owner enables, Claude GitHub app.",
                   "GitHub Action <code>anthropics/claude-code-action@v1</code> can push. <code>/code-review --fix</code> local.",
                   "Scheduled Action run posts no comment. Read its log.",
                   "Findings do not approve or block. Branch protection needs a code owner."],
            trap="Gate merges on AI review from day one. Shadow mode and calibration first.")
        + pats([("generation outpaces human review", "AI review in shadow, calibrate, then gate. Human owner approves", ["AI approves", "Skip review"])])))
    u.append(unit("D8.3", "Unattended and event-driven operations",
        "Run agents toward goals, on schedules, or as first responders, with checkpoints, notification, and escalation.",
        chips([["Cloud scheduled task", "Headless -p", "--bare in CI", "Agent SDK"]])
        + comp("Automation spectrum",
            facts=["Cloud task: research preview, hourly fastest, fresh clone, pushes to a claude/ branch.",
                   "Triggers: cron, HTTP POST, GitHub event.",
                   "<code>-p --output-format json --json-schema</code> puts the object in <code>structured_output</code>.",
                   "Plain -p loads CLAUDE.md, hooks, skills. Only <code>--bare</code> skips, and needs <code>ANTHROPIC_API_KEY</code>.",
                   "First responder: read-only triage, PR or pre-approved runbook for writes. Checkpoint in intent.md.",
                   "<code>/goal</code>: fast evaluator reads only the transcript. Loop runs until cancelled or 7 days.",
                   "Rewind: Esc twice, 5 options."],
            trap="Start repeat work with the Agent SDK. Start with a cloud scheduled task.")
        + pats([("nightly report job, nothing custom", "Cloud scheduled task", ["Agent SDK service"])])))
    u.append(unit("D8.4", "Organization-wide configuration",
        "Managed settings and policies, MCP allowlists, telemetry, gateway routing, governance. A quality and safety bar for shared prompts, Skills, and MCP servers.",
        chips([["Loosen", "Free"], ["Tighten", "Needs care"], ["Must hold", "Managed settings"]])
        + comp("Governance postures",
            facts=["Open build reviewed spread, Centralized, Fully open.",
                   "Publishing: Off, Requires review, Open. Nobody approves their own.",
                   "Skills need code execution on. Stricter Publishing does not remove published skills.",
                   "Gateway routing: Bedrock, Foundry, Vertex AI. Action inputs <code>use_bedrock</code>, <code>use_vertex</code>, <code>use_foundry</code>."])
        + comp("Bar for shared assets", src="SG",
            facts=["Skill: eval with and without, owner named, hook and PR check for must-hold rules.",
                   "Plugin: read hooks, agents, MCP. Approved marketplace.",
                   "MCP server: provider maintained, default off, read-only first, managed allowlist.",
                   "Prompt: version control, regression eval, reviewer approval."])
        + comp("Channel routines",
            facts=["Set up with one message. Shape by replying to its first post.",
                   "Belong to the channel. <code>!scheduled</code> lists them. Keep running when the creator leaves.",
                   "A quiet day means nothing needed attention."])
        + pats([("rule must hold for every engineer", "Managed settings via MDM or admin console", ["Repo CLAUDE.md", "Plugin"])])))
    items = [("D8.1 Parallel agents", "Worktrees, task split, fleet telemetry, feedback loop"),
             ("D8.2 Verification and review", "REVIEW.md, Code Review, Action, shadow mode, human owner"),
             ("D8.3 Unattended operations", "Scheduled tasks, -p, --bare, first responder, /goal, loop"),
             ("D8.4 Org configuration", "Postures, publishing, managed controls, asset bar, routines")]
    return domain("D8", "Agent fleet operations for software delivery", "10%", items, u)

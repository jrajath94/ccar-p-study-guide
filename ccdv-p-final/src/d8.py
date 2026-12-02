from kit import *
import svg as S


def d8():
    b = []
    b.append(objmap([
        ("Parallel agent orchestration", "Fan out large engineering tasks to agents on isolated worktrees. Decompose tasks. Plan merges and conflicts. Diagnose fleet failures from fleet telemetry.", "8.1, 8.2", "XSG"),
        ("Verification and AI code review", "Keep verification up when generation outpaces review. Start AI review in shadow mode, calibrate against humans, then gate merges. Design human oversight.", "8.3, 8.4", "XSG"),
        ("Unattended and event-driven operations", "Run agents toward goals, on schedules, or as first responders, with checkpoints, notification, and escalation.", "8.5, 8.6", "XS"),
        ("Organization-wide configuration", "Managed settings and policies, MCP allowlists, telemetry, gateway routing, governance. A quality and safety bar for shared prompts, Skills, and MCP servers.", "8.7, 8.8", "XSG"),
    ]))

    b.append(h2("8.1 Parallel sessions on worktrees", "d8-1"))
    b.append(layers(
        "One worktree per task. Start with two or three sessions. Add more only while review keeps up.",
        "A parallel session is a full Claude Code instance on its own task. A subagent is a scoped helper inside one session.",
        "Parallel sessions know nothing about each other. If two edit the same files, they collide. A worktree gives each its own checkout on its own branch. The human reviewer is the real throughput limit.",
        "Split work by files using the plan mode plan. Tasks that share files run in one session, one after another. Start each with <code>claude --worktree feature-auth</code>. Put repeat jobs in <code>.claude/agents/</code>. List git-ignored files each worktree needs in <code>.worktreeinclude</code>.",
        "Leading measure: concurrent sessions per engineer while review quality holds. Lagging: merged changes per engineer per week, with the rework rate."))
    b.append(fig(S.flow_h(["Plan mode: find independent tasks", "Split by files", "One worktree per task", "2 to 3 sessions", "Review gate merges"],
                          aria="Parallel fan-out"), "Fan-out with isolation. Shared files mean one session in sequence."))
    b.append(table(["Fleet failure", "Fleet telemetry sign", "Fix", "Src"], [
        ["Merge conflicts", "Many PRs touch the same files", "Re-split by file ownership. Run shared-file tasks in sequence.", tag("S") + tag("G")],
        ["Review backlog", "Time to first review climbs, rework rises", "Fewer sessions, AI review first pass", tag("S")],
        ["Same mistake across agents", "Review flags one error twice", "Add the correction to CLAUDE.md", tag("S")],
        ["Prompt fatigue stalls sessions", "Sessions wait on approvals", "Tune permission allow rules for safe commands", tag("S")],
        ["Cost spike", "Tokens per merged PR jump", "Check effort, model default, runaway loops", tag("S") + tag("G")],
    ], widths=["20%", "30%", "38%", "12%"]))

    b.append(h2("8.2 A feedback loop before a person looks", "d8-2"))
    b.append(layers(
        "Give Claude one command that exits non-zero on failure, and make showing its output part of done.",
        "The feedback loop is a check Claude runs during the task. A verifier subagent is a separate final check in a fresh context.",
        "Late signals are slow: CI in minutes, testers in days, production in weeks. If a human must check all agent output, the human is the bottleneck.",
        "List commands in the CLAUDE.md Commands section with healthy output. Example: <code>make build</code> ends with Build succeeded, <code>make test</code> all green, <code>make lint</code> zero warnings. "
        "Bug fix order: reproduce as a test, confirm it fails for the right reason, commit it, make it pass without editing it.",
        "Proof of a fix is a test that existed before the fix and that the agent could not rewrite. A hook can block test edits during a fix task."))

    b.append(h2("8.3 AI in the PR review loop", "d8-3"))
    b.append(layers(
        "Claude judges mechanics. Humans judge intent and risk. A human code owner approves.",
        "Claude reviews each PR with passes defined in REVIEW.md at the repo root. Findings are ranked by severity.",
        "Human review quality falls with load. AI review gives every PR the same passes. But the author agent must never approve its own work: separation of duties.",
        "REVIEW.md passes: Bugs, Security, Compliance (against spec.md, plan.md, design principles). Important means break behavior, leak data, or breach policy. Nit means style, at most five per review. Tune monthly.",
        "Findings do not approve or block. Branch protection needs a code owner. A compliance finding exists because the review reads the committed plan.md, which a diff-only reviewer would not open."))
    b.append(table(["Path", "Use", "Setup", "Can push fixes?"], [
        ["Managed Code Review", "Automatic review on PRs", "An Owner turns on Allow code review and installs the Claude GitHub app. Team and Enterprise.", "No. Findings only."],
        ["GitHub Action <code>anthropics/claude-code-action@v1</code>", "Custom CI, @claude comments, scheduled jobs", "<code>/install-github-app</code> (repo admin). Tune with <code>claude_args</code>.", "Yes"],
        ["<code>/code-review</code> in the terminal", "Check a fix before you push", "Local. <code>--fix</code> applies findings to your tree.", "Local only"],
    ], widths=["26%", "22%", "36%", "16%"]))
    b.append(p("Code Review timing: once when a PR opens, on every push, or only on <code>@claude review</code>. A scheduled Action run does not post a comment by itself. Read its log. " + tag("S")))

    b.append(h2("8.4 Shadow mode, then calibrate, then gate", "d8-4"))
    b.append(p("The exam guide asks how to introduce AI review when generation outpaces review. The course gives the parts. The rollout order is standard practice. " + tag("X") + tag("G")))
    b.append(fig(S.flow_rows(["Shadow: AI reviews, humans decide, no effect on merge", "Compare AI findings with human findings", "Measure precision and missed defects",
                              "Tune REVIEW.md, cap Nits, exclude generated paths", "Gate only on calibrated Important findings", "Human code owner still approves"], per_row=3,
                             kinds=["base", "base", "accent", "base", "ok", "warn"], aria="Shadow mode rollout"),
                 "AI review rollout. Same idea as the LLM judge in D5: no gate authority before calibration."))
    b.append(table(["Measure", "Type", "Src"], [
        ["Time to first review, share of comments resolved without a human touching the branch", "Leading", tag("S")],
        ["Defects caught before merge vs reaching production", "Lagging", tag("S")],
    ], widths=["66%", "18%", "16%"]))

    b.append(h2("8.5 Unattended work: the automation spectrum", "d8-5"))
    b.append(layers(
        "Start repeat work with a cloud scheduled task. Drop down the spectrum only when you need more control.",
        "Options from least to most control: cloud scheduled task, headless <code>-p</code>, <code>--bare</code> for CI, the Agent SDK in your product.",
        "Each step down gives control but adds hosting and upkeep. Pick the least that does the job.",
        "Cloud task: claude.ai/code/routines or <code>/schedule</code>. Triggers: cron, HTTP POST, GitHub event. Headless: <code>-p</code> with <code>--output-format json --json-schema</code> puts the object in <code>structured_output</code>. Resume with <code>claude --resume</code> and the session_id.",
        "Plain <code>-p</code> loads CLAUDE.md, hooks, skills, plugins, MCP. Only <code>--bare</code> skips them, and it needs ANTHROPIC_API_KEY, not your subscription login."))
    b.append(fig(S.flow_h(["Cloud scheduled task (default)", "Headless -p in your pipeline", "--bare in CI (same setup everywhere)", "Agent SDK in your product"],
                          kinds=["ok", "base", "base", "warn"], aria="Automation spectrum"), "Least to most control."))
    b.append(table(["Cloud scheduled task limit", "Value"], [
        ["Status", "Research preview"],
        ["Fastest recurring schedule", "Hourly"],
        ["Start point", "Fresh clone of the default branch"],
        ["Push target", "A <code>claude/</code> branch unless the prompt names another"],
    ], widths=["46%", "54%"]))
    b.append(code('claude -p "Extract the exported function names from src/core/style.js" \\\n  --output-format json \\\n  --json-schema \'{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}\' \\\n  | jq \'.structured_output.functions\''))
    b.append(h3("Event-driven first responder"))
    b.append(p("A CI failure or alert triggers Claude with no person in the path. Claude triages read-only, posts in the thread, and escalates. "
               "For writes it opens a PR or runs a pre-approved runbook. Use the control band tiers from D3 and the approval rules from D4. " + tag("S")))
    b.append(table(["Design element", "Course mechanism"], [
        ["Trigger", "Band breach, ticket, channel message, schedule, webhook, GitHub event"],
        ["Checkpoint", "intent.md in the Stage 1 Plan format. Session resume. Server-side event history."],
        ["Notification", "Post in the thread or channel. Quiet routines post nothing when nothing needs attention."],
        ["Escalation", "Confidence gate sends to a human. P1 mentions a person."],
        ["Cap", "<code>--max-turns</code>, dontAsk, allowed tools, spend limits"],
    ], widths=["24%", "76%"]))

    b.append(h2("8.6 Steering long sessions", "d8-6"))
    b.append(table(["Tool", "What it does", "Trap"], [
        ["Plan mode", "Research and plan, no edits", "Skimming the plan"],
        ["/compact with instructions", "Summarize and keep what you name", "Bare /compact drops what matters"],
        ["Rewind (Esc twice on empty prompt)", "Back to a checkpoint. 5 options: restore code and conversation, conversation, code, summarize from here, summarize up to here.", "Picking Restore code when the chat must roll back"],
        ["/goal", "Keep working until a fast evaluator confirms the condition. /goal clear cancels.", "The evaluator reads only the transcript. The condition must show in output."],
        ["Loop", "Run a prompt on an interval. Poll a CI run or deploy.", "A fixed loop runs until cancelled or seven days"],
        ["Worktrees", "Own file tree per agent. Clean worktrees are removed on exit.", "Missing git-ignored files: use .worktreeinclude"],
    ], widths=["22%", "48%", "30%"]))
    b.append(note("ex", "A goal the evaluator can check: all tests in src/billing pass, and the type checker reports zero errors. " + tag("S")))

    b.append(h2("8.7 Organization-wide configuration and governance", "d8-7"))
    b.append(layers(
        "Loosening is free. Tightening needs care. Mandatory controls go in managed settings.",
        "Governance decides who can build, share, and use customizations: skills, plugins, projects, organization instructions.",
        "Shared skills spread good work. Ungoverned sharing spreads near-duplicates, untested workflows, and sensitive data. A rule nobody can bypass must live where engineers cannot edit it.",
        "Three postures: Open build reviewed spread (sharing on, Publishing Requires review), Centralized (sharing off, Publishing Off, Owner provisioning only), Fully open (all on, Publishing Open).",
        "Skills need code execution on. A stricter Publishing setting does not remove published skills. Turning off Public projects makes them private, and they stay private."))
    b.append(table(["Distribution control", "Default or rule"], [
        ["Owner provisioning", "Enabled by default. Reaches every member's skills list."],
        ["Skill sharing", "On by default unless the org set a preference. Use, not edit."],
        ["Share with groups", "Off by default"],
        ["Publishing", "Off, Requires review, or Open. Under review, nobody approves their own."],
    ], widths=["32%", "68%"]))
    b.append(table(["Org-wide control for coding agents", "Where"], [
        ["Managed settings and policies", "MDM or admin console. Engineers cannot override."],
        ["MCP allowlist", "<code>allowManagedMcpServersOnly</code>"],
        ["Hooks", "<code>allowManagedHooksOnly</code>"],
        ["Plugins", "<code>strictKnownMarketplaces</code>, <code>disableSideloadFlags</code>"],
        ["Telemetry", "OpenTelemetry export to your stack"],
        ["Gateway routing", "Model access through the API or Bedrock, Foundry, Vertex AI where traffic must stay on the cloud agreement. GitHub Action inputs use_bedrock, use_vertex, use_foundry."],
        ["Version floor", "<code>requiredMinimumVersion</code>"],
    ], widths=["34%", "66%"]))
    b.append(p(tag("S")))
    b.append(h3("A quality and safety bar for shared assets"))
    b.append(table(["Asset", "Bar before wide sharing", "Src"], [
        ["Skill", "Eval with and without the skill. Passes your cases better than baseline. Gaps named. Owner named. Hook and PR check for must-hold rules.", tag("S")],
        ["Plugin", "Hooks, agents, MCP servers read. From an approved marketplace.", tag("S")],
        ["MCP server", "Provider maintained. Default tools off, needed tools on. Read-only first. On the managed allowlist.", tag("S")],
        ["Prompt", "Version controlled. Regression eval. Reviewer approval under Requires review.", tag("S") + tag("G")],
    ], widths=["16%", "72%", "12%"]))

    b.append(h2("8.8 Channel routines", "d8-8"))
    b.append(ul([
        "Set up with one message: what to read, what to look for, what to post, and when.",
        "Shape it by replying in the thread of its first post. Claude applies the feedback to later runs.",
        "Routines belong to the channel. Anyone in it can list (<code>!scheduled</code>), change, pause, or stop one.",
        "A routine keeps running when its setup person leaves.",
        "A quiet day means nothing needed attention. It is not a failure.",
    ]))
    b.append(p(tag("S")))
    b.append(traps([
        ("A subagent is a second full session", "Scoped helper inside one session"),
        ("Parallel sessions may share files", "Shared files run in one session in order"),
        ("A verifier subagent replaces the loop", "The loop runs all task long. The verifier runs once."),
        ("Claude's review approves the PR", "A human code owner approves"),
        ("Code Review pushes fixes", "Findings only"),
        ("Scheduled Action posts a comment", "Read the run log"),
        ("-p skips CLAUDE.md", "Only --bare skips it"),
        ("Start repeat work with the Agent SDK", "Start with a cloud scheduled task"),
        ("Gate merges on AI review from day one", "Shadow mode and calibration first"),
        ("Stricter Publishing removes old skills", "Owners must remove them"),
        ("Routine stops when its creator leaves", "It keeps running"),
    ], src="SX"))
    return sec("d8", "D8 Agent fleet operations for software delivery", "".join(b), weight="10%", kicker="Domain 8")

from kit import *
import svg as S


def d1():
    b = []
    b.append(objmap([
        ("Multi-agent orchestration", "Pick supervisor and worker, parallel dispatch, or one thread. Set context isolation. Place human approval.", "1.1, 1.2", "XS"),
        ("Durable execution and state", "Keep a long agent alive through drops, restarts, and model changes. Use sessions, event history, checkpoints, memory.", "1.3", "XSD"),
        ("Architecture selection at scale", "Move between workflow and agent patterns from cost, reliability, and quality data. Pick the loop runtime.", "1.4", "XSG"),
        ("Context and memory architecture", "Choose compaction, context editing, caching, memory, mid-conversation changes, and tool search.", "1.5", "XSD"),
    ]))

    # 1.1 subagents
    b.append(h2("1.1 Subagents and context isolation", "d1-1"))
    b.append(layers(
        "Delegate when the middle work does not matter. Keep it in the main thread when each step needs the last.",
        "A subagent is a focused helper with its own context window. It starts with a custom system prompt and a task. Only its summary comes back.",
        "The context window is finite. Every file read and tool result fills it. When it fills, Claude loses track of early parts. "
        "A separate window keeps the main thread clean. The cost: the main thread never sees the steps, so any detail it needs later is lost in the handoff.",
        "Claude Code ships three built-in subagents: General purpose, Explore, and Plan. Custom subagents are markdown files in "
        "<code>.claude/agents/</code> with a name, description, tools, model, and optional skills. The full subagent transcript goes to a separate file.",
        "The one question: does the intermediate work matter? No means delegate. Yes means keep it in the main thread. "
        "Bug pipelines (reproduce, debug, fix) and test runners are anti-patterns for subagents."))
    b.append(fig(S.flow_h(["Main thread asks one question", "Subagent reads 15 files in its own window",
                           "Only the summary returns", "Main context holds question plus summary"],
                          aria="Subagent isolation"),
                 "The refunds example in the course. Without a subagent the main thread holds all 15 files."))
    b.append(h3("Design a subagent that stops on time"))
    b.append(table(["Fix", "What to do", "Why it works"], [
        ["Specific description", "Say when to use it and what the caller must pass, for example the exact files to review.",
         "The description steers when it runs and also shapes the input prompt the main agent writes."],
        ["Output format", "Define sections, for example Summary, Critical Issues, Major Issues, Minor Issues, Recommendations, Approval Status.",
         "The course calls this the most important fix. Sections give natural stopping points."],
        ["Obstacles Encountered", "Ask for setup issues, workarounds, special flags, dependency problems.",
         "The main thread does not rediscover the same fixes."],
        ["Least tools", "Research: Glob, Grep, Read. Reviewer: Bash for git diff, no Edit or Write. Changer: Edit and Write.",
         "No side effects outside the role. Clear roles."],
    ], widths=["20%", "44%", "36%"]))
    b.append(table(["Good use", "Anti-pattern", "Why the anti-pattern fails"], [
        ["Research and exploration", "Expert persona, for example a Python expert", "Claude already has that knowledge. Nothing is added."],
        ["Code review in a fresh context", "Sequential bug pipeline in three subagents", "Each step depends on the last. Information is lost at each handoff."],
        ["Task that needs a custom system prompt", "Test runner subagent", "It hides the full output that you need to debug. The course says it performed worst."],
    ], widths=["32%", "32%", "36%"]))
    b.append(note("why", "A reviewer in a separate context reviews better. Claude reviews code worse when it wrote that code in the same thread, because the same assumptions shaped both."))

    # 1.2 orchestration patterns
    b.append(h2("1.2 Orchestration patterns for production", "d1-2"))
    b.append(p("The exam guide names supervisor and worker hierarchies, parallel dispatch, delegation boundaries, inter-agent messages, and human approval flows. "
               "The course shows them in Managed Agents and in fleet work."))
    b.append(fig(S.tree("Which orchestration pattern?", [
        ("Steps depend on each other", "One agent, one thread. Keep full context.", "base"),
        ("Independent pieces of research", "Parallel subagents. Each returns a summary.", "ok"),
        ("Specialist skills", "Coordinator delegates to specialists. Managed Agents multi-agent coordination.", "ok"),
        ("Action is risky or outbound", "Human approval gate before the action runs.", "warn"),
    ], aria="Orchestration choice"), "Pick by dependency first, then by risk."))
    b.append(note("ex", "Course incident example: a coordinator delegates to three specialists. A permission policy holds the Slack draft until a human approves it. "
                  "Memory flags a similar past incident. " + tag("S")))
    b.append(table(["Inter-agent failure", "Evidence", "Fix"], [
        ["Lost detail in handoff", "Worker summary omits the fact the next step needs", "Merge the steps into one thread, or require a structured output with that field"],
        ["Runaway worker", "Subagent runs long, burns tokens", "Output format with sections, max turns, narrow task"],
        ["Grader shares the worker's bias", "Grader always passes", "Grader runs in its own context window with a rubric (Managed Agents outcomes)"],
        ["Unsafe autonomy", "Worker sends or deploys alone", "Approval gate in code: permission policy, hook, or human-in-the-loop event"],
    ], widths=["24%", "36%", "40%"]))
    b.append(p(tag("S") + " " + tag("G")))

    # 1.3 durable execution
    b.append(h2("1.3 Durable execution and state", "d1-3"))
    b.append(layers(
        "A long agent must survive a dropped connection, a restart, and a model change. Keep state outside the process.",
        "Managed Agents host the loop. Four primitives: agent, environment, session, events. The session is one run. Events carry messages, tool calls, and results.",
        "A loop on your server dies with your server. A loop on Anthropic infrastructure keeps its event history on the server, so a client can reconnect and resume. "
        "Durable facts belong in memory that you own, not in the context window.",
        "Create the agent once and reuse it. Create the environment (cloud, with <code>limited</code> networking and an <code>allowed_hosts</code> list). "
        "Create a session. <b>Open the stream first</b>, then send the <code>user.message</code> event. Read <code>agent.message</code>, "
        "<code>agent.tool_use</code>, and <code>session.status_idle</code>.",
        "Idle is not done. Read <code>event.stop_reason.type</code>. <code>end_turn</code> means finished or interrupted. "
        "<code>requires_action</code> means a tool call waits for your answer. A stream opened after the kickoff misses earlier events.", src="SD"))
    b.append(fig(S.flow_rows(["Create agent (reusable persona)", "Create environment (sandbox, network)", "Create session (one run)",
                              "Open event stream", "Send user.message", "Read events, check stop_reason.type"], per_row=3,
                             aria="Managed agents order"),
                 "The order matters. The stream delivers only events after it opens."))
    b.append(table(["Need", "Mechanism", "Source"], [
        ["Reconnect after a drop", "Open a new stream, list past events from the server history, skip live events already seen", tag("S")],
        ["Survive across sessions", "Memory tool or written memory. You own the storage backend for the memory tool.", tag("S")],
        ["Resume a Claude Code run", "<code>claude --resume</code> with the <code>session_id</code>. Suits a plan step then a work step.", tag("S")],
        ["Change instructions mid-session", "Managed Agents: send a <code>system.message</code> event. The agent's own system field cannot change in a session.", tag("D")],
        ["Survive a model version change", "Pin the model ID, run the regression eval on the new model, roll out in steps. Model IDs are pinned snapshots.", tag("D") + tag("G")],
        ["Checkpoint inside Claude Code", "Each user prompt creates a checkpoint. Rewind returns to it.", tag("S")],
    ], widths=["26%", "60%", "14%"]))
    b.append(p("Managed Agents building blocks from the course: agents, sessions, environments, tools, MCP, memory, outcomes (rubrics and graders), and multi-agent coordination. "
               "Managed Agents are on by default for every API account. " + tag("S")))

    # 1.4 architecture selection
    b.append(h2("1.4 Architecture selection at scale", "d1-4"))
    b.append(layers(
        "Use the least autonomy that meets the goal. Let production data move you up or down.",
        "A workflow runs fixed steps in code. An agent decides its own steps in a loop. Both use the same model.",
        "Autonomy costs tokens, latency, and predictability. It buys flexibility on open problems. "
        "If the steps are known and stable, code is cheaper and more reliable. If the steps vary by input, an agent wins.",
        "Measure cost per task, success rate on an eval suite, and incident rate. Move a step from agent to workflow when it is stable and high volume. "
        "Move from workflow to agent when exceptions pile up in code. For a long loop, use Managed Agents. For full control, write the loop or use the tool runner.",
        "The course rule: managed agents fit long loops. A manual loop fits when you need full control. The tool runner (beta, 7 SDK languages) removes loop boilerplate.", src="SXG"))
    b.append(fig(S.flow_h(["Workflow in code (fixed steps)", "Workflow with judgment steps (claude -p)",
                           "Tool runner loop", "Hand-written loop (full control)", "Managed Agents (long loops)"],
                          aria="Autonomy spectrum", size=10.5),
                 "The loop runtime spectrum. Pick by control need and loop length, then confirm with eval and cost data."))
    b.append(note("rem", "Tool runner: in TypeScript the helper is <code>betaZodTool()</code> and needs Zod 3.25.0 or later. "
                  "Languages: TypeScript, Python, Ruby, C#, Go, Java, PHP. You write no while loop and no stop reason handling. " + tag("S")))

    # 1.5 context
    b.append(h2("1.5 Context and memory architecture", "d1-5"))
    b.append(layers(
        "Each context tool fixes one failure mode: cost, window size, or memory across sessions. Pick the one that matches what breaks.",
        "Context is everything Claude sees on a turn: system prompt, message history, tool definitions and results, files and skills, thinking blocks.",
        "Every turn re-sends the whole conversation. Cost grows with length, and a full window fails the request. "
        "Irrelevant content also lowers focus. So you remove, summarize, reuse, or store outside.",
        "Four course patterns: just-in-time context, server-side compaction, prompt caching, the memory tool. The docs add context editing, "
        "tool search, and mid-conversation system messages.",
        "Caching does not shrink the window. Compaction can lose details. Memory tool storage is yours, not Anthropic's.", src="SD"))
    b.append(table(["Tool", "What breaks", "What it does", "Trap", "Src"], [
        ["Just-in-time context", "Window fills with things not needed now", "Load only what is needed. Tools pull more on demand.", "Stuffing the whole manual into the prompt", tag("S")],
        ["Server-side compaction", "Window near its limit", "<code>context_management</code> with edit <code>compact_20260112</code> (beta <code>compact-2026-01-12</code>). Summarizes old turns past a threshold.", "Expecting zero loss. Guidance before the summary can drop.", tag("S")],
        ["Context editing", "Old tool results or thinking clutter the window", "<code>clear_tool_uses_20250919</code> clears oldest tool results. <code>clear_thinking_20251015</code> manages thinking blocks. Beta header <code>context-management-2025-06-27</code>.", "Docs say compaction is the primary strategy. Editing is for fine control.", tag("D")],
        ["Prompt caching", "Cost of re-sending a stable prefix", "<code>cache_control</code> on the last stable block. Prefix order is tools, system, messages.", "It lowers cost and latency. It does not shrink the window.", tag("S") + tag("D")],
        ["Memory tool", "Facts must survive sessions", "Claude reads and writes a memory directory through tool calls. You build the storage. Anthropic injects the instruction.", "Thinking Anthropic stores it", tag("S")],
        ["Written memory", "Preferences across chats", "Notes added back at the start of the next chat, for example CLAUDE.md", "Storing live numbers. Keep durable facts. Look up changing ones.", tag("S")],
        ["Tool search tool", "Large tool catalog fills context and lowers pick accuracy", "Set <code>defer_loading: true</code>. Claude searches and loads only the 3 to 5 tools it needs.", "Deferring every tool. At least one tool, normally tool search, stays loaded.", tag("D")],
        ["Mid-conversation system message", "New instruction needed partway, without a cache miss", "Append a <code>role: system</code> message. The cached prefix stays the same.", "Editing the top-level system field breaks the cache", tag("D")],
    ], widths=["16%", "19%", "33%", "22%", "10%"]))
    b.append(note("why", "Prompt caching matches the request prefix byte for byte. Anything you change early in the prefix (a tool, a timestamp in the system prompt, an earlier message) "
                  "invalidates everything after it. The tools array sits even before the system field, so a tool edit loses the whole cache. "
                  "That is why cache-safe changes go at the end: a mid-conversation system message, or <code>tool_addition</code> and <code>tool_removal</code> blocks (beta). " + tag("D")))
    b.append(note("ex", "Docs: a multi-server setup (GitHub, Slack, Sentry, Grafana, Splunk) can use about 55k tokens of tool definitions before any work. "
                  "Tool search typically cuts that by over 85 percent. Tool pick accuracy drops past 30 to 50 tools. " + tag("D")))
    b.append(table(["Memory kind", "Where it lives", "Lasts"], [
        ["Parametric", "Model weights, from training", "Until the model changes"],
        ["Context window", "This conversation", "This conversation. Up to 1M tokens on current flagship models."],
        ["Compaction summary", "This conversation", "Continues one long conversation"],
        ["Written or tool memory", "Files you own", "Across conversations"],
    ], widths=["28%", "36%", "36%"]))

    # 1.6 skills and plugins
    b.append(h2("1.6 Skills, plugins, and reusable patterns", "d1-6"))
    b.append(p("The exam guide asks you to choose reusable-pattern standards for a team. The course gives three ways to share a skill."))
    b.append(table(["Method", "Reach", "Use it for", "Note"], [
        ["Repo commit to <code>.claude/skills</code>", "Anyone who clones", "Team standards", "Updates arrive on pull"],
        ["Plugin in a marketplace", "Across repos and community", "Skills that are not project specific", "Listed does not mean trusted"],
        ["Enterprise managed settings", "Whole organization", "Mandatory rules. The keyword is must.", "Highest priority. Linux path <code>/etc/claude-code/.claude/skills/</code>"],
    ], widths=["26%", "20%", "28%", "26%"]))
    b.append(rules([
        ("a subagent needs a skill", "list it in the subagent <code>skills</code> field, or keep the Skill tool in its tools. Subagents start fresh and do not inherit invoked skills."),
        ("you test a skill", "run realistic prompts with and without the skill, change one thing at a time, and ship when your cases beat the baseline. Name the gaps."),
        ("a policy must always hold", "back the advisory skill with a hook at edit time and a required PR check at merge time."),
        ("you install a plugin", "read its hooks, agents, and MCP servers first. They run with your privileges. Plugin hooks stack with yours."),
        ("you package a plugin", "manifest at <code>.claude-plugin/plugin.json</code> is optional. Only <code>name</code> is required. Plugin settings honor only the agent and subagent status line keys."),
        ("an organization must limit plugin sources", "set <code>strictKnownMarketplaces</code> in managed settings."),
    ]))
    b.append(traps([
        ("Subagent steps show in the main thread", "Only the summary returns. Steps stay in a transcript file."),
        ("General purpose, Explore, and Plan are custom types", "They are the built-in types."),
        ("Give every subagent every tool", "Least tools for the role."),
        ("Expert persona subagent adds skill", "It adds nothing. Claude already has the knowledge."),
        ("Grader is the same agent checking itself", "The grader runs in its own context window."),
        ("Use Managed Agents for every loop", "Use them for long loops. Write the loop for full control."),
        ("session.status_idle means done", "Check stop_reason.type. requires_action needs your answer."),
        ("Prompt caching shrinks the window", "It cuts the cost of reuse only."),
        ("Memory tool data sits at Anthropic", "You own and build the storage backend."),
        ("Compaction keeps every detail", "It is a summary and can lose details."),
        ("Plugin for a mandatory company rule", "Enterprise managed settings."),
        ("A skill alone enforces a policy", "Skills are advisory. Add a hook and a PR check."),
    ]))
    b.append(note("rem", "Course numbers: 3 built-in subagents. 4 subagent fixes. 4 managed agent primitives. 8 Managed Agents building blocks. "
                  "4 context patterns. 3 skill sharing methods. The <code>/agents</code> wizard was removed in Claude Code v2.1.198. " + tag("S")))
    return sec("d1", "D1 Advanced agent architecture and orchestration", "".join(b), weight="17%", kicker="Domain 1")

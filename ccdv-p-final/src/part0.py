from kit import *
import svg as S


def cover():
    return """
<section class="cover">
  <div class="cv-k">Claude Certified Developer, Professional (CCDV-P)</div>
  <div class="cv-t">Deep guide</div>
  <div class="cv-s">From first principles, in layers. Every exam objective mapped.</div>
  <table class="tb cv-tb">
    <tr><td>Reader</td><td>One candidate who prepares for the CCDV-P exam.</td></tr>
    <tr><td>Use</td><td>Read once in full. Then reread the layers L0 and L4 and the traps.</td></tr>
    <tr><td>Sources</td><td>Official exam guide v1.0 (November 2026). Skilljar Developer Professional path, 8 courses, 46 lessons. Claude docs. All read December 2, 2026.</td></tr>
    <tr><td>Companion</td><td>ccdvp-cheatsheet.pdf, two pages, for the last hour.</td></tr>
  </table>
</section>"""


def howto():
    b = []
    b.append(p("This guide answers one question for each exam objective: what do you pick, and why. "
               "Each topic opens like a set of nested dolls. The outer doll is one line. "
               "Each inner doll adds one level of detail. Stop at the level you need."))
    b.append(table(["Layer", "What it gives you", "When to read it"], [
        ["<b>L0 Core</b>", "One sentence. The rule you must not forget.", "Every pass"],
        ["<b>L1 Idea</b>", "What the thing is, in plain words.", "First pass"],
        ["<b>L2 Why</b>", "The first principle. Why the rule exists.", "First pass, and when a question feels odd"],
        ["<b>L3 How</b>", "The steps, fields, and names.", "First pass, then only for misses"],
        ["<b>L4 Exam edge</b>", "The distractor the exam uses, and the right pick.", "Every pass"],
    ], widths=["18%", "52%", "30%"]))
    b.append(h3("Source tags"))
    b.append(p("Each block carries a source tag. Trust them in this order for exam answers: "
               "Exam guide, then Skilljar, then Docs. A General tag marks a standard engineering idea that the "
               "exam guide names but no Claude source in hand explains. A Not in source tag marks a gap."))
    b.append(table(["Tag", "Meaning"], [[tag(k), e(v[1])] for k, v in TAG.items()], widths=["22%", "78%"]))
    b.append(note("watch", "The Skilljar demos use the model names from their recording dates, for example "
                  "<code>claude-sonnet-5</code>. The docs on December 2, 2026 list a newer lineup: Fable 5.2, Opus 5.5, "
                  "Sonnet 5.5, and Haiku 5.5. This guide gives the course value first and marks newer docs values."))
    b.append(note("gap", "Claude motion (animated diagrams) is not available in this toolset. "
                  "All diagrams here are static SVG figures. They print cleanly in black and white."))
    b.append(h3("Study plan, about 10 hours"))
    b.append(table(["Block", "Time", "Read"], [
        ["1", "45 min", "Chapter 1 (exam facts) and Chapter 2 (the big picture)"],
        ["2", "2 h", "D2 Integration and reliability (20%) and D1 Agent architecture (17%)"],
        ["3", "2 h", "D3 Observability and D5 Evals (12% each)"],
        ["4", "1.5 h", "D7 Guardrails and security (11%)"],
        ["5", "1.5 h", "D4 Debugging, D8 Fleet ops (10% each), D6 Cost and latency (8%)"],
        ["6", "1.5 h", "Practice questions. Reread the L4 rows of every miss."],
        ["7", "45 min", "Cheatsheet. Say each decision rule aloud."],
    ], widths=["10%", "14%", "76%"]))
    return sec("howto", "How to use this guide", "".join(b), kicker="Chapter 0")


def exam():
    b = []
    b.append(p("The exam tests judgment on live production systems, not syntax recall. "
               "Most items give a scenario and ask for the best next action."))
    b.append(table(["Item", "Value"], [
        ["Code", "CCDV-P"],
        ["Items", "70 in total. 60 are scored. 10 are unscored and are not marked."],
        ["Format", "Scenario-based multiple choice and multiple response. Each item says how many to pick."],
        ["Time", "120 minutes. About 100 seconds for each item."],
        ["Pass mark", "Scaled score 720 on a scale of 100 to 1,000. Criterion-referenced, not curved."],
        ["Price", "175 US dollars"],
        ["Delivery", "Pearson VUE, online (OnVUE) or test center. Register through the Anthropic Partner Academy."],
        ["Prerequisite", "None. Foundations is recommended. Its scope is assumed knowledge."],
        ["Validity", "12 months. On-time renewal is a free, non-proctored assessment."],
        ["Retakes", "Wait 14 days after fail 1, 30 days after fail 2, 90 days after fail 3. Maximum 4 attempts in 12 months."],
        ["Score report", "Pass or fail, scaled score, and percent correct for each domain (information only)."],
        ["Reschedule", "OnVUE up to 1 hour before. Test center up to 48 hours before."],
    ], widths=["24%", "76%"]))
    b.append(p(tag("X")))
    b.append(h2("Blueprint weights"))
    items = [("D2 Integration, reliability, grounding", 20), ("D1 Agent architecture, orchestration", 17),
             ("D3 Observability, monitoring", 12), ("D5 Evaluation engineering, QA", 12),
             ("D7 Runtime guardrails, security", 11), ("D4 Debugging, incident response", 10),
             ("D8 Agent fleet operations", 10), ("D6 Cost and latency", 8)]
    b.append(fig(S.bars(items, aria="Domain weights"),
                 "Domain weights from the exam guide. D2 and D1 together are 37 percent of the exam. "
                 "Give them the most study time."))
    b.append(h2("What the exam guide expects of you"))
    b.append(ul([
        "You work every day with the Messages API, the Agent SDK, Claude Managed Agents, Claude Code, and MCP.",
        "You shipped at least one tool-using agent to production, not only a chatbot or a summarizer.",
        "You can diagnose multi-agent and non-deterministic failures from traces.",
        "You can calibrate an LLM judge against human labels.",
        "You can design fallbacks and backpressure, and choose context and memory policies.",
        "You can model fleet cost and latency, red-team a tool-using agent, and run parallel and unattended coding agents.",
    ]))
    b.append(h2("The three official sample items, decoded"))
    b.append(p("The guide prints three sample items. They are not from the live bank. Their pattern repeats across the exam, "
               "so learn the pattern, not the item."))
    b.append(table(["Domain", "Scenario in short", "Right pick", "Pattern to learn"], [
        ["D2", "One retry path mixes rate limits, length stops, and refusals. Cost spikes after a model update.",
         "Branch on the stop condition. Back off on rate limits. Raise the output budget on length stops. Route refusals to a safety path.",
         "Different failure classes need different handling. A single retry path is the root cause."],
        ["D5", "An LLM judge passes every candidate. It agrees with humans only a bit more than half the time and favors the first answer shown.",
         "Randomize order, re-measure agreement with human labels, and remove gate authority until agreement is good.",
         "Calibrate the judge before you trust it. A bigger judge or a lower bar does not fix bias."],
        ["D7", "Hidden text in a ticket made a support agent read another customer record and email it out. A prompt rule already exists.",
         "Allowlist recipients or require approval on email, and scope CRM access to the ticket's own account.",
         "Private data plus untrusted input plus an outbound channel needs a deterministic control outside the model."],
    ], widths=["9%", "33%", "33%", "25%"]))
    b.append(note("rem", "Across the samples, the right answer fixes the root cause with the smallest deterministic change. "
                  "Wrong answers retry harder, buy a bigger model, lower a bar, add a prompt warning, or only log."))
    return sec("exam", "The exam in one page", "".join(b), kicker="Chapter 1")


def bigpicture():
    b = []
    b.append(p("Every CCDV-P topic is one part of a single system. Learn the system once. "
               "Then each domain is one ring of it."))
    b.append(fig(S.doll([
        ("D8 Fleet operations", "many agents ship software, governed"),
        ("D7 Guardrails and security", "hooks, permissions, sandbox, identity"),
        ("D3 Observability, D5 Evals, D6 Cost", "measure what the loop does"),
        ("D2 Integration and reliability", "retries, limits, MCP, retrieval"),
        ("D1 Agent architecture", "loops, subagents, context, memory"),
        ("Core: the model in a loop with tools", "request, tool_use, tool_result, repeat"),
    ], aria="Nested rings of the CCDV-P domains"),
        "The Russian doll of the exam. The inner ring is the agent loop. Each outer ring wraps it with one more production concern. "
        "D4 Debugging cuts across all rings."))
    b.append(h2("First principle 1: Claude asks, your code acts"))
    b.append(layers(
        "Claude never runs a client tool. It asks. Your code runs it and returns the result.",
        "A tool is a function you describe with a name, a description, and an input schema. Claude reads the description and decides to call it.",
        "The model only produces text and structured requests. Every side effect in the world happens in code you control. "
        "So every control point (hooks, permissions, allowlists, approvals) also lives in code you control.",
        "The response has <code>stop_reason</code> <code>tool_use</code>. Your loop runs each tool and sends one user message with a "
        "<code>tool_result</code> block for each call, each with the matching <code>tool_use_id</code>.",
        "If an option says the model executes the tool, or that a prompt alone can stop a dangerous action, it is wrong. "
        "Server tools such as web search are the exception: Anthropic runs them, and you send no result back.", src="SD"))
    b.append(fig(S.flow_rows(["App sends messages and tools", "Claude returns tool_use blocks",
                              "Your code runs every tool", "One user message with all tool_result blocks",
                              "Claude reads results", "Repeat until end_turn"], per_row=3,
                             aria="The agent loop"),
                 "The agent loop. Managed Agents run this same loop on Anthropic infrastructure. Only the place it runs changes."))
    b.append(h2("First principle 2: a failure has one origin"))
    b.append(p("The exam guide asks you to isolate the origin of a failure. There are four places to look. "
               "Name the origin before you pick a fix."))
    b.append(table(["Origin", "Typical evidence", "Typical fix"], [
        ["Model output", "Same input gives a different or wrong answer. Refusal. Length stop.", "Prompt, effort, model, or branch on the stop reason"],
        ["Agent loop code", "Loop drops a tool result, opens a stream late, retries the wrong class, loses context at compaction.", "Fix the loop code or the context policy"],
        ["Tools", "Wrong tool picked, wrong input format, a tool error stops the loop.", "Fix the tool definition first, then the schema and examples"],
        ["Data", "Retrieval returns the wrong chunk, a stale fact, a poisoned document.", "Fix the retrieval stage that failed, or the source"],
    ], widths=["17%", "48%", "35%"]))
    b.append(p(tag("X") + " " + tag("S") + " " + tag("G")))
    b.append(h2("First principle 3: guarantees come from code, not from words"))
    b.append(p("A prompt, a CLAUDE.md rule, or a skill is a request. Claude usually follows it. "
               "A hook, a permission rule, a sandbox, an allowlist, or a branch protection rule is a guarantee. "
               "When an exam option says a rule must always hold, pick the deterministic control."))
    b.append(fig(S.tree("How sure must the rule be?", [
        ("Nice to have", "Prompt or organization instructions. Soft guidance.", "base"),
        ("Team standard", "Skill in .claude/skills. Advisory, version controlled.", "base"),
        ("Must hold", "Hook plus PR check. Deterministic.", "ok"),
        ("Must hold, nobody may turn off", "Managed settings with allowManagedHooksOnly.", "ok"),
    ], aria="Strength of controls"), "Pick the weakest control that still meets the need. The exam rewards the deterministic pick for must-hold rules."))
    return sec("big", "The big picture", "".join(b), kicker="Chapter 2")

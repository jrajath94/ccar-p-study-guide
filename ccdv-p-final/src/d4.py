from kit import *
import svg as S


def d4():
    b = []
    b.append(objmap([
        ("Complex failure diagnosis", "Isolate the origin among model output, loop code, tools, and data in multi-turn, multi-agent, non-deterministic failures. Treat refusals and retrieval failures as classes.", "4.1, 4.2", "XSDG"),
        ("Incident response and learning loops", "Choose triage, mitigation, rollback, and communication. Turn the incident into evals, monitoring, and postmortem findings.", "4.3 to 4.5", "XSG"),
    ]))

    b.append(h2("4.1 Diagnose by origin", "d4-1"))
    b.append(layers(
        "Find where the failure starts before you change anything. Change only the part at fault.",
        "An agent failure starts in one of four places: model output, the agent loop code (the exam guide calls it the agent harness), a tool, or data.",
        "Agent runs are non-deterministic. Two runs can differ. A fix aimed at the wrong origin can look like it worked by chance. "
        "So hold the input fixed, rerun, and compare against an eval.",
        "Replay the trace. Freeze the inputs. Swap one part at a time: the model, the tool result, the retrieved data. The part that flips the outcome is the origin.",
        "Wrong tool picked: check the tool definition first. Wrong value format: fix the schema and add input examples. Refusal: a policy class, not a bug in your loop.", src="XSG"))
    b.append(table(["Symptom", "Likely origin", "First check", "Src"], [
        ["Claude calls the wrong tool or too many tools", "Tool definition", "Description: what it does, when to use it, when not, what it does not return", tag("S")],
        ["Claude passes 0142, code wants MEG-2026-0142", "Tool schema", "Format in the parameter description, plus <code>input_examples</code>", tag("S")],
        ["API rejects request after parallel tool calls", "Loop code", "Loop read only the first tool_use block. Return one result per call.", tag("S")],
        ["One tool error stops the whole run", "Loop code", "Return the error with <code>is_error: true</code>", tag("S")],
        ["Session looks finished but nothing happened", "Loop code", "Idle with <code>requires_action</code>. Answer the tool call.", tag("S")],
        ["First events missing", "Loop code", "Stream opened after the kickoff", tag("S")],
        ["Agent forgets a constraint late in a long run", "Context policy", "Compaction dropped it. Use SessionStart with the compact matcher, or directed /compact.", tag("S")],
        ["Same prompt now refused", "Model output", "<code>stop_details.category</code>. Fallback path. Check for reasoning extraction wording.", tag("D")],
        ["Answer confident but wrong source", "Data or retrieval", "Stage-by-stage retrieval check (see 2.7)", tag("G")],
        ["Subagent result lacks a needed detail", "Orchestration", "Dependent steps split across agents. Merge them.", tag("S")],
    ], widths=["30%", "16%", "42%", "12%"]))
    b.append(fig(S.flow_h(["Freeze inputs from the trace", "Rerun several times", "Swap one part", "Outcome flips?", "That part is the origin"],
                          aria="Isolation method"), "Isolation by swap. Non-determinism means one rerun proves little."))

    b.append(h2("4.2 Multi-agent and non-deterministic failures", "d4-2"))
    b.append(table(["Failure", "Evidence in traces", "Fix"], [
        ["Handoff loss", "Worker summary misses a field. Next agent guesses.", "Structured output contract, or one thread"],
        ["Echo or loop between agents", "Same messages repeat, cost climbs", "Max turns, goal condition, loop detection"],
        ["Grader collusion", "Grader passes everything", "Grader in its own context, with a rubric. Calibrate it (D5)."],
        ["Flaky outcome", "Pass rate swings between runs", "Measure pass rate over many runs, not one run"],
        ["Injected instruction followed", "Action matches text inside a tool result", "Deterministic control on the tool (D7)"],
    ], widths=["22%", "40%", "38%"]))
    b.append(p(tag("G") + tag("S")))

    b.append(h2("4.3 On-call alert triage with Claude Tag", "d4-3"))
    b.append(layers(
        "Claude diagnoses in the alert thread. A person approves any rollback in that thread.",
        "Claude Tag sits in the on-call channel with monitoring, paging, and code host connected. You send the standing job and the runbook once.",
        "The on-call engineer must learn fast if the alert is real and what changed. That reading of dashboards, logs, and deploys is the slow part. Rollback is risky, so a human approves.",
        "Invite with <code>/invite @Claude</code>. Ask <code>@Claude what can you access from this channel?</code> Send one message: who to mention, wait for approval before rollback, runbook link.",
        "Channel permissions decide if Claude runs the rollback step or writes it out for a person. After the fix, Claude opens a draft PR, not a merge."))
    b.append(fig(S.flow_rows(["Paging alert tags Claude", "Cause and fix posted in thread", "On-call engineer approves in thread",
                              "Claude runs rollback (if permitted)", "Claude confirms recovery", "Claude opens a draft PR"], per_row=3,
                             kinds=["accent", "base", "warn", "base", "base", "accent"], aria="Alert flow"),
                 "On-call flow from the course."))
    b.append(table(["Routine", "Behavior"], [
        ["Dashboard check on a schedule", "Compares with the last check. Posts only when something changed."],
        ["Monday on-call handoff", "Scheduled. Keep a time zone in the message."],
        ["List routines", "Ask Claude. Anyone in the channel can change or disable one by name."],
    ], widths=["35%", "65%"]))

    b.append(h2("4.4 Escalation triage", "d4-4"))
    b.append(ul([
        "Claude sets severity and owner on each escalation, in its thread, with or without a tag (Respond automatically on).",
        "It matches earlier tickets and tags the owning team.",
        "Only a P1 mentions a person, and only when your instructions say so.",
        "Claude drafts the customer reply. An agent reviews it and sends it from the support tool.",
        "To fix a severity or owner, reply in the thread. Claude keeps the correction for the channel when asked.",
        "With Respond automatically off, Claude replies only when tagged in a thread.",
    ]))
    b.append(p(tag("S")))

    b.append(h2("4.5 Postmortems and the learning loop", "d4-5"))
    b.append(layers(
        "Every incident leaves an eval, a monitoring check, and a blameless postmortem behind.",
        "Claude Cowork drafts the engineering postmortem and the customer review from your files. A person reviews and sends.",
        "Memory is wrong under stress. A timeline from evidence is not. One scapegoat line hides the real causal chain, so the same failure returns.",
        "Put the template, runbook, logs, and screenshots in one folder. Ask for a timestamped timeline, customer impact, root cause, contributing factors, and owners. State the tone: blameless.",
        "Keep root cause apart from contributing factors. Customer review: quantify impact as how many customers and for how long. Suspect deploys go in an internal appendix."))
    b.append(table(["Item", "Engineering postmortem", "Customer incident review"], [
        ["Plugin (optional)", "Engineering plugin, <code>/incident-response</code>", "Operations plugin, <code>/runbook</code> and <code>/status-report</code>. Save as <code>/incident-review</code>."],
        ["Inputs", "Template, runbook, logs, screenshots, incident channel", "Template, war-room export, ticket CSV"],
        ["Audience", "Engineers", "Customers. CSMs forward it."],
        ["Key asks", "Timeline from evidence, root cause apart from factors, owners", "Impact count and duration, direct quotes, remediation owners"],
        ["Schedule example", "Every weekday at 6pm, incidents resolved in last 24 hours", "Every weekday at 9am, #inc- channels resolved in last 24 hours"],
        ["Draft path", "Incidents/&lt;incident-id&gt;/incident-response-draft.md", "Support/Incidents/&lt;incident-id&gt;/customer-review.md"],
    ], widths=["18%", "41%", "41%"]))
    b.append(fig(S.flow_rows(["Detect (band or alert)", "Triage and mitigate (rollback first)", "Communicate (thread, status page)",
                              "Postmortem from evidence", "Regression eval added", "Monitoring coverage added"], per_row=3,
                             aria="Learning loop"), "The learning loop the exam guide asks for. Mitigate before you root-cause."))
    b.append(rules([
        ("users are hurt now", "mitigate first: rollback or feature off. Root-cause after."),
        ("a rollback is needed", "the on-call engineer approves in the thread"),
        ("the fix is ready", "Claude opens a draft PR through the review gate"),
        ("the fix ships", "the owning team adds an eval for the incident"),
        ("you write a postmortem", "build the timeline from evidence and ask Claude to flag uncertain points"),
        ("the review goes to customers", "keep suspect deploys in an internal appendix"),
    ]))
    b.append(traps([
        ("Claude rolls back once it finds the cause", "Only after the on-call engineer approves in the thread"),
        ("Admin settings do not matter", "Permissions decide if Claude runs the step or writes it out"),
        ("Dashboard routine posts each check", "Only when something changed"),
        ("Every escalation mentions a person", "Only P1, when instructions say so"),
        ("Claude sends the customer reply", "Claude drafts. An agent sends."),
        ("The plugin is required", "Optional. The prompt works alone."),
        ("Vague impact is fine", "Count of customers and duration"),
        ("Fix the bug, skip the eval", "Each production incident gets an eval"),
    ]))
    return sec("d4", "D4 Advanced debugging and incident response", "".join(b), weight="10%", kicker="Domain 4")

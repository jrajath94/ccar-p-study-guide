from kit import *
import svg as S


def sigma_svg():
    w, h = 680, 150
    body = []
    bands = [("mean", 0, "ok"), ("1σ: log only", 1, "base"), ("2σ: Claude diagnoses, read-only", 2, "warn"), ("3σ: PR or pre-approved runbook", 3, "stop")]
    for i, (name, k, kind) in enumerate(bands):
        y = 6 + (3 - i) * 34
        body.append(f'<rect x="150" y="{y}" width="520" height="32" fill="{S.FILL[kind]}" stroke="{S.LINE}" stroke-width="1"/>')
        body.append(S.label(160, y + 20, name, size=11.5, anchor="start", color=S.INK, weight=600))
    labels = ["above 3σ: about 1 in 740", "above 2σ: about 1 in 44", "above 1σ: about 1 in 6", "baseline: 30 days hourly"]
    for i, t in enumerate(labels):
        body.append(S.label(142, 6 + i * 34 + 20, t, size=10.5, anchor="end", color=S.MUTED, weight=500))
    return S.raw(w, h, "".join(body), "Control band tiers")


def d3():
    b = []
    b.append(objmap([
        ("Telemetry and instrumentation", "Trace agent loops and tool calls. Track token, cost, and cache metrics. Trace grounding and reasoning. Configure content capture under privacy rules such as ZDR.", "3.1, 3.2", "XSDG"),
        ("Production monitoring and alerting", "Define SLIs and SLOs. Design alerts and dashboards. Detect quality drift, regressions, and odd usage, also after a model update.", "3.3, 3.4", "XSG"),
        ("Trace analysis at scale", "Sample, aggregate, and group failures into cohorts to find systemic causes.", "3.5", "XG"),
    ]))

    b.append(h2("3.1 Three records, three questions", "d3-1"))
    b.append(layers(
        "What was said: Compliance API. Who did what and when: audit logs. How it runs: OpenTelemetry.",
        "Visibility is your record of what members did and what Claude produced. It has three pieces: the Compliance API, OpenTelemetry, and retention.",
        "You can answer questions about the past only from records you already kept. A gap before recording starts cannot be filled later. So set it up before members get access.",
        "Primary Owner enables the Compliance API. Route it to the security tool you already run and name a reviewer. Route OTel to your observability stack. Set retention to match your data policy.",
        "Audit logs hold metadata only, no prompts and no completions. Telemetry is not the content record. A record nobody reviews is not a control."))
    b.append(table(["Record", "Holds", "Use it when"], [
        ["Compliance API", "Conversation content, file content, activity feed events, audit log events. Covers chat, Cowork, Claude Code.", "You must know what was said or shared"],
        ["Audit logs", "Metadata: who did what and when, for admin and member actions", "You need actions, not content"],
        ["OpenTelemetry export", "Usage patterns and performance. Content only where opted in.", "You need operational health"],
        ["Full data export", "All data of the organization. A Primary Owner capability.", "Bulk, not case by case"],
    ], widths=["22%", "50%", "28%"]))
    b.append(fig(S.tree("What is the question?", [
        ("What was said or shared?", "Compliance API", "accent"),
        ("Who did what, when?", "Audit logs (metadata)", "base"),
        ("Is it running well?", "OpenTelemetry to your stack", "base"),
        ("Must content never reach Claude?", "Inference hooks: allow or deny before Claude answers", "warn"),
    ], aria="Which record"), "Match the record to the question. Retention deletes after the fact. An inference hook blocks at the door."))
    b.append(h3("Content capture and privacy"))
    b.append(table(["Surface", "Default", "Turn content on"], [
        ["Claude Code OTel", "Operational data", "Prompt logging is a documented opt-in"],
        ["Cowork export, current versions", "Metadata only. Prompts, responses, tool inputs off.", "Device policy <code>otlpContentCapture</code>"],
        ["Cowork export, older versions", "Can send content", "Set the policy to metadata only"],
        ["All metadata", "Always has member email addresses and connected folder paths", "Filter in your collector if required"],
    ], widths=["30%", "40%", "30%"]))
    b.append(table(["Retention fact", "Value"], [
        ["Default", "Kept until you or members delete it"],
        ["Shortest custom window", "30 days. There is no zero-retention option in this setting."],
        ["Scope", "Whole organization. A chat in a project follows the project window."],
        ["Activity feed events", "Six years, whatever the window"],
        ["Remote session transcripts", "Six years, unless a member deletes the session"],
        ["Local session transcripts", "Your finite window, else six years. With HIPAA readiness: 30 days from capture."],
        ["Shorter window later", "Erases history. Deleted content never comes back."],
        ["Full data separation", "An organization question, not a retention setting"],
    ], widths=["34%", "66%"]))
    b.append(p(tag("S")))
    b.append(note("gap", "The exam guide names zero-data-retention (ZDR) as a constraint on content capture. On the API, ZDR is an arrangement with Anthropic. "
                  "Some features are not ZDR eligible, for example the Message Batches API (29-day retention). Under ZDR, keep content out of your own traces too, "
                  "or capture only hashes, token counts, and IDs. Cache diagnostics fingerprints hold only hashes and token estimates. " + tag("D") + tag("G")))

    b.append(h2("3.2 What to instrument in an agent loop", "d3-2"))
    b.append(p("Treat one user task as one trace. Each model call and each tool call is a span inside it. The exam guide lists the signals. " + tag("X") + tag("G")))
    b.append(table(["Signal", "Field or method", "Why", "Src"], [
        ["Tokens per call", "<code>usage.input_tokens</code>, <code>output_tokens</code>", "Your bill is based on them", tag("S")],
        ["True input total", "<code>input_tokens + cache_read_input_tokens + cache_creation_input_tokens</code>", "input_tokens alone leaves out the cached prefix", tag("S") + tag("D")],
        ["Cache hit rate", "cache read share of the true total", "A drop means the prefix changed", tag("D")],
        ["Cache miss cause", "Cache diagnostics: send <code>diagnostics.previous_message_id</code>", "Says where two requests diverged: model, system, tools, or messages", tag("D")],
        ["Stop reason mix", "<code>stop_reason</code> counts per route", "A rise in refusal or max_tokens is a regression signal", tag("D") + tag("G")],
        ["Tool spans", "tool name, latency, is_error", "Find slow or failing tools", tag("G")],
        ["Grounding trace", "Citations or retrieved chunk IDs on each claim", "Trace an answer back to its source", tag("D") + tag("G")],
        ["Reasoning trace", "Summarized thinking blocks", "See why a step happened, without extraction prompts", tag("D")],
        ["Request ID", "Response request ID", "Support cases and joins across systems", tag("D")],
        ["Agent identity", "Service account or agent name on each action", "Separate agent actions from human actions", tag("S")],
    ], widths=["18%", "34%", "36%", "12%"]))
    b.append(note("rem", "Hook decisions go to the OpenTelemetry export with a timestamp and an allow or block verdict. That is the leading indicator for approval-gate wait time. " + tag("S")))

    b.append(h2("3.3 Closing the loop: control bands", "d3-3"))
    b.append(layers(
        "Detection is deterministic code. Claude acts only through gated routes, more at higher bands.",
        "Stage 6 (Maintain) lets a trigger start Claude with no person in the path. A confidence gate decides if output continues or goes to a human.",
        "Chance alone trips a 1σ band about four times a day. Paging on noise trains people to ignore pages. Tiers match the action to the evidence.",
        "Baseline: mean of the last 30 days of hourly readings (720 readings). Sigma is the standard deviation. Write tiers in version-controlled <code>bands.yaml</code>. Detection script is unit tested. No model in detection.",
        "1σ only logs. 2σ: Claude diagnoses read-only. 3σ: Claude opens a PR or runs a pre-approved runbook, nothing else. A drift rule counts as 2σ."))
    b.append(fig(sigma_svg(), "Response tiers and how often chance alone crosses each band, for bell-curve readings."))
    b.append(table(["Western Electric rule (1956 handbook)", "Tier"], [
        ["Four of the last five readings above 1σ", "Drift, counts as 2σ"],
        ["Eight readings in a row above the mean", "Drift, counts as 2σ"],
    ], widths=["70%", "30%"]))
    b.append(code("metric: ci_test_failure_rate\nbaseline: rolling_30d\nrules: western_electric\ntiers:\n  1sigma: { action: log }\n  2sigma: { action: diagnose, tools: \"Read,Grep,Bash(gh run view *)\" }\n  3sigma: { action: propose, routes: [pull_request, runbook:rollback-deploy] }"))
    b.append(note("ex", "Release 4f2c9e1 at 13:52 set CACHE_SECONDS from 60 to 0. claims-core allows 50 requests a second. At 14:00 the 5xx rate read 1.9% against a mean of 0.2%: tier 3σ. "
                  "The agent ran rollback-deploy at 14:02. Version 8c41d07 was live at 14:04. It wrote intent.md, and the fix left an eval behind. " + tag("S")))
    b.append(table(["Confidence gate", "What it is"], [
        ["Deterministic check", "A script decides pass or escalate"],
        ["Adversarial reviewing agent", "A second agent tries to find faults"],
    ], widths=["35%", "65%"]))

    b.append(h2("3.4 SLIs, SLOs, and drift for LLM systems", "d3-4"))
    b.append(p("The course teaches bands. The exam guide also names SLIs and SLOs. Use the standard definitions. " + tag("X") + tag("G")))
    b.append(table(["Term", "Meaning", "LLM example"], [
        ["SLI", "A measured indicator of service health", "Share of requests with end_turn under 8 s. Eval pass rate on sampled traffic."],
        ["SLO", "Target for an SLI over a window", "99% of requests end without error over 28 days"],
        ["Error budget", "1 minus SLO. The failure you may spend.", "Spend it on releases. Freeze when it is gone."],
        ["Quality drift", "Slow change in output quality", "Judge score trend, refusal rate trend, output length trend"],
        ["Behavioral regression", "A known-good behavior breaks", "A regression eval fails after a prompt or model change"],
        ["Anomalous usage", "Odd volume or pattern", "Token spike from one key, runaway agent loop, cost per task jump"],
    ], widths=["20%", "36%", "44%"]))
    b.append(rules([
        ("a model update ships", "compare the stop reason mix, output length, refusal rate, cost per task, and judge scores against the old baseline"),
        ("a signal crosses 1σ", "log it only"),
        ("a drift rule fires", "treat it as 2σ: diagnose read-only"),
        ("cost per task jumps but volume is flat", "check cache hit rate and cache diagnostics first"),
        ("an alert fires on noise often", "tune the band from dismissals, not by more pages"),
    ], src="SG"))

    b.append(h2("3.5 Trace analysis at scale", "d3-5"))
    b.append(layers(
        "One trace shows a symptom. A cohort shows the cause.",
        "At high volume you cannot read every trace. You sample, aggregate, and group failures that share a feature.",
        "A systemic issue, for example one tool version or one tenant config, spreads thin across many traces. Each trace looks like noise. Grouping makes the shared cause visible.",
        "Sample traces (keep all errors, sample successes). Tag each trace with model, prompt version, tool versions, tenant, and route. "
        "Group failures by these tags. Compare failure rate per group with the baseline.",
        "If an option says read more single traces, and another says group failures by a shared attribute, pick the cohort.", src="XG"))
    b.append(fig(S.flow_h(["Sample traces (all errors, some successes)", "Tag by model, prompt, tool, tenant", "Group failures into cohorts", "Compare rate with baseline", "Root cause, then eval"],
                          aria="Cohort analysis"), "Failure-cohort analysis. General method."))

    b.append(h2("3.6 Managing spend", "d3-6"))
    b.append(p("This course lesson also feeds D6 (cost). It is here because it is part of the Observability course. " + tag("S")))
    b.append(table(["Fact", "Value"], [
        ["Bill", "Per-member platform fee plus pooled token consumption. Consumption drives it, not headcount."],
        ["Sales-assisted billing", "Monthly in arrears"],
        ["Self-serve Enterprise", "Prepaid credits. Usage pauses when they run out."],
        ["Uncapped", "Means unlimited"],
        ["Default model", "Mid-range. The most capable model at high effort is the most expensive setup."],
        ["Skills vs projects", "A skill loads only when a task calls for it. Project context is present in each project conversation."],
        ["Scheduled Cowork tasks", "Keep consuming on cadence until deleted"],
        ["Analytics API", "Reads usage and cost"],
        ["Spend Limits API", "Sets per-member caps"],
        ["Review cadence", "Start monthly. Weekly or biweekly during rollout."],
    ], widths=["30%", "70%"]))
    b.append(rules([
        ("a cap increase request arrives", "question it before you approve"),
        ("the same group asks again", "decide if usage grows (adjust settings) or the cap is too low (re-base the cap)"),
        ("the top model runs routine work", "lower the default model for that role"),
    ]))
    b.append(traps([
        ("Audit logs show what was said", "Metadata only. Use the Compliance API."),
        ("Telemetry is the content record", "The Compliance API is"),
        ("Access key scope is fixed by role", "Scope is set per key at creation"),
        ("A late start has no gap", "Gaps cannot be filled later"),
        ("There is a zero-retention setting", "Shortest custom window is 30 days"),
        ("Telemetry metadata is harmless", "It holds emails and folder paths. Filter if required."),
        ("1σ is an incident", "1σ only logs"),
        ("3σ lets Claude act freely", "PR or pre-approved runbook only"),
        ("A model decides detection", "Detection is deterministic"),
        ("Claude Tag runs in Teams", "Public beta in Slack. Teams is only an incident source."),
        ("Analytics API sets caps", "Spend Limits API sets caps"),
    ]))
    return sec("d3", "D3 Observability and production monitoring", "".join(b), weight="12%", kicker="Domain 3")

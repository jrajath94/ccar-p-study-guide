from kit import *
import svg as S


def timeline_svg():
    w, h = 680, 120
    body = []
    scale = 600 / 20.0
    body.append(S.label(4, 22, "One at a time", size=11, anchor="start", color=S.INK))
    x = 110
    for name, d in [("project", 6.5), ("weather", 7.0), ("permit", 6.4)]:
        ww = d * scale * 0.88
        body.append(S.box(x, 8, ww, 24, name, "warn", size=10))
        x += ww
    body.append(S.label(x + 6, 24, "19.9 s", size=11, anchor="start", color=S.INK, weight=700))
    body.append(S.label(4, 72, "Parallel", size=11, anchor="start", color=S.INK))
    for i, name in enumerate(["project", "weather", "permit"]):
        body.append(S.box(110, 52 + i * 0 , 10.8 * scale * 0.88, 24, "all three overlap in threads", "ok", size=10))
        break
    body.append(S.label(110 + 10.8 * scale * 0.88 + 6, 68, "10.8 s", size=11, anchor="start", color=S.INK, weight=700))
    body.append(S.label(110, 108, "Course demo: three independent lookups. Bars are to scale.", size=10, anchor="start", color=S.MUTED, weight=500))
    return S.raw(w, h, "".join(body), "Parallel tool timing")


def d6():
    b = []
    b.append(objmap([
        ("Cost architecture at scale", "Model and forecast cost. Route and cascade across the Claude family. Cache and diagnose the cache. Choose batch or real time. Enforce per-tenant budgets.", "6.1 to 6.4", "XSDG"),
        ("Latency engineering", "Tell time to first token from total latency. Apply streaming, parallel tools, cache checkpoints, and effort tuning.", "6.5", "XSD"),
    ]))

    b.append(h2("6.1 Pick the cheapest model you would ship", "d6-1"))
    b.append(layers(
        "Run a 20 to 30 example eval, start at the small model, and step up only when quality fails.",
        "Four tiers: Fable, Opus, Sonnet, Haiku. Set with the <code>model</code> parameter. Route each task type to its own model inside one endpoint.",
        "Bigger costs more and runs slower. Smaller can fail on hard work. Only an eval on your real workload shows where the line is for you.",
        "Make 20 or 30 real examples. Run Haiku. If quality holds, stop. Else Sonnet. Use Opus only where needed. Fable only where its extra cost is worth it.",
        "The smartest model is not the safe default. It is the most expensive."))
    b.append(fig(S.flow_h(["Eval: 20 to 30 real examples", "Haiku", "Sonnet", "Opus", "Fable (only where worth it)"],
                          kinds=["accent", "ok", "base", "warn", "stop"], aria="Model ladder"),
                 "The model ladder. Step right only when the eval fails."))
    b.append(table(["Tier", "Course ID", "Docs ID, Dec 2 2026", "Docs price in / out per MTok"], [
        ["Fable", "claude-fable-5-1", "claude-fable-5-2", "$8 / $40"],
        ["Opus", "claude-opus-5-5", "claude-opus-5-5", "$4 / $20"],
        ["Sonnet", "claude-sonnet-5", "claude-sonnet-5-5", "$2 / $10"],
        ["Haiku", "claude-haiku-4-5", "claude-haiku-5-5", "from $0.10 / from $0.50"],
    ], widths=["14%", "26%", "28%", "32%"]))
    b.append(p(tag("S") + tag("D") + " All current models list a 1M token context window and 128K max output in the docs."))
    b.append(note("ex", "Routing in one app from the course: every file is classified with Haiku, client updates are drafted with Sonnet, only RFP responses use Opus. " + tag("S")))
    b.append(h3("Cascades"))
    b.append(p("A cascade sends a request to a small model first and escalates on low confidence or a failed check. "
               "It cuts cost when most traffic is easy. It adds latency on the escalated share. Measure both. " + tag("X") + tag("G")))

    b.append(h2("6.2 Effort and thinking", "d6-2"))
    b.append(layers(
        "Effort sets how hard the model works, not what it knows. Start at the default and move one level at a time.",
        "Levels: low, medium, high, xhigh, max. Thinking on newer models is adaptive. Effort controls its depth.",
        "Too little effort stops early with unfinished work. Too much wastes tokens and time. A model knows only what it learned, so effort cannot add facts.",
        "Stopped early: up one level. Overthinks: down one level. Still wrong at max: up one model. After a model change: back to the default.",
        "On Opus 5 thinking is adaptive and on by default, with no token budget. Effort goes inside <code>output_config</code>. Thinking text stays hidden unless <code>display: summarized</code>."))
    b.append(code('thinking = {"type": "adaptive", "display": "summarized"},\noutput_config = {"effort": "high"},'))
    b.append(table(["Set effort with", "Scope"], [
        ["<code>--effort</code> flag", "This session only"],
        ["<code>/effort</code>, <code>/model</code> slider, settings <code>effortLevel</code>, <code>CLAUDE_CODE_EFFORT_LEVEL</code>", "This and future sessions"],
        ["Skill or subagent frontmatter", "While that skill or subagent runs"],
        ["Max", "Session only, unless set by the environment variable"],
        ["Organization cap", "Levels above the cap run at the cap"],
    ], widths=["62%", "38%"]))
    b.append(table(["Use thinking for", "Skip thinking for"], [
        ["Math and multi-step logic", "Simple classification"],
        ["Code debugging", "Extraction"],
        ["Regulatory analysis, trade-offs", "Boilerplate"],
    ], widths=["50%", "50%"]))
    b.append(note("watch", "Docs default effort differs by model on Dec 2 2026: high on Fable 5.2 and Sonnet 5.5, medium on Opus 5.5 and Haiku 5.5. The course says high is the default thinking effort for its Opus 5 example. Ultracode is a session-only setting that runs at xhigh, not an effort level. " + tag("D") + tag("S")))

    b.append(h2("6.3 Tool-heavy cost: caching and programmatic calling", "d6-3"))
    b.append(layers(
        "Every request re-sends everything. Cache the stable prefix first. Then move independent lookups into a script.",
        "Old tool results ride along on every later request, so cost grows with each call.",
        "Input tokens at request 1 were 606. At request 37 they were 47,905. The same tool definitions and results were billed again and again.",
        "Caching: put <code>cache_control: {type: ephemeral}</code> on the last tool. Programmatic tool calling: add the code execution tool (<code>code_execution_20260120</code> or later), mark tools with <code>allowed_callers</code>, send the container ID back, describe each result shape.",
        "Programmatic calling helps only when calls do not depend on each other. It does not support strict tools, disable_parallel_tool_use, forced tool_choice from the script, or Haiku 4.5 (as of October 2026)."))
    b.append(table(["Run (40 engineers, utilization question)", "Requests", "Tool calls", "Input tokens", "Cost"], [
        ["Classic loop", "42", "41", "1,124,799", "$2.29"],
        ["Programmatic tool calling", "3", "41", "28,486", "$0.0667"],
    ], widths=["34%", "13%", "13%", "20%", "20%"]))
    b.append(table(["Cache fact (course, Sonnet 5)", "Value"], [
        ["Read", "A tenth of the base input price"],
        ["Write, 5 minute TTL", "1.25 times base input"],
        ["Write, 1 hour TTL (<code>\"ttl\": \"1h\"</code>)", "Twice base input"],
        ["Default lifetime", "5 minutes, renewed free on each use"],
        ["Minimum prefix", "1,024 tokens. Shorter is not cached, with no error."],
        ["Any tool change", "Loses the whole cache"],
        ["True input total", "input_tokens + cache_read_input_tokens + cache_creation_input_tokens"],
        ["Eight-question test, 14 tools (3,305 tokens)", "Input cost $0.0554 to $0.0154"],
    ], widths=["48%", "52%"]))
    b.append(p(tag("S")))
    b.append(note("watch", "Docs on Dec 2 2026: cache reads cost 10 percent of base input in general, 2.5 percent on Fable 5.2 and 5.1, and 5 percent on Opus 5.5 and Sonnet 5.5. "
                  "Prefix order is tools, then system, then messages. Up to 4 breakpoints. Automatic caching uses one breakpoint slot and is not on Bedrock bedrock-runtime. " + tag("D")))
    b.append(fig(S.flow_h(["tools", "system", "messages (stable part)", "cache_control breakpoint", "new turn (not cached)"],
                          kinds=["accent", "accent", "accent", "ok", "gray"], aria="Cache prefix"),
                 "A change to any block left of the breakpoint invalidates the cache from that point on."))
    b.append(rules([
        ("the same tools repeat in every request", "add cache_control to the last tool"),
        ("requests are more than five minutes apart", "use ttl 1h"),
        ("the cache hit rate drops", "use cache diagnostics to find where the prefix changed"),
        ("you must add an instruction mid-conversation", "append a system message, do not edit the top-level system field"),
        ("tool calls are independent lookups", "test programmatic tool calling"),
        ("each call needs the last result", "keep the classic loop"),
        ("the work can wait", "use the Message Batches API at 50 percent off"),
    ], src="SD"))

    b.append(h2("6.4 Fleet cost model and tenant budgets", "d6-4"))
    b.append(p("Cost per month is roughly requests times tokens per request times price per token, by model. Each factor has a lever. " + tag("G")))
    b.append(table(["Factor", "Lever", "Src"], [
        ["Requests", "Cache answers, merge calls, programmatic tool calling", tag("S") + tag("G")],
        ["Input tokens", "Just-in-time context, caching, context editing, tool search", tag("S") + tag("D")],
        ["Output tokens", "Ask for shorter answers, set max_tokens, lower effort", tag("D") + tag("S")],
        ["Price per token", "Model routing, batch at 50 percent", tag("S") + tag("D")],
        ["Per-tenant control", "Workspaces with their own limits, gateway quotas, per-member caps (Spend Limits API) in Claude apps", tag("D") + tag("S")],
        ["Forecast", "Trend of tokens per task times expected volume. Review on a cadence.", tag("S") + tag("G")],
    ], widths=["22%", "66%", "12%"]))

    b.append(h2("6.5 Latency engineering", "d6-5"))
    b.append(layers(
        "Know which latency you must cut: time to first token, or total time.",
        "Time to first token (TTFT) is the wait before the first token appears. Total latency is the time to the full response.",
        "A user who sees progress tolerates a longer total. A batch job cares only about total. So streaming fixes perceived latency, and parallel tools and smaller models fix total.",
        "Stream with <code>client.messages.stream</code>. Show the tool name from <code>content_block_start</code>. Run independent tools in threads. Cache the prefix. Lower effort. Pick a faster model. Shorten prompts and outputs.",
        "At <code>content_block_start</code> the tool input is empty. It arrives in <code>input_json_delta</code> pieces. Call <code>stream.get_final_message()</code> at the end, and the rest of the loop stays the same.", src="SD"))
    b.append(fig(timeline_svg(), "Parallel tool calls cut total latency from 19.9 s to 10.8 s in the course demo."))
    b.append(table(["Lever", "Cuts TTFT", "Cuts total", "Src"], [
        ["Streaming", "Perceived, yes", "No", tag("D") + tag("S")],
        ["Parallel independent tools", "No", "Yes", tag("S")],
        ["Prompt caching", "Yes", "Yes", tag("D")],
        ["Lower effort", "Often", "Yes", tag("S") + tag("D")],
        ["Faster model", "Yes", "Yes", tag("D")],
        ["Shorter output, max_tokens", "No", "Yes", tag("D")],
    ], widths=["40%", "20%", "20%", "20%"]))
    b.append(rules([
        ("Claude returns several tool_use blocks", "run every one and return one tool_result each, all in one user message"),
        ("a tool fails", "send the error back with is_error true, keep the loop alive"),
        ("tools change data or depend on order", "run them one after another"),
        ("the user stares at a spinner", "stream and show a status line from the tool name"),
    ]))
    b.append(traps([
        ("Smartest model by default", "Start at Haiku, step up on failure"),
        ("Fable for every hard task", "Only where its extra cost pays"),
        ("Max effort to be safe", "Start at default"),
        ("Effort adds knowledge", "Effort sets work, the model sets knowledge"),
        ("Set a thinking budget on Opus 5", "Adaptive, no budget. Use effort."),
        ("Caching always saves", "Prefix under 1,024 tokens on Sonnet 5 is not cached"),
        ("input_tokens is the total", "Add cache read and creation tokens"),
        ("One message per tool result", "All results in one user message"),
        ("Read tool input at block start", "It is empty until deltas arrive"),
    ]))
    return sec("d6", "D6 Cost and latency optimization at scale", "".join(b), weight="8%", kicker="Domain 6")

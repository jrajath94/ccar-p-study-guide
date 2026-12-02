from kit import *
import svg as S


def d2():
    b = []
    b.append(objmap([
        ("Reliability engineering", "Design retry and backoff, circuit breakers, graceful degradation, and model, region, and platform fallback. Tell rate limits, refusals, and context stops apart. Respect feature parity across platforms.", "2.1, 2.2", "XDG"),
        ("Scale and throughput", "Find the binding limit: requests, token throughput, or batch economics. Design queues, backpressure, batch pipelines, tenant quotas.", "2.3", "XDG"),
        ("Production MCP and change management", "Run remote MCP with auth. Version tools and schemas. Test migrations. Keep config parity. Version prompts. Roll out in steps with rollback.", "2.4, 2.5", "XSDG"),
        ("Retrieval and grounding", "Choose agentic search or RAG. Chunk, embed, use hybrid search and reranking. Cite sources. Declare uncertainty. Diagnose failures by stage.", "2.6, 2.7", "XSDG"),
    ]))

    b.append(h2("2.1 Every response tells you how it ended", "d2-1"))
    b.append(layers(
        "Branch on how the request ended. Each failure class needs its own path.",
        "A request ends in one of two ways. It fails with an HTTP error, or it succeeds with a <code>stop_reason</code>. A refusal and a length stop are successes at the HTTP level.",
        "A retry helps only when the cause is temporary. A rate limit clears with time. A length stop repeats if you send the same budget. "
        "A refusal repeats on the same model at extra cost. So one undifferentiated retry path wastes money and fixes nothing. This is official sample item 1.",
        "Read the HTTP status and <code>error.type</code> first. Then read <code>stop_reason</code> on a 200. Route each value to its handler.",
        "If an option says retry harder for every failure, reject it. If an option branches on the stop condition, prefer it.", src="XD"))
    b.append(table(["Signal", "Meaning", "Right action"], [
        ["429 <code>rate_limit_error</code>", "Rate limit, ramp limit, or spend cap", "Honor <code>retry-after</code>. Back off with jitter. A spend-cap 429 has no retry-after and keeps failing until access resumes."],
        ["429 with <code>ramp_limit_exceeded</code>", "Usage grew too fast, even under ITPM and OTPM", "Ramp traffic up slowly. Smooth bursts."],
        ["529 <code>overloaded_error</code>", "API overloaded across all users", "Back off and retry. Consider a fallback model or platform."],
        ["500 <code>api_error</code>", "Internal error", "Retry unless <code>x-should-retry</code> is false. Keep the request ID."],
        ["504 or <code>timeout_error</code>", "Request timed out", "Use streaming for long requests."],
        ["400 <code>invalid_request_error</code>", "Bad request, or your own spend limit reached", "Do not retry unchanged. Fix the request."],
        ["401, 403", "Credential or permission", "Do not retry. Fix credentials or scope."],
        ["413 <code>request_too_large</code>", "Over the byte limit", "Shrink the request"],
        ["200, <code>end_turn</code>", "Natural finish", "Use the response"],
        ["200, <code>max_tokens</code>", "Hit your output budget", "Raise <code>max_tokens</code> or continue. A cut tool_use block needs a retry with more tokens."],
        ["200, <code>tool_use</code>", "Claude calls a tool", "Run every tool and return every result"],
        ["200, <code>pause_turn</code>", "Server tool loop hit its iteration limit (default 10)", "Send the assistant content back with the same tools"],
        ["200, <code>refusal</code>", "A safety classifier declined", "Read <code>stop_details.category</code>. Use a fallback path. Discard partial output."],
        ["200, <code>model_context_window_exceeded</code>", "Response filled the context window", "Treat as truncated. Compact or trim."],
        ["200, <code>stop_sequence</code>", "Your stop sequence fired", "Read <code>stop_sequence</code>"],
    ], widths=["30%", "30%", "40%"]))
    b.append(p(tag("D")))
    b.append(fig(S.tree("Request ended. Which class?", [
        ("429, 529, 5xx", "Temporary. Back off with jitter, honor retry-after, cap attempts.", "ok"),
        ("max_tokens", "Budget. Raise the output budget or continue. Do not resend the same.", "warn"),
        ("refusal", "Policy. Route to the safety path or a fallback model.", "warn"),
        ("400, 401, 403", "Permanent. Fix the request. Never retry unchanged.", "stop"),
    ], aria="Failure classes"), "The branch that official sample item 1 rewards."))
    b.append(h3("SDK retry facts"))
    b.append(ul([
        "The SDK retries a failed request up to two times by default (three attempts). <code>max_retries</code> changes it. 0 turns it off.",
        "It follows <code>x-should-retry</code> when present. Otherwise it retries connection errors, timeouts, 408, 409, 429, and 500 and above.",
        "It waits for <code>retry-after</code> when present. Otherwise it uses exponential backoff from 0.5 to 8 seconds.",
        "It does not retry an error inside a stream. A stream error arrives after the HTTP 200 as an error event.",
    ]))
    b.append(p(tag("D")))
    b.append(h3("Refusals and fallback"))
    b.append(p("Newer models (Fable 5.x, Opus 5 and 5.5, Sonnet 5.5, Haiku 5.5) include safety classifiers. A refusal is a normal 200 with <code>stop_reason: refusal</code>. "
               "<code>stop_details.category</code> names the area: <code>cyber</code>, <code>bio</code>, <code>frontier_llm</code>, <code>reasoning_extraction</code>, or <code>general_harms</code>. " + tag("D")))
    b.append(table(["Fallback approach", "Use when", "Note"], [
        ["Server-side fallback, <code>fallbacks: \"default\"</code> (beta)", "Claude API or Google Cloud (Anthropic managed)", "The API retries on the recommended model for the category"],
        ["SDK middleware", "Any platform with an Anthropic SDK", "Configure once. Applies fallback credit."],
        ["Manual retry plus fallback credit", "Raw HTTP or custom logic", "Fallback credit avoids paying the prompt cache twice"],
    ], widths=["36%", "34%", "30%"]))
    b.append(note("watch", "A <code>reasoning_extraction</code> refusal comes from a prompt that asks for reasoning in the output, for example a scratchpad tag or a reasoning JSON field. "
                  "It has no recommended fallback. Change the prompt. Use adaptive thinking with <code>display: summarized</code> instead. " + tag("D")))

    b.append(h2("2.2 Resilience patterns", "d2-2"))
    b.append(p("The exam guide names these patterns. The Claude docs give the error signals. The patterns themselves are standard engineering. " + tag("X") + " " + tag("G")))
    b.append(table(["Pattern", "First principle", "Claude-specific detail"], [
        ["Exponential backoff with jitter", "Retries at the same moment cause a new spike. Random spread smooths load.", "Honor retry-after first. SDK range 0.5 to 8 s."],
        ["Retry budget", "Unlimited retries multiply load during an outage.", "Cap attempts. Count retries as a metric."],
        ["Circuit breaker", "Stop calls to a failing dependency, then test it with a few calls before full traffic.", "Open on a run of 529 or 5xx. Half-open with probes."],
        ["Graceful degradation", "A smaller answer beats no answer.", "Cheaper model, cached answer, or a clear message"],
        ["Model fallback", "A second model covers a failure on the first.", "Use for refusals and overload. Watch cost and output change."],
        ["Region or platform fallback", "One provider outage should not stop you.", "Claude API, Bedrock, Google Cloud, Foundry. Check feature parity first."],
        ["Idempotency", "A retry must not repeat a side effect.", "Tools that write need an idempotency key"],
    ], widths=["22%", "42%", "36%"]))
    b.append(fig(S.flow_h(["Closed: traffic flows", "Failure rate crosses limit", "Open: fail fast, degrade", "Half-open: few probe calls", "Closed again if probes pass"],
                          kinds=["ok", "warn", "stop", "base", "ok"], aria="Circuit breaker"),
                 "Circuit breaker states. General pattern, not a Claude feature."))
    b.append(note("watch", "Feature parity is not equal across platforms. The course says web search is not on every cloud platform. "
                  "The docs say programmatic tool calling runs on the Claude API, Claude Platform on AWS, and Microsoft Foundry deployments hosted on Anthropic. "
                  "Automatic prompt caching returns 400 on Amazon Bedrock bedrock-runtime. Check parity before you fail over. " + tag("S") + tag("D")))

    b.append(h2("2.3 Scale and throughput", "d2-3"))
    b.append(layers(
        "Find the binding constraint first: requests per minute, input tokens per minute, output tokens per minute, or the ramp. Then fix that one.",
        "Messages API limits are RPM, ITPM, and OTPM for each model class. The API uses a token bucket, so capacity refills all the time.",
        "A bucket allows short bursts but not a sustained rate above the refill. A 60 RPM limit can act like 1 request per second. So bursts trip limits early. "
        "Queues and backpressure turn bursts into a steady flow.",
        "Cache stable prefixes: cached reads do not count toward ITPM. Use the Message Batches API for work that can wait. Put a queue in front of the API with per-tenant quotas.",
        "If the item says limits trip under the average rate, the cause is bursts or the ramp limit. If it says cost dominates and latency does not matter, pick batch.", src="DG"))
    b.append(table(["Fact", "Value", "Src"], [
        ["Rate limit algorithm", "Token bucket, continuous refill", tag("D")],
        ["Cache-aware ITPM", "Only <code>input_tokens</code> and <code>cache_creation_input_tokens</code> count. Cache reads do not.", tag("D")],
        ["Example", "2,000,000 ITPM and 80% cache hit rate gives about 10,000,000 total input tokens a minute", tag("D")],
        ["OTPM", "Counts real output only. <code>max_tokens</code> does not count against OTPM.", tag("D")],
        ["Ramp limit", "Caps how fast usage grows. Error code <code>ramp_limit_exceeded</code>. Batches are not subject to it.", tag("D")],
        ["Batch discount", "50 percent of standard prices", tag("D")],
        ["Batch size", "100,000 requests or 256 MB, whichever comes first", tag("D")],
        ["Batch timing", "Most finish within 1 hour. Expire if not done in 24 hours.", tag("D")],
        ["Batch results", "Available for 29 days. Not ZDR eligible.", tag("D")],
        ["Workspace limits", "You can set your own limits per workspace", tag("D")],
    ], widths=["26%", "62%", "12%"]))
    b.append(fig(S.flow_h(["Tenants send work", "Admission with per-tenant quota", "Queue (backpressure when full)", "Workers within RPM, ITPM, OTPM", "Batch API for deferred work"],
                          aria="Throughput design"),
                 "Throughput design. Admission control protects shared capacity from one noisy tenant."))
    b.append(rules([
        ("the job can wait up to 24 hours", "use the Message Batches API for half price"),
        ("users wait on the answer", "use the real-time API with streaming"),
        ("ITPM is the binding limit and prefixes repeat", "cache the prefix. Cached reads do not count."),
        ("429 comes after a sudden traffic jump", "suspect the ramp limit. Ramp up slowly."),
        ("one tenant starves others", "add per-tenant quotas and isolation in your queue, and workspace limits"),
        ("a 429 has no retry-after", "suspect the spend cap. Retrying will not help."),
    ], src="DG"))

    b.append(h2("2.4 Production MCP", "d2-4"))
    b.append(layers(
        "Use the provider's MCP server. Turn every tool off, then turn on only what the job needs.",
        "MCP connects Claude to third-party services. The provider publishes and maintains the server, so an API change does not break you.",
        "Custom wrappers break when an API changes and you pay to maintain them. MCP moves that work to the provider. "
        "But every enabled tool is attack surface and context cost, so scope it.",
        "API: declare the server in <code>mcp_servers</code> (type, url, name, optional authorization_token). Add an <code>mcp_toolset</code> entry in <code>tools</code>. Send the beta header <code>mcp-client-2025-11-20</code>. "
        "Claude Code: declare servers in <code>.mcp.json</code>.",
        "The default toolset enables all tools. Set <code>default_config</code> enabled False, then enable each tool in <code>configs</code>.", src="SD"))
    b.append(table(["Feature", "Job", "Who maintains it"], [
        ["Tools", "Your internal systems: database, tracker, private APIs", "You"],
        ["Skills", "Your procedures: templates, checklists", "You, as instructions"],
        ["MCP", "Third-party services", "The provider"],
    ], widths=["20%", "55%", "25%"]))
    b.append(code('tools = [{\n  "type": "mcp_toolset",\n  "mcp_server_name": "slack",\n  "default_config": {"enabled": False},\n  "configs": {\n    "search_messages": {"enabled": True},\n    "list_channels": {"enabled": True}\n  }\n}]'))
    b.append(p("Result: Claude can search and list. It cannot post or delete. " + tag("S")))
    b.append(h3("One MCP server per environment"))
    b.append(p("An allowlist rule names the server and the tool. It does not name the arguments. So one server for all environments cannot tell staging from production. "
               "The course uses <code>deploy-dev</code>, <code>deploy-staging</code>, and <code>deploy-prod</code>, each with <code>release</code>, <code>status</code>, and <code>rollback</code>. " + tag("S")))
    b.append(table(["Concern", "Production practice", "Src"], [
        ["Auth", "Token in an environment variable, for example <code>Bearer ${DEPLOY_PROD_TOKEN}</code>. Each job holds only its own environment token.", tag("S")],
        ["Allowlist", "Pre-approve tools by name, for example <code>mcp__deploy-staging__release</code>", tag("S")],
        ["Org control", "<code>allowManagedMcpServersOnly</code> makes the tool surface an allowlist owned by the platform team", tag("S")],
        ["Tool and schema versioning", "Treat a tool schema change as an API change. Version it. Run the tool-pick eval before and after.", tag("G")],
        ["Config parity", "Keep the same servers and settings across platforms and machines. In CI, <code>--bare</code> gives the same setup everywhere.", tag("S") + tag("G")],
        ["Gateway or routing", "A gateway in front of models and MCP servers centralizes auth, quotas, logging, and routing", tag("X") + tag("G")],
    ], widths=["22%", "66%", "12%"]))

    b.append(h2("2.5 Change management: CI/CD with Claude", "d2-5"))
    b.append(layers(
        "The agent may act up to the production gate. It cannot pass the gate.",
        "Claude runs in the pipeline for judgment steps, in a sandbox, with deployment exposed as MCP tools. Gates differ per environment.",
        "Pipelines run fixed scripts. Judgment steps (triage a flaky test, write a changelog, find why a build broke) waited for a human. "
        "Rollback was a runbook a human followed under pressure. Automation is safe only after the gates exist.",
        "Build up in this order: read-only judgment steps with <code>claude -p</code>, write steps behind gates as pull requests, sandboxed jobs with short-lived scoped tokens, "
        "deployment tools through MCP, autonomy tiers per environment, rehearsed rollback in staging.",
        "Production fails closed: if the hook fails to run, the release is denied. <code>dontAsk</code> denies anything that would prompt. Rollback stays on the allowlist because it is a pre-approved runbook."))
    b.append(fig(S.flow_rows(["Read-only judgment steps (claude -p)", "Write steps as PRs behind branch protection", "Sandboxed jobs, short-lived scoped tokens",
                              "Deploy, status, rollback as MCP tools", "Autonomy tiers by environment", "Rehearsed single-command rollback"], per_row=3,
                             aria="CI/CD build-up order"), "The course build-up order. Prerequisites: AI in the PR review loop and hooks as approval gates."))
    b.append(table(["Environment", "Allowlist", "Release decision", "Approver"], [
        ["Dev", "release, status, rollback", "Hook allows", "Nobody"],
        ["Staging", "release, status, rollback", "Hook asks, or allows from the pipeline on main", "Engineer, or the approved merge"],
        ["Production", "status, rollback", "Denied unless the hook allows. Hook failure denies.", "Release manager through the change ticket"],
    ], widths=["16%", "24%", "34%", "26%"]))
    b.append(note("ex", "Staging job: on push to main, release the commit, call <code>status</code> (it waits until five minutes after the release and returns 5xx rate per endpoint), "
                  "and roll back if any endpoint is over 1 percent. Flags: <code>--allowedTools</code> with the three staging tools and <code>--permission-mode dontAsk</code>. " + tag("S")))
    b.append(table(["Measure", "Type"], [
        ["Share of pipeline failures triaged without paging a human", "Leading"],
        ["DORA measures from CI and deploy tools", "Lagging"],
    ], widths=["70%", "30%"]))
    b.append(h3("Model migration and prompt versioning"))
    b.append(ol([
        "Pin the model ID. Current IDs are pinned snapshots, also the dateless ones. " + tag("D"),
        "Keep prompts, skills, CLAUDE.md, and hooks in version control. Treat a change as a release. " + tag("S"),
        "Run the eval suite on the new model or prompt before merge. Gate on the pass rate. " + tag("S"),
        "Roll out to a small share of traffic. Watch quality, refusals, latency, and cost against the baseline. " + tag("G"),
        "Keep a single-command rollback to the old model ID or prompt version. " + tag("S") + tag("G"),
    ]))
    b.append(note("watch", "After a model update, a new refusal class, shorter outputs, or a new cost profile can appear. Official sample item 1 starts there. "
                  "Effort defaults also differ by model: when you change models, start effort again at the default. " + tag("X") + tag("S")))

    b.append(h2("2.6 Grounding with web search", "d2-6"))
    b.append(layers(
        "Web search is a server tool. Add one entry. Anthropic runs it. You write no handler and send no tool result.",
        "It lets Claude look up facts newer than its training, during the request.",
        "Claude has no facts after its training cutoff. When a wrong reference carries liability, each one needs a check against an official source.",
        "Add <code>{type: web_search_20260209, name: web_search}</code> to tools. Limit sites with <code>allowed_domains</code> as bare domains. Join every text block. "
        "Read sources from <code>web_search_tool_result</code> blocks (title and url).",
        "On <code>pause_turn</code>, send the content back with the same tools. Dynamic filtering is on by default on Claude 4.6 and later. Each search is billed on top of tokens. Not every cloud platform has it."))
    b.append(note("ex", "Meridian checks four Canadian engineering standards against csagroup.org, cwbgroup.org, ontario.ca, and canada.ca. "
                  "Two check out, one is right except its subclause number, one is wrong. Demo on <code>claude-sonnet-5</code>, recorded September 2026. " + tag("S")))

    b.append(h2("2.7 Retrieval at scale: agentic search or RAG", "d2-7"))
    b.append(p("The Skilljar path does not teach RAG internals. The exam guide lists them. This section gives the first principles and marks the source. " + tag("X") + tag("G")))
    b.append(table(["Choice", "Pick it when", "Cost"], [
        ["Agentic search (Claude calls search tools in a loop)", "Questions vary. Corpus changes often. Exact match terms matter, for example code or IDs.", "More tokens and latency per answer"],
        ["RAG (retrieve top chunks, then one call)", "Large stable corpus. High volume. Tight latency.", "Index build and upkeep. Chunk quality limits answers."],
        ["Hybrid search (keyword plus vector)", "Queries mix exact terms and meaning", "Two indexes, a merge step"],
        ["Reranking", "Top-k has the answer but not at the top", "One more model call. Better precision."],
    ], widths=["32%", "44%", "24%"]))
    b.append(fig(S.flow_h(["Ingest and chunk", "Embed and index", "Retrieve (keyword, vector, hybrid)", "Rerank", "Generate with citations"],
                          aria="RAG stages"), "Diagnose a bad answer stage by stage, from the left. The first stage that drops the fact is the origin."))
    b.append(table(["Symptom", "Stage at fault", "Check"], [
        ["Fact is not in the index", "Ingest or chunk", "Search the index for the source text"],
        ["Fact split across two chunks", "Chunking", "Chunk size and overlap"],
        ["Fact in the index but not in top-k", "Retrieval or embedding", "Recall at k. Try hybrid search."],
        ["Fact in top-k but low", "Ranking", "Add a reranker"],
        ["Fact in context but answer wrong", "Generation", "Quote first, cite, allow I do not know"],
    ], widths=["34%", "26%", "40%"]))
    b.append(h3("Grounding practices from the docs"))
    b.append(ul([
        "Allow Claude to say I do not know. This can sharply reduce false information. " + tag("D"),
        "For long documents (over 20k tokens), ask for word-for-word quotes first, then the answer from the quotes. " + tag("D"),
        "Verify with citations. If Claude cannot find a supporting quote, it retracts the claim. " + tag("D"),
        "Citations API: set <code>citations.enabled=true</code> on each document. <code>cited_text</code> does not count toward output tokens, and pointers are always valid. " + tag("D"),
        "Search result content blocks give RAG results natural citations. " + tag("D"),
        "Anthropic does not offer its own embedding model. The docs point to Voyage AI as one provider. " + tag("D"),
    ]))
    b.append(traps([
        ("Retry every failure the same way", "Branch on the class: rate limit, length, refusal, permanent error"),
        ("A refusal is an HTTP error", "It is a 200 with stop_reason refusal"),
        ("Writing a handler for web search", "Server tool. One entry. No tool_result."),
        ("https:// in allowed_domains", "Bare domains. Subdomains included."),
        ("pause_turn is the final answer", "Send content back with the same tools"),
        ("One MCP server for all environments", "One per environment so the allowlist tells them apart"),
        ("dontAsk allows everything", "It denies anything that would prompt"),
        ("A failed production hook lets release through", "Production fails closed"),
        ("DORA is the leading indicator", "Triage share is leading. DORA is lagging."),
        ("Fail over to any platform", "Check feature parity first"),
    ], src="SD"))
    return sec("d2", "D2 Production integration, reliability, and knowledge grounding", "".join(b), weight="20%", kicker="Domain 2")

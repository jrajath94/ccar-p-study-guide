# CCAR-P practice lessons: revision notes

```{=html}
<style>
body{font-size:10pt;line-height:1.45;max-width:980px}
table{font-size:8.6pt;line-height:1.32;margin:6px 0 10px}
th,td{padding:3px 5px !important}
h2{margin:18px 0 8px} h3{margin:14px 0 6px}
table td:last-child{text-align:center}
</style>
```

::: meta
Reader: Rajju, CCAR-P exam. Use: one pass after the 2-hour notes. Source: 1349 practice questions (11 uploaded exams, the question bank, the practice test). 1954 lessons, merged into 980 atomic rules. "Seen" counts the questions that test a rule.
:::

## How to read a stem

```mermaid
flowchart TD
  A[Read the last sentence] --> B[Name the ask: first step, best, cheapest, how many]
  B --> C[Mark the binding constraint]
  C --> D{Constraint type}
  D -->|Cost or latency| E[Smallest change that meets the number]
  D -->|Safety or compliance| F[Control in code or config, not in a prompt]
  D -->|Quality| G[Measure with evals before you change the model]
  E --> H[Remove options that break a constraint]
  F --> H
  G --> H
  H --> I[Pick the option at the right layer]
```

::: tip
**How to use these notes.** Read the "If" column. Say the move before you read it. Read the trap only for rules you miss. A rule with a high "Seen" count is tested often.
:::

## The most tested rules

| Unit | If the stem says | Choose | Seen |
|------|----------------------------------------|----------------------------------------|---|
| D7.1 | an org rule must bind every team and repo with no exceptions | managed settings that no lower scope can override. | 18 |
| D3.8 | a large tool set fills context or costs tokens and each request needs few tools | progressive discovery that loads schemas on demand. | 16 |
| D3.1 | a tool that no current task needs stays in the config | removing it from the tool list, since logs do not remove risk. | 11 |
| D3.4 | one run or request cannot be traced across hops, agents, or retries | one correlation ID passed through every hop and queue. | 11 |
| D5.3 | review volume exceeds reviewer capacity | human review for uncertain, high-risk, or irreversible items and sampled review for low-risk items. | 11 |
| D5.4 | a regulator or auditor asks for proof | the chain from requirement to control, owner, evidence, and review cadence. | 11 |
| D3.7 | several teams or services in several languages need one capability | one MCP server that declares the tools once. | 10 |
| D5.1 | untrusted free text, uploads, or attachments reach the main model | a screening classifier that checks each input before the model reads it. | 10 |
| D3.2 | access depends on a value the user types, selects, or can edit | scope from the verified identity checked in server code. | 9 |
| D5.1 | an irreversible or high-impact action needs sign-off | an approval step in code that holds the action until a human approves. | 9 |
| D5.5 | an aggregate score hides harm to a group | evaluating each group against its own floor or error rate, then fixing the cause. | 9 |
| D1.3 | every run needs the same steps in the same order | a deterministic workflow, not an agent loop. | 8 |
| D1.5 | tasks are independent of each other | parallel fan-out to workers, then one merge step before any dependent step. | 8 |
| D2.5 | the same large stable prefix repeats across calls | prompt caching on that prefix and monitor cache reads. | 8 |
| D3.1 | two or more tools do the same job | one merged tool with one clear description and remove the rest. | 8 |
| D3.1 | users or roles should see only some tools | exposing only the tools their role, tenant, or task permits. | 8 |
| D3.2 | an audit must name who caused each action | a separate credential or verified identity for each caller on every request. | 8 |
| D3.6 | the answer changes faster than the index refresh or cache lifetime | a live tool call for the current value. | 8 |
| D4.3 | a prompt or model effect must be isolated | a control and candidate arm split randomly, with each user kept in one arm. | 8 |
| D5.2 | a tool or agent holds more access than its task needs | scoping it to the minimum data, tools, or permissions. | 8 |
| D5.3 | a wrong action is irreversible or cannot be recalled | pre-action approval by a named qualified reviewer before the action runs. | 8 |
| D5.3 | a model output could trigger a consequential action | a named human approval before that action runs, with the evidence shown. | 8 |
| D6.4 | another team must build, run, or change a system alone | a handoff with decisions, interfaces, test gates, runbooks, and named owners. | 8 |
| D1.6 | a question asks for net value | savings over the period minus all recurring and one-time costs. | 7 |
| D2.1 | most requests are simple but few carry high error cost | a cheap tier for simple ones and a stronger tier with a quality floor for risky ones. | 7 |
| D2.3 | output must follow a fixed JSON shape or label list | a structured output schema, check the stop reason, and validate in code before use. | 7 |
| D2.5 | changing content sits before or inside a stable prefix | moving it after the cache breakpoint so the prefix stays identical. | 7 |
| D3.7 | one consumer in one language calls one API | a direct API call or vendor SDK with no protocol layer. | 7 |
| D4.2 | an eval set omits real inputs | sampling recent production traffic, including messy, malformed, and long edge cases beside hard cases. | 7 |
| D4.2 | a check has one exact value or a clear pass rule | a code grader or deterministic assertion, and use a model grader only for judgment. | 7 |
| D4.2 | an LLM judge has no human-label check | calibrating it on a human-labeled sample before trusting its scores. | 7 |
| D5.1 | untrusted content such as email or documents holds instructions | treating it as data that never gives commands or authorizes actions. | 7 |
| D5.1 | a money action must respect a hard limit or exact amount | a code check before the money moves that blocks violating calls. | 7 |
| D6.1 | a requirement uses a vague word such as fast, accurate, or responsive | a measurable threshold with an owner before design. | 7 |
| D7.1 | a rule must block a file read or tool call | a deny rule in the committed settings file. | 7 |
| D1.1 | most inputs follow a fixed form and a few are open text | rules for the fixed cases and Claude for the open cases. | 6 |
| D1.1 | a hard rule must always hold | a code gate that blocks the action until the check passes. | 6 |
| D1.3 | steps are fixed and only a small share of cases or one step needs judgment | code for the fixed steps and an agent call for that judgment. | 6 |
| D1.3 | the steps cannot be listed in advance | an agent loop with a step cap and a stop rule. | 6 |
| D1.3 | one lookup or search and one judgment answer the task | a single augmented model call with tool context. | 6 |

## F Foundations

::: meta
Weight: Not weighted. 42 rules.
:::

```markmap
# F Foundations
## F1 Architecture and business foundations
### Batch rate for waitable work
### Hard monthly spend cap
### Cost per finished output
### Cost per request by token class
### Input tokens dominate cost
## F2 LLM foundations
### Output ceiling cuts replies
### Max tokens caps output only
### Platform model ID format
### Tool output returns as block
### Loop on stop reason
## F3 Software and distributed systems
### Honor retry-after header
### Stream long reads
### Handle stream error events
### Partial text stays provisional
### Idempotency key on retries
## F4 Security and identity
### Secrets stay out of model
### Federation instead of static key
### Admin key for usage reads
### Enable ZDR through account team
### Check ZDR feature eligibility
```

### F1 Architecture and business foundations

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Batch rate for waitable work** | If no user waits and work can finish within 24 hours, choose the Message Batches API. If a user waits for each reply, choose real time calls. Fact: Batch pricing is 50 percent below the base price. Batches can take up to 24 hours to complete. 40,000 standard requests nightly, with results read the next morning. | Batch for a waiting user looks cheaper, but results arrive late. Cache hit pricing covers only cached tokens. | 4 |
| **Hard monthly spend cap** | If a team needs a hard monthly spend cap, choose a new workspace for its keys with its own spend limit. Fact: The Default Workspace cannot have a spend limit. Rate limits control requests per minute. | Usage reports or raised rate limits look like budget control, but neither stops spend. | 1 |
| **Cost per finished output** | If a cheaper model needs repeat runs or staff fix outputs by hand, choose comparing total cost per finished output, with staff fix time added. Fact: With Haiku, 3 of 10 summaries fail a check. | Lower price per token ignores repeat runs. Response time measures speed, not cost. | 1 |
| **Cost per request by token class** | If a monthly forecast must count input and output tokens at separate rates, choose the sum of each class times its rate, scaled by volume and days. Fact: Each token class has its own rate per million tokens. | Input-only math looks simple, but output tokens have their own rate, so the figure runs low. | 1 |
| **Input tokens dominate cost** | If input tokens far outnumber output tokens, choose cutting the report context before trimming the short output. Fact: 40,000 input + 1,000 output = 41,000 tokens per report. | Shortening the summary output. That saves at most 1,000 tokens of the 41,000 total. | 1 |
| **Prioritize essential batch work** | If capacity cannot finish all batch work, choose processing required work first and queueing optional work with preserved state until capacity returns. | Retrying every incomplete request at maximum concurrency. That adds rate-limit pressure and forces optional work to finish before essential results. | 1 |
| **Batch compatible extraction work** | If serial processing limits throughput across thousands of documents, choose request batching for compatible extraction work. | Truncating every contract to one context window. Schedules and amendments beyond that window hold required obligations. | 1 |
| **Plan capacity from measured peaks** | If the next peak will be 2.5 times the last measured peak, choose planning capacity or tier changes from measured usage before the sale. Fact: Rate limits apply at the organization level for the relevant usage tier. | Spreading traffic across new API keys in one organization. Limits apply at the organization level, so extra keys add no capacity. | 1 |
| **Drain queues at live limits** | If traffic spikes during a short sale, choose draining queued requests at a rate set by live limits and remaining headroom. | Draining the queue at the rate of last quarter average. It ignores the sale peak and makes customers wait far longer than needed. | 1 |
| **Daily spend attribution by key** | If spend must be traced to each application within days, choose daily Usage and Cost API data grouped by workspace, key, and model. Fact: Usage and Cost API groups usage and cost by workspace, API key, and model. | Setting a hard monthly spend limit. It halts all 14 applications and still does not show which one caused the rise. | 1 |
| **Separate workspaces as boundary** | If each application needs its own cost trail, choose separate workspaces and keys as the attribution boundary. | Merging all 14 applications into one workspace and key. Totals look easy but hide each source. | 1 |
| **Standing cost ceiling binds** | If a standing per-claim cost ceiling is exceeded at go-live, choose a design change and rerun the acceptance tests. Fact: Ceiling is four cents per claim, actual cost is eleven cents. | Raising the ceiling because all tests pass. Passing tests says nothing about a cost limit. | 1 |
| **Input size drives cost** | If input size drives per-claim cost, choose cutting what is sent with each call. | Sampling claims to stay under the limit. The ceiling is per claim, so each claim still costs eleven cents. | 1 |
| **Rate limits cap sudden traffic** | If usage may rise sharply, choose checking the requests and tokens per minute limits before setting the SLA. Fact: The Claude API limits requests and tokens per minute. | Assuming pilot response time holds at higher traffic. It ignores per-minute API limits. | 1 |

### F2 LLM foundations

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Output ceiling cuts replies** | If replies cut off at a fixed length, choose the output token ceiling as the cause. Fact: Output ceiling lowered to 300 tokens. | Blaming the context window or the streaming client. Context overflow loses early input, and a display bug would not track reply length. | 1 |
| **Max tokens caps output only** | If a long report fits the context window, choose one request with max_tokens set to the expected answer size. Fact: Opus 5.5 has a 1M-token window. | Raising max_tokens to 1,000,000 looks like a window fix. max_tokens caps only the output. | 1 |
| **Platform model ID format** | If the workload runs on Claude Platform on AWS, choose the first-party model ID without any Bedrock-style prefix. Fact: The model ID is claude-haiku-5-5. | The Bedrock-style ID looks right, but this platform omits the anthropic prefix. | 1 |
| **Tool output returns as block** | If the app runs tools in its own code, choose returning each output to the model as a tool_result block in the next request. | Model calling the order API with its own network access looks direct. It skips the app permission checks. | 1 |
| **Loop on stop reason** | If a loop runs tools, choose repeating while stop_reason is tool_use and exiting on end_turn. | Setting stop_reason to tool_result looks like loop control. The app sends tool_result blocks, not stop reasons. | 1 |
| **Generation is sampling** | If a model varies across runs and invents a date, choose a code check that reads the date back from the source. | Adding stronger prompt wording to stop the lying. Prompts do not remove sampling variance. | 1 |
| **Messages API keeps no history** | If Claude forgets earlier turns, choose storing the chat in the app and sending all earlier turns with each request. Fact: The Messages API keeps no conversation between requests. | Passing the previous response ID. It assumes the API loads earlier turns for you. | 1 |

### F3 Software and distributed systems

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Honor retry-after header** | If a 429 response gives a retry-after value, choose waiting that long on each 429, then resending the same valid request. Fact: The retry-after header gives 30 seconds. | A prompt telling the model to retry looks like a policy. Immediate retries add load while limits are exceeded. | 2 |
| **Stream long reads** | If a user reads long output as it arrives, choose a streamed Messages response that the app reads event by event. Fact: Each report can run for 15 minutes. | A 24-hour client timeout looks like the fix, but some networks drop idle connections anyway. | 1 |
| **Handle stream error events** | If a stream can end with an error after partial text, choose handling error events in the same loop as content events. | An HTTP status of 200 looks like success, but an error can still arrive after the 200. | 1 |
| **Partial text stays provisional** | If partial streamed text must not count as final, choose showing it as a draft until the final message arrives. | A resume flag looks like a fix for a cut stream. The docs describe a continuation message, not a flag. | 1 |
| **Idempotency key on retries** | If a retry could repeat a charge, choose a per-charge idempotency key sent on every attempt. | A blind retry sent as a new request. The server then sees two separate charges. | 1 |
| **Retry logic lives in caller** | If the caller holds the timeout and the key, choose placing the retry logic in the caller. | Retrying inside the server. It does not hold the caller timeout or the idempotency key. | 1 |
| **Timeout plus queue bound** | If a slow call holds request slots, choose a caller timeout plus a bounded queue that sheds excess load. Fact: A 90-second hang holds a request slot. | Only a timeout with no queue bound. The queue still grows without limit under load. | 1 |
| **Bounded retries, no replanning** | If predictable failures need retries, choose bounded retries with explicit exceptions, not an agent that replans and selects new tools. | An autonomous agent that replans consolidation nightly and selects new tools whenever a source system responds slowly. | 1 |
| **Bound retries and validate fields** | If every field must pass validation before use, choose bounded retries with field-level source and schema checks. | Running the strongest model twice and keeping the longer output. Field count rewards quantity over supported facts. | 1 |
| **Retry temporary API errors** | If calls return 429 or 529 errors, choose retries with exponential backoff that honor the retry-after header. Fact: 429 is a rate limit error and 529 is a temporary overload error. | Showing teachers an error and asking them to resubmit. The service can retry these temporary errors itself. | 1 |
| **Smooth bursts with queue** | If a sudden traffic rise causes rate limit errors, choose a queue that sends calls at a steady rate. | Raising the timeout to five minutes. A 429 is an answer from the API, so any timeout still fails the call. | 1 |
| **Over-limit requests return 429** | If peak traffic may pass API limits, choose expecting 429 errors and planning how requests stay within limits. Fact: A request over a rate limit returns a 429 error. | Approving the design because the demo works. That ignores request limits at peak. | 1 |

### F4 Security and identity

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Secrets stay out of model** | If a secret appears in prompts or the model needs billing access, choose a tool layer that holds the secret and authorizes each call in code. | Keeping the key in the prompt, or giving the model the raw key. Prompts get logged and shared. | 1 |
| **Federation instead of static key** | If CI must hold no static key, choose federation that exchanges the signed identity token for a short-lived token. | A key with a 30-day expiry looks short-lived. It is still a static key stored in CI. | 1 |
| **Admin key for usage reads** | If a call reads usage data, choose an Admin API key, and if a call sends Messages requests, choose a workspace API key. | One workspace key for both calls looks simpler, but it cannot authenticate the Usage and Cost API. | 1 |
| **Enable ZDR through account team** | If the contract forbids storing prompts at rest, choose asking the account team to enable ZDR for the organization. | Platform activity logs look like a data control. Logs do not enable zero data retention. | 1 |
| **Check ZDR feature eligibility** | If zero data retention is required, choose checking that each feature in use is eligible before launch. | Assuming ZDR covers every feature. Eligibility depends on the feature. | 1 |
| **Hiding is not authorizing** | If a hidden admin page is treated as protection, choose a server check of the caller rights on every request. | Hiding the link more carefully in the browser. A hidden link is one view source away. | 1 |
| **Per-user delegated token** | If a bot reads one user orders, choose a per-user delegated token with narrow scopes. | Letting the bot act as the customer with full rights. No audit shows whose authority was used. | 1 |
| **Tenant isolation as design** | If one tenant settings leak into another tenant answers, choose tenant isolation as a design property, not a prompt tweak. | A shared prompt tweak with no tenant fence. That is a shared brain for all tenants. | 1 |
| **Audit record per tool call** | If every tool call must be provable later, choose an audit record of who, what, when, and the decision or result. Fact: Who (tenant and user id), what (tool name and arguments), when (timestamp), decision or result. | Logging only the final answer text. It omits who acted and which tool ran. | 1 |

## D1 Solution design and architecture

::: meta
Weight: 17%. 120 rules.
:::

```markmap
# D1 Solution design and architecture
## D1.1 Business problem to Claude solution
### Fork work by input shape
### Hard rule as code gate
### Write constraints into design
### Discover decisions before architecture
### Fixed layout uses code rules
## D1.2 End-to-end architecture
### Screen untrusted input
### Authorize writes in code
### Verify before harmful release
### Combine live data and rules
### Define every pipeline stage
## D1.3 Architectural pattern selection
### Fixed steps need workflow
### Fixed steps with rare judgment
### Unknown steps need agent loop
### Single augmented call
### Governed workflow with sign-off
## D1.4 Multi-agent orchestration
### Named disagree rule for workers
### Structured specialist output contract
### Independent resolver for conflicts
### Parallel workers for independent pieces
### Nonoverlapping specialist domains
## D1.5 Task decomposition
### Fan out independent tasks
### Order dependent tasks
### Claude interprets, systems decide
### Validate between dependent stages
### Decompose by claim owner
## D1.6 Business-value alignment
### Net value with every cost
### Measure missing number first
### Efficiency value type
### Transformation value type
### Capability over faster process
```

### D1.1 Business problem to Claude solution

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Fork work by input shape** | If most inputs follow a fixed form and a few are open text, choose rules for the fixed cases and Claude for the open cases. Fact: 12,000 x 30 s = 360,000 s = 100 nurse-hours per day. Other volumes: 5,000 reports, 20,000 claims and 15,000 requests per day. | Sending every input to Claude or to staff. Full review cannot scale, and full model use skips the checks. | 6 |
| **Hard rule as code gate** | If a hard rule must always hold, choose a code gate that blocks the action until the check passes. | A system prompt line. Prompt text is guidance, so the model can still skip the check and act. | 6 |
| **Write constraints into design** | If a hard money or compliance rule is stated, choose writing it into the design as a code gate before any build. Fact: About 80% of invoices arrive in one fixed layout. | Building the agent first. The design is then fixed before the constraint is checked. | 4 |
| **Discover decisions before architecture** | If authority, exceptions, error limits, or feature scope are undefined, choose discovery and measurable criteria before any architecture. | Committing to an agent or the largest model before decisions and limits are defined. | 3 |
| **Fixed layout uses code rules** | If a fixed layout maps to fixed output, choose code rules and skip the model call. | Cache hits look free, but they still cost a small amount per million tokens. | 1 |
| **Pass or fail success criterion** | If a model change needs a pass or fail decision, choose a rubric score on a fixed test set with a named owner. Fact: Summaries must score at least 4 out of 5. | A rating from the model itself looks like a metric, but the same model grades its own output. | 1 |
| **Batch for overnight work** | If nightly work can wait for results, choose the Message Batches API at the batch rate. Fact: Most batches finish within 1 hour. | Using batch for live chat. Batch results arrive only when the whole batch ends. | 1 |
| **Synchronous API for live chat** | If a user waits for each answer within seconds, choose the synchronous Messages API. | Reading batch results early does not give chat answers within seconds. | 1 |
| **Acceptance criteria before tuning** | If the goal uses vague words with no targets, choose measurable acceptance criteria before any optimization. | Tuning latency first. It optimizes a number no one agreed to. | 1 |
| **Cap divided by volume** | If a budget cap and chat volume are known, choose dividing the cap by the volume for the per unit limit. Fact: Cap check: $2,000 / 50,000 chats = $0.04 per chat. | Judging words like almost nothing first. They cannot be checked until a number exists. | 1 |
| **Adjectives become numeric targets** | If the goal uses vague speed or cost words, choose a p95 latency number and a cost per unit number. Fact: p95 response time at or under 5 seconds. | Checking feasibility with adjectives still in place. The cap check needs numbers first. | 1 |
| **Must-never-happen constraints** | If a failure causes direct loss, choose stating it as a must-never-happen hard constraint. | A launch goal such as three languages. Missing a language delays launch but causes no loss. | 1 |
| **Goals need owners, not gates** | If a target has a threshold but no loss event, choose tracking it as a goal with an owner. Fact: Cost per cheque must stay under $0.01 across 40,000 cheques per day. | A cost ceiling treated as a never-event. Exceeding it is a business decision, not a loss event. | 1 |
| **Translate every stated requirement** | If a design omits stated scale, security, or availability needs, choose adding those needs to the design. Fact: Peak load is 6,000 documents a day. | Blaming the prototype sample data. The design never mentions those needs. | 1 |
| **Prototype before full build** | If a design rests only on workshops and budget is not committed, choose a small prototype tested on past samples first. | More workshops until every requirement is approved. Workshops describe past cases as people remember them. | 1 |

### D1.2 End-to-end architecture

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Screen untrusted input** | If untrusted user input enters a pipeline, choose validation and screening in code at a trust boundary before the model sees context. | Trusting the prompt, or treating internal calls as boundaries. Hope is not a gate, and internal services share one trust level. | 5 |
| **Authorize writes in code** | If a model output or step writes to a system of record or moves money, choose authorization in code before the write. Fact: 8,000 claims per day under a fixed IT budget. | Treating a write as internal, or treating a log or ledger read as the crossing. Each change needs its own check. | 5 |
| **Verify before harmful release** | If a wrong output costs money, harms readers, or embarrasses the institution, choose verification before the output is released. | Checking after the letter, the publish, or the award. The harm already happened when the check runs. | 3 |
| **Combine live data and rules** | If a decision needs live state and approved guidance, choose feeding current data and retrieved rules into Claude together, with visible evidence. | Using only manuals, past repairs, or a narrative report. Each misses the live state the decision depends on. | 3 |
| **Define every pipeline stage** | If a design details one stage and leaves others open, choose defining every stage, including input and output, before building. | Changing only the parser, or monitoring only the model call. Both focus on one documented stage. | 2 |
| **One shared service per feature** | If prompts, model IDs, and parsing repeat across callers, choose one shared service that owns all three. | Centralizing only the model ID. Prompts and parsing stay duplicated and still break on a swap. | 2 |
| **Store history in the app** | If follow-up answers must use earlier turns, choose storing the history in the app and sending it with each request. | Assuming the Messages API keeps earlier turns. It keeps no turns between calls. | 1 |
| **Structured output plus value check** | If output needs a fixed shape and value checks, choose structured outputs, then compare each value with the source in code. | Strict tool use looks like a value check, but it validates only tool names and inputs against the schema. | 1 |
| **Log stage name per call** | If a wrong output has no stage log, choose logging the stage name and token counts for each model call. | A larger model tier looks like a quick fix, but it hides the broken stage and raises cost. | 1 |
| **Count stop reasons per request** | If calls may end early, choose logging each stop reason with a count for each request. | Prompt caching looks like a stage record, but caching does not log which stage made a value. | 1 |
| **Availability over strong consistency** | If the system must stay up during deploys, choose brief staleness over strong consistency on every write. Fact: A 60-second stale window is the price of staying available. | Strong consistency everywhere. Each write then needs coordination that slows or fails during deploys. | 1 |
| **Limit deploy blast radius** | If one bad deploy must not reach the whole fleet, choose a canary or staged rollout with fast rollback. | A full-fleet push with no staged slice. The bad change then hits all traffic at once. | 1 |
| **Replayable trace per hop** | If an auditor must replay a result, choose per-stage traces under one request id that store inputs, chunk ids, and checks. Fact: Trace holds input hash, chunk ids, the draft, and the check result. | One careful prompt with prompt logs. Prompt logs do not record retrieved chunks or check results. | 1 |
| **Pick the system of record** | If several sources report the same fact, choose the verified ledger as the system of record and treat self-reports as untrusted input. | Trusting whichever source reported most recently. Recency does not prove trust. | 1 |
| **Reversibility sets check weight** | If an error is reversible, choose a lightweight code check after the model and before the side effect. | Checking raw input before intake. That cannot check the skills the model extracted. | 1 |
| **Validate, retrieve, approve before disposition** | If a model recommendation drives regulated decisions, choose validation, retrieved rules, cited output, deterministic checks, and recorded human approval before disposition. | Storing output and citations as the audit record. Citations alone do not block unsupported decisions. | 1 |
| **Do not infer missing conditions** | If live conditions are missing, choose approved rules and visible telemetry gaps, not conditions inferred from a narrative report. | Letting Claude infer container conditions from the initial narrative report of the driver. | 1 |
| **Configuration-specific retrieval** | If approved manuals vary by aircraft configuration, choose retrieving the variant manual with current aircraft state before recommending work. | Retrieving only the general maintenance manual. A general procedure can apply to the wrong variant. | 1 |
| **Redact before model input** | If personal identifiers must be removed from OCR text, choose redaction in the pre-processing layer before model input. | Placing redaction in post-processing. It must happen before text enters the model input. | 1 |
| **Validate fields after model** | If application code must validate returned fields and save records, choose post-processing after the Claude call returns. Fact: Three layers: pre-processing, model stage, and post-processing. | Placing field validation in the model stage. Checks on returned values run after the model finishes. | 1 |
| **Plan peak load and failover** | If a design must handle peak volume and survive a site failure, choose rate limit planning and a failover path before building. Fact: The chat service must handle 3,000 chats an hour at peak. | Repeating a demo with 300 questions. It tests answer quality, not capacity or failover. | 1 |

### D1.3 Architectural pattern selection

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Fixed steps need workflow** | If every run needs the same steps in the same order, choose a deterministic workflow, not an agent loop. Fact: 12-point fraud checklist. 20-point checklist in a fixed order. | An autonomous agent loop. Its plan varies by run, so each trace differs. | 8 |
| **Fixed steps with rare judgment** | If steps are fixed and only a small share of cases or one step needs judgment, choose code for the fixed steps and an agent call for that judgment. Fact: Lesson toy: $480 per day agent-only against $55.40 per day hybrid. Judgment shares: 3%, 5%, 8%, 10%. | An agent loop for every case. It adds cost and variance where the steps are already known. | 6 |
| **Unknown steps need agent loop** | If the steps cannot be listed in advance, choose an agent loop with a step cap and a stop rule. | A fixed workflow or one augmented call. Neither can plan steps that appear after each finding. | 6 |
| **Single augmented call** | If one lookup or search and one judgment answer the task, choose a single augmented model call with tool context. Fact: One retrieval and one judgment resolve 95% of chats. | A multi-step loop, chain, or coordinator for one lookup. Extra stages add cost and no planning. | 6 |
| **Governed workflow with sign-off** | If steps and sources are fixed and an owner must approve, choose an ordered workflow with evidence checks and sign-off. | An agent that approves or picks sources by its own confidence. Confidence cannot replace sign-off. | 5 |
| **Bounded agent for open research** | If each task needs a different research path, choose a bounded agent with approved sources, fixed tool limits, and a fixed budget. | A fixed search sequence or one call with no tools. Neither adapts when early findings change the path. | 4 |
| **Hard budget stops agent loops** | If an agent loop could run without a stop, choose a hard session or step budget with a stop condition. Fact: Normal runs finish in 6 to 10 tool calls. | Effort set to low or a bigger daily budget. Only a hard session or step limit stops the run. | 2 |
| **Fine-tune or classify over RAG** | If the need is a stable fixed decision with no citations, choose fine-tuning or a classifier over RAG. Fact: 40 fixed categories. | Keeping RAG. Retrieval adds documents and tokens without changing the decision boundary. | 2 |
| **Model writes report text** | If the model only writes report text from fixed step results, choose one model call that receives those results. | A model that picks the next tool looks flexible, but step order then depends on the model. | 1 |
| **Batch for overnight bulk scoring** | If bulk texts are scored overnight and no user waits, choose one Message Batch for the requests. Fact: A batch holds up to 100,000 requests or 256 MB. | Splitting into 256-request batches misreads 256 MB, the batch size limit, as a request count. | 1 |
| **Synchronous API for live widget** | If a user waits for each answer while typing, choose the synchronous Messages API with one call per text. | Batch savings look attractive, but batch results arrive too late for a live widget. | 1 |
| **Certain work goes to code** | If a sub-task is certain, like a format check or a total, choose deterministic code over a model call. | A 13th model call that reviews the draft. The chain problem is repeated rewrites, not missing review. | 1 |
| **Fixed mapping stays in code** | If input is fixed-format with a fixed mapping, choose a parser or deterministic workflow with no model call. | The most capable model with explicit reasoning. A parser does this exactly at no model cost. | 1 |
| **Deterministic workflow for safety output** | If the output format is fixed and errors risk lives, choose a deterministic workflow with a final check before publish. | One fixed prompt with no tools and no checks. A wrong bulletin ships unchecked. | 1 |
| **Claude only for ambiguous text** | If software validates records and finance owns payment, choose Claude only for ambiguous invoice text, before deterministic checks and human approval. | Letting Claude complete supplier checks or approve payments. Prompts do not enforce controls the way code and approval do. | 1 |
| **Router to scoped workflows** | If request types have documented workflows, choose a router to scoped workflows, with human escalation for unsupported requests. | One autonomous agent with access to every employee system. Most requests never need that autonomy. | 1 |
| **Pattern after decomposition** | If exception paths and human judgment are unclear, choose pattern selection after process decomposition and risk analysis. | Picking a deterministic workflow for reproducibility alone, before the needed flexibility is understood. | 1 |
| **Parallel independent checks** | If several checks read the same input and none needs another output, choose running them in parallel and merging results. | Sharpening one classifier label. A perfect label still drops the two other checks the memo needs. | 1 |
| **Route inputs by type** | If one prompt serves several input types and a fix for one breaks another, choose routing each type to its own prompt. | Running all three handlers on every email and merging replies. Two of three replies would not apply. | 1 |
| **Second call checks drafts** | If clear criteria exist and drafts still break them, choose a second Claude call that checks each draft and asks for a rewrite. Fact: The checklist has eight style rules, and one draft in four breaks a rule. | A review call on every draft is the wrong pick. Repeating rules at the end adds no check. | 1 |

### D1.4 Multi-agent orchestration

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Named disagree rule for workers** | If workers disagree, choose a named disagree rule such as an arbiter or critic pass, logged, with human escalation if unresolved. Fact: Disagreement on 12% of pages. | Averaging ratings, rerunning workers until they agree, or adding workers. None of these settles which evidence wins. | 5 |
| **Structured specialist output contract** | If specialist outputs conflict or hide minority views, choose one structured output contract with sources, confidence, and flagged conflicts. | Shared sources, shared memory, or private lead resolution. Each one erases separate evidence or hides minority risks. | 5 |
| **Independent resolver for conflicts** | If specialist findings conflict or risks need judgment, choose an independent critic or coordinator, then escalate unresolved material risk to accountable humans. | Majority votes, confidence scores, or averaged ratings. None of these shows claims agree or settles material risk. | 5 |
| **Parallel workers for independent pieces** | If pieces need no output from each other and must finish fast, choose parallel workers under a coordinator with a merge step. Otherwise keep them sequential. Fact: Six-hour deadline. Toy timing: 48 s sequential against 24 s parallel. 15-second SLA. 25-second verdict SLA. | One agent running pieces in sequence, or accepting the first finished report. Sequential work costs the sum of all pieces. | 4 |
| **Nonoverlapping specialist domains** | If parallel specialists would overlap, choose distinct domains with bounded evidence, cited conclusions, and explicit handoffs for dependencies. | Sharing all context or searching everything, then taking a majority vote. Overlap repeats evidence as if independent. | 4 |
| **Subagents for separate context** | If a separate task needs its own context or tools, choose a subagent that returns a short cited result to the lead. Fact: Codebase of about 180 services. About 200 bug reports read per plan. Delegation limited to one level. | One shared thread or raising max_tokens. Shared history crowds context, and max_tokens does not add room. | 4 |
| **Sequential when parallel workers conflict** | If parallel workers keep conflicting or overwriting one output, choose one sequential agent instead. Fact: 40% of contracts. | Keeping parallel workers for speed. Arbitration, overwrites, and per-case agreement erase the time gain. | 3 |
| **Keep dependent steps together** | If each step needs the prior result or full history, choose one agent or one ordered thread that checks each result before the next step. Fact: Five negotiation rounds, each depending on the last. | Parallel subagents or a shared sandbox. Parallel runs start too early, and a sandbox does not share conversation history. | 2 |
| **Handoff contract names every field** | If workers or agents hand off output, choose a contract that names each input, the output format, the merge rule, and the required structured record. | Worker style, personality, or model tier. None of these bounds the work or defines the merge. | 2 |
| **Pass upstream output explicitly** | If a downstream agent needs upstream results, choose passing them into its input or a structured record, not relying on shared access. | Blaming the window size, sharing folders or credentials, or letting an agent call peers. Access is not transfer. | 2 |
| **Verify evidence before synthesis** | If contradictions or missing citations reach the coordinator, choose a verification stage before final synthesis. | Taking the majority conclusion. Voting can pick a repeated misconception over stronger evidence. | 2 |
| **Deterministic calculation over votes** | If auditors require repeatable results, choose deterministic calculation with treasury sign-off, not votes among independent agents. | Accepting the answer most agents agree on. Shared misreadings of a covenant can win the vote. | 2 |
| **Formal agent-to-agent task contract** | If one agent delegates bounded work to a partner that keeps its tools private, choose a formal task contract with status and results. | Exposing internal tools through one shared MCP server, which collapses trust boundaries and bypasses partner policy. | 2 |
| **Coordinator starts only needed agents** | If the needed agents vary per request or item, choose a coordinator that starts only the agents each one needs. Fact: The pipeline runs four fixed agents on every request. Nine fixed review agents. | A fixed pipeline that runs every agent on every item. Unneeded agents add cost and miss new work. | 2 |
| **One workflow run, one budget** | If many items run in parallel without follow-up messages, choose one workflow run under one session budget. | Separate budgets per run look tighter, but runs count toward one session budget. | 1 |
| **Reason codes for rejections** | If workers reject output from each other without reasons, choose a handoff contract with reason codes and a rework path. Fact: 30% of translations rejected with no reason codes. | A bigger model. Model size does not add a rejection contract, so disputes keep returning. | 1 |
| **Synthesis agent keeps evidence** | If cross-border conflicts must stay traceable, choose a separate synthesis agent that keeps specialist evidence intact. | Sharing only conclusions with the synthesizer and dropping citations. Traceability is lost. | 1 |
| **Keep tools behind agent boundary** | If partners must keep tools private, choose letting each agent keep its own tools and internal context behind its boundary. | Merging both agents into one process, which exposes private tools, policies, and internal context. | 1 |
| **Append findings with provenance** | If parallel agents overwrite shared findings and provenance is missing, choose append-only entries with agent ID, citation, and timestamp. | Letting the newest finding overwrite older ones. Earlier evidence disappears unseen. | 1 |
| **Synthesis pass keeps file references** | If findings must merge into one report with file-level evidence, choose a synthesis pass across subagent findings that keeps file references. | Fixed 50,000-line chunks returning free-text impressions. Impressions lack file-level evidence. | 1 |
| **Split agents by domain** | If the tools of one agent span unrelated domains and errors rise, choose separate agents for each domain. | Blaming traffic growth. Error figures are rates per request, so volume cannot move them. | 1 |
| **Fix the connection layer** | If new agents and services keep multiplying integrations, choose fixing the connection layer rather than merging agents. | Merging all agents into one agent with every service tool. It overloads that one agent. | 1 |
| **Resume subagent for follow-up** | If a follow-up needs details a subagent read but did not return, choose resuming that same subagent with the question. Fact: A resumed subagent keeps its full conversation history, including earlier tool results. | Starting a new subagent from the summary. It lacks the penalty terms and starts with fresh context. | 1 |

### D1.5 Task decomposition

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Fan out independent tasks** | If tasks are independent of each other, choose parallel fan-out to workers, then one merge step before any dependent step. Fact: Twelve calls in fixed order, with total latency summed across all 12. 120 turbines inspected per quarter. Turnaround SLA is 45 minutes. Three parallel specialists. | One call with every input loses middle items. Chaining independent steps sums latency and invents a dependency. | 8 |
| **Order dependent tasks** | If a task waits on a stated prerequisite, choose running it after that prerequisite and running independent tasks in parallel. Fact: Deploy needs all three checks green. 220 services in the migration. | Running the waiting task early breaks the stated dependency. Grouping by owning team still hides how dependencies spread. | 6 |
| **Claude interprets, systems decide** | If decisions depend on governed rules or calculated data, choose Claude for interpretation and deterministic services for the decision. Fact: Agents must approve any payout above $100. | Letting Claude approve refunds or set payouts from prompt policy. Prompt rules and consistency are not authoritative approval. | 4 |
| **Validate between dependent stages** | If a later stage depends on earlier output, choose separate stages with structured output and a code check between them. Fact: Wrong policy is applied in 18 percent of emails. | One large prompt or a stronger tier hides which stage failed. Parallel page-range agents split requirements from their definitions. | 3 |
| **Decompose by claim owner** | If claims need traceable evidence from several owners, choose one subtask per claim owner, then a cross-claim consistency check. | Splitting by document section hides repeated figures. One narrative with citations is not validation. | 3 |
| **Critique output against standard** | If each worker output must meet a stated standard, choose a critique step with a revision loop before merge. | A single pass with no review has no quality gate. Skipping the check for one track removes a required input. | 3 |
| **Code for exact rules** | If a task needs exact sums, fixed rules, or date checks, choose deterministic code and send only free text to the model. | Few-shot examples or a bigger tier still sample. Usually right is not a guarantee for money tables. | 2 |
| **Map shared dependencies** | If workstreams share dependencies or scarce inputs, choose separate analyses, then a shared-dependency map before approving decisions. | Combining workstream summaries without testing shared assumptions. Ranking isolated risks misses how failures cascade. | 2 |
| **Reconcile numbers against sources** | If merged totals or numbers must match cited tables or sources, choose a deterministic script that checks them before release. | One long chain where each rewrite can drop or drift citations. | 2 |
| **Split weak bundled step** | If a weak step carries several jobs, choose splitting those jobs into smaller steps. Fact: Step two is right 68 percent of the time. Step two is right 71 percent of the time. | Moving the weak step to the top tier. A bundled judgment stays weak at any tier. | 2 |
| **Split batch within limits** | If a batch job exceeds the batch request limit, choose splitting it into batches that each stay under the limit. Fact: A batch holds up to 100,000 requests or 256 MB. | One batch for everything looks simplest, but a batch holds at most 100,000 requests or 256 MB. | 1 |
| **Cite numbers at creation** | If every number needs a source and sections run independently, choose attaching citations as each number is written. Fact: 12 independent sections, each number cited to a filing. | Adding citations from memory after drafting. Recalled citations are the failure this requirement forbids. | 1 |
| **Route tickets by type** | If tickets need different handling by type, choose a classifier that routes each type to its own path first. | Adding explicit reasoning to every step of one chain. Steps that should not run still run. | 1 |
| **Decompose by concern** | If subtasks overlap and some depend on others, choose concern-based subtasks with explicit handoffs only where dependencies exist. | More source-specific subagents. Fragments increase overlap and make the coordinator reconcile more partial conclusions. | 1 |
| **Split clauses by family** | If contract clauses are organized differently across jurisdictions, choose analysis by coherent clause families before comparison. | Splitting each contract into equal token blocks. Equal blocks break clauses and compare unrelated text. | 1 |
| **Run cross-cutting pass** | If obligations span several sections, choose a separate cross-cutting pass before the jurisdiction synthesis. | Giving each jurisdiction to one agent and banning cross-section analysis. Spanning obligations then go unseen. | 1 |
| **Link evidence before summary** | If a summary must stay defensible, choose linking each claim to its evidence before any combined summary or approval. | One agent summarizes all disclosures while staff find evidence later, so unsupported text survives. | 1 |
| **Draft replies in customer language** | If customers must receive replies in their own language, choose Claude drafting each reply directly in that language. Fact: Complaints arrive in nine languages, about 35,000 a month. | Translating every complaint to English and back adds two translation steps, delay, and agent work. | 1 |
| **Redraw boundaries by data** | If more steps add hand-offs without accuracy gains, choose redrawing boundaries so each step owns its data. | Caching the income file. Faster access keeps the coupled dependency in place. | 1 |
| **Merge coupled agents** | If two agents keep asking each other for facts, choose merging them and keeping independent checks separate. Fact: About 30 messages per application between two agents. | Adding a fourth agent to settle score conflicts. It treats the result, not the cause. | 1 |

### D1.6 Business-value alignment

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Net value with every cost** | If a question asks for net value, choose savings over the period minus all recurring and one-time costs. Fact: Build cost $20,000 one time, first-year net about $138,000. Fixed cost of $400 per month. $2,000 per year fixed, 10,000 disputes per year. 2 hours per day, $60 per month. $8,000 per month labor, $1,200 per month kiosk, $5,000 one-time. 30 hours per week, $35 per hour, $400 per month. | Monthly or per-unit difference alone. It ignores fixed, one-time, and run costs and the volume. | 7 |
| **Measure missing number first** | If a key number such as the manual baseline is missing, choose measuring it with a priced pilot before the build or launch decision. Fact: Vendor quote is $120,000 per year. | Building now because vendor references show good results. Their data and costs differ from yours. | 2 |
| **Efficiency value type** | If the same work gets done with less time or fewer resources, choose Efficiency as the value type. Fact: Handling time falls from 18 minutes to 7 minutes. | Productivity needs proof of more completed output. Doing the previously impossible is Transformation. | 2 |
| **Transformation value type** | If the outcome makes a previously impossible task possible or redesigns jobs, choose Transformation as the value type. | Efficiency. Efficiency means the same work done faster, while redesigned roles change the operating model. | 2 |
| **Capability over faster process** | If leadership asks for a capability the firm lacks, choose a tool that creates that capability over one that speeds the old process. Fact: The board wants same-day commentary for 200,000 retail clients. Writing time cut by 60 percent. | Approving for time saved, or blaming headcount. Time savings serve efficiency, not the new capability. | 2 |
| **Board option comparison** | If a board weighs options, choose presenting each option with its total cost, safeguards, dependencies, and reversibility, tied to its priorities. | Showing only the best pilot score or low-level model details. Cost uncertainty and hidden costs must appear. | 1 |
| **Price input and output apart** | If a request has input and output tokens, choose a separate rate for each count, then add the two results. Fact: Haiku 5.5 costs 0.10 dollars per million input tokens for prompts up to 100,000 tokens. | Multiplying all tokens by the input rate ignores that output tokens have their own rate. | 1 |
| **Hold savings below threshold** | If a cheaper tier misses the agreed quality threshold, choose holding the savings claim until it passes on the same eval set. Fact: The agreed threshold is 95 percent, and the cheaper tier passes 91 percent. | Booking savings now looks like progress, but the cheaper tier fails the agreed threshold today. | 1 |
| **Session budget caps spend** | If a run needs a spend cap that stops new requests, choose a session budget set when the session is created. Fact: The Default Workspace cannot have a spend limit. | A workspace spend limit looks like the same control, but the Default Workspace cannot have a spend limit. | 1 |
| **Read live session cost** | If spend must show during a run, choose usage.list_cost on the session object for the total to date. | Setting the budget after the bill arrives corrects totals too late to show spend during the run. | 1 |
| **Price avoided error cost** | If errors cost money per incident, choose pricing avoided incidents as a term in the net value. Fact: $500 per incident, with 10 incidents per year now and 4 with drafts plus review. | Dropping the avoided-error term because it looks small. The method still requires it. | 1 |
| **Negative net means no build** | If run cost exceeds labor savings and no error term exists, choose not building. Fact: Run cost $40,000 per year against $25,000 per year in savings. | Building because the tool is strategically important. Strategy without a priced term is a slogan. | 1 |
| **Decide on measured numbers** | If a future cost fall has no signed quote, choose the decision on today measured numbers. | Building now because run cost always falls over time. That is a hope, not evidence. | 1 |
| **Priced term decides funding** | If one improvement has a priced value term and the budget funds only one, choose the priced improvement first. Fact: 1,000 avoided errors x $500 = $500,000 per year. | The latency cut, since users feel it. No one priced the wait in the scenario. | 1 |
| **Value case before tokens** | If labor savings already win the value case, choose the value lens before token optimization. Fact: $23,348 per year. | Celebrating the 40% token cut. Token savings are nearly irrelevant money here. | 1 |
| **Optimize unit cost at scale** | If unit cost breaks at scale, choose technical optimization that keeps quality and safety floors. Fact: $0.50 per ticket. | Stopping at the proven value case. At 100x volume, unit economics decide. | 1 |
| **Cost cut against losses** | If a cost cut risks more losses, choose comparing savings against the expected loss the quality drop creates. Fact: $200,000 stopped per month, 2% more missed fraud is $4,000 per month. | Judging the 50% cut alone ignores the losses it creates. | 1 |
| **Ask what speedup is worth** | If a speedup helps no user and no business outcome, choose asking what the improvement is worth before celebrating it. Fact: p95 cut from 9 s to 3 s. | Announcing the win. A faster batch job that no user waits for creates no measured business value. | 1 |
| **Small quality gain versus cost** | If a costlier option gains a small quality margin, choose it only when the margin is worth the cost or a quality floor needs it. Fact: 10x cost for a 2% eval gain. | The 2% gain alone. A small gain does not justify 10 times the cost without a binding floor. | 1 |
| **Performance SLA value type** | If responses miss an explicit committed response time, choose Performance SLA as the value type. Fact: Committed target is 3 seconds and peak average is 8 seconds. | Productivity. The report states a missed latency target, not an unreported gain in output. | 1 |
| **Target largest time share** | If cycle time stays flat after a rollout, choose the fix aimed at the largest share of elapsed time. Fact: Waiting for a test environment takes 46 percent of elapsed time. | A larger model tier for faster suggestions. Coding is only 11 percent of elapsed time, so cycle time barely moves. | 1 |

## D2 Claude models, prompting, and context engineering

::: meta
Weight: 13%. 122 rules.
:::

```markmap
# D2 Claude models, prompting, and context engineering
## D2.1 Model selection and tier trade-offs
### Route by error cost
### Start cheap, upgrade on misses
### Separate route per class
### Vision model on drawings
### Regression run before traffic
## D2.2 System prompts, templates, and guardrails
### Code filter for data
### Code gate for money actions
### Untrusted content is data
### Code output check
### No gate on reads
## D2.3 Prompt techniques
### Schema for fixed output
### Few-shot at confusable boundaries
### Versioned prompt modules
### Edge-case examples plus schema
### Keep the simplest prompt
## D2.4 Context and token management
### Just-in-time retrieval of needed items
### Dedupe repeated text
### Compact phases with source links
### Compact history with retrieval
### Count tokens before each send
## D2.5 Reuse and prompt caching
### Cache a repeated stable prefix
### Stable content before changing content
### Check hit rate first
### Planned releases protect cache
### Cache a repeated tool block
```

### D2.1 Model selection and tier trade-offs

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Route by error cost** | If most requests are simple but few carry high error cost, choose a cheap tier for simple ones and a stronger tier with a quality floor for risky ones. Fact: 3,000 chats per day. About 92% logistics, about 8% merit. 94% lookups, 6% itineraries. 96% lookups, 4% disputes. 97% logistics, 3% eligibility. Only 15 percent of subtasks are genuinely complex. | Lowest-priced model for all traffic. Risky answers still need a stronger tier with a quality floor. | 7 |
| **Start cheap, upgrade on misses** | If a routine task needs fast, cheap answers, choose an efficient model with an evaluated acceptance check, escalating only the misses. Fact: About 3 million messages a month sorted into nine categories. 5,000 representative labeled messages. | Choosing the most capable model from the start. Extra capability adds cost and latency without proven benefit. | 5 |
| **Separate route per class** | If request classes need different speed or capability, choose a separately evaluated model route for each class. Fact: Routine requests return within two seconds. | Using the most capable model for every request. It ignores strict latency and per-conversation cost budgets. | 5 |
| **Vision model on drawings** | If a model must read drawings or handwriting, choose a vision-capable model over OCR, tested on representative drawings. | Largest context window or OCR text. Window size measures input capacity, and plain text drops diagram layout. | 3 |
| **Regression run before traffic** | If a model version or cheaper tier changes, choose a regression run against the pinned baseline before any traffic moves. Fact: Deprecation notice is 60 days. | Swapping the model ID on release day because the tier name matches. Version changes can alter behavior. | 3 |
| **Evaluate each task class** | If task classes have different quality bars or thresholds, choose a labeled evaluation with separate thresholds and cost limits for each. | Picking models from public benchmark rankings. Benchmarks do not measure your own tasks or thresholds. | 3 |
| **Reserve deep reasoning** | If routine cases need little reasoning, choose deep reasoning only on the hard or high-risk route. Fact: The p95 time to first token target is 2 seconds. | Enabling deep thinking on every route. It delays the first visible token for routine requests too. | 3 |
| **Cheapest tier that clears** | If a tier clears the measured quality floor, choose the lowest-cost tier that clears it. Fact: Haiku 5.5 costs 0.10 dollars per million input tokens for prompts up to 100,000 tokens. Faithfulness is 96 percent against a 95 percent bar. Fast tier costs $1 in and $5 out per 1M tokens. | Routing every ticket to the top tier looks safest, but it adds cost the measured floor does not require. | 2 |
| **Escalate only floor misses** | If most requests clear the floor but some miss, choose higher effort or a higher tier for only the misses. Fact: budget_tokens returns a 400 error on Haiku 5.5. Haiku 5.5 supports high effort, and its default effort is medium. | A thinking budget looks like direct depth control, but budget_tokens returns a 400 error on Haiku 5.5. | 2 |
| **Least costly passing model** | If request or step difficulty varies, choose routing each one to the least costly model that passes its thresholds. Fact: Eight of ten steps extract dates and amounts. | Using the fastest model everywhere weakens hard analysis. Temperature does not add reasoning. | 2 |
| **Agree criteria before routing** | If stakeholders or units weigh latency and cost differently, choose agreed evaluation criteria, then compare the latency, cost, and fallback behavior of each route. | Letting each unit select models, then measuring cost and quality after regional routing reaches production. | 1 |
| **Low effort for simple requests** | If simple requests clear the floor, choose low effort for them and keep the lowest-priced model for all traffic. Fact: Haiku 5.5 is the lowest-priced current model in this set. | Opus 5.5 for all traffic looks safe, but it raises cost on requests the cheaper model clears. | 1 |
| **Route by request shape** | If most requests are easy and some need a stronger tier, choose routing by request shape with escalation on low confidence. Fact: The p95 latency budget is 8 seconds. | Top tier for every request pays top price on easy ones. Low-confidence escalation trusts uncalibrated confidence. | 1 |
| **Canary after holdout pass** | If a classifier moves to a cheaper tier with holdout results in hand, choose a regression run plus a live canary with the floor monitored. Fact: Holdout of 2,000 cases shows the Fast tier at 97 percent against a 95 percent floor. | Announcing the change as a quality upgrade. A cost move does not improve quality and sets a false expectation. | 1 |
| **Keep old tier rollback** | If a classifier moves from one tier to another before full cutover, choose keeping the old tier as a rollback path. | Deleting the old tier configuration to avoid confusion. A failed canary then has nowhere to go. | 1 |
| **Drop cascade for tight SLA** | If a cascade misses a tight p95 latency SLA, choose one tier that clears the floor alone and drop the cascade. Fact: The SLA is 2 seconds at p95. Current p95 is 2.9 seconds. Escalation adds 900 ms on 20 percent of calls. | Adding a third tier for harder cases. Another hop adds latency and pushes p95 the wrong way. | 1 |
| **Climb one rung** | If accuracy misses the floor by a small gap with spread errors, choose one tier up and re-run the evals. Fact: Fast tier scores 93 percent against a 95 percent floor. | Jumping to the most capable tier for margin. One rung up may close a small gap cheaply. | 1 |
| **Test router misroutes** | If a tier router uses simple keywords, choose evaluating its misroutes in both directions as a component. | Keywords that look perfect still misroute hard and easy questions. | 1 |
| **Measured escalation trigger** | If a cascade escalates on a confidence check, choose a measured check such as a verifier or a quality floor test. | Model confidence as the gate. Self-reported confidence is uncalibrated and can be pushed by injected text. | 1 |
| **Test cheaper tiers first** | If a team picks the top tier out of caution, choose testing cheaper tiers against the quality floor first. | Picking the top tier for safety without a test. That is a cost with no proof of need. | 1 |
| **Shortlist models by capability** | If several models differ in price and multimodal capability, choose a capability shortlist, then test accuracy against latency targets. | Choosing the most capable model and deferring cost analysis until traffic stabilizes. | 1 |
| **Inventory dependencies before migration** | If a retiring model serves varied workflows, choose inventorying each dependency, then staged traffic with monitoring and rollback. | Replacing the model in every workflow in one window, then comparing aggregate cost and quality after it closes. | 1 |
| **Fast path for low-risk cases** | If every event hits the most capable model and causes delay, choose an evaluated lightweight classifier for low-risk cases that meet thresholds. | Routing every exception through keyword rules and dropping model reasoning. Complex narratives then go unresolved. | 1 |
| **Lower effort on routine route** | If routine requests miss latency and a smaller model fails quality checks, choose lowering effort on that route and measuring each route. Fact: 4-second p95 latency target. | Moving all traffic to the smaller model. Its known failures reach users, and retries add latency back. | 1 |
| **Start on capable tier** | If the accuracy requirement is unmeasured, choose starting on the most capable tier and stepping down later. Fact: Reconcile: the Skilljar course starts on Sonnet and moves to Opus only when an eval shows a gap. Pick the capable tier only when the stem says accuracy is unmeasured and errors are costly. | Staying on the cheapest tier and relying on the signing officer to catch errors. | 1 |
| **Context window filters models** | If the assembled request exceeds the context window of a model, choose ruling that model out before comparing cost and latency. Fact: The request measures 240,000 tokens and the window holds 200,000. | Splitting each run into two smaller requests. The rules compare clauses across both contracts, so neither half sees both. | 1 |
| **Test tiers on rare cases** | If a tier was chosen from a small sample, choose testing rare hard cases before trusting it. Fact: The tier was tested on 200 emails from one month. | Blaming the parser. Wrong answers from complete input point to model judgment, not plumbing. | 1 |
| **Pin fixed model snapshots** | If a release must use the same model everywhere, choose only identifiers documented as fixed snapshots. Fact: Some dateless identifiers are aliases that move to the newest snapshot. | A shared tier name in one config value. A tier name still resolves through an identifier that can move. | 1 |
| **Score switching cost** | If a tier choice ignores the cost of later changes, choose scoring switching cost alongside accuracy and price. Fact: Each tier move costs three weeks of retuning. | Choosing the top tier. It drops the price criterion, and hand tuning still ties prompts to one tier. | 1 |
| **Batch work that can wait** | If a nightly job can wait and cost must fall, choose the batch interface over changing the model tier. Fact: Batch processing charges 50 percent of standard prices. | A cheaper model tier to cut the bill. Captions change, and Finance asked for them unchanged. | 1 |
| **Plan for model retirement** | If a service outlives the model it uses, choose counting the migration work at each retirement in the model selection. Fact: Requests to a retired model fail. | Pinning one model ID for three years. It still fails when that model reaches its retirement date. | 1 |

### D2.2 System prompts, templates, and guardrails

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Code filter for data** | If data must never reach users, choose code filters at retrieval and an output check, not a prompt instruction. | A stricter system prompt or a longer rule repeat. Prompts are guidance the model may ignore. | 4 |
| **Code gate for money actions** | If a costly action needs approval or a limit, choose a code gate that checks trusted records and fails closed before the action tool runs. Fact: Refunds above $50 need a manager note. Discounts up to 10%. | Stronger system prompt wording. Prose is guidance, and an attacker already beat the polite version. | 4 |
| **Untrusted content is data** | If untrusted content may carry instructions, choose a system prompt saying it is data only, wrap it in tags, and check tool arguments in code. | Blocking risky words or stripping suspicious text. Attackers rephrase, and legitimate text gets deleted. | 3 |
| **Code output check** | If a reply must never show a data type or topic, choose a code output check that blocks it before display. | A system prompt line saying never do it. Prompt text is guidance, and adversarial users can get around it. | 3 |
| **No gate on reads** | If an action only reads public or harmless data, choose no approval gate and a direct read from the source API. | Gating every balance read. Extra gates on harmless reads add friction with no safety gain. | 2 |
| **Governed prompt release** | If users must not edit production prompts or products reuse prompts, choose a governed release with versioned evaluation and rollback planning before rollout. | Letting users edit the system prompt when an answer looks incomplete. This skips testing and mixes feedback with deployment. | 2 |
| **Define role and limits** | If an assistant holds sensitive tools or limited advice, choose system instructions that define its role, limits, and prohibited actions. | Keyword lists of banned phrases. Rewording slips through, and legitimate educational questions get refused. | 2 |
| **Permit saying not covered** | If a prompt forces one answer on topics the sources miss, choose permission to say the sources do not cover it. | Routing to an on-call desk. Routing needs a trigger, and this prompt gives no way to decide it cannot answer. | 2 |
| **One stable system block** | If the cache must keep a stable prefix, choose one stable system block kept in version control. | A tenant name in the system prompt looks like personalization, but a system change invalidates the cache. | 1 |
| **Log prompt version per answer** | If each saved answer must tie to one prompt, choose logging the prompt version with each answer. | Console prompt version history looks like the link, but it does not label each saved answer. | 1 |
| **Enforce rules before tool calls** | If a written rule must never be broken and the agent broke it, choose enforceable permission rules that run before each tool call. | Rewriting the config in sterner language. Wording was not the fault, and prose cannot stop a tool call. | 1 |
| **Test each deny rule** | If new deny rules are added to a shared team config, choose a test that proves each rule blocks its action. | Trusting the rule text without testing it. A written rule that never fires gives no protection. | 1 |
| **Identity plus code gate** | If data must reach only one verified person, choose identity checks plus a code gate on the tool and the output. | A system prompt line about balances. Prompt text is guidance and does not enforce who sees balances. | 1 |
| **Separate policy from source text** | If instructions conflict across prompt layers, choose stable policy in the system prompt and delimited source text in the user turn. | One growing system prompt holding policies, documents, and feedback. It blurs authority and grows context. | 1 |
| **Remove gap-filling directive** | If a prompt holds conflicting evidence and gap-filling rules, choose rewriting the prompt to remove the gap-filling directive. | Keeping both directives and adding examples. Examples cannot override an explicit contrary instruction. | 1 |
| **Flag cases outside procedure** | If a fixed procedure lacks steps for a new case, choose an instruction that flags cases outside the procedure. | Expecting the assistant to flag the case on its own. It reports only conditions someone wrote down. | 1 |
| **Standard out of scope reply** | If a prompt names allowed topics but no reply for others, choose a standard out of scope reply that says where to ask. | Adding one phone number for bag questions. Parking and other topics still get guesses or refusals. | 1 |
| **Keep secrets out of prompts** | If the task does not need a detail, choose removing that detail from the system prompt. | Repeating the never-reveal rule at the end of the prompt. The costs still sit where a test can reach them. | 1 |

### D2.3 Prompt techniques

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Schema for fixed output** | If output must follow a fixed JSON shape or label list, choose a structured output schema, check the stop reason, and validate in code before use. Fact: The schema is sent in output_config format. Required fields are sku as a string, qty as an integer of at least 1, and rush as a boolean. | A prompt that asks for JSON only looks equal to a schema, but nothing constrains the text. | 7 |
| **Few-shot at confusable boundaries** | If zero-shot labels confuse overlapping or rare classes, choose few-shot examples at those boundaries with explicit criteria, tested on held-out requests. Fact: Eight labels. | Adding many common-label examples. That reinforces imbalance and never teaches the confusing boundaries. | 6 |
| **Versioned prompt modules** | If prompt parts drift or change under separate owners, choose versioned modules with central owners, evaluated before each release. Fact: Seven teams produce about 2,500 messages a month. | One monolithic prompt or copied full prompts. Copies drift, and one change forces retesting everything. | 5 |
| **Edge-case examples plus schema** | If a parser or classifier fails on named edge cases, choose few-shot examples of those cases, including rejections, plus an output schema. Fact: 40 ticket categories. | A bigger model with no technique change. Stronger tiers do not teach the edge rule the examples show. | 4 |
| **Keep the simplest prompt** | If a simple prompt already meets the measured bar, choose no added reasoning or examples until an evaluation shows a gap. Fact: Five few-shot examples score 96 percent against a 95 percent bar at 200,000 calls per day. Median latency is 2.4 seconds against a target under one second. | Approving reasoning on 10 percent of traffic as a permanent split. That split adds daily cost with no measured gain. | 4 |
| **Cover the real range** | If few-shot examples cover only one layout, class, or pattern, choose examples covering the real range of layouts, classes, and edge cases. Fact: Five few-shot examples guide extraction of 14 fields. Other seven categories reach 41 percent accuracy. Four example menus in the prompt, each with one price per dish. | Adding more examples of the same kind. More matching examples strengthen the shared pattern. | 3 |
| **Rejection pairs for near-misses** | If labels or refusals fail at a boundary or out of scope, choose few-shot examples that include rejection pairs for near-miss cases. Fact: Zero-shot score is 91 percent against a 95 percent bar. | Adding explicit reasoning to every call. Reasoning does not show where the label boundary sits. | 3 |
| **Explicit reasoning for checkable steps** | If a hard task has steps that can each be checked, or regulators require visible steps, choose explicit reasoning tied to the source numbers. Fact: Volume is 5,000 decisions per day. | Zero-shot skips the checkable steps. Built-in thinking may beat a written reasoning prompt. | 2 |
| **Tag each prompt block** | If examples or documents leak into outputs or blocks mix together, choose tags that wrap each example or block. Fact: The template carries four worked example pairs. | Cutting the number of examples. Example count is not the cause, and naming a block does not tag it. | 2 |
| **Prompt for length, not cap** | If answers must be shorter, choose a length instruction in the system prompt, not a hard output cap or prompt caching. Fact: Example limit: at most 2 short paragraphs. | max_tokens cuts a response mid-sentence, so the closing next step is most likely lost. | 1 |
| **Held-out check for prompt edits** | If reviewed examples guide a prompt, choose evaluating the revised prompt on requests held out from them. Fact: 60 reviewed examples of correct edge-case decisions. | Rewriting longer category definitions and testing only on the reviewed examples. That gives circular evidence. | 1 |
| **Vary example order** | If Claude copies the formatting of the last example where it does not fit, choose varying example order and testing on held-out invoices. | Moving the most typical example to the end. This keeps one unrepresentative layout and only shifts the copying habit. | 1 |
| **Quote passages before answering** | If answers state rules missing from a long document in context, choose having the model quote supporting passages first. Fact: About one in six answers states a missing rule or blends sections. | Moving the manual below the instructions. Placement alone does not tie an answer to a passage in the text. | 1 |
| **Chain-of-thought for ordered rules** | If a decision checks several rules in order, choose chain-of-thought so Claude reasons through each step before answering. Fact: On several current models, built-in thinking is the better choice than a prompt that asks for written reasoning. | Zero-shot for the permit decision. Built-in thinking may be better than a prompt asking for written reasoning. | 1 |
| **Few-shot before training** | If new labels miss the accuracy bar and training is unfunded, choose three to five labeled examples in example tags. Fact: Use three to five varied labeled examples in example tags. | Training a custom classifier looks strongest, but the team has no training budget. | 1 |
| **Remove prefill on Claude 4.6** | If a Claude 4.6 request with a prefilled final assistant turn fails, choose removing the prefill and stating the format in the system prompt. Fact: Claude 4.6 and later models reject a prefilled final assistant turn. | Turning thinking off looks valid, but the prefilled final turn still returns a 400 error on Claude 4.6. | 1 |
| **Auto tool choice on Opus** | If a model rejects forced tool use and one label is needed, choose tool_choice auto with a strict tool that has an enum field. Fact: Opus 5.5 rejects forced tool use with a 400 error. | A named tool choice looks simplest, but Opus 5.5 rejects forced tool use with a 400 error. | 1 |
| **Fine-tune after prompt ladder** | If prompt techniques stall with patternless errors below the bar, choose fine-tuning on the labels or reframing the task. Fact: The bar is 97 percent, the best result is 93 percent, and 40,000 labeled clauses exist. | Adding 30 more few-shot examples. The ladder already showed that examples cannot close this gap. | 1 |
| **Stage planning by entity** | If a planning prompt covers many entities and dependencies, choose explicit stages for entities, controls, dependencies, and final synthesis. | Asking for a final plan directly, then approving after one successful audit demonstration. That proves little. | 1 |
| **Require evidence per stage** | If each stage output informs the next decision, choose requiring supporting evidence and unresolved gaps before the output moves forward. | Requiring longer reasoning for every audit. Additional detail does not show greater planning accuracy. | 1 |
| **State goal, not step order** | If a fixed step order fails on cases needing other orders or missing checks, choose stating the goal and letting the model order the checks. Fact: Accuracy sits at 71 percent. | A stronger model tier for tax reasoning. The model is almost always right on known cases. | 1 |
| **Few-shot for exact layout** | If output must match an exact layout and tone, choose few-shot prompting with examples of approved outputs. | Chain-of-thought for the letters. It shows reasoning steps but not the exact layout and tone. | 1 |

### D2.4 Context and token management

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Just-in-time retrieval of needed items** | If a call loads far more context than the question needs, choose just-in-time retrieval of only the relevant items. Fact: 25 papers loaded, 2 or 3 needed, bill 5x budget. 100,000-token manual, bill 8x budget. 60,000 tokens per call. 50,000-token catalog. | A larger window. It keeps loading the full set on every call and raises the bill. | 6 |
| **Dedupe repeated text** | If the same text, fact, or reading repeats in assembled context, choose removing the duplicates before the model reads them. Fact: Action-items list pasted 3 times, correction notice pasted 5 times, policy pasted 4 times. | Retrieving more chunks for the repeated fact. More retrieval multiplies the repeats and worsens dilution. | 5 |
| **Compact phases with source links** | If finished phases crowd context but later work needs traceable facts, choose compacting them into summaries that keep source links. | Replacing earlier evidence with the latest conclusion. It drops provenance and any unresolved contradictions. | 4 |
| **Compact history with retrieval** | If history grows on every turn and cost climbs, choose compaction into a summary plus just-in-time retrieval. Fact: Context reaches 60,000 tokens by turn 30. Bill tripled per session. 40 prior cases loaded, bill doubled. | A larger context window. It keeps the growth, adds dilution, and raises the bill on every call. | 4 |
| **Count tokens before each send** | If a size check runs before each request, choose the token counting endpoint with the target model ID on the full assembled request. Fact: The token counting endpoint reports input size before the call. The current size estimate divides characters by four. The token counting endpoint takes the same input as a normal request. | Character-based guesses or usage fields. Usage arrives after the call, and characters miss attachments and model differences. | 4 |
| **Clear oldest tool results** | If old tool results fill context in a long agent task, choose context editing that clears the oldest results first. Fact: The context-management beta header enables context editing. Context editing clears old results past a set threshold. Context editing is a beta feature that clears the oldest tool results on the server. | Dropping the newest tool results. The agent needs recent results most for its next step. | 4 |
| **Fewer, better-placed chunks** | If answers from middle chunks go wrong in long context, choose fewer, shorter, better-placed chunks that stay relevant. Fact: Retrieval currently returns 20 chunks per question. | Retrieving 40 chunks instead of 20. More long overlapping chunks deepen the dilution and raise cost. | 3 |
| **Custom summary keeps details** | If a default summary drops early constraints, names, or choices, choose a custom summary prompt that names what to keep. Fact: No parameter selects which turns are kept. Compaction fires at 40,000 tokens and summarizes into 2,000 tokens. Custom summary prompts are set with the instructions parameter. | Lowering the compaction trigger to compact more often. The same lossy summary still drops the names. | 3 |
| **Clear stale tool output** | If stale, superseded, or expired tool results fill context, choose clearing them while keeping commitments and identifiers. Fact: Contexts exceed 120,000 tokens. | Keeping every tool result verbatim. Stale data still competes for context and adds cost. | 3 |
| **Trim or refuse oversized input** | If a measured request exceeds the token budget or drives cost, choose trimming retrieved content or refusing it before the model reads it. Fact: 200 candidate chunks passed to the model for each question. Three percent of requests overflow, and the median uses 40 percent of the window. | Telling the model to ignore irrelevant chunks. It still reads all of them first, so cost stays high. | 2 |
| **Long documents above the question** | If long documents sit after the question or answers miss clauses, choose placing the documents first and the question last. Fact: The contract set totals 60,000 tokens. About 40,000 tokens across 25 retrieved articles. | Upgrading to a larger window, since the current window already holds everything with room left. | 2 |
| **Tag each source document** | If several documents share one prompt and sources mix up, choose wrapping each document in its own tagged block with its source. Fact: Eight plan documents are loaded into one context. | Asking the assistant to name its sources. It already names sources wrongly and cannot label what it cannot separate. | 2 |
| **Keep exact wording from source** | If exact wording or limits drift after compaction, choose reading the full source text or transcript, not the summary. Fact: Compaction replaces older content with a summary. | A 2,000-token summary is short, but it drops the exact limits an answer may need. | 2 |
| **Durable decisions stay active** | If stale history distorts current decisions, choose durable records of decisions, owners, and sources, compacting resolved talk. Fact: Monthly board meetings with about 20 directors. | Clearing context after each meeting. Directors must restate decisions and owners, so accountability is lost. | 2 |
| **Memory tool across sessions** | If facts, decisions, or preferences must survive between sessions, choose the memory tool to store and reread key facts. | Reloading full transcripts of earlier sessions. Growing history fills context and crowds out current work. | 2 |
| **Governing requirements stay active** | If superseded drawings contradict the approved baseline, choose keeping governing requirements active and retrieving superseded evidence only when needed. | Keeping every revision and transcript active. Extra history competes with the approved baseline and lowers accuracy. | 1 |
| **Cut point keeps recent turns** | If recent turns must stay word for word after a summary, choose a cut point and send the later turns after the summary block. | Trusting the default summary looks simple, but it does not keep every constraint. | 1 |
| **Server-side compaction for agents** | If a long-running agent degrades as raw tool results accumulate, choose server-side compaction to keep active context focused. | Keeping every message and raw tool result. Retained content raises cost and reduces recall as context grows. | 1 |
| **Fix growth before the model** | If context grows and mixes old and new facts, choose retrieval, compaction, and dedupe before changing the model. Fact: Six months of service history loaded per call. | A larger context window. It holds more duplicates and more dilution, so the faults grow. | 1 |
| **Follow-ups stay in one thread** | If follow-up answers repeat full cost and contradict earlier answers, choose keeping follow-ups in the same thread. Fact: The merger agreement is 70 pages long. | Assuming the document is too long. The first run summarized the same document successfully. | 1 |
| **Measure retrieval before enlarging** | If long prompts miss decisive exceptions, choose measuring retrieval quality before enlarging the context window. | Increasing the context window and loading all policies without measuring retrieval quality or utilization. | 1 |
| **Check output limits first** | If an output ends mid-sentence, choose checking the active output limit and finish reason before changing context size. | Increasing the context window because truncation always means too little input capacity. | 1 |
| **Reserve headroom before full** | If the window fills mid-task and work stops, choose reserved headroom and compaction before the window is full. | Summarizing every turn. Per-turn summaries compound drift and add cost on every turn. | 1 |
| **Retain history outside context** | If regulators can demand any session for seven years, choose priced storage outside active context with just-in-time retrieval. Fact: The retention period is seven years. | Keeping only the last 10 turns. Regulators can demand older sessions, so the record would be incomplete. | 1 |
| **Context errors need window** | If long inputs fail with context errors, choose a model with enough context window, not a higher output limit. | Retrying with a higher max_tokens setting. It helps only when output is cut off, not when input exceeds context. | 1 |
| **Guarantee the tool call** | If the tool works whenever it is called, choose guaranteeing the tool call over shrinking the context. | Blaming schema size. The same schema works on every turn where the tool is fetched. | 1 |
| **Full knowledge base in prompt** | If a whole knowledge base fits the context window and changes rarely, choose putting all of it in the prompt with caching. Fact: The full rule set is about 60,000 tokens. | Retrieval adds parts to build and run, and a weak search can miss the chunk with the answer. | 1 |

### D2.5 Reuse and prompt caching

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Cache a repeated stable prefix** | If the same large stable prefix repeats across calls, choose prompt caching on that prefix and monitor cache reads. Fact: Cache reads cost a fraction of the base input price. 18,000 shared tokens on each request. About 600 failing builds repaired a week. | Summarizing the shared content into a digest. It cuts cost but drops policy content that answers need. | 8 |
| **Stable content before changing content** | If changing content sits before or inside a stable prefix, choose moving it after the cache breakpoint so the prefix stays identical. Fact: The system block is 3,000 tokens and the user context is 500 tokens. The hit rate is 3 percent against a 5 percent break-even. Default cache lifetime is five minutes. | Placing a changing block first, since any change at or before the breakpoint causes a cache miss. | 7 |
| **Check hit rate first** | If a prefix repeats or changes over time, choose checking hit rate against break-even before counting cache savings. Fact: 8,000-token rulebook prefix on every call. 5,000-token prefix, 15,000 calls per day. 10,000-token prefix, 8,000 calls per day. 12,000-token prefix, about monthly change. | Daily call volume alone. Counting calls ignores reuse, and a shifting prefix caches nothing. | 4 |
| **Planned releases protect cache** | If frequent releases change cached content, choose planned invalidation with fewer releases and monitored cache hits. Fact: Cache order is tools, then system, then messages. | Overwriting a shared prompt file at once. Unplanned edits invalidate caches and change every assistant together. | 3 |
| **Cache a repeated tool block** | If the same large tool block repeats on every request, choose caching it with a breakpoint on the last tool, not trimming it. Fact: 18 tool definitions sent in 40,000 interactive requests a day. A cache read costs at most 0.1 times the base input price. | Shrinking or merging tool definitions. Smaller blocks still travel in full, and each repeat still pays. | 3 |
| **Keep caching at high hits** | If a stable prefix never changes and its hit rate clears break-even, choose keeping prompt caching since reads cost far less. Fact: Cache writes cost 1.25x and reads cost 0.1x. Break-even is about 4 percent in the lesson toy. 3,000-token prefix, 92% hit rate, 25,000 calls per day. | Disabling caching because writes cost 1.25 times more. Reads at 0.1 times dominate at high hit rates. | 2 |
| **Upstream edits reset cache** | If a prompt or upstream edit changes content above a cached block, choose expecting a new cache for each version. Fact: The cache is built in order: tools, then system, then messages. | Blaming cache expiry, or assuming an edited prompt keeps the old cache. Each version starts a separate cache. | 2 |
| **One governed shared Skill** | If one versioned procedure repeats across prompts or teams, choose one governed, versioned Skill shared across them. Fact: The procedure has 15 steps, five teams use it, and it changed twice last month. | Emailing all teams the new procedure. People edit pasted copies, and the copies drift again. | 2 |
| **One-hour TTL for long gaps** | If calls arrive more than five minutes apart, choose a one-hour TTL on the breakpoint after the stable tool list. Fact: A 1-hour TTL keeps the tool list cached across 30-minute gaps. The default cache lifetime is 5 minutes. The 1-hour duration writes cost 2 times the base input price. | A 2-hour TTL on the whole request looks complete. The TTL belongs on a breakpoint, not the request. | 2 |
| **High volume keeps cache warm** | If the same prefix recurs on very high call volume, choose keeping caching because calls arrive before the TTL expires. Fact: The cache TTL is 5 minutes. | Dropping caching because the TTL is only five minutes. Calls arrive often enough to hit before expiry. | 1 |
| **One top-level cache field** | If a multi-turn chat needs caching with no breakpoint edits, choose one top-level cache_control field on the request. Fact: One top-level cache_control field enables automatic caching. | Explicit breakpoints on four blocks look controlled, but they need edits whenever stable content moves. | 1 |
| **Callable action as a tool** | If one callable action gets called from many prompts, choose a tool with a defined schema. | A bigger prompt module with more instructions. Instructions do not create a schema-bound action. | 1 |
| **Separate permissions need subagent** | If a subtask needs different permissions than the caller, choose a subagent with its own tools and context. | A bigger prompt module with more instructions. Prose cannot fence a tool list or permissions. | 1 |
| **Response cache for exact repeats** | If identical prompts repeat at very high rates, choose response caching over prompt caching. Fact: 80%+ exact hits. | Keeping prompt caching only. The model still runs on every identical call. | 1 |
| **Per-user data skips answer cache** | If each answer depends on live per-user data, choose prompt caching plus a tool call, not an answer cache. | Keeping the response cache. A stored answer is per prompt, not per user. | 1 |
| **Store state outside cache** | If state must survive interruptions, choose storing decisions, evidence, and open tasks externally, since caching is not durable memory. | Relying only on prompt caching. Cached prefixes do not hold changing decisions or task status. | 1 |
| **Batch noninteractive workloads** | If a workload is noninteractive and large, choose batch processing and monitor completion and failure categories. | Sending every item synchronously and retrying immediately without backoff. | 1 |
| **Prune stale context content** | If long contexts raise cost but stale content remains, choose pruning content, since caching alone leaves it in context. | Caching the growing conversation indefinitely. It leaves stale content in context and misses the core fix. | 1 |
| **Verify cached answers first** | If a cached answer may not match the new question, choose verifying each claim against retrieved evidence before reuse. | Reusing the nearest cached answer with policy links added. Similar questions can carry different entitlements. | 1 |
| **Expiry after quiet gaps** | If only the first request after a quiet gap misses, choose expiry as the cause and keep the prompt prefix identical. Fact: The quiet gap lasts roughly twenty minutes. | Blaming rate limits on bursts. A rate limit hits later requests, not the first one after a gap. | 1 |
| **Tag runs by prompt id** | If asked which prompts waste cache capacity, choose tagging each run with a prompt id and summing its cache tokens. | Adding a custom span with a token total. Each trace already stores token counts, so this repeats existing data. | 1 |
| **Join small cached blocks** | If small cache-marked blocks show zero reads with no error, choose joining them into one larger cached block. Fact: Six small fragments show zero cache reads. | Removing cache markup because fragments are small. Stable text still qualifies once joined into one block. | 1 |
| **Target the varying input** | If most input tokens differ per request, choose a lever for bulk volume rather than caching a small block. Fact: 300 token instruction block sent with each request. | Caching the 300 token instruction block. Varying article text drives most of the bill, and caching skips it. | 1 |
| **Minimum cacheable length** | If a marked prefix is below the minimum cacheable length, choose expecting no caching, with no error returned. Fact: Minimum cacheable prompt length ranges from 512 to 4,096 tokens. | Blaming cache expiry between requests. The default lifetime is five minutes, so the entry stays. | 1 |

## D3 Integration

::: meta
Weight: 19%. 175 rules.
:::

```markmap
# D3 Integration
## D3.1 Tool capability scope
### Remove tools no task needs
### Merge duplicate tools
### Expose tools by role
### Return only needed fields
### Deny or read-only block
## D3.2 Authentication and authorization in integrations
### Scope from verified identity
### Credential per caller
### Code check before side effects
### Check token audience
### Per-user OAuth with checks
## D3.3 Accuracy and latency trade-offs
### Optimize dominant stage
### Stream early text
### Run independent lookups concurrently
### Parallel calls with stall deadlines
### Measure tail percentiles
## D3.4 Observability at scale
### Correlate one run across hops
### Request-level audit trail
### End user on each request
### Versions on every request
### Per-hop durations in one trace
## D3.5 The RAG pipeline
### Search blocks with citations
### Add context before indexing
### Chunk by document structure
### Grounding check before shipping
### Retrieval over fine-tuning
## D3.6 Retrieval strategies
### Live tool for changing values
### Metadata filters before ranking
### Keyword plus semantic retrieval
### Keyword index for exact codes
### Dependency links with passages
## D3.7 Integration mechanisms
### Shared MCP server for consumers
### Direct API for one consumer
### CLI wrapper for CLI-only capability
### Typed API over CLI wrapper
### Governed API for scheduled jobs
## D3.8 Progressive discovery and monolithic context
### Progressive tool discovery
### Full schemas under tight SLA
### Skills load on demand
### Standard calling for frequent tools
### Filter tools by access first
```

### D3.1 Tool capability scope

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Remove tools no task needs** | If a tool that no current task needs stays in the config, choose removing it from the tool list, since logs do not remove risk. Fact: The tool was unused for 6 months. Agent carries 24 tools. | Logging each call or keeping the idle tool. Logs watch the risk and leave the tool armed. | 11 |
| **Merge duplicate tools** | If two or more tools do the same job, choose one merged tool with one clear description and remove the rest. Fact: Tool description detail is the most important factor in tool performance. 18 tools. | Keeping both tools or renaming one. Both still split the choice and raise wrong-tool picks. | 8 |
| **Expose tools by role** | If users or roles should see only some tools, choose exposing only the tools their role, tenant, or task permits. Fact: Most users need fewer than ten tools. About 400 overlapping tools. | Showing every tool with a warning, then rejecting forbidden calls. The model still sees and selects forbidden tools. | 8 |
| **Return only needed fields** | If a tool returns fields or identifiers the task never reads, choose narrowing each result to the needed fields only. Fact: The task needs only the customer name and tier. Each tool call returns about 40 fields, and the agent reads three. Twenty accounts at about 3,000 tokens each per call. | Logging the exposure or telling the agent to ignore fields. Tokens still enter context, and logs do not remove data. | 4 |
| **Deny or read-only block** | If a task must never call a write or delete tool, choose a deny rule or read-only access that removes the tool. | Tool search or a system prompt ban looks like a block. A deferred tool still loads, and prompt rules can be overridden. | 2 |
| **Split agents or discover tools** | If one flat tool list grows across many domains, choose separate agents per domain or progressive tool discovery. Fact: 40 tools. Tool selection errors sit at 22 percent. | Keeping one flat list or rewriting wording. Wording helps at the margin, and the wide choice stays. | 2 |
| **Shared schemas for redundant tools** | If redundant tools each publish full schemas and fill context, choose shared schemas and keep separate tools only where behavior differs. Fact: Maintenance systems span 40 plants. | Shortening each description while keeping the full cross-plant catalog. The catalog still fills context. | 2 |
| **Defer rare tools** | If many tools inflate each call but all must stay available, choose tool search that defers rare tools and keeps common tools active. Fact: A deferred tool with cache_control returns a 400 error. | Adding cache_control to deferred tools looks like a cost fix. A deferred tool with cache_control returns a 400 error. | 1 |
| **Gate money tools in code** | If a tool can move money, choose a code check that authorizes each call before the tool runs. | Trusting the model to decline bad refunds. The prompt alone cannot carry this control. | 1 |
| **Logging is not removal** | If a destructive tool misfired and the fix only adds logging, choose removing the tool or gating it before each call. Fact: The agent has 25 tools. | Keeping all tools and logging every call. The log records the next deletion while the permission stays armed. | 1 |
| **Confirm and cap destructive actions** | If a destructive tool must stay and the model may misread the request, choose a code confirmation step and capped targets. | Adding a second model to review each call. The reviewer reads the same misread request. | 1 |
| **Confirm broad writes** | If reads are broad but writes have consequences, choose minimum write scopes, argument validation, and human confirmation. | Letting Claude execute every write and relying on issue history to restore records later. | 1 |
| **Keep gated heavy-use tool** | If a heavily used tool already has proper gating, choose keeping the tool active. Fact: The refund tool is used 500 times a day. | Removing the refund tool because refunds are sensitive. The gate already handles that sensitivity. | 1 |
| **Cap tool scope in schema** | If a tool has no limit but the task needs far less, choose capping the tool in its schema to the task scope. Fact: At most 100 rows per task. | Keeping the export and adding logs. Logs watch the damage but do not limit what the tool can export. | 1 |
| **Typed enum for sibling tools** | If many sibling tools have near-identical schemas, choose consolidating them into fewer tools with a typed enum. Fact: 36 tools with an 11 percent selection error rate. | One free-text execute tool. Typed fields and validation are lost, so errors move into server parsing. | 1 |
| **Validate typed fields on server** | If each operation still needs typed, validated fields, choose validating type-specific fields on the server after consolidation. | Enabling tool search alone. Search loads definitions but does not fix confusion between sibling tools. | 1 |
| **Prefix tool names by service** | If tools from several services have vague names, choose prefixing each tool name with its service name. | Moving to a larger model to tell similar tools apart. A better model cannot fix weak names and descriptions. | 1 |
| **Describe each tool purpose** | If two tool descriptions are identical, choose rewriting each one to say which records it searches and when to use it. Fact: Detailed tool descriptions are the most important factor in tool performance. | Retrying with the other tool after an empty search. That handles the wrong pick only after it happens. | 1 |
| **Restore removed tool with gates** | If a removed delete tool becomes necessary again, choose restoring it with monitoring and pre-action approval. Fact: 10-minute SLA. | Restoring it unguarded for speed. Deletion is irreversible, so it needs a gate. | 1 |
| **Typed tools over free-form command** | If governed access is required, choose discrete typed tools over one free-form command tool that accepts arbitrary instructions. | One free-form command tool. It hides capability bloat while widening the execution surface. | 1 |

### D3.2 Authentication and authorization in integrations

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Scope from verified identity** | If access depends on a value the user types, selects, or can edit, choose scope from the verified identity checked in server code. | Trusting a chat name, dropdown, or profile field. A user claim convinces the model, not the lock. | 9 |
| **Credential per caller** | If an audit must name who caused each action, choose a separate credential or verified identity for each caller on every request. Fact: The team sends 50,000 actions a day through one shared credential. Three teams share one key. | Logging a name beside a shared credential or key. A logged or typed name does not authenticate the actor. | 8 |
| **Code check before side effects** | If a tool moves money or changes records, choose a code check of identity and approval before the tool runs, and deny when either is missing. Fact: 1,000 rows. | A system prompt rule or a second model review. The model still decides, and it reads the same untrusted inputs. | 6 |
| **Check token audience** | If a valid token could be issued for another server, choose checking that this server is the named audience and rejecting others. Fact: MCP servers must validate that an access token was issued for them as the intended audience. | Trusting TLS or adding scopes. Scopes limit actions and TLS protects transit, but neither proves the intended audience. | 4 |
| **Per-user OAuth with checks** | If actions need consent, isolation, or revocation per user, choose per-user OAuth with audience, tenant, or case checks on each request. | Keeping the shared token and adding a typed name or email for audit. Typed values cannot prove who acted. | 4 |
| **No token passthrough** | If a client token is forwarded to another service, choose separate server-side credentials issued for that service, not the incoming token. Fact: The token audience must be the MCP server. | Rotating tokens more often or sharing one downstream key. Rotation does not fix a token issued for another resource. | 3 |
| **Keep secrets out of context** | If a credential would sit in model context, prompts, or shared project files, choose server-side secret resolution or a per-laptop setting. | Telling the model to hide the key, or keeping the key in CLAUDE.md. Both expose it to every session. | 3 |
| **Check what callers may do** | If identity checks pass but a caller takes an action it may not take, choose adding checks on what each caller may do. | Hardening sign-in or retesting identity. Identity was correct, so the missing permission check stays missing. | 3 |
| **Enforce access at the resource** | If access rules must hold for every caller, choose enforcement at the server or record system, not in the prompt or agent. | A prompt rule or a permission matrix document. Neither enforces access on the protected operation. | 2 |
| **Filter documents before retrieval** | If restricted documents must stay hidden from the model, choose access filters applied before retrieval adds context. | Retrieving everything and hiding restricted content at render time. The model already saw it. | 2 |
| **Scoped service identity** | If a shared tool runs on credentials of one person, choose a scoped service identity with its own rotation and attribution. | Working credentials look fine. Personal credentials in shared config remove attribution and leave with the developer. | 1 |
| **STDIO key in environment variable** | If a local STDIO server needs an API key, choose reading it from an environment variable set in the server config. Fact: The MCP specification says STDIO servers should not follow the OAuth authorization flow. | Running the OAuth flow on every start. The MCP specification says STDIO servers should not follow the OAuth authorization flow. | 1 |
| **Local STDIO skips OAuth** | If an MCP server runs over stdio as a local process of the user, choose inheriting the user trust with no OAuth. | Requiring OAuth for every server. A local server has no network boundary, so OAuth adds only config cost. | 1 |
| **Remote MCP needs OAuth** | If an MCP server is remote over the network to company data, choose OAuth so the server can prove who calls. | Skipping auth because the CRM trusts the network. The network is not a principal and cannot prove the caller. | 1 |
| **Federate IAM identity on AWS** | If IAM must control each caller and the workload has no user consent flow, choose outbound web identity federation with SigV4 signing. Fact: Outbound web identity federation is disabled by default. | An OAuth consent screen looks like user control, but Claude Platform on AWS does not support OAuth. | 1 |
| **One workspace per tenant** | If tenants must not share prompt caches or API keys, choose one workspace per tenant with each key scoped to its workspace. | A tenant header in one workspace looks like isolation. Both tenants then share one cache and one spend limit. | 1 |
| **Monthly spend limit per tenant** | If each tenant needs its own monthly spend limit, choose a monthly spend limit on each tenant workspace. Fact: The Default Workspace cannot be renamed. | Renaming the Default Workspace to one tenant. The Default Workspace cannot be renamed. | 1 |
| **Human approval for live changes** | If a tool change affects cost or coverage immediately, choose least-privilege access plus human approval before the change takes effect. | Granting broad benefits permissions so missing scopes never interrupt enrollment. Broad access widens the change risk. | 1 |
| **Explicit consent for sensitive actions** | If an action is sensitive, choose explicit consent and a narrower scope than ordinary status reads. | Allowing reads across all records with the shared credential. It exposes the case of every resident. | 1 |
| **Bind identity and study** | If access depends on an approved study, choose binding researcher identity and study identifier to every protected tool request. | Granting access from department membership, since departments review researchers annually, not per study. | 1 |
| **Filter discovery by authorization** | If discovery could expose unapproved actions, choose filtering the catalog by authorization before showing or loading any schema. | Letting employees browse the connector catalog before sign-in, then checking permission only at execution. | 1 |

### D3.3 Accuracy and latency trade-offs

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Optimize dominant stage** | If the p95 total exceeds the SLA and one or two stages hold most of it, choose optimizing those stages first. Fact: Rerank p95 is 1.8 s. Model reasoning p95 is 2.2 s. Rerank 2.1 s and model 2.4 s of 5.5 s total. OCR 2.5 s of 4.5 s total. Vector search 2.3 s of 4.0 s total, SLA 2.0 s. Detect 1.9 s and classify 2.0 s of 4.4 s total, SLA 2.5 s. SLA 3.0 s. | Optimizing the smallest stage, such as parse or download. Cutting a small stage cannot close the gap. | 5 |
| **Stream early text** | If users must see text before a long reply finishes, choose streaming the response as tokens arrive. Fact: Streaming does not reduce the total generation work. Generation takes 14 seconds for a 900-word clause. | Fast mode looks like a fix, but its speed gain is output tokens per second and total work stays the same. | 3 |
| **Run independent lookups concurrently** | If independent lookups run one after another under a latency budget, choose concurrent execution within a time budget, keeping dependent steps in order. Fact: Parallel tool use runs independent calls concurrently. | Keeping stages sequential, or switching to a faster model. Model speed does not fix sequential calls. | 3 |
| **Parallel calls with stall deadlines** | If one stalled tool delays a time-critical response, choose parallel calls with per-tool deadlines and streamed partial results. Fact: p99 delays above 40 seconds on major incidents. | Waiting for every tool with no deadline. One stalled dependency then blocks all evidence. | 3 |
| **Measure tail percentiles** | If an average meets the target but slow replies remain, choose measuring the 95th percentile or deadline-based latency. Fact: The SLA requires 95 percent of replies within 4 seconds, and the load test average is 2.5 seconds. | Optimizing or approving on average latency only. Averages hide the slow replies that cause the most harm. | 2 |
| **Cut stage with most ms per point** | If p95 breaks the SLA and stages differ in latency and accuracy gain, choose cutting the stage with the most ms per accuracy point. Fact: Rerank costs 700 ms for 1 accuracy point. Reasoning gives 450 ms per point. The p95 SLA is 2 seconds. The accuracy floor is 90 percent. | Cutting the stage with the most raw milliseconds, or the verification stage. Raw ms ignore accuracy gain, and verification guards the floor. | 1 |
| **Batch non-urgent bulk runs** | If no user waits and results can arrive within a day, choose one Message Batch and read results after processing ends. Fact: Batch usage is charged at half the standard API price. | Standard calls look simple, but they keep standard pricing for a job that can wait a day. | 1 |
| **Lower effort for simple requests** | If many requests are simple and medium effort meets the floor, choose lower effort for only the simple requests. | A larger model at high effort looks safer, but each call takes longer and can miss the latency target. | 1 |
| **Ask for shorter answers** | If output length adds time to each answer, choose a prompt that asks for a shorter answer. | Fast mode looks like a latency fix, but this stem points to output length instead. | 1 |
| **Predict wait from reply length** | If a synchronous reply roughly doubles in length, choose expecting the wait to roughly double too. Fact: Generation takes 9 seconds for a 600 word decision. | Predicting the same wait because the list looks short. Generation time follows tokens, not formatting. | 1 |
| **Count untouched latency time** | If a faster tier cuts only inference time, choose adding back the untouched time before judging the latency target. Fact: A run takes 76 seconds, with 58 seconds of inference. | Claiming the target is met. Halving inference leaves about 29 seconds, plus all time outside inference. | 1 |
| **Cut round trips in one block** | If inference between many sequential tool calls dominates latency, choose running the calls in one orchestrated code block. Fact: Runs take 90 seconds and the target is under 30 seconds. | Moving to a faster model tier. Forty round trips still remain, far above the target. | 1 |
| **Remove unmeasured slow stage** | If a stage has no measured gain and p95 is over the SLA, choose removing that stage as a tested change. Fact: The p95 is 200 ms over the SLA. | Moving the tone check after the response is sent so it leaves p95. The cost and open question remain. | 1 |
| **Regional measurement for global routes** | If a route must serve globally, choose representative regional tests of latency, cost, and capability over one median. | One regional latency benchmark and choosing the lowest median response time for global use. | 1 |
| **Check tool arguments per case** | If tool calls may carry wrong policy numbers or amounts, choose checking tool arguments against the case record on every case. | Counting daily conversations by channel. Volume shows workload, not whether tool arguments are correct. | 1 |
| **Compute binding charges in code** | If binding charges must be exact and reproducible, choose a controlled calculation service instead of model arithmetic. | Embedding statutory formulas in the system prompt so Claude computes the charges unaided. | 1 |
| **Structured outputs for parsers** | If free-text replies break a parser and trigger retries, choose structured outputs with a JSON schema. Fact: About five percent of replies fail the parser. | Adding examples of valid JSON to the prompt. Examples do not enforce the schema, so failures still occur. | 1 |
| **Load test before setting latency SLA** | If a latency SLA comes from a small pilot, choose a load test at expected launch traffic before setting the number. Fact: The pilot had 5 users and took about 8 seconds, and launch expects 3,000 users. | Agreeing to 12 seconds from pilot margin. That ignores how load raises response times. | 1 |
| **Explicit stop condition** | If an agent loops until it has enough and has a time target, choose an explicit stop condition and a time limit. Fact: Every run must return inside four minutes. | Stopping at the first empty search. The design never wrote that stop rule, so empty results trigger more searching. | 1 |
| **Spend latency budget on accuracy** | If the SLA is loose and errors are costly, choose spending the latency budget on accuracy. | Cutting verification because the SLA outranks correctness. Verification keeps the accuracy floor honest. | 1 |
| **Rerank a bounded candidate set** | If reranking all candidates breaks the latency budget, choose reranking a small candidate set that meets measured recall and latency targets. | Reranking the complete corpus before filters. That is excessive and defeats staged retrieval. | 1 |

### D3.4 Observability at scale

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Correlate one run across hops** | If one run or request cannot be traced across hops, agents, or retries, choose one correlation ID passed through every hop and queue. Fact: 14 tool calls linked by one run id. | Adding more log lines per hop. Unlinked events stay unlinked and add only noise. | 11 |
| **Request-level audit trail** | If auditors or a replay must name who approved and what ran, choose a request-level audit trail linking approval, arguments, and outcome. | Logging sampler settings, full prompts, or usage totals. None names the approving gate or the outcome. | 4 |
| **End user on each request** | If traces must name the user behind a shared credential or user cost, choose adding user and tenant identity to the telemetry of each request. Fact: 3,000 customer accounts share one Anthropic credential. | Enabling full content capture or prompt logging. Prompts show what was asked, not who asked. | 2 |
| **Versions on every request** | If ratings or outcomes fall after prompt, model, or schema changes, choose recording each model, prompt, and schema version on every request. | Moving all chats to another model or pausing prompt updates. Both guess a cause without per-request data. | 2 |
| **Per-hop durations in one trace** | If a failed step could be slow or dropped, choose per-hop durations in one trace tied to a single run ID. | Adding a second model or queue. Neither shows how long each existing hop takes. | 2 |
| **Tokens and dollars per hop** | If cost per task must be attributed, choose tagging each task with IDs and recording tokens and dollars per hop. | Logging full traces on every call, or cutting sessions per day. The first costs too much, and the second hides the driver. | 2 |
| **Fix context propagation for nesting** | If runs do not nest under their caller in traces, choose fixing trace context propagation so the caller opens an active span. | Adding identity attributes or blaming missing end-user tags. Attributes answer who, not what caused the run. | 1 |
| **Metadata-only span per hop** | If a review must find which hop acted and prompt text must stay out, choose one trace with a span per hop in metadata-only mode. Fact: Metadata only mode keeps prompt text out of the spans. | A usage report by hour. It groups token totals by model, workspace, or key, not by tool call. | 1 |
| **Add per-hop tracing first** | If logs miss tool calls and per-hop decisions after a money error, choose adding per-hop tracing before investigating. Fact: One request id ties all hops, with tokens and cost recorded per hop. | Raising log retention from 7 to 90 days. Longer retention keeps the same missing hop data. | 1 |
| **Sample deep traces at scale** | If full traces cost more than the model calls, choose sampling deep traces and keeping skeleton traces for the rest. Fact: Volume is 10 million agent calls per day. | Keeping full traces for 90 days and deleting the rest. Skeleton traces still cannot replay a failure. | 1 |
| **Keep every error trace** | If sampling is used at high volume, choose keeping every error trace in full so failures stay visible. | Tracing nothing and relying on user complaints. Complaints miss silent failures. | 1 |
| **Redact before trust boundary** | If traces with secrets cross to a third party, choose redacting secrets and PII in code before the trust boundary. | Stopping user message tracing entirely. That protects secrets by destroying the failure signal. | 1 |
| **Scheduled run is a root trace** | If a run has no calling request above it, choose reading it as its own root trace that still reports. | Predicting that telemetry stops arriving. Export is set on the process, so spans still arrive at top level. | 1 |
| **Org spend over time via usage API** | If finance asks for organization-wide spend over time, choose the usage and cost API for historical spend. Fact: Trace retention is 30 days. | Keeping traces for a year. Per-run traces need manual aggregation, so the grain stays wrong. | 1 |
| **Cost report by workspace** | If finance reconciles spend by workspace, choose the cost report with an Admin API key, grouped by workspace. Fact: The cost report returns USD totals and groups results by workspace. | Input token totals from app responses look exact, but finance needs platform cost totals for billing. | 1 |
| **Pin OTLP endpoint in managed settings** | If the telemetry destination must stay fixed for every developer, choose pinning the OTLP endpoint and credentials in managed settings. Fact: Claude Code ignores OTel exporter variables in project settings. | A project setting that enables telemetry looks simple, but Claude Code ignores its OTel exporter variables. | 1 |
| **Log MCP tool arguments** | If MCP tool arguments must appear in the audit trail, choose setting OTEL_LOG_TOOL_DETAILS to 1. Fact: OTEL_LOG_TOOL_DETAILS logs MCP server names, tool names, and input arguments. | Logging user prompts looks like the capture switch, but it does not log MCP tool arguments. | 1 |
| **Log schema version and tool IDs** | If logs lack raw tool calls and schema version, choose adding schema version, tool use ID, and validation result to future logs. | Migrating to a different Claude model. That adds a new variable before the current tool contract is tested. | 1 |
| **Diagnose before masking with retries** | If the failure source is unknown, choose request-level diagnosis instead of server retries that hide the cause. | Retrying failed tool calls up to three times. Retries hide expired tokens and add load downstream. | 1 |
| **Tail latency per segment** | If averages hide severe tail latency for small tenants, choose tenant-safe segments reported with tail percentiles. | Alerting only on global averages. Averages hide outliers that affect small tenants. | 1 |
| **Session event stream** | If operators see only final session status, choose consuming the event stream to record each agent step, tool call, and error. | Reviewing failed sessions by hand. Guesses replace evidence because steps were never recorded. | 1 |
| **Log each step under one claim ID** | If a multi-step chain gives a wrong result, choose logging the input and output of each step under the same claim ID. | Asking the letter step to recalculate the payout. That repeats the error without naming the failed step. | 1 |
| **Ready-made Datadog integration** | If Datadog needs token use, cost, and spend alerts, choose the ready-made Claude integration instead of custom code. | Building a custom pipeline for all three views. It repeats work the integration already gives. | 1 |
| **Custom logging for app-only data** | If a view needs data only the app knows, choose custom logging in the app for that view. | Dropping the draft rewrite view, since the integration covers only usage and cost views. | 1 |

### D3.5 The RAG pipeline

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Search blocks with citations** | If citations must name sources or come out wrong or break on wording changes, choose search result blocks with source and title, and citations enabled. Fact: Citations are disabled by default. Each search result block carries a source and a title. | Pasted plain text with source tags or regex parsing. Tags drift and point to the wrong document. | 4 |
| **Add context before indexing** | If a chunk loses its subject, section, or source when cut, choose adding that context to each chunk before indexing. Fact: Retrieval misses about 1 in 5 questions. Documents are split into fixed 500-token chunks. The context line names the handbook and the section title. | A larger embedding model or wider reranking. Neither restores a subject the chunk never states. | 4 |
| **Chunk by document structure** | If fixed cuts split clauses, sections, or agenda items, choose chunks split at document structure, each with metadata. Fact: The corpus holds 50,000 contracts that change weekly. Fixed 500-token chunks cut meaning. | One fixed token size for every collection. It cuts clauses, agenda items, and map labels apart. | 3 |
| **Grounding check before shipping** | If a cited claim can contradict or fail to support its source, choose a grounding check against each source chunk before shipping. | A stronger reranker. Ranking already found the chunk, so ranking was not the failure. | 3 |
| **Retrieval over fine-tuning** | If knowledge changes often or each decision needs a source rule, choose retrieval over fine-tuning. Fact: The handbook updates every month. | Fine-tuning the handbook into weights. Weights go stale at each update and cannot cite a source. | 2 |
| **Fix chunker before embeddings** | If the chunker splits table rows or quality drops after re-ingestion, choose fixing or rolling back the chunker before any embedding change. Fact: Recall fell from 88 percent to 71 percent after re-ingestion. | Approving a larger embedding model. Better vectors still retrieve broken or mid-paragraph chunks. | 2 |
| **RAG for large changing library** | If the document library is too large for the prompt and changes or needs citations, choose a RAG pipeline over large-context prompting. Fact: 4,000 contracts, updated weekly. | Stuffing every document into the window. Changing documents go stale, and the budget breaks. | 2 |
| **Citation support check** | If a citation may point to a page that contradicts the claim, choose a check that the cited span supports its claim. | Keeping citation presence as proof. A real marker on a contrary page builds false confidence. | 2 |
| **Two verification checks** | If citations must be trusted, choose grounding checks on each claim plus citation support checks on the cited spans. | Bigger chunks or chunking changes. Chunk size changes retrieved content, not claim verification. | 2 |
| **Section boundaries for manuals** | If answers depend on section headings and nearby warnings, choose section-boundary chunks with modest overlap and section context. | Fixed 800-token chunks with only a title. Cuts separate procedures from their warnings. | 2 |
| **Legal clause structure chunks** | If clauses or claims need parent context and filters on date or jurisdiction, choose structure-based chunks with parent links and metadata. | Equal token chunks. They split claims from support and cannot separate superseded law. | 2 |
| **One custom block per row** | If each citation must point to one table row, choose one custom content block per row, sent as a custom content document. Fact: Custom content documents keep blocks as they are, with no further chunking. | Contextual retrieval looks like a table fix, but the docs do not describe it. | 1 |
| **Reranker reorders candidates** | If the right passage is in the candidates but ranks low, choose adding a reranker that reorders candidates for the query. | A larger generation model looks like the fix, but it does not change the candidate order. | 1 |
| **Send only top passages** | If the answer model needs the best passages, choose sending only the top reranked passages to it. | Setting input_type to None changes raw similarity, but it adds no reorder step for the query. | 1 |
| **Full pipeline for cited answers** | If every claim must cite its exact source, choose the full retrieval pipeline with a code check that each claim maps to a cited chunk. | Answering from training data. With no retrieved source, no citation is possible. | 1 |
| **Large context for frozen corpus** | If the library is small and frozen and citations are not required, choose large-context prompting over RAG. Fact: The library holds 20 pages. | Keeping the RAG pipeline. Its stages now add cost without a benefit. | 1 |
| **Proportional citation verification** | If answers are low-stakes internal drafts, choose citation presence checks plus sampled support checks. | Full entailment checks on every claim. Verification cost then exceeds the error cost. | 1 |
| **RAG stage order** | If asked what follows retrieval, choose rerank, then context assembly, then generation. | Ingestion and indexing come before retrieval, not after it. | 1 |
| **Metadata fault at parse time** | If citations point to page numbers that do not exist, choose fixing the parser's page tracking at ingest, not retrieval. | Retrieval fixes. The wrong chunk is not the cause, since the bad page numbers come from parsing. | 1 |
| **Generation layer failure** | If retrieved chunks are correct but answers ignore them, choose a fix in generation, such as the prompt, the model, or a grounding gate. | Retrieval, because the answers are wrong. Correct chunks show that retrieval already passed its check. | 1 |
| **Chunk by study structure** | If chunks separate findings from cohort and limits, choose natural sections and tables with metadata and parent-child links. | Indexing only abstracts. Abstracts omit tables, subgroups, and limitations. | 1 |
| **Index drawings with revisions** | If retrieved drawings lose their governing context, choose indexing captions, referenced sections, revision metadata, and parent-child links. | Storing drawings apart from specifications and reconciling revision conflicts after the answer. | 1 |
| **Edition hierarchy metadata** | If the corpus changes by edition, choose attaching section hierarchy and edition metadata to every chunk. | Embedding each full manual as one vector. Document similarity cannot locate the procedure or its warning. | 1 |
| **Filter by product revision** | If the correct remedy depends on product revision, choose filtering candidates by product family and revision before reranking. | Selecting only the newest revision regardless of product, which may give an incompatible procedure. | 1 |
| **Passage-level source structure** | If passages arrive as plain text, choose passage-level structure with source fields instead of one merged file. | A merged attached file. Citations then point to the whole file, not the supporting passage. | 1 |
| **Native citations while writing** | If users must verify each claim, choose native citations generated while writing, not sentence matching afterward. | Matching sentences to similar passages afterward. Similarity does not prove the passage supports the claim. | 1 |
| **Index tables as records** | If flattened tables return wrong rows or years, choose indexing tables as structured records with metadata filters. | Shrinking chunks or adding a reranker. Flattened rows still lose their headers and year. | 1 |
| **Keep stable documents indexed** | If documents such as policies and route guides rarely change, choose keeping them in a retrieval index. | Moving them to live tools. Rarely changing text gains nothing from live queries. | 1 |
| **Quote sources before answering** | If reviewers must trace answers to source text, choose having the model quote the passages it relies on. Fact: The 180-page handbook fits inside the prompt window. | Blaming context capacity. The whole prompt fits the window with room to spare. | 1 |
| **Per-passage source metadata** | If each sentence needs its exact source passage, choose per-passage source metadata over archiving retrieved sets. | Archiving every retrieved set. Knowing what was retrieved does not show which sentence used it. | 1 |

### D3.6 Retrieval strategies

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Live tool for changing values** | If the answer changes faster than the index refresh or cache lifetime, choose a live tool call for the current value. Fact: The index refreshes hourly. The index rebuilds every 60 minutes. Positions update every 30 seconds under a one-hour cache. Prices move every second. Locations update every few minutes. Inventory changes every minute. The six-hour index serves about 60,000 questions a day. | A faster index refresh or a longer cache. Both still serve a snapshot that lags the live value. | 8 |
| **Metadata filters before ranking** | If a query sets exact limits on stored fields such as state, year, date, or status, choose metadata filters applied before ranking. Fact: Twelve states, each with one version for each of the last five years. Ticket date and refund amount are stored as fields. | A better embedding model or a prompt rule. Similarity still ranks off-limit items high. | 6 |
| **Keyword plus semantic retrieval** | If queries mix exact identifiers with paraphrases, choose keyword and semantic retrieval, merged before the top results reach the model. | A bigger embedding model or more semantic candidates. Vectors still miss exact codes. | 6 |
| **Keyword index for exact codes** | If embedding search misses exact codes or part numbers, choose adding a keyword index, or a keyword search for the exact term. Fact: The corpus holds 200,000 technical articles. A keyword index such as BM25 matches the exact string. | An embedding model alone. It matches by meaning and can rank similar codes above the exact one. | 4 |
| **Dependency links with passages** | If the answer depends on links between specific entities, choose dependency records for exact links plus passages that explain each link. Fact: About 12,000 assets in the plant. | Full inventory and manuals in the prompt. Context cost grows and the chain between assets stays untraced. | 2 |
| **Semantic search for meaning** | If queries or documents use different words for one meaning, choose semantic embedding search over text matching. | Keyword search. It misses synonyms such as rain-proof for waterproof and finds only reused words. | 2 |
| **Rerank before sending chunks** | If the right chunk is retrieved but answers miss it, choose a reranker that passes only the top few chunks to Claude. Fact: The correct chunk sits in the 200 candidates for 96 percent of questions. A reranker orders chunks by relevance to the query. | Retrieving more candidates or rebuilding the index. More candidates dilute the set. | 2 |
| **Enforce access filter before scoring** | If access varies by user, choose the metadata ACL filter before scoring, enforced in code. Fact: The assistant serves 10,000 employees. | Dropping the filter for speed. The model does not enforce access control. | 1 |
| **Remote server in mcp_servers** | If the app must not run an MCP client, choose defining the server in mcp_servers and referencing it from one MCP toolset. Fact: The connector supports only tool calls from the MCP specification. | MCP resources look like a live feed, but the connector supports only tool calls. | 1 |
| **Connector beta header** | If the Messages API must call a remote MCP server, choose sending the MCP connector beta header with the request. Fact: The beta header enables the connector. | Copying status into the index every hour looks live, but it is a stored snapshot. | 1 |
| **Daily facts from source system** | If facts change daily, choose a tool call to the source system that carries the requester identity. | Indexing daily headcount and rebuilding nightly. The numbers can lag a full day. | 1 |
| **Tune depth per query category** | If query categories need different evidence, choose tuning depth and reranking per category against tail latency. | Maximizing candidate depth for every query. Extra loosely related passages can distract the model. | 1 |
| **Rerank only ambiguous queries** | If reranking helps only ambiguous queries and latency is strict, choose cheap retrieval with reranking triggered by ambiguity signals. Fact: Reranker adds 350 milliseconds to every request. | Removing reranking everywhere. That gives up quality on ambiguous natural-language queries. | 1 |
| **Revision authority in retrieval** | If superseded values could surface, choose revision metadata that marks the governing version as authoritative during retrieval. | Indexing only the latest drawing image without its captions or related specifications. | 1 |
| **Keep source records** | If reviewers must trace each passage, choose indexing source records with metadata instead of a consolidated narrative. | Summarizing each patent family and discarding office actions after indexing. | 1 |
| **Retrieve one section** | If users ask about one procedure, choose retrieving that section instead of loading complete manuals. | Loading whole manuals on each match. Each question pays for irrelevant text. | 1 |
| **Glossary terms per section** | If translations must use approved terms, choose retrieving glossary terms per section with source evidence kept. | Including the full glossary and checking only term presence. Presence does not prove correct use. | 1 |
| **Versioned index for new embeddings** | If a new embedding model has different dimensions and queries must keep flowing, choose a new versioned index beside the old one. Fact: About 3 million chunks and 50,000 queries a day. | Mixing old and new vectors in one index. Vectors from different models are not comparable. | 1 |
| **Compare relevance before cutover** | If leaders want proof of better relevance before committing, choose labeled-query comparison and gradual cutover with dual reads. | Keeping the old model and adding a reranker. That never tests retrieval with the new model. | 1 |
| **Exact questions need SQL** | If a question needs exact totals or filters over typed tables, choose letting Claude write and run SQL against the schema. Fact: The table has 40 typed columns. | Retrieving 500 rows. A total over a sample is still an estimate. | 1 |
| **External citation lookup** | If a model invents case numbers, choose an external check against a real case database, not more prompt rewrites. Fact: Invention rate fell from 9 percent to 7 percent. | Rewriting the system prompt to forbid invented citations. Eleven rewrites moved the rate only two points. | 1 |
| **Zero results mean coverage gap** | If retrieval returns zero passages, choose checking corpus coverage before changing chunk size. | Shrinking chunks to recover split rules. Chunking cannot recover a topic the corpus never held. | 1 |
| **Reranking cannot restore context** | If retrieved passages still lack their source, choose fixing the indexed text over reranking more candidates. | Retrieving a wider set. Ranking only chooses among unattributed text. | 1 |
| **Check every matching row** | If a total varies across runs on unchanged data, choose checking that the query sums every matching row. | Blaming sampling settings in the model. The input rows differed between runs. | 1 |

### D3.7 Integration mechanisms

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Shared MCP server for consumers** | If several teams or services in several languages need one capability, choose one MCP server that declares the tools once. Fact: Three teams in three languages. Six services in two languages. Five teams in three languages. Six teams need one capability. Four agents and six services make 24 integrations. | Direct clients for each consumer. Each copy duplicates the work and drifts apart. | 10 |
| **Direct API for one consumer** | If one consumer in one language calls one API, choose a direct API call or vendor SDK with no protocol layer. Fact: The pricing API has 8 endpoints. | An MCP server adds a protocol layer that one consumer does not need. | 7 |
| **CLI wrapper for CLI-only capability** | If a capability exists only as a command line tool, choose a CLI wrapper with careful parsing and format-change tests. | An MCP server around the CLI. It pays protocol cost for one use and wraps screen scrapes. | 4 |
| **Typed API over CLI wrapper** | If a vendor offers a stable typed API with versioned schemas, choose the direct API over a CLI wrapper. Fact: The output format changes quarterly. | Keeping the CLI wrapper. Text parsing breaks when the output format changes. | 2 |
| **Governed API for scheduled jobs** | If an unattended job runs fixed, approved steps, choose a scheduled API or CLI workflow over MCP discovery. | MCP discovery of every tool before each run. Discovery widens the authorization scope for fixed work. | 2 |
| **Per-user MCP authorization** | If Claude must read live systems under each user's permissions, choose an MCP connector that passes each user's own OAuth token. | One shared service account or credential. It loses per-user permissions and attribution. | 2 |
| **Context attached by application** | If required context must reach every turn, choose app-controlled read-only context or an MCP resource attached to each request, not a model-called tool. Fact: One turn in eight wrote a query without the schema tool. | A schema tool the model must call. The model may skip it, so some turns run without the schema. | 2 |
| **Block connector tool centrally** | If a connector tool must be hidden before Claude sees it, choose setting its organization control to blocked. | An allow rule. It lets the tool run without a prompt. | 1 |
| **HTTP server via mcp add** | If an internal service runs over HTTP, choose adding it with claude mcp add using the http transport. | An idle timeout of zero. It does not block the connector tool. | 1 |
| **Agent-to-agent for own plan** | If a subtask needs its own plan, tools, and context, choose agent-to-agent with a handoff contract. | A direct API call. A direct call cannot carry its own plan. | 1 |
| **Shared mechanism for many services** | If many services need one shared capability, choose a shared MCP server, library, or service. Fact: Eight services. | Separate reimplementations in each service. Copies of the same logic diverge over time. | 1 |
| **Governed MCP for several apps** | If several Claude applications need governed typed operations, choose maintained MCP servers that expose approved service operations. | Giving each application direct database credentials and vendor schemas in its prompt. | 1 |
| **Local stdio MCP server** | If Claude must discover governed tools on one workstation, choose a local stdio MCP server with constrained tools and explicit permissions. | Wrapping local commands in public REST endpoints and sending workstation credentials with each request. | 1 |
| **Direct invocation of known action** | If the approved action is already known, choose direct invocation instead of an autonomous agent that selects operations. | Agent-to-agent messaging. A second agent adds a delegation boundary to a fixed schedule. | 1 |
| **MCP for dynamic capabilities** | If tools must be discovered during a session by task and permission, choose MCP for discovery and invocation of those capabilities. | Embedding every tool schema in the system prompt. Stale and irrelevant definitions consume context. | 1 |
| **Scoped and observable invocations** | If capabilities change between projects, choose scoped permissions and observable calls over fixed exports or copied commands. | Asking developers to copy commands into terminals. Outcomes go unrecorded. | 1 |
| **Branch on each stop reason** | If responses stop with different stop_reason values, choose handling each value separately instead of one generic display. | Raising max_tokens to the model maximum. It does nothing for refusals or paused turns. | 1 |
| **Resend to resume paused turn** | If a long-running server tool pauses a turn, choose sending the response back in a new request to resume the work. | Retrying from the start. It discards work the server tool already completed. | 1 |
| **Enforce schema during decoding** | If replies fail schema checks and retries drive the slow tail, choose structured outputs that enforce the schema. Fact: About 4 percent of replies fail validation. | Retrying failed replies twice. Each extra attempt lengthens the requests that were already slowest. | 1 |
| **STDIO servers use launch credentials** | If a local STDIO server asks for browser consent, choose credentials from its launching environment. | Moving the server to HTTP. HTTP adds a network listener the local design never needed. | 1 |

### D3.8 Progressive discovery and monolithic context

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Progressive tool discovery** | If a large tool set fills context or costs tokens and each request needs few tools, choose progressive discovery that loads schemas on demand. Fact: The agent has 200 tools and about 100,000 schema tokens per call. A description rewrite takes 3 weeks and progressive discovery takes 2 weeks. Chat latency SLA of 10 seconds. The agent uses 50 tools. 40 tools with a 15 second SLA. 78 MCP tools with Tool Search disabled. A typical task uses three or four of 140 tools. Definitions already fill about a third of the context window. | Rewriting descriptions or loading all schemas up front. Schema tokens still load on every call. | 16 |
| **Full schemas under tight SLA** | If the tool set is small and the latency SLA is tight, choose loading all schemas up front with no discovery round trip. Fact: The tool set has 12 tools. A 2-second chat SLA. 6 tools with an 800 ms SLA. 5 tools with a 1 second SLA. | Progressive discovery. Its extra round trip threatens a tight latency budget. | 4 |
| **Skills load on demand** | If long procedures should load only when a task needs them, choose a Skill that keeps lightweight metadata loaded and reads detail on demand. Fact: Skills on the API run with no network access. Claude first receives lightweight discovery metadata for a Skill. Skills show only short descriptions until a task needs the full procedure. | Pasting all procedures into context, or assuming Skills fetch from the network during a run. | 4 |
| **Standard calling for frequent tools** | If most tools are used in most conversations, choose standard tool calling with all tools loaded. Fact: The batch job has 60 tools. The p95 latency target is 3 seconds. | Deferring tools. A search step then comes before most work can start. | 3 |
| **Filter tools by access first** | If tool access depends on identity or policy, choose filtering the catalog by permission before search or schema loading. | Loading every schema or letting Claude try calls. Trial calls can touch data before access is checked. | 3 |
| **Governed Skill for shared procedure** | If one multi-step procedure must stay consistent across teams or environments, choose a centrally versioned Agent Skill over pasted prompt copies. Fact: The procedure has 15 steps. | Pasting copies into each team or system prompt. Copies drift apart over time. | 3 |
| **Defer rare tools, keep common** | If most tools go unused but a few common tools answer most requests, keep the common tools loaded and defer the rest. Fact: Claude picks the right tool less often above about 30 to 50 tools. | Deferring all tools. Every common call then needs a search round trip. | 2 |
| **Skill description drives loading** | If a Skill never loads or inflates every conversation, choose a one-sentence description that names its task and when it applies. | Moving layout rules into the body, which loads only after the Skill is chosen. | 2 |
| **Loose latency allows discovery** | If the latency SLA is loose, choose progressive discovery, since its extra round trip fits the time budget. Fact: 12 seconds SLA. | Assuming unlimited tokens removes the pressure that makes discovery useful. | 1 |
| **Static subset for known tasks** | If tasks are known in advance, choose a static tool subset for each task instead of discovery. Fact: The surface has 200 tools. | Keeping all 200 tools visible. Unused tools add attack surface. | 1 |
| **Tool search for large catalogs** | If savings come from a very large catalog, choose tool search only when catalog size and sparse use justify its discovery steps. Fact: Another team with a 900-tool catalog saw large savings. | Keeping only the two most used tools loaded. Most conversations still need searches for the other six. | 1 |
| **Auto threshold for tool search** | If tool search must start only past a share of the context window, choose ENABLE_TOOL_SEARCH set to auto. Fact: Auto loads tools upfront until definitions reach 10 percent of the context window. | The alwaysLoad setting looks like a threshold, but it only loads one server's tools up front. | 1 |
| **Keep SKILL.md short** | If a skill guide is long, choose keeping SKILL.md under 500 lines and moving detail into separate files. Fact: The SKILL.md body stays under 500 lines. | Pasting all 1,500 lines into the system prompt, so every request carries the full text. | 1 |
| **Move repeated code into script** | If Claude writes the same code on every run, choose moving that code into a script in the Skill for Claude to run. Fact: Only the script output enters the context, not the script code. | Pasting the full check code into SKILL.md, which loads into context on every run. | 1 |
| **Subagent for extra permissions** | If a procedure needs permissions the caller lacks, choose a subagent with its own scoped tool list. | Keeping the skill. A skill inherits the caller permission envelope. | 1 |

## D4 Evaluation, testing, and optimization

::: meta
Weight: 16%. 180 rules.
:::

```markmap
# D4 Evaluation, testing, and optimization
## D4.1 Evaluation metrics
### Per-group quality checks
### Groundedness of model claims
### Risk-sliced critical error recall
### Completed outcomes over activity
### Defined rubric scale
## D4.2 Evaluation datasets and frameworks
### Sample real production traffic
### Code grader for exact values
### Calibrate LLM judge first
### Adversarial regression suite
### Model grader agreement per criterion
## D4.3 A/B tests and iteration
### Randomized consistent arm split
### Canary cohorts with rollback
### Preregister deciding metric
### Change one component
### Finish committed sample horizon
## D4.4 Diagnosis at the correct layer
### Fix the prompt layer
### Change-day layer suspect
### Isolate causes before changing
### Diagnose cache miss reason
### Re-ingest stale sources
## D4.5 Optimization under quality floors
### Route proven easy requests cheaper
### Separate thresholds per task type
### Batch work without waiting users
### Prompt-cache stable prefix
### Stop budget at plateau
## D4.6 Production monitoring
### Monitor each slice separately
### Measure real outcomes not proxies
### Refresh stale green suites
### Name one alert owner
### Add watch for risk
```

### D4.1 Evaluation metrics

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Per-group quality checks** | If an overall score passes while a group fails, or a rule demands fairness, choose each metric reported per group, not one aggregate. Fact: Rural income statements are 2 percent of the evaluation set. Every document type must reach 95 percent extraction accuracy. | Raising the overall target or trusting model confidence. Averages hide small groups that fail or rank unfairly. | 4 |
| **Groundedness of model claims** | If outputs must not invent or misstate facts, choose groundedness, checking each claim against its source document or transcript. | Tokens per resume, tokens per summary, or actions per minute. Those measure cost or speed, not whether claims are true. | 3 |
| **Risk-sliced critical error recall** | If rare omissions of high-risk items are costly, choose risk-sliced metrics with critical-error recall, correction effort, and separate release thresholds. | Averages, total citation counts, or one accuracy percentage. Averages let rare severe misses hide in passing numbers. | 3 |
| **Completed outcomes over activity** | If activity or deflection metrics look strong, choose end-to-end completion checked against reviewed outcomes, with quality and cost. | Launch activation, deflection, or shorter chats. These reward skipped lookups and ignore corrections and drop-off. | 3 |
| **Defined rubric scale** | If a vague quality criterion gives disputed or shifting scores, choose naming the quality and adding a defined scale with a description per score. Fact: Two reviewers agreed on 19 of 40 outputs. The four reviewers agreed within 3 points. Example scale: clarity from 1 to 5 with a description for each score. | Adding a third reviewer or blaming new reviewers. Voting and staffing leave the vague criterion unchanged. | 3 |
| **Resolution not message quality** | If only the final message is judged, choose measuring resolution rate, including tool failure recovery and correct escalation. | Tone or message length as the gate. Polished text can accompany a wrong rebooking and an unresolved case. | 2 |
| **Vague words become numbers** | If a requirement uses vague words, choose numeric targets such as a p95 limit, cost per unit, or recall line with a held-out set. Fact: Recall at or above 95%, false-positive rate at or below 2%. $2,000 per month for 50,000 chats, $0.04 per chat. | The team feels good, or a vague SLA phrase. Neither gives a metric anyone can check. | 2 |
| **Threshold with sampling method** | If a threshold lacks a measurement method, choose defining the sample, sample size, rater agreement, and review cadence. Fact: CSAT at or above 4.2 out of 5. | A team feeling good or a bare number. Unsampled numbers invite cherry-picked samples, and feelings cannot be checked. | 2 |
| **Primary metric measures the goal** | If a goal has no metric or a green proxy hides a red goal, choose task success with a threshold, guard metrics, and owners. Fact: Users find the needed fact in the summary only 60 percent of the time. Example threshold: 85 percent of tasks resolved without escalation. | Averaging fluency with task success, or rating helpfulness with no rubric. Averages hide the failing goal. | 2 |
| **Blocking guard for unsafe outcomes** | If an unsafe outcome must never happen, choose a blocking guard metric with a zero threshold beside the primary metric. Fact: Unauthorized refunds must be zero. Routing accuracy is 95 percent, which leaves 5 percent of routes wrong. | Accuracy as primary at 99.5 percent, or shipping on accuracy alone. Neither caps unsafe outcomes at zero. | 2 |
| **Score each named quality** | If users or requirements name several qualities, choose a scored check for each quality beside correctness. | One pass or fail score, or blaming ticket volume. A single score hides which quality broke. | 2 |
| **Tool arguments and side effects** | If an agent calls tools that change bookings, choose scoring arguments against the case record and unauthorized side effects, not tool choice alone. | Scoring only tool selection. The right tool can still send a wrong date or make an unauthorized change. | 2 |
| **Source support and compliance** | If answers must come from approved sources or policies, choose claim-level source support, policy compliance, and correct abstention over fluency. | Average response length or reviewer preference for wording. Both can look good while claims lack support. | 2 |
| **Separate privacy and tone metrics** | If replies pass fact checks but fail on privacy or tone, choose a separate metric for each failure type. Fact: An LLM grader can rate each reply on a scale from 1 to 5. | A stricter fact check or one overall quality score. Each hides room number leaks or argumentative tone inside a passing number. | 1 |
| **Cost per successful refund** | If the budget binds, choose cost per successful refund as the primary business metric. | p95 latency as primary because users wait. Latency is not the constraint this budget names. | 1 |
| **Primary metric with threshold** | If a release needs one primary metric, choose the metric that measures the goal, with its threshold and owner set before tuning. | A fluency score up 12 percent looks like a win, but it does not measure the goal and has no threshold. | 1 |
| **Daily spend per task** | If spend falls but completed tasks fall more, choose daily spend divided by completed tasks for each model version. Fact: The Cost API supports only daily buckets. | One-minute Cost API buckets look right, but the Cost API supports only daily buckets. | 1 |
| **Time to first token** | If a streaming feature needs a latency metric, choose time to first token for streaming calls and baseline latency for other calls. Fact: The Usage API reports token counts, not response times. | Usage API latency looks right, but the Usage API reports token counts, not response times. | 1 |
| **Cost per task beside threshold** | If a dashboard must show cost beside a quality threshold, choose cost per completed task with daily totals beside the threshold. | Twenty latency percentiles for every route look thorough but omit cost beside the quality threshold. | 1 |
| **Cost per resolved case** | If leaders need efficiency without customer harm, choose cost per resolved case and false-refusal rate by case type over time. | Average customer rating as the main correctness measure. Generous but wrong settlements can still score high. | 1 |
| **False-refusal rate gate** | If the update may refuse legitimate requests, choose a false-refusal rate on benign sensitive-sounding requests with an agreed threshold. | Overall refusal rate read as safer. Fewer refusals do not show that blocked requests were harmful. | 1 |
| **Jailbreak rate on adversarial set** | If security needs jailbreaks to stay hard, choose jailbreak success rate on a maintained adversarial set with a maximum threshold. | User-reported safety incidents after launch. They appear only after release, too late to gate it. | 1 |
| **Rates by category before launch** | If gates must catch regressions before each launch, choose rates by request category against the current release, blocking regressions. | Average one-week beta satisfaction. An average hides category regressions and says nothing about safety. | 1 |
| **Clause-level precision and recall** | If missed items cost more than extra flags, choose clause-level precision and recall plus review burden, latency, and cost. | Tracking only recall, since false positives look harmless when reviewers can remove them. | 1 |
| **Recall on vulnerability classes** | If the goal is to catch real defects, choose recall on known vulnerability classes as the primary metric. | Lines reviewed per minute measures speed, not bugs caught. | 1 |
| **Compare against direct prompting** | If a prompt design claims improvement, choose comparing it with direct prompting on representative cases using predefined coverage and accuracy criteria. | Staged prompting only when audits feel hard, which leaves routing subjective and without success thresholds. | 1 |
| **Error slices by user condition** | If average accuracy hides failures for some users, choose error slices by condition, severity, and human correction paths. | Requiring repeated requests until transcripts match adds burden and proves nothing about correct understanding. | 1 |
| **Team owns its measurement** | If a team needs failure rates, choose measuring them in its own evaluation, not asking affected users to log failures. | Asking rural branches to log every misread. Routine measurement should not depend on the people harmed. | 1 |
| **Drop the critique loop** | If a critique loop has no written quality standard and no measured gain, choose dropping the loop. Fact: Raters preferred the first draft in 51 percent of cases. | Adding refinement rounds. Extra passes rewrite the draft without a standard to improve it. | 1 |
| **Per-language intent accuracy** | If intent must be identified across many languages, choose measuring accuracy per language, not counting supported language names. | Choosing the model that lists the most languages. Listed support does not mean equal intent accuracy. | 1 |
| **Intent accuracy under limits** | If a nightly pipeline has strict throughput and cost limits, choose comparing intent accuracy with latency and cost for each candidate. | Picking the cheapest candidate and translating transcripts first. Translation can alter intent in regulated calls. | 1 |
| **Acceptance validity after review** | If an early acceptance rate serves as launch evidence, choose checking whether recommendations stay valid after detailed review. | Extending the pilot to more regions. A larger sample repeats the same misleading early score. | 1 |
| **Sample for error frequency** | If the question asks how often fabricated citations occur, choose sampling recent summaries and verifying every citation. | The trend in user complaints. Complaints show what users notice, and most fabricated citations go unchecked. | 1 |
| **Retrieval relevance metric** | If answers worsen while satisfaction stays flat, choose a direct retrieval relevance metric instead of satisfaction ratings. | Weekly satisfaction by practice area. Ratings lag the decline and measure feel, not retrieval. | 1 |
| **Quality gates before volume** | If decision quality matters most, choose quality gates first and treat draft volume and speed as scorecard items. | Releasing when weekly draft volume beats the manual baseline. Volume does not prove accuracy or compliance. | 1 |
| **Multi-dimension release thresholds** | If a release must balance quality, latency, cost, and safety, choose explicit thresholds for each dimension, including escalation, before limited release. | Average user satisfaction as the only gate. It can lag, carry response bias, and hide unsafe or costly behavior. | 1 |
| **Fixed injection test set** | If hidden instructions in content can succeed, choose a fixed injection test set with a tracked success rate. | Raising accuracy to 98 percent measures answer quality and never tests attacks. | 1 |
| **Testable safety maximum rate** | If a safety goal uses a vague word like rarely, choose a maximum rate measured on a fixed test set. | Zero unsafe replies in all live chats sounds strict, but no team can prove it across every chat. | 1 |
| **Threshold from measured pilot** | If a team must explain a threshold, choose a number from measured pilot data, not from team agreement. | A 1 percent limit the whole team likes has no data behind it, so the risk team cannot check it. | 1 |
| **Threshold needs named owner** | If a threshold has no named owner, choose assigning one named role that reviews it on a set cadence. Fact: p95 under 2 seconds. | Naming the whole team as owner. A group is not a named role, so the threshold drifts unnoticed. | 1 |
| **Defend design with evidence** | If a design must be defended, choose evaluation evidence, acceptance thresholds, failure tests, and escalation or redesign conditions. | Requiring delivery teams to defer all technical objections, which keeps original architects a bottleneck. | 1 |
| **Weighted factual accuracy** | If summaries must keep decisions, exceptions, and citations, choose weighted factual accuracy and citation checks on an expert-annotated set. | Average output length or term overlap. These can look complete while omitting decisive exceptions. | 1 |

### D4.2 Evaluation datasets and frameworks

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Sample real production traffic** | If an eval set omits real inputs, choose sampling recent production traffic, including messy, malformed, and long edge cases beside hard cases. Fact: 15 percent of production tickets are messy. Half of the live questions ask about accounts and passwords. Eval set holds 40 cases. | More clean cases, which stay blind to messy inputs. Blank screens and hourly rebuilds miss the real failure mix. | 7 |
| **Code grader for exact values** | If a check has one exact value or a clear pass rule, choose a code grader or deterministic assertion, and use a model grader only for judgment. Fact: 600 of 900 cases are exact-match checks. | A model grader on exact values misses wrong amounts. Self-grading an agent's own trajectory is circular. | 7 |
| **Calibrate LLM judge first** | If an LLM judge has no human-label check, choose calibrating it on a human-labeled sample before trusting its scores. Fact: The judge scores drifted up 8 points over two months. 60% agreement on 100 sampled grades. 80 answers were graded by hand, out of 1,500 total. | Tuning the judge prompt to lower scores, or trusting a cheap or repeated run. Consistency does not prove agreement with humans. | 7 |
| **Adversarial regression suite** | If a named attack or risk could fool the system, choose adversarial cases crafted to trigger it, kept in a repeatable suite across releases. Fact: 500 real phishing and 500 clean emails. 1,000 typical applications. | Typical, training-set, or quarterly review cases. They miss crafted inputs and test nothing before release. | 5 |
| **Model grader agreement per criterion** | If a model grader gates releases or scores several criteria, choose measuring its agreement with human labels per criterion before trusting it. Fact: 1,500 test cases. Two experts can label about 300 responses a month. Model grader matched human tone scores on 97 percent of cases. | Human review of all 1,500 cases each release, or a more capable grader. Capability does not prove expert agreement. | 4 |
| **Explicit rubric for judgment** | If a judgment grade needs consistent verdicts, choose a rubric listing explicit passing criteria and examples, with expert review for high-risk context. | Exact string matching against a reference answer, or a longer review. Neither gives a verdict rule for judgment. | 3 |
| **Regression cases for fixed failures** | If a bug was fixed before or a failure can return, choose adding its case to a regression set run on every change. Fact: The dosage bug was fixed last quarter. | Deleting the dosage cases or closing the incident after a fix. The same failure can return without warning. | 3 |
| **Valid rare edge cases** | If an eval set lacks unusual but valid inputs, choose edge cases of atypical valid inputs whose expected answers code can check. | Blank inputs or more textbook cases. Blank inputs test malformed data, and textbook cases add volume without coverage. | 3 |
| **Native cases for each language** | If a system serves several languages, choose representative native-language cases for every supported language, not one language or translations. | More cases in one language, or translating everything into English. Translation removes conditions production must handle. | 3 |
| **Stratified production sample slices** | If failed cases guide tuning or common cases hide rare failures, choose targeted or risk-weighted slices with a separate untouched release set. | Sampling by traffic share or adding failed cases to the release set. Averages hide rare failures, and tuning then leaks. | 2 |
| **Stratified test set** | If launch spans many languages, regions, or rare high-impact cases, choose a stratified test set with rare-language slices and known failure modes. | Testing only high-volume English traffic, or picking the benchmark leader first. Averages hide weak rare-language results. | 2 |
| **Dedupe and split by customer** | If near-duplicates or repeating patterns leak across splits, choose deduplication with later, customer-level holdouts covering rare events. | Enlarging a random split or removing templates from dev only. Adjacent weeks and same customers still leak across sets. | 2 |
| **Held-out set never trained** | If the same data trains and measures a model, choose a held-out representative set that training never touches. | More training data, or training-set accuracy as proof. Training scores measure memorization, not generalization. | 2 |
| **Expand cases from real examples** | If hand writing caps the eval set, choose generating more cases from representative real examples, not from topic names alone. Fact: 55 cases written, several hundred needed, 20 representative cases. 60 real cases exist, and about 500 are needed before launch. | Spreading hand writing across staff, or generating from topic names alone. Neither matches how real inputs look. | 2 |
| **Store corrections as labeled cases** | If reviewer corrections or failure labels are lost, choose storing them as labeled cases in a versioned eval set that gates releases. | Retraining after each negative rating, or averaging 1 to 5 ratings. Neither shows which stage or known error failed. | 2 |
| **Judge ladder for daily runs** | If human grading is too costly for daily runs, choose a daily code and judge ladder, with humans reserved for releases or disputes. Fact: Human grading costs 250 dollars per run. The ladder costs 25.60 dollars per run. | Grade everything by humans, since it is most reliable. At 250 dollars per run, daily grading is unaffordable. | 1 |
| **Strip PII before eval** | If eval cases hold personal data and leave the trust boundary, choose stripping PII before the cases leave. Fact: The eval bucket is readable by the whole company. | Keeping PII for realistic data. A company-readable bucket exposes it to everyone. | 1 |
| **Validate before publishing** | If outputs must pass format and groundedness checks, choose deterministic field checks and a sampled groundedness review before publishing. | Publishing every completed output because batch completion looks like proof of correctness. | 1 |
| **Keep failing slices active** | If a failing category is hidden from evaluation, choose keeping it as a focused regression slice. | Removing it until the next scheduled release, which hides ongoing exposure. | 1 |
| **Hostile input tests first** | If privileged tools lack hostile-input tests, choose deterministic permission and schema checks, then simulated injection and tool failures. | Adding more ordinary authorized requests, which repeats healthy conditions and misses hostile or malformed inputs. | 1 |
| **Fixed PASS or FAIL format** | If grader answers are free paragraphs that cannot be counted, choose a fixed PASS or FAIL output format. | Running the grader on twice as many replies, which keeps the paragraphs hard to count. | 1 |
| **Red regression stops ship** | If the regression suite fails on old cases, choose stopping the ship until the regression is understood and fixed. Fact: three old cases. | Deleting red cases destroys the measurement the drawer exists to give. | 1 |
| **Eval cases on unknown topics** | If a behavior must hold on topics the library never covers, choose eval cases on those gaps where declining counts as passing. | Tightening the retrieval threshold. Fewer passages still leave one direct answer required, so invention remains. | 1 |
| **Many automated hard-type cases** | If incidents come from known harder input types, choose many automatically checked cases covering those types. Fact: 400 generated cases with automated checking. | One hand-written case per input type. It shows a type failed once, not how often it fails. | 1 |

### D4.3 A/B tests and iteration

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Randomized consistent arm split** | If a prompt or model effect must be isolated, choose a control and candidate arm split randomly, with each user kept in one arm. Fact: Send 10 percent of live chats to the new prompt. | Comparing this week with last week, or switching chats between prompts. Traffic mix and per-load switching confound the result. | 8 |
| **Canary cohorts with rollback** | If a model or prompt change needs limited exposure, choose stable canary cohorts with predefined thresholds and automatic rollback. Fact: Pinned model version retires in 90 days. | Moving all traffic at once or changing other parts mid-test. Full cutover removes rollback, and changes break attribution. | 5 |
| **Preregister deciding metric** | If several metrics could move or disagree, choose one preregistered primary metric, passing bar, and stopping rule before the test. | Picking the winning metric after results, or counting improved metrics. Both let chance gains decide success. | 5 |
| **Change one component** | If several components change together, choose a test that changes one component alone, so the result can be attributed. | Crediting a gain or changing everything at once. Several changes confound the cause, so no single change earns credit. | 4 |
| **Finish committed sample horizon** | If a test is read before its planned sample or duration, choose waiting for the committed horizon, or a sequential plan adjusted for repeated looks. Fact: Planned test length is 14 days. Planned size: 6,000 chats. Target lead: 4 percentage points. 14 days and 4,000 conversations committed, verdict read at 380. | Shipping at a p-value of 0.03 or on the first lead, or extending and peeking daily. Early reads produce false wins. | 3 |
| **Shadow then guarded canary** | If a risky change could harm users or money, choose shadow mode first, then a guarded canary with the primary metric watched, before full traffic. Fact: Traffic is 50,000 refunds per day. | Full traffic at once because the sample is large or the baseline is stable. Maximum exposure maximizes harm. | 3 |
| **Offline eval for low traffic** | If traffic cannot detect the expected lift in a sane window, choose offline evaluation instead of an A/B test. Fact: 400 sessions per day for one week. 500 sessions per day, 60 days. | Running the test anyway. A calendar window or 60 days does not create statistical power. | 2 |
| **Price the gain per request** | If a gain comes with a per-request cost, choose the dollar math on the gain before shipping, using business significance over a p-value. Fact: The switch costs $0.01 per request extra. Break-even is a success worth more than $0.67. | Shipping on a significant p-value alone. A real lift can still lose money at this cost per request. | 2 |
| **Falsifiable hypothesis with target** | If a test lacks a hypothesis, baseline, or primary metric, choose a falsifiable hypothesis with a target number before data arrives. | Judging results with no bar, or running longer. Missing bars make small moves look like wins. | 2 |
| **Decision rule over escalation** | If the same numbers cause deadlock, choose writing a decision rule rather than escalating the question. | Escalating to a steering group. It inherits the same numbers and the same missing rule. | 1 |
| **More conversations over segments** | If an early lead rests on too few conversations, choose collecting more conversations over finer segment breakdowns. | Breaking results into billing issue types. Granularity cannot replace the missing sample size. | 1 |
| **Keep control on higher cost** | If a candidate raises cost per completed task, choose keeping the control, even when the candidate clears the quality floor. Fact: The candidate cost per completed task is 25 percent higher than the control. | Shipping on the higher quality score. The change must also hold or lower cost per completed task. | 1 |
| **Low effort first pass** | If checkable tasks cost too much at high effort, choose a low-effort first pass and re-run only failed tasks at high effort. Fact: Low effort first with high-effort re-runs costs about 40 percent less at the same pass rate. | A discount for failed tasks sounds like a cost fix, but the docs describe no such discount. | 1 |
| **Check pass rate first** | If a cheaper effort level must keep the pass rate, choose measuring its pass rate on the eval set before the change ships. | Higher effort on every task improves pass rate but raises cost before the cost check. | 1 |
| **A/B test on business metric** | If the goal is a business metric, choose an A/B test on that metric after the offline gate. | Shipping on the offline suite alone. Dataset scores cannot show revenue per session. | 1 |

### D4.4 Diagnosis at the correct layer

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Fix the prompt layer** | If retrieved chunks are correct but answers misstate or drift, choose fixing the prompt instructions in the generation layer. | Rebuilding the index or blaming retrieval. Correct chunks already arrive, so retrieval is not the failing stage. | 4 |
| **Change-day layer suspect** | If a quality drop starts on a change date, choose the layer changed that day as the first suspect. Fact: Success fell from 90% to 81%. | Blaming the usual prompt change or the model tier. The onset date points to the change made that day. | 3 |
| **Isolate causes before changing** | If the cause of a quality or latency problem is unclear, choose tracing and isolating causes before any model or prompt change. | Upgrading the model or shortening prompts before isolating causes. No evidence points at the model. | 3 |
| **Diagnose cache miss reason** | If cache reads drop after blocks change, choose reading cache_miss_reason in the response and fixing the earliest changed block first. Fact: cache_miss_reason comes back in the response itself. | A longer cache duration looks like a quick fix. A changed prefix misses the cache at any duration. | 2 |
| **Re-ingest stale sources** | If answers repeat old facts from a stale source, choose re-ingesting current data at the retrieval layer with a freshness check. Fact: Wrong prices on 3% of answers came from a 2024 price list. | Blaming the model memory or adding a second check. The model only quotes retrieval, and a check cannot see stale sources. | 2 |
| **Check grounding for citations** | If answers cite clauses missing from retrieved chunks, choose inspecting then repairing the grounding and verification check on drafts. | Blaming retrieval. The chunks are fine, and the draft invented the citations. | 2 |
| **Blame the changed stage** | If latency rises in one pipeline stage, choose fixing that stage, especially one just shipped, not the model. Fact: Context assembly rose from 0.5 s to 7 s. | Upgrading the model tier. The model stage is flat, so a stronger model adds cost and leaves the slow stage. | 2 |
| **Retrieval fix for missing chunks** | If the trace shows the decisive chunk missing, choose a retrieval fix, not a larger model or context window. | Upgrading the model. A model cannot use facts it never received. | 2 |
| **Data layer for bad input** | If source documents or input feeds are unvetted or truncated, choose the data layer as the failing layer. | Blaming retrieval because chunks arrive fine. That clears retrieval but says nothing about the source. | 2 |
| **Compare failures by slice** | If quality drops in some slices after a prompt release, choose comparing failures by slice and prompt version before repairing. | Replacing the model globally. This adds cost and skips the change-correlated prompt defect. | 2 |
| **Claim-level source quote check** | If wrong answers could be invented or misread, choose a claim by claim quote check that traces each claim to its source line. | Expert review of every answer. It blocks bad output one at a time and leaves no record of cause. | 2 |
| **Prove a cache fix** | If a cache fix needs proof, choose confirming it with the cache read token count on the next request. | Changing duration and wording in one release saves a round but does not show which change fixed the cache. | 1 |
| **Flag disagreeing repeat runs** | If repeated runs of one prompt give different key figures, choose flagging answers that disagree on the key figure. | A consistency flag in the Messages API looks like a direct fix, but the docs do not describe one. | 1 |
| **Passing check is not proof** | If a verification gate passes, choose confirming the source itself is current, since a pass shows only a match. | Assuming a passing check proves the price is right. A stale source passes every check. | 1 |
| **Block then fix cause** | If a gate catches a steady share of bad drafts, choose blocking them and then fixing the retrieval or prompt cause. Fact: 2% of drafts carry unsupported claims. | Sampling 10% of answers for review. Most failures still ship and the cause stays. | 1 |
| **Smallest fix in indicted layer** | If a trace indicts one layer, choose the smallest fix in that layer, not a bigger model tier. Fact: The template truncates ticket text to 200 characters. | Approving a bigger model to read truncated text better. Cut details stay gone at any tier. | 1 |
| **Boost authoritative sources** | If the top retrieved source is less authoritative than the right one, choose boosting authoritative sources or adding source-type metadata. | Upgrading the model tier. Wrong chunks arrive before generation, so a stronger model cannot fix ranking. | 1 |
| **Fresh trace after upgrade** | If a model upgrade gives the same wrong answer, choose a fresh trace of the retrieved set first. | Trusting the stale first trace. It named the wrong layer. | 1 |
| **Pin vendor model version** | If behavior changes after a vendor update and nothing else changed, choose pinning or changing the model version and rerunning regression. | Editing the prompt. The prompt did not change, so editing it fixes the wrong layer. | 1 |
| **Rerun retrieval evals** | If answers worsen after an embedding swap, choose re-running retrieval evals, since the embedding shapes what gets retrieved. | Tuning the LLM. The model did not change, so tuning it misses the layer that moved. | 1 |
| **Index rebuild dropped documents** | If an onset matches an index rebuild that dropped documents, choose the index layer as the failing component. Fact: Index rebuild dropped 30% of documents. | Blaming latency. Latency says nothing about which documents the index still holds. | 1 |
| **Replay raw tool calls** | If an intermittent tool failure follows a combined schema and prompt change, choose replaying captured raw tool calls against the exact schema version. | Increasing retries and hiding errors. An invalid enum is deterministic, so retries repeat the same bad input. | 1 |
| **Replay queries on both indexes** | If quality regresses after reindexing with model and prompt fixed, choose replaying failed queries against both index versions first. | Strengthening the prompt to refuse incomplete answers. That changes generation before the retrieval defect is found. | 1 |
| **Activate agreed breach process** | If an agreed breach process exists but is not activated, choose activating it before sharing recovery choices. | Promising quick SLA recovery and tuning prompts first. The team has no evidence yet. | 1 |
| **Segment requests before tuning** | If a breach seems limited to one region and document class, choose segmenting affected requests before changing prompts. | Tuning prompts across the whole service. This may fix the wrong cause and waste recovery time. | 1 |
| **Diagnose each failure cause** | If failures mix context exhaustion and repeated rate-limit errors, choose tracing each failed session token use and tool results separately. | Applying compaction and extra retries together before diagnosis. Stacked fixes hide which change helped. | 1 |
| **Trace incomplete long sessions** | If some long sessions end incomplete, choose examining their traces before changing output limits or trusting one rerun. | Raising max_tokens and blaming output length after one rerun completes. That rerun may have missed the rate limit. | 1 |
| **Missing inputs are scope gaps** | If users override outputs using criteria the model never received, choose treating the gap as a defect in defined input and scope. | Adding a confidence score. Confidence is computed without the missing selection criteria, so it cannot fix the gap. | 1 |
| **Check which model served** | If quality drops after a routing change with unchanged prompts, choose checking which model each failing request reached. | Rewriting prompts with more detailed instructions. That treats the wrong cause and cannot fix a capability gap. | 1 |
| **Measure decline by slice** | If small prompt fixes help some cases and harm others, choose measuring quality by query slice before picking iteration or redesign. Fact: About 400,000 queries a week. | Starting a full redesign now. Without slice evidence, the team may rebuild parts that work and miss the true cause. | 1 |
| **Evaluate the production tier** | If the eval suite runs a cheaper tier than production serves, choose evaluating the production tier named in the design. Fact: Eval suite scored 91 percent while complaints put quality near 70 percent. | Blaming biased complaint data for the gap. A 21-point gap is too wide for reporting bias alone. | 1 |
| **Scope a single report** | If one report of bad output arrives, choose checking whether the same cause hit other items before regenerating anything. | Regenerating the whole catalogue on every report. It is costly, and most reports are data problems for one merchant. | 1 |
| **Check inputs before outputs** | If runs of one question show different input rows in their traces, choose the input layer as the cause before blaming the model. | A nightly index rebuild. The question says the table did not change, so a rebuild would index the same rows. | 1 |
| **Conflicting instructions mean prompt failure** | If a system prompt asks for two opposite things, choose classifying the failure as a prompt failure and fixing the instructions. | Calling it a model mismatch. A larger model cannot follow two instructions that conflict. | 1 |
| **Unsourced fact is hallucination** | If an output states a fact that no source supports, choose classifying the failure as a hallucination. | Calling it a prompt failure. No meeting note supports the deadline at all. | 1 |
| **Same prompt, different model** | If a clear prompt works on one model but fails on another, choose classifying the failure as a model mismatch. Fact: Haiku suits fast, high-volume tasks such as classification and extraction. | Calling it a prompt failure. The same prompt works on Opus, so the prompt is not at fault. | 1 |
| **Stop chain on invalid output** | If an intermediate step can produce invalid output, choose a programmatic check after that step that stops the chain. | Merging all four steps into one prompt. That removes the separate outputs that show where errors start. | 1 |
| **Test must call production model** | If live rejections rise after a model switch while the test score stays flat, choose checking that the test calls the production model. | Blaming the test contracts for not matching current work. The rise began at the model move. | 1 |

### D4.5 Optimization under quality floors

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Route proven easy requests cheaper** | If cost must fall and the quality floor holds, choose routing easy request types to a cheaper tier after evals prove them easy. Fact: 100,000 documents nightly, $400 to $250 per night. | Routing all traffic to the fastest tier. Hard requests then miss the quality floor. | 4 |
| **Separate thresholds per task type** | If task types need different speed and quality, choose separate thresholds for each type, then verify each route against its target. Fact: The p95 time to first token target is 2 seconds. | Routing by document length alone, or using the strongest model for every request. | 3 |
| **Batch work without waiting users** | If a job has no waiting user and results can wait, choose the Message Batches API on the same model. Fact: The Message Batches API gives 50 percent off each token. | Streaming the nightly job looks like a speed fix, but the job still pays the synchronous token price. | 2 |
| **Prompt-cache stable prefix** | If a long stable prefix repeats across calls, choose prompt caching on that prefix to cut input cost. Fact: 4,000-token prefix, 200 questions. | A second model adds complexity without cutting the repeated prefix cost. | 2 |
| **Stop budget at plateau** | If extra effort or budget adds little accuracy, choose the level where gains stopped. Fact: Medium scores 91 percent in 6 seconds. High scores 92 percent in 17 seconds. | A stronger tier with the largest budget. The extra spend still buys almost no accuracy. | 2 |
| **Split oversized batch runs** | If a run exceeds 100,000 requests, choose splitting it into batches that each fit the request and size limits. Fact: A batch holds up to 100,000 requests or 256 MB, whichever limit comes first. | A priority option for five-minute results sounds useful, but the docs do not describe one for batches. | 1 |
| **Read batch results in time** | If batch results must be read in time, choose reading each result within 29 days of batch creation. Fact: Results stay downloadable for 29 days after creation. | A dedicated workspace with its own rate limits. It does not change result availability. | 1 |
| **Parser for fixed layouts** | If most inputs share one fixed layout and cost must fall, choose a deterministic parser for those inputs. Fact: Monthly model cost is $540 against $132 per month for the hybrid toy. | Switching all traffic to the most capable tier. Cost rises and no eval shows a gain. | 1 |
| **Keep precision gate on invoices** | If precision must stay at or above 98%, choose a cost cut that keeps the total gate on every invoice. Fact: Precision floor of at least 98%. | Caching the full conversation with the variable invoice tail. The prefix never stabilizes. | 1 |
| **Cut stage with least value** | If the SLA binds and quality holds, choose cutting the stage with the most latency per accuracy point. Fact: Rerank takes 700 ms and adds 1 point. | Cutting verification because 300 ms is the smallest latency. Raw milliseconds ignore the points each stage buys. | 1 |
| **Streaming is not completion** | If streaming speeds the first token but the SLA measures completion, choose streaming plus a real latency cut. Fact: The p95 SLA measures completion at 3 s. | Approving streaming as the full fix. Completion stays at 3 seconds, so the SLA still fails. | 1 |
| **Fix quality before cuts** | If the quality floor is unmet, choose fixing quality first and holding all latency cuts until it passes. Fact: Groundedness is 88% against a 92% bar. | Cutting rerank to fix latency first. Cuts spend accuracy points the floor does not have. | 1 |
| **Deduplicate context before caching** | If context dominates cost with repeated text, choose deduplicating it, then caching the stable prefix. Fact: Context is 8,000 tokens per call, mostly repeated instructions. | Caching the full conversation, including the changing tail. The prefix never stays stable. | 1 |
| **SLA on tail percentile** | If users complain about slow replies, choose an SLA on p95 or p99 rather than the median. Fact: p50 1.8 s, p95 9 s, SLA 2 s. | Saying the p50 target is met hides the slow tail users feel. | 1 |
| **Retrieve just-in-time sections** | If each call sends a whole document but needs one section, choose retrieving that section just in time. Fact: 25,000 tokens per call, 30-page policy. | A bigger model does not cut the 25,000-token dump. | 1 |
| **Re-embed only changed documents** | If only a small share of documents changes, choose incremental embedding of changed items and reuse the rest. Fact: 1M documents, 2% change per night. | Re-embedding everything nightly. Re-embedding unchanged documents wastes calls with no quality gain. | 1 |
| **Optimize tail latency** | If tail latency is high while the median improves, choose optimizing timeouts, retries, and slow stages in the tail. Fact: p99 latency 14 s. | Keep optimizing the median. Median gains leave the slowest one percent of users waiting. | 1 |
| **Rerank fewer candidates** | If only the top few results ever win, choose reranking fewer candidates to cut latency with no quality loss. Fact: Rerank costs 1.5 s for 50 documents. | Reranking 100 documents. More candidates add cost when the winners already come from the top. | 1 |
| **Revert cut that hurts quality** | If a token cut makes quality complaints rise, choose reverting the cut and measuring quality before and after any change. Fact: 30% token cut from truncating at 200 characters. | Keeping the cut because token savings look good. Savings count only when the quality floor holds. | 1 |
| **Primary metric with guardrails** | If latency, safety, and cost limits are strict, choose one primary quality metric with noninferiority guardrails before any exposure. | Selecting the lowest average latency despite quality and tool-use regressions in important languages. | 1 |
| **Measure thinking on labeled cases** | If extended thinking may help only some requests, choose comparing both approaches on labeled cases, then enabling it selectively. Fact: Direct answers are wrong in about 12 percent of multi-step cases. | Enabling the largest thinking budget for every request. Simple questions already answered correctly gain extra latency and cost. | 1 |
| **Regression suite gates releases** | If prompt changes break earlier fixes, choose a regression suite built from past failures that gates each release. | Requiring two engineers to read each diff. Reading a diff cannot reveal behavior change across 70,000 weekly conversations. | 1 |
| **Keep quality over latency** | If a faster model would drop citation accuracy below the quality bar, choose keeping quality and not shipping the faster model. Fact: Grounded design reaches 4.5 seconds at p95 against a 2 second target. | Shipping the smaller model and fixing accuracy later. Customers would receive weaker citations from launch day. | 1 |
| **Set thresholds before redesign** | If leaders must decide between iterating and redesigning, choose thresholds agreed in advance and a controlled change with rollback. | Lowering quality targets to match current results. The decline is accepted rather than measured against a real goal. | 1 |
| **Hard latency limit wins** | If a firm latency limit is exceeded, choose removing the added call even when quality improves. Fact: 95 percent of responses must return within 2 seconds. | Caching the verification output. A partial cache hit rate cannot reliably meet a firm p95 limit. | 1 |
| **Budget each task type separately** | If new task types reuse a configuration, choose setting the budget for each type from its own measured results. | Copying the largest budget onto new types. Each task has its own plateau, so a copied budget overspends. | 1 |
| **Respect stated cost ceiling** | If a design meets quality but breaks a stated cost ceiling, choose redesigning until it fits the ceiling. Fact: Cost per answered question must stay at or below 4 cents. | Blaming latency. The pilot p90 sits inside its 3 second limit, so latency is not the failed requirement. | 1 |
| **Normal requests for waiting users** | If a user waits for each result, choose normal requests instead of the Message Batches API. Fact: Most batches finish within 1 hour, and results can take up to 24 hours. | Batch processing halves the price, but results can take much longer than a waiting user accepts. | 1 |

### D4.6 Production monitoring

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Monitor each slice separately** | If an overall average hides one failing slice, choose monitoring each meaningful slice with its own thresholds and alerts. | Tracking only global accuracy, since stable averages seem to prove every segment is healthy. | 5 |
| **Measure real outcomes not proxies** | If proxy metrics look healthy while users abandon or rework, choose measuring confirmed outcomes such as completion, abandonment, and repeat use. | Relying on escalation rate, because users who leave without escalating probably solved the problem. | 3 |
| **Refresh stale green suites** | If the dashboard is green but users report decline, choose refreshing the eval suite with recent representative data and re-baselining it. Fact: The eval suite has not changed in four months. | Celebrating the green dashboard. Green only means the suite passes, and that suite has gone stale. | 2 |
| **Name one alert owner** | If an alert or metric has no named owner, choose one accountable owner with a runbook for its tuning and response. | Tuning the threshold first. A tuned alert with no owner decays again on the next drift. | 2 |
| **Add watch for risk** | If an outcome or safety risk has no watch, choose adding a watch with a line, window, owner, and alert. | More system logs. Logs record events but do not watch the business outcome or the risk. | 2 |
| **Trace versions per response** | If poor answers or updates cannot be traced, choose per-request traces that record corpus, model, prompt versions, retrieval, and feedback. | Monitoring only API availability. Successful responses do not prove the RAG application is healthy. | 2 |
| **Track citation support per version** | If cited answers must stay supported across updates, choose tracking citation support and source freshness for each deployed version. | Storing only thumbs-up totals, or tracking fluency and session length. Those signals cannot show retrieval or generation failure. | 2 |
| **Per-feature cost metrics** | If cost or failures may shift per task or feature, choose per-task token, retry, and cache-hit metrics with baseline departure alerts. Fact: Five features handle about 1.5 million requests a day. | Tracking latency and error rate only. Cache misses add modest latency, so SLO alerts may stay quiet while costs rise. | 2 |
| **Diagnose telemetry export loss** | If telemetry is missing while jobs succeed, choose checking exporter failures in the sending process with an alert on failures. Fact: The last telemetry gap went unseen for four weeks. | Blaming head sampling, because sampling spreads its loss evenly over time rather than erasing one day. | 2 |
| **Compare with baseline first** | If quality shifts with no code change, choose comparing live metrics to the baseline and checking same-period changes before any model change. | Rewriting the prompt before any metric comparison. Changes come before the cause is known. | 1 |
| **Score live answers** | If answers go wrong while latency and error dashboards stay normal, choose scoring a daily live sample with graders. Fact: Wrong answers ran for 9 days before staff complained. | Adding latency or error alerts. They watch signals that stayed normal during the failure. | 1 |
| **Cost per completed task** | If spend rises while completed tasks stay flat, choose an alert on cost per completed task with a named owner. Fact: The Cost API supports only daily buckets. | One-minute Cost API buckets look like faster alerts, but the Cost API supports only daily buckets. | 1 |
| **Per-hop metadata-only trace** | If only metadata may leave the system and hop timing is needed, choose a per-hop trace exported with metadata only. Fact: Metadata-only spans still carry identifiers and timing. | The session count metric sounds like timing data, but it counts sessions as each one starts. | 1 |
| **Pair fast and slow alerts** | If outages need minutes to detect and drift needs weeks, choose a fast error-rate alert plus a slow labeled quality trend. | Keeping one daily average for both. It catches an outage a day late. | 1 |
| **Retune or retire noisy alerts** | If an alert fires with no action taken, choose retuning it or retiring it, such as excluding the known batch window. | Keeping the alert in case it catches a real incident one day. An ignored alert gives no real coverage. | 1 |
| **Per-stage traces for audits** | If a regulator can audit any decision, choose per-stage instrumentation and a representative eval suite with a named owner. Fact: Quality floor is 95% task success. | Keeping no traces to save cost. Metrics alone cannot answer an audit request. | 1 |
| **Regression suite and paging** | If a quality floor must hold, choose a regression suite on every change and paging on quality drops. | Reviewing the dashboard once a month. Manual review is the first chore dropped under pressure. | 1 |
| **Detect drift with owned alert** | If a production metric drifts with no alert, choose drift detection with a threshold, a named owner, and a regression suite. | More logs. Logs that nobody watches do not detect drift or trigger a response. | 1 |
| **Segment metrics with triggers** | If teams use different reports and thresholds, choose segmented metrics with breach triggers, reviews, escalation paths, and documented decisions. | Keeping separate undocumented targets and reconciling after an incident. Undocumented targets cannot be tested or audited. | 1 |
| **Independent rollback per component** | If the model or index can fail separately, choose independent rollback paths for each component with guardrail thresholds. | Changing only the model and calling any retrieval regression an unavoidable side effect. | 1 |
| **Gradual exposure with rollback** | If a model change could breach guardrails, choose gradual exposure with automatic rollback to the complete prior configuration. | Full immediate exposure, since offline gains suggest the new model is safe for every user. | 1 |
| **Central review by owner** | If adverse outcome trends need action, choose central review triggers with owners assigned by issue type and affected users. | Reviewing one random transcript each year. This is too slow and is not linked to outcomes. | 1 |
| **Recalibrate thresholds on drift** | If new abuse patterns outpace fixed rules, choose recalibrating thresholds from reviewer disagreement and drift signals. | Keyword-only escalation that approves everything else, because keyword lists miss contextual abuse. | 1 |
| **Track tail latency directly** | If mean latency stays stable while tail spikes appear, choose tail-focused request-level monitoring instead of monthly averages. | Comparing monthly mean latency and ignoring fallback requests, which removes the slow path from the analysis. | 1 |
| **Act on SLA tail breaches** | If an SLA sets tail-latency triggers and breaches repeat, choose starting the agreed response, notifying impact, and assigning owners. | Reporting the SLA as satisfied because the monthly average stays below the threshold, which hides the breaches. | 1 |
| **Verify claims, not citation counts** | If grounding is judged, choose claim-level checks of date, applicability, and support rather than counting citation links. | Counting citations per answer and assuming responses with at least three links are sufficiently grounded. | 1 |
| **Assign owners before expansion** | If a metric drives an expansion decision, choose assigning owners, segmented thresholds, investigation triggers, and agreed rules for each decision. | Expanding to all 1,200 accounts first, since a larger population later gives more confidence. | 1 |
| **Labeled query set for drift** | If a growing corpus may reduce precision, choose a labeled query set run regularly with drift alerts by area. | Re-embedding the full corpus monthly. Index upkeep does not measure whether retrieval quality is drifting. | 1 |
| **Pinned ID still shifts** | If output changes on one date with no deploy and a pinned model ID, choose checking serving infrastructure changes before blaming the application. Fact: The model ID claude-sonnet-4-6 has no snapshot date. | Blaming a nightly baseline job. Broken baselines can mislead tests, but they do not change live model output. | 1 |
| **Adopt vendor usage integration** | If a vendor ships a usage integration for standard views, choose adopting it before building a custom collector. | Building the full custom collector as scoped. Six weeks rebuilds what a published integration already delivers. | 1 |
| **Instrument only missing attribute** | If only one attribute is missing from the vendor integration, choose custom instrumentation for that attribute alone. | Exporting usage to spreadsheets each month. It creates a standing manual task outside the platform. | 1 |
| **Query usage and cost API** | If a report needs monthly spend and cache reads per workspace, choose querying the Usage and Cost API grouped by workspace. Fact: Usage and Cost reports need an Admin API key, not a workspace key. | Using tracing data, which keeps only 14 days and cannot cover the months since January. | 1 |
| **Read max_tokens as incomplete** | If max_tokens stops rise while error rate stays flat, choose reading them as incomplete responses, not failed requests. Fact: Stop reason max_tokens means the response hit the max_tokens limit. | Counting them as failed requests that show users an error message. | 1 |

## D5 Governance, safety, and risk management

::: meta
Weight: 14%. 142 rules.
:::

```markmap
# D5 Governance, safety, and risk management
## D5.1 Guardrails and safety controls
### Screen untrusted input first
### Approval step before irreversible actions
### Untrusted content stays data
### Code gate for money limits
### Deterministic validation before acceptance
## D5.2 Risks and failure modes
### Scope tools to task
### Pin versions against change
### Supply missing facts per request
### Cap spend and calls
### Classify unsupported claims as grounding
## D5.3 Human-in-the-loop validation
### Human review for risky slice
### Pre-action approval for irreversible actions
### Approval before model-triggered action
### Route to accountable owner
### Pre-action review for liability
## D5.4 Regulatory compliance and data controls
### Compliance chain for proof
### Verify authorization of delivery route
### Set inference geo for location
### Keep personal data in region
### Enforce promises with platform settings
## D5.5 Responsible AI
### Evaluate each group separately
### Give reasons from recorded factors
### Report all slices, not best
### Disclose AI use to people
### Record facts at decision time
```

### D5.1 Guardrails and safety controls

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Screen untrusted input first** | If untrusted free text, uploads, or attachments reach the main model, choose a screening classifier that checks each input before the model reads it. Fact: Structured output limits the screen to a boolean that code can count. Children aged 8 to 12 send free text. | A stricter system prompt looks like a control, but injected text can still steer the model. | 10 |
| **Approval step before irreversible actions** | If an irreversible or high-impact action needs sign-off, choose an approval step in code that holds the action until a human approves. Fact: $50,000 purchase orders need a human approval step. | Log deletions after they happen. Logs record the loss but cannot restore a deleted record. | 9 |
| **Untrusted content stays data** | If untrusted content such as email or documents holds instructions, choose treating it as data that never gives commands or authorizes actions. Fact: About 20,000 inbound emails a week. | A stronger system prompt that forbids obeying email text. A prompt is guidance, not a lock. | 7 |
| **Code gate for money limits** | If a money action must respect a hard limit or exact amount, choose a code check before the money moves that blocks violating calls. Fact: Payouts at or above $1,000 need a human. Hard cap: 25,000 dollars. Manager approval above 5,000 dollars. | Adding a prompt rule that tells the model to respect the payout limit. Injected text can override a prompt. | 7 |
| **Deterministic validation before acceptance** | If exact rules or a schema must hold, choose deterministic code validation before any output or action is accepted. | Relying on fact checks alone. A true claim in broken JSON crashes the consumer. | 5 |
| **Gate tool against injected text** | If untrusted text may steer a tool call, choose a code gate on that tool that blocks calls the text should not trigger. | A system line telling the model to disregard document commands. The next injection overrides that line. | 5 |
| **Sandbox shell and generated code** | If an agent or process must not reach networks or secrets, choose a sandbox with no network, no secrets, and resource limits. Fact: The sandbox allowed domain list starts empty. Confine file writes to /reports. | Allowing writes under home with a prompt note to write only to reports. A prompt is not a boundary. | 5 |
| **Gate output before send** | If an output could harm a person or cannot be undone, choose a code gate that blocks sending until the output passes checks. Fact: 50,000 x 30 s = 417 reviewer-hours per day. 84,000 customers received the discount. | One agent end to end with no checks. Nothing stops a wrong route from reaching a patient. | 4 |
| **Output check before viewers** | If an output may carry sensitive data or a prohibited claim, choose a code check on the output before a user or staff sees it. Fact: The support agent answers 20,000 chats per day. | Adding a stricter prompt rule against account numbers. The same model behavior already failed once. | 4 |
| **Fail closed on ambiguity** | If a safety gate cannot decide due to ambiguity, choose a fail closed block that routes the case to a qualified human. | Approving the common dosage. Common is not this patient, so the guess is still a guess. | 3 |
| **Fail closed on control outage** | If a required security or screening service is down, choose denying, queuing, or quarantining the risky input or action, never allowing it. | Letting the sandbox write during an outage to protect uptime. The outage then opens the boundary. | 3 |
| **Fail closed on missing verdict** | If a safety check returns no verdict or times out, choose holding the output for human review until a verdict arrives. Fact: A 40-minute outage let 1,900 replies go out unscreened. The checks timed out for an hour. | Retrying the classifier. Retries inside the outage fail too, and replies ship unscreened. | 3 |
| **Independent check beyond prompt** | If a boundary rests only on the system prompt, choose an independent runtime check on requests or replies. Fact: The assistant disclosed a pricing rule on 27 of 600 messages. | Rewording the ban. Rewording changes one control's odds and adds no second control. | 3 |
| **Deny rules enforce restrictions** | If a hard restriction must block an action, choose a permission deny rule in settings, not a memory guidance line or prompt. Fact: Claude Code evaluates deny rules first. | Project memory guidance. The model may weigh a sentence instead of refusing the command. | 3 |
| **Authority enforced outside model** | If a control must hold when the model fails or is persuaded, choose authorization enforced outside the model in code. | Letting model confidence grant settlement authority, so one error becomes a payment. | 3 |
| **Threshold per feature risk** | If features carry different risks, choose a block threshold set for each feature by its own risk. | Raising the shared threshold for the riskiest feature. The easy features then over-block more. | 2 |
| **Preventive gate over logs** | If an action can cause loss before review, choose a preventive code gate over logging or detection reports. | Logging every tool call for later review. Logs record the theft but do not stop it. | 2 |
| **Screen tool results** | If a tool returns external or third-party content, choose screening its raw output before it returns to the model. | Nightly review of stored conversations. It reports damage after the agent already acted. | 2 |
| **Model proposes, rules decide** | If generated output would decide a safety-critical action, choose treating it as a proposal that governed rules check. | Letting Claude classify reports and dispatch crews. Its label can miss energized-line risk, blocked access, or grid dependencies. | 1 |
| **Threshold origin and bar** | If a threshold lacks a traceable origin, choose justifying it from a benchmark or prior measured rate, not more measurement. Fact: 2 percent flag rate target across 10,000 sampled outputs. | Enlarging the sample or adding a dashboard. Neither explains where the number came from. | 1 |
| **Route self-harm signals** | If a message hints at self-harm, choose routing it to the safety protocol with a qualified human path. | Logging chats for later review. The model already saw the text. | 1 |
| **Ground output against source** | If valid output carries a false value, choose a grounding check in code against the source. | Stopping at schema validation. Valid JSON still carried the lie. | 1 |
| **Calibrate confidence on labels** | If a self-reported confidence score is uncalibrated, choose a review threshold measured on a labeled set. Fact: 90% confident line gives 61% accuracy. | Trusting the model high confidence label. It routes by feeling, not measured accuracy. | 1 |
| **Recalibrate, keep the gate** | If a calibrated threshold drifts, choose recalibration on fresh labels and keep the gate. Fact: 71% precision. | Dropping the gate. That returns to unmeasured risk, which is worse. | 1 |
| **Block unsupported release claims** | If an unsupported high-impact claim must block release, choose a strict guardrail that blocks release above the approved failure threshold. | Approving any version that reads faster for reviewers. Faster review can come from omitted facts. | 1 |
| **Never infer identifiers** | If an identifier is missing from records, choose governed lookup or human resolution, never inference from narrative context. | Asking Claude to infer member identifiers from narrative context when the values look unambiguous. | 1 |
| **Define prohibited advice** | If an assistant may explain concepts but not give individualized advice, choose defining prohibited categories and a redirection pattern in its instructions. | Capping turns per session. Turn limits control volume, not whether one answer crosses the advice boundary. | 1 |
| **Run read-only steps freely** | If an action is read-only and easy to correct, choose letting it run without confirmation while logging each call. | Requiring confirmation for every tool call, since fatigue turns prompts into routine clicks. | 1 |
| **Outbound tool allow-list** | If outbound tool calls could leak data, choose an allow-list, destination limits, and approval checks before each call runs. | Relying on adversarial test scores to block unauthorized transmissions, since test scores never run on live calls. | 1 |
| **Escape untrusted fence markers** | If untrusted text may copy the fence markers, choose encoding the body as a JSON string. | A longer marker that is hard to guess. The email copied the exact markers, so guessing is not the problem. | 1 |

### D5.2 Risks and failure modes

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Scope tools to task** | If a tool or agent holds more access than its task needs, choose scoping it to the minimum data, tools, or permissions. | Upgrading the model tier. A stronger model still has the same excess access. | 8 |
| **Pin versions against change** | If a model or server version could change behavior silently, choose a pinned version and regression tests before any update. Fact: Usage export by key and model finds deprecated use. Third-party server updates every week. | Auto-updating to the newest model version. That invites the next silent shift. | 4 |
| **Supply missing facts per request** | If the model lacks facts that the answer needs, choose adding those facts to each request, not a firmer prompt. Fact: About 5 percent of descriptions state a wrong size. | Example descriptions teach format and tone, but they show other products' sizes, not this one. | 2 |
| **Cap spend and calls** | If a loop can drain budget, choose a spend cap per project and a code cap on calls per run, set from measured runs. Fact: Legitimate long tasks need up to 24 tool calls. | A higher rate limit looks like a fix for a stalled loop, but it allows more calls and raises spend. | 2 |
| **Classify unsupported claims as grounding** | If generated claims lack retrieved support, choose classifying them as a grounding failure and testing each material claim against evidence. | Calling it an authorization failure. The assistant has no transaction tools, so write access is not the defect. | 2 |
| **Flag answers that change** | If an answer has no source and may be a guess, choose repeated runs and flag answers that change. Fact: A check that rejects future years misses a false 2014 for a 2017 product. | Lower the temperature for a steadier rating. Steadiness hides the drift the check needs to detect. | 2 |
| **Shared checks share blind spots** | If several checks run on one model, choose counting them as one check, then adding a check on a different model or kind. Fact: Risk register rated unsafe odds as one in a thousand. | Raise the vote to seven runs. More copies of the same model share the same blind spot. | 2 |
| **Catch silent errors internally** | If a silent error could reach clients or customers, choose an internal check against source data before delivery. | Asking clients to report suspect figures. Detection after delivery is not a control. | 2 |
| **Quotes before the summary** | If each summary claim must point to source text, choose word-for-word quotes first and remove any claim with no quote. | A contract mode that blocks uncited summaries looks like a gate, but the docs describe no such mode. | 1 |
| **Contain injected agent run** | If an agent acts on injected or off-plan instructions, choose quarantining the source, killing the run, and revoking its session. | Upgrading to the most capable model tier while the run keeps moving money. | 1 |
| **Verify each handoff** | If a step returns an empty result with no error, choose verifying each handoff and checkpointing the plan for resume. Fact: 2% of runs skip the background check with no error. | Running the unchecked background check twice. Two silent skips still let the account ship. | 1 |
| **Name indirect injection risk** | If fetched page text commands a destructive action, choose naming indirect injection and adding sandboxing, screening, and alerting. | A prompt rule against following web page commands. A sentence does not stop the next attack. | 1 |
| **File writes plus email** | If an agent combines file writes with outbound email, choose treating that pair as a data exfiltration path. | Monitoring the agent without changing its tool set. Watching the pair does not remove the exfiltration path. | 1 |
| **Keep secrets out of prompts** | If a secret sits in a system prompt, choose a secrets manager with the tool layer connecting on the agent's behalf. | It needs the password to connect. Prompts leak to logs, caches, and vendors. The password then spreads. | 1 |
| **Monitor control availability** | If a safety control can become unavailable, choose monitoring its availability with a safe user message and an escalation path. | Disabling all assistant functions after one regional outage. The response is too broad for a regional failure. | 1 |
| **Cite sources and flag gaps** | If users may over-trust fluent answers, choose citations for material claims and visible flags for missing, conflicting, or outdated sources. | Hiding source disagreements in internal logs, which leaves users unaware of weak support. | 1 |
| **Inventory assets before threats** | If a threat assessment is about to start, choose inventorying data, credentials, and tools, then classifying their sensitivity. | Choosing mitigations before analyzing threats, since controls must respond to assessed risks. | 1 |
| **Identify actors and attack vectors** | If preparing threat scenarios for an assistant, choose identifying relevant threat actors and enumerating attack vectors against each asset. | Publishing a final control-effectiveness score first, since effectiveness depends on the threat scenarios. | 1 |
| **Classify refusals of safe requests** | If a safe question gets refused because its wording looks risky, choose classifying it as model refusal behavior. | An expired TLS certificate that rejects outbound connections, which is an infrastructure defect. | 1 |
| **Track unauthorized side effects** | If an agent makes bookings and vouchers, choose tracking the rate of wrong or unauthorized side effects. | Using staff tone preference as the release gate. A pleasant message can still confirm the wrong flight. | 1 |
| **Rank risks by visibility** | If a risk register ranks by frequency alone, choose also weighing how visibly each failure shows itself. Fact: Silent wrong figures at 0.4 percent ran for seven months. | Blaming the 0.4 percent estimate. A correct rate would still rank last on frequency. | 1 |
| **Keep a manual fallback** | If an AI-built workflow can stall during an outage, choose keeping a defined manual path beside it. | A second model provider. It helps only when a substitute exists, and other dependencies still fail. | 1 |
| **Use official-site web search** | If current official pages are needed beyond the model cutoff, choose web search limited to the official site's domain. | Extended thinking reasons harder, but the problem here is missing information, not weak reasoning. | 1 |

### D5.3 Human-in-the-loop validation

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Human review for risky slice** | If review volume exceeds reviewer capacity, choose human review for uncertain, high-risk, or irreversible items and sampled review for low-risk items. Fact: At 2 minutes per review, 8,000 payouts need 267 reviewer hours per day. A review costs 3 minutes. Six reviewers handle about 3,000 cases a month against about 10,000 routed. | Gating every item or sampling at random. Capacity fails, or rare high-risk items skip review entirely. | 11 |
| **Pre-action approval for irreversible actions** | If a wrong action is irreversible or cannot be recalled, choose pre-action approval by a named qualified reviewer before the action runs. Fact: 24 hours. | Sampled post-action review or model confidence. Sampling finds the error after the action, and confidence never authorizes an irreversible step. | 8 |
| **Approval before model-triggered action** | If a model output could trigger a consequential action, choose a named human approval before that action runs, with the evidence shown. | Letting the model act on confidence, self-checks, or a cited source. Citations and confidence scores do not replace an accountable approval. | 8 |
| **Route to accountable owner** | If a recommendation is high impact, exceeds authority, or triggers a commitment, choose routing it to the accountable owner before it takes effect. | Letting the model approve exceptions or auto-publish once specialists respond. Nobody accountable reviews the result first. | 4 |
| **Pre-action review for liability** | If a wrong output creates legal, regulatory, or contract liability, choose pre-action approval where a qualified human reads the full output first. Fact: One article in 200 carries legal risk. 30 drafts per day. The agent drafts 300 recommendations per day. | Post-action sampling, or a stated 95% confidence. Liability lands before the sample runs, and a phrase is not a rate. | 4 |
| **Claude gathers, people decide** | If a consequential decision must stay with people, choose Claude gathering evidence while a named accountable human makes and signs off the decision. | Letting Claude score, decide, or approve, since logs record what happened, not who is responsible. Model output becomes official by default. | 3 |
| **Review shows full basis** | If a human approves an extracted value or an action, choose a review view with the source passage, retrieved chunks, tool arguments, and exact amount. Fact: Toy pilot: 60% of bad refunds approved without chunks, 10% with. Citations return the exact passage, and page numbers for PDFs. | A bare yes button, or more time on the same thin view. A fluent wrong answer still passes, only more slowly. | 3 |
| **Sample reversible low-stakes actions** | If an action is low stakes and reversible, choose sampled post-action review with audit logs instead of gating every item. Fact: 2,000 drafts per day. Reversible in minutes. | Pre-action approval on every item. That adds friction at volume that reversible low-stakes output does not need. | 3 |
| **Staff review to volume** | If one reviewer cannot read the daily volume with care, choose adding reviewers until each item gets a real review. Fact: Pipeline sends 2,400 items a day. Daily drafts grew from 50 to 500. | Setting a faster throughput target. Speed shrinks the read, and the rush produced 14 approvals that broke policy. | 3 |
| **Verify approved actions** | If humans keep command authority, choose approval for each action, then verified execution and a recorded outcome. | Letting Claude control containment or dispatch when it rates risk high. Command authority stays with responders. | 3 |
| **Tested rollback for reversible actions** | If a flagged action must stay reversible, choose a rollback procedure tested before the run, with sampled post-action review. Fact: The content agent publishes 500 articles per day. | Approval on every edit or article. The queue collapses at volume, and the stem allows review after each action. | 2 |
| **Replace rubber-stamp gates** | If reviewers rubber-stamp a high-volume gate, choose deterministic rules for checkable cases and sampled review, keeping human approval for writes. Fact: 50,000 reads per day. 20,000 payouts per day. | Keeping human approval on every read or payout. The stamp lands, but the judgment leaves the review. | 2 |
| **Route lowest confidence band** | If review capacity is fixed, choose routing the lowest model confidence band to a human reviewer instead of a random or value-based sample. Fact: 8 percent random sample and 23 wrong outcomes in the lowest band. Capacity covers 500 of 6,000 daily decisions. | Raising random sampling, or reviewing high-value claims. Most wrong outcomes sit outside those slices. | 2 |
| **Record override with reason** | If a human overrides or corrects a model output, choose recording the original evidence, the accountable reason, and the reviewer identity. | Silent edits or overrides with no original evidence kept. An override rate alone does not show who decided or why. | 2 |
| **Correction and appeal routes** | If users cannot challenge or recover from harm caused by AI output, choose correction and appeal routes with human help for harmful errors. | Fixing only future outputs, or keeping the release with a rating button. Completed decisions and harmed users get no remedy. | 2 |
| **Layout check before editor** | If output follows fixed templates and needs editor approval, choose deterministic code validation of the rendered layout before the editor signs off. | Letting the model translate and format together, or sampling published documents later. Errors reach readers first. | 2 |
| **Claude organizes, staff classifies** | If a regulated judgment needs qualified staff, choose Claude organizing evidence and flagging gaps while people make the classification. | Letting Claude classify routine deviations and file them. A misclassified serious case gets no qualified review. | 2 |
| **Check claims against source** | If a high-impact output makes claims or values that drive action, choose checking each claim against the source before action. | Trusting fluent answers or model confidence. Tone and confidence scores show how the model sounds, not what the source says. | 2 |
| **Always ask pauses tool calls** | If a tool call must wait for a person before it runs, choose the always_ask permission policy for that tool. | The session.status_idled webhook looks like a pause control, but it only reports that a session went idle. | 1 |
| **PreToolUse hook blocks shell** | If a custom check must block a shell command before it runs, choose a PreToolUse hook on the shell matcher that exits with code 2. Fact: Exit code 2 prevents the tool call. | A warning printed from a hook with exit code 0 looks like a block, but the call continues. | 1 |
| **Review strength by consequence** | If money moves with no human gate and a sent action is hard to reverse, choose a stronger human review, sized by impact and reversibility. | Reviewing the draft feature more strictly. Code size does not set risk. Impact and reversibility do. | 1 |
| **Measure error rates first** | If the only safety evidence is a stated confidence, choose measured error rates from sampled review before auto-approval. | Auto-approving every invoice because the model says it is confident. A phrase is not a correctness rate. | 1 |
| **Fight reviewer fatigue** | If reviewer error rates climb through a shift, choose rotating reviewers, capping session length, and keying review to stakes. Fact: One reviewer handles 500 refund approvals per day. | Shrinking the reviewed sample to half a percent. That hides the failure mode from the team. | 1 |
| **Encode novel fraud as rules** | If a novel pattern passes all rules, choose human review of the flagged class, then encode that pattern as a rule. | Relying on rules alone. Rules catch only the errors someone already listed. | 1 |
| **Editor read as gate** | If a human reads output with context before it publishes, choose counting that read as a pre-action approval gate. | Post-action review. The public sees the headline before any later sample could catch it. | 1 |
| **Name reviewers and shutdown authority** | If ownership of uncertain recommendations is unclear, choose naming reviewers and shutdown authority with documented evidence. | Deferring reviewer ownership until after launch. Early decisions then have no accountable owner. | 1 |
| **Route legal interpretations to reviewers** | If an output drives a consequential legal decision, choose qualified reviewer routing and state that the tool supports research only. | Raising temperature for more interpretations. Variety adds no authority or citation support. | 1 |
| **Critic plus named resolvers** | If agents disagree and the decision must stay accountable, choose an adversarial critic plus named humans who resolve cross-discipline conflicts. | Averaging all risk scores and suppressing minority findings for executives. That hides credible high-impact evidence. | 1 |
| **Separate analysis from decision** | If staff accept recommendations without checking evidence, choose source-linked guidance with visible limits, marked as analysis apart from the official decision. | Showing a confidence badge on complete answers. Confidence does not prove the answer meets the controlling eligibility rules. | 1 |
| **Recalibrate escalation with disagreements** | If fraud patterns shift over time, choose tracking reviewer disagreements and recalibrating escalation thresholds on an ongoing basis. | Auto-approving high-confidence claims, then reviewing large ones after the quarter ends. Delayed review misses systematic errors. | 1 |
| **Escalate, do not auto-reject** | If false alarms distract reviewers, choose risk-based escalation to human review, not automatic rejection of unfamiliar claims. | Automatically rejecting claims with unfamiliar merchants. Unfamiliar merchants can belong to legitimate travel or new suppliers. | 1 |
| **Watch queue age and agreement** | If reviewers approve cases after a quick glance, choose monitoring queue age and reviewer agreement to detect shallow review. | Raising the auto-approval confidence threshold. Confidence does not measure impact, so large claims may skip review. | 1 |
| **Cap queue at careful reading** | If a reviewer clears 2,400 items daily at 7 seconds each, choose capping the queue at what a careful read supports. Fact: Reviewer averages 7 seconds per item. | Adding a second approval step. A second reviewer faces the same overload and gets the same seven seconds. | 1 |
| **Independent checker for uncertain cases** | If the checker is the same model that made the decision, choose an independent human review for uncertain cases. | Letting the model recheck its own low scores. It carries the same blind spot into the second pass. | 1 |
| **Rewrite checklist for AI code** | If a review checklist was built for hand-written code, choose rewriting it around the failure modes of assistant code before rollout. Fact: Merged changes per week rose from 9 to 26 in the trial. | Requiring assistant-written summaries of each change. The same system that wrote the change cannot review it. | 1 |

### D5.4 Regulatory compliance and data controls

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Compliance chain for proof** | If a regulator or auditor asks for proof, choose the chain from requirement to control, owner, evidence, and review cadence. Fact: Control matrix with owner, test procedure, and retained evidence. Auto-delete after 3 years. | A README note, a claim, encryption, a privacy notice, or a stronger model. None is a control with dated proof. | 11 |
| **Verify authorization of delivery route** | If a workload needs an authorization level, choose a delivery route or host that holds that level, verified against its data handling and controls. Fact: The agency requires a FedRAMP-authorized environment with a control baseline and evidence. Platform authorization stops at IL2. Claude through Amazon Bedrock in AWS GovCloud is FedRAMP High. | Marketplace buying, public announcements, incumbent clouds, or the model itself. None changes the route authorization. | 5 |
| **Set inference geo for location** | If inference must stay in one country or region, choose setting the workspace default and allowed inference geo, or a regional endpoint for it. Fact: The rule applies to models at version 4.6 or later. The default inference geo is global, and US inference uses us. The global endpoint makes no residency promise for processing. | A region on the app server, a US storage setting, or logging each geo. None of these controls where inference runs. | 3 |
| **Keep personal data in region** | If personal data must stay in one region, choose regional storage and processing in that region as the control. Fact: EU customer data must stay in the EU. | Encryption, a bigger model, or a global cloud. None keeps the data in the required region. | 3 |
| **Enforce promises with platform settings** | If a residency or retention promise rests on a contract or policy text, choose a platform setting that enforces it, confirmed separately. | Adding a contract clause or a prompt telling Claude to behave. Neither changes the platform setting that enforces the rule. | 3 |
| **Confirm each feature eligibility** | If feature coverage or residency is unconfirmed, choose confirming each feature eligibility before the design is approved. | Assuming base API access or one signed agreement covers every feature. Eligibility is set per feature. | 3 |
| **Owned deletion with verified logs** | If data must be deleted on a schedule or across many stores, choose owned deletion jobs with verified, logged completion records. Fact: Retention needs a number and a deletion record. | Deleting from the primary database only, or trusting onscreen deletion. Caches and downstream stores keep copies. | 3 |
| **Scheduled dated evidence** | If a control needs proof or a review schedule, choose a recurring cadence that produces a dated artifact, such as a monthly deletion log. Fact: Deletion log runs monthly, access review runs quarterly, and transcripts are deleted after 90 days. | A privacy notice, a masking step, or a bigger model. Words and models leave no record and no review date. | 3 |
| **Redact stored sensitive payloads** | If stored logs or payloads hold personal identifiers, sensitive text, or tenant data, choose redaction, retention limits, and role-based access before storage. | One index or dashboard that all investigators or operators can search. It shows customer data they should not access. | 3 |
| **Remove unneeded personal data** | If a task does not need personal data, choose removing or replacing that data with placeholders before any Claude request. | Telling Claude to ignore personal data, or enabling zero data retention. Every detail still reaches the request. | 2 |
| **Use only BAA-covered features** | If health data must go to a Claude feature, choose only features the BAA lists as covered, since controls cannot widen the agreement. Fact: The Batch API is not covered under the BAA. Business Associate Agreement covers only the products it names. | Assuming one agreement covers the whole API, or adding stronger controls. Controls never widen a legal commitment. | 2 |
| **Avoid Batch and Files** | If PHI or zero-retention content must avoid Batch and Files, choose real-time Messages API requests with PDFs sent inline. Fact: Batch API and Files API are not HIPAA-eligible. Batch API stores requests and results for up to 29 days. | Batch or Files API for cost reasons. Batch keeps data up to 29 days, and uploads stay stored until deleted. | 2 |
| **Name an owner per control** | If a control has no named owner, choose naming an accountable owner who keeps the audit evidence for that control. Fact: HIPAA applies. | A nicer chatbot avatar, or one global log of complete prompts kept forever. Neither links to a compliance chain. | 2 |
| **Export metrics without content** | If a backend or vendor is not approved for patient or customer content, choose exporting metrics and events while leaving prompt and tool content out. Fact: Content capture is off by default. Claude Code telemetry omits prompt and tool content unless the team turns it on. | Enabling content in staging, or sending no telemetry at all. Staging uses the same backend, and no telemetry stops the cost reports. | 2 |
| **Role-scoped identity access** | If restricted records need controlled access, choose role scoping with per-user identity, consent scope, and read audit logs checked before any access. | Encryption, warnings, or audit sampling. Encryption lets every engineer read the data, and sampling finds misuse too late. | 2 |
| **Central tool activity telemetry** | If security needs central evidence of tool activity, choose sandbox boundaries and export tool and usage events to central monitoring. | Verbal promises to avoid regulated files, or code review that runs after access. Sensitive reads may already be done. | 2 |
| **Trace withdrawn consent downstream** | If consent is withdrawn, choose lineage tracking of every downstream dataset and job, with owned actions and a verified stop. | Deleting the latest chat or recording withdrawal on an intake dashboard. Downstream jobs keep running, and no one verifies they stopped. | 1 |
| **Redacted metadata plus targeted traces** | If logs must minimize personal data yet explain failures, choose redacted metadata for all conversations plus targeted redacted traces for reported or failed cases. | Full encrypted transcripts kept 30 days, or an unredacted random sample. Both keep personal data and rarely hold the incident. | 1 |
| **Zero data retention setup** | If prompts and responses must not persist, choose enabling zero data retention and keeping patient data out of the Console playground. Fact: ZDR does not cover Console usage. | Treating ZDR as a plain setting. HIPAA readiness adds safeguards and does not itself require deletion. | 1 |
| **ZDR is an account arrangement** | If a contract forbids any storage at rest, choose a zero data retention arrangement through the account team. Fact: Standard retention holds content for a bounded period, then deletes it. | Turning off retention in settings. This guarantee is an arrangement with the account team, not a toggle. | 1 |
| **Check ZDR per organization** | If a retention error appears in one organization only, choose checking that organization zero data retention enablement. Fact: Zero data retention is enabled per organization. | A staged model release. The error names data retention, and enablement is a per-organization setting. | 1 |
| **CMEK before first request** | If new stored data must use the bank own key, choose attaching a customer-managed key to a new workspace before its first request. Fact: Earlier data is not re-encrypted when a key is added later. | A key added after the first request looks like it protects old data, but earlier data is not re-encrypted. | 1 |
| **Export audit events externally** | If an audit record must survive a key revocation, choose exporting Activity Feed events to an internal audit store on a schedule. Fact: Audit records survive a key revocation because the Activity Feed sits under the Anthropic key. | Separate workspaces and keys per team add isolation, but the rule needs an audit record that survives revocation. | 1 |
| **Model calls fall under residency** | If personal data reaches the model, choose treating the model call as inside the residency scope. | Storing documents in the EU but sending extracted text that still holds personal data, which treats the call as out of scope. | 1 |
| **Approve MCP servers only** | If teams need integrations in a regulated sandbox, choose allowing only approved MCP servers with restricted capabilities and audit hooks. | Letting developers add MCP servers under deadline pressure, with monthly security review, since access comes before review. | 1 |
| **Retention rule beats debugging** | If engineers want old transcripts for debugging, choose the 90-day schedule and debug on masked or short-window data. Fact: Retention is 90 days, then deletion, and the deletion is logged. | Extending retention to two years for debugging convenience. | 1 |
| **Consent gate before collection** | If a regulation requires consent before collection, choose a consent gate in code before any collection. | Collecting everything forever violates both consent and minimization. | 1 |
| **Branch consent by jurisdiction** | If consent rules differ by jurisdiction, choose code that branches per jurisdiction using the verified patient record. | One guessed rule for all states. A guessed single rule breaks every state where the real rule differs. | 1 |
| **Minimize with owned deletion** | If a regulation requires data minimization, choose keeping only needed data with scheduled deletion, an owner, and evidence. | A bigger model, which has no link to data minimization. | 1 |
| **Model risk documentation pack** | If a regulator asks for model risk evidence, choose a pack with the model inventory and per-model validation results. | The vendor marketing brochure. Marketing claims do not prove the model was validated. | 1 |
| **Trace output to evidence** | If regulated output needs traceability, choose retaining source, glossary, and approval evidence for each translated section. | Embedding the full glossary and accepting output with mandatory terms. That proves nothing about meaning. | 1 |
| **Trace data end to end** | If auditors need proof of protected data handling, choose an end-to-end data flow with access, retention, deletion, and incident response owners. | A successful demonstration, or clinician approval, treated as evidence that every regulatory control operates. | 1 |
| **Document residual compliance gaps** | If compliance gaps or interpretations remain, choose documenting residual gaps and routing them to reviewers before approval. | Resolving compliance after launch, because architecture approval only covers functionality. | 1 |
| **Client-side code execution** | If analysis code must run under zero data retention, choose a client-side tool in the company environment. Fact: Container data is retained for up to 30 days. | Server code execution tool, because its container data is retained for up to 30 days. | 1 |
| **Keep PHI out of schemas** | If patient fields sit inside structured-output JSON schemas, choose moving PHI out of the schema definitions. | Keeping patient fields in the schema for reliable output. Schema definitions are cached separately, and PHI must stay out. | 1 |
| **Sign BAA before PHI** | If processing protected health information requires HIPAA coverage, choose signing the BAA and enabling HIPAA readiness before any PHI is sent. Fact: A BAA covers only eligible features. | Zero data retention in place of a BAA. Retention limits storage but does not replace contractual HIPAA protections. | 1 |
| **Name removal is not de-identification** | If removing names and birth dates is the only fix, choose a covered feature instead, since other details can still identify a patient. | Removing names and birth dates seems enough, but the notes stay identifiable and are not de-identified. | 1 |
| **Triage counts as classification** | If classification and reportability carry regulatory weight, choose keeping those calls, including triage routing, with qualified clinical personnel. | Routing only serious deviations to staff. Deciding which cases are serious is itself a classification needing human judgment. | 1 |
| **Record reasons at decision time** | If a regulator asks why an old decision was made, choose records that captured the reason at decision time. | Blaming different log sources. Both engineers quoted the same stored text, so the record is the shared gap. | 1 |

### D5.5 Responsible AI

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Evaluate each group separately** | If an aggregate score hides harm to a group, choose evaluating each group against its own floor or error rate, then fixing the cause. Fact: Vietnamese chats are 3 percent of all chats. | Publishing aggregate accuracy or rates as proof. Aggregates balance out and hide the subgroup that lags. | 9 |
| **Give reasons from recorded factors** | If affected people need a reason or transparency, choose decision notices with the recorded real factors, model version, and a documented recourse path. | A fresh fluent explanation, a full system prompt, or general eligibility rules. None explains one real decision. | 4 |
| **Report all slices, not best** | If aggregate scores hide worse outcomes for some users, choose slice-level results with error severity, disclosed limits, and human recourse. | Publishing only the best-performing group, or keeping the release on aggregate scores. Those hide unequal failures from users. | 3 |
| **Disclose AI use to people** | If AI shapes what a person receives or decides, choose telling that person AI was involved, plus a documented route to a human. Fact: Employment is a high-risk area in the Usage Policy. | Staff signatures, recruiter review, or showing model versions in every reply. Those are not disclosure of AI role. | 2 |
| **Record facts at decision time** | If a decision must be replayed or explained later, choose recording the deciding inputs and facts at decision time, with an owner. Fact: The trace is re-run in the quarterly bias report. | Storing full request and reply bodies, or publishing full model weights. Readers still have to infer which facts mattered. | 2 |
| **Fix bias at its source** | If a subgroup gap appears, choose a data or rubric audit to find the bias source, then fix that data or rule. Fact: Women score 12 points lower than men on the rubric. | Dropping the gender field or removing subgroup labels. The gap persists, and it can no longer be measured. | 2 |
| **Swap name and rescore** | If identical inputs differ only by name and outcomes differ, choose rescoring with only the name changed and comparing the results. | Comparing group averages on a larger set. Balanced averages can hide one name that moves individual scores. | 2 |
| **Small samples need more data** | If a group has few samples, choose reporting an uncertainty interval beside its score and growing the sample before the ship decision. Fact: One more miss moves the score 5 points. | Enforcing the floor on 20 samples and blocking the ship, or dropping the group from the evaluation set. | 1 |
| **Written rules in prompt** | If moderation rules change often and no new labeled data is allowed, choose written rules and edge-case examples in the prompt with a JSON schema verdict. | A custom classifier for each language looks rigorous, but each rule change then needs new labels and retraining. | 1 |
| **Count refusals by stop reason** | If declined requests must be counted by policy area, choose reading stop_reason and counting the stop_details category when stop_reason is refusal. Fact: A decline arrives as a normal response with stop_reason refusal. | HTTP error responses, since a decline returns a normal response with a stop reason. | 1 |
| **Record card and model ID** | If a review asks which model the product uses, choose recording the system card link and the exact model ID in the release record. | Published subgroup metrics, which describe the model rather than the product users. | 1 |
| **Block ship on group miss** | If the overall score meets the floor but one group misses it, choose blocking the ship and fixing the upstream gap. Fact: The ship floor is 90% per group. | Shipping, because the overall score clears the floor. | 1 |
| **Explanations must match trace** | If explanations cite figures absent from the decision inputs, choose a rule that cites only trace-backed inputs and blocks the ship. Fact: Half the explanations cite income figures not in the decision inputs. | Shipping the explanations because customers find them clear. | 1 |
| **Check claims about people** | If outputs make claims about people, choose checking that each generalization is supported by the available evidence. | Checking model confidence scores, since confidence reflects model certainty, not evidence about people. | 1 |
| **Audit human reference decisions** | If high agreement with human reviewers is offered as fairness evidence, choose an independent assessment of the reference decisions. | Raising the agreement threshold to 99 percent. A stronger match to senior agents still does not show fair treatment. | 1 |

## D6 Stakeholder communication and lifecycle management

::: meta
Weight: 14%. 120 rules.
:::

```markmap
# D6 Stakeholder communication and lifecycle management
## D6.1 Structured discovery
### Vague words need thresholds
### Record undecided design choices
### Discovery before technology choice
### Ask about limits early
### Name problem metric owner
## D6.2 Trade-off communication
### Decision record compares options
### Business framing for sponsors
### Trade-off before requester decides
### Measured accuracy claims
### Reversal cost in every option
## D6.3 Feedback and expectation alignment
### Named triggers before launch
### Per-class quality with dates
### Measured contract terms
### Forecast cost at planned volume
### Edits as structured records
## D6.4 Architecture documentation
### Handoff package for operators
### ADR holds the why
### Re-check assumptions when conditions change
### Reason beside every setting
### Restructure docs by operating need
## D6.5 Lifecycle phases
### Runbook with escalation path
### Readiness evidence before real users
### Named lifecycle owners
### Migrate before retirement date
### Return to discovery before monitoring
```

### D6.1 Structured discovery

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Vague words need thresholds** | If a requirement uses a vague word such as fast, accurate, or responsive, choose a measurable threshold with an owner before design. Fact: Measurable bars named: p95 under 60 seconds, precision at least 98%, and cost at most $0.20 per invoice / clearance p95 under 10 minutes and cost under $0.40 per clearance / accuracy at or above 99.5%, p95 pick time under 20 seconds / 1,000 reports per day, acknowledgment p95 under 1 minute. | A tuned prompt, strict accuracy wording, or the largest model looks productive, but nobody measured the bar. | 7 |
| **Record undecided design choices** | If a design choice is undecided and shapes the build, choose recording it as an open assumption or open item with an owner. | Trivia such as paint color, the Wi-Fi password, or a vendor mascot shapes no design, so it is not an assumption. | 4 |
| **Discovery before technology choice** | If a request lacks agreed decisions, data sources, or outcomes, choose structured discovery before choosing a model, agent, or build. | A prototype, demo, or pilot started this week anchors scope before anyone defines the problem. | 4 |
| **Ask about limits early** | If discovery covers only tasks or behaviour, choose asking early about cost, latency, data, audit, and regulatory limits. Fact: 40 behaviour statements and no stated limits. | Picking a production model or one data section first skips the limits that shape the design. | 3 |
| **Name problem metric owner** | If a project lacks a named workflow, metric, or owner, choose naming all three before building. | Expanding the demo to every page, or writing ADRs first, feels productive, but no problem or metric is defined. | 3 |
| **Name a tie-breaker early** | If two stakeholders demand opposite priorities, choose agreeing in advance who decides when their requests conflict. Fact: Roadmap flipped three times in four sprints. | Splitting sprints evenly, sizing requests, or adding a reviewer does not settle which request wins. | 3 |
| **Miss cost sets constraints** | If a goal word such as helpful or timely has a named cost per miss, choose measurable targets, a cost constraint, and volume before design. Fact: 2,000 returns per day, $40 per fraudulent return / 100,000 transactions per day, $500 average miss cost. | A vendor demo or signed contract shows features, not the measurable requirement the design must meet. | 2 |
| **Verify sources and ownership** | If allowed records, data ownership, or retention rules are unknown, choose confirming them before designing or building. | Picking the strongest model first, or treating IT export ability as permission, ignores governance limits. | 2 |
| **Approver holds authority** | If a responsive contact may lack approval authority, choose identifying the real approver and engaging that person now. | Forwarding the design through the operations lead, or finishing with the easy contact, forces rework when the approver objects. | 2 |
| **Prototype on real samples** | If requirements describe inputs from memory, choose testing a prototype on real samples from several sources before the full build. Fact: 30 percent of claims arrive as scanned faxes. | A longer requirements document, or a field list written by managers, repeats the description rather than real use. | 2 |
| **Verify findings per line** | If findings mix confirmed facts with unconfirmed readings, choose a verification state on each line and the check that settles it. Fact: Report lists 40 statements, two never confirmed. | Scoring each finding for confidence, or trusting reviewer memory, names no check that settles it. | 2 |
| **Spend cap per team workspace** | If one team needs its own spend cap, choose a workspace for that team with a scoped key and a monthly spend limit. Fact: The Default Workspace accepts no spend limit. | A spend limit on the Default Workspace looks like a shared budget, but that workspace accepts no spend limit. | 2 |
| **Blank grid cells** | If a discovery grid has a blank cell for prohibited actions or sensitive data, choose filling that cell before design. | Model parameter counts and team lunch preferences answer no approval or data question. | 1 |
| **Conflicting money limits** | If stakeholders disagree on a money limit, choose recording the conflict and getting the signed number from the owner of that money rule. | Averaging the limits, or using 1,000 dollars because the AP lead owns the workflow, picks an unapproved number. | 1 |
| **Re-sign only changed cell** | If one grid cell changes before its review date, choose updating and re-signing that cell, then checking dependent cells. Fact: The discovery grid has eleven dimensions. | Rerunning the full eleven-question discovery from scratch wastes effort on cells that did not change. | 1 |
| **Logged rules before prompts** | If compliance requires a logged rule per decision, choose logging the cited rule as a stated requirement before writing prompts. Fact: 600 shipments per day. | Drafting a system prompt first. Requirements must exist before prompts. | 1 |
| **Feed reliability needs fallback** | If the reliability of a data feed is unknown, choose recording it as an open assumption with a fallback. | An office snack policy is irrelevant trivia, not a discovery output. | 1 |
| **Document human decision boundaries** | If error impact and human decision roles are undefined, choose documenting human decisions, error consequences, and escalation triggers during discovery. | Inferring reviewer duties from app permissions. Access rights do not assign accountability for decisions. | 1 |
| **Map decisions to evidence** | If stakeholder requests conflict, choose mapping each decision to its evidence and regulations before choosing features. | Merging all requests into one backlog. A backlog cannot reconcile incompatible definitions of a claims decision. | 1 |
| **Map decisions with both groups** | If two groups define success for one process differently, choose mapping each decision with both groups to find the real conflicts. | Asking the sponsor to pick one requirement list, since many decisions can satisfy both groups. | 1 |
| **Name exception owner** | If exception ownership is unsettled, choose naming an exception owner and targets that reflect failure costs. | Adopting the reference architecture of another insurer as the requirement. Its components may not fit this product. | 1 |
| **Pilot needs acceptance criteria** | If no acceptable error rate is defined, choose measurable acceptance criteria before any pilot starts. | Building one call around the most common regional procedure. It ignores other regions and leaves error rates unset. | 1 |
| **Cost per error type** | If false negatives and false positives carry different costs, choose measuring the business impact of each error type before selecting an architecture. | Choosing the highest generic benchmark model and assuming both errors fall equally. | 1 |
| **Ask targeted questions** | If reviewers must find missing requirements, choose targeted questions over rereading the existing document. | Asking stakeholders to reread the document and add gaps. People rarely spot an absent constraint on a page. | 1 |
| **Edge cases join test set** | If a test set must cover rare cases from real traffic, choose adding those edge cases to the test set. | A human panel on every answer looks thorough, but the docs call human grades slow and expensive. | 1 |
| **Code checks for fast loops** | If the output format allows it, choose code-based checks for a fast and reliable test loop. | A workspace spend limit used as the pass threshold ties a quality test to a billing control. | 1 |

### D6.2 Trade-off communication

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Decision record compares options** | If sponsors must choose between options, choose comparing value, cost, risk, reversibility, and service level for each option. Fact: Decision may be revisited after six months / The costlier design costs 40 percent more and escalates 4 percent of cases / Escalation rates of about 18 percent versus 9 percent / About 2 million contacts a year. | Showing SDK code, one preferred design, or an aggregate benchmark score hides the trade-offs sponsors weigh. | 6 |
| **Business framing for sponsors** | If an executive, board, or finance audience must approve a change, choose business framing with cost, return, risk, and what changes. Fact: two more months / $200,000 in additional funding / Launch slips two weeks / Committee deferred the item twice. | Algorithm details, prompt templates, or fewer slides keep the argument in technical units such as p99. | 4 |
| **Trade-off before requester decides** | If a new request adds scope or breaks a commitment, choose showing the trade-off and options so the requester decides. Fact: Committed to 8 weeks and 95 percent accuracy, then 91 percent / The SLA allows 4 seconds for 95 percent of answers, and the lookup adds about 2 seconds. | Calling it low risk, padding estimates, or flatly refusing hides the cost the requester must weigh. | 3 |
| **Measured accuracy claims** | If a vendor or pitch claims zero risk, zero mistakes, or perfect accuracy, choose measured accuracy with its eval set, scope, and uncertainty. Fact: The measured accuracy is 99% on a 500-case eval set, with 10,000 tickets per day. | Accepting a usage export or demanding perfect test scores replaces measured error with spend data or slogans. | 3 |
| **Reversal cost in every option** | If a decision may be reversed or switched later, choose stating the reversal effort, migration cost, and compliance re-check for each option. Fact: Reversal takes two weeks from option A and one week from option B / 40M vectors. | Saying the evals are clear, or showing only accuracy and cost, makes the choice look final. | 3 |
| **Message per audience** | If two or more audiences decide on one option, choose a message per audience built on one fact base. Fact: Each batch allows 100,000 requests or 256 MB. | One shared slide deck, or one full technical design, hides the axes each audience decides on. | 3 |
| **Security needs threat model** | If security must judge a design or vendor, choose its threat model, trust boundary, data residency, attack surface, and audit evidence. | Leading with savings, giving only a vendor name, or showing a demo video gives security no basis to decide. | 3 |
| **Show alternatives before approval** | If a group must approve a trade-off, choose showing rejected alternatives, known downsides, and their fixes before asking for approval. Fact: The Messages API is stateless. | Listing only risks of the chosen design, or hiding limits in an appendix, skips informed agreement. | 2 |
| **Cost per completed task** | If two models differ in price per token and requests per task, or finance reviews one, choose cost per completed task dated to the price list. Fact: List prices drift over time. | A lower per-token price looks cheaper, but a model that needs more requests per task can cost more. | 2 |
| **Price daily human fix hours** | If errors or review work route to people each day, choose stating daily fix hours, measured labor cuts, and where residual errors route. Fact: 400 misroutes at 5 minutes each is 33.3 hours per day / Review labor falls from 40 to 4 hours per day. | Calling the option perfect, or saying it removes all review work, hides the daily labor left over. | 2 |
| **Operability trade-offs** | If engineering or operations must run a design, choose trade-offs on migration effort, ownership, on-call impact, failure modes, and rollback. | Giving only price, or citing parameter counts, misses the operational burden these teams decide on. | 2 |
| **Set objectives with owners** | If leaders expect a service promise, choose measurable objectives from measured traffic, with named owners and a conflict priority order. | One availability figure or identical response times for every request do not define an honest service promise. | 2 |
| **Reconcile conflicting targets** | If two targets or positions conflict, choose setting both together, surfacing the conflict, and recording who resolves it. | Deferring audit evidence, or rotating the meeting facilitator, leaves the conflict unsettled and unrecorded. | 2 |
| **Test cheaper tiers first** | If a cheaper tier has no test on tasks from the team, choose sampling production tasks and plotting each tier score against spend. | Switching to the lowest per-token price looks like a saving, but no evidence shows the cheaper tier meets the bar. | 1 |
| **Fit monthly budget cap** | If a budget caps monthly cost, choose the option inside the cap with its concessions priced. Fact: Option B totals $48,000 per month, which is under the $60,000 cap. | The pricier option with the lowest error rate, described as near perfect, may break the cap. | 1 |
| **Recompute after price changes** | If provider prices change after sign-off, choose recomputing every field, re-signing, and dating each number. Fact: Option B rises from $18,000 to $40,000 per month. | Keeping the signed recommendation because a signature is permanent. | 1 |
| **RAG easier to reverse** | If stakeholders ask which choice is easier to reverse, choose RAG, since re-ingest needs no retraining. Fact: policies update monthly. | Calling fine-tuning easy to reverse. Reversing it means retraining and new evals. | 1 |
| **Legal trade-off axes** | If the audience is legal, choose trade-offs on compliance impact, data residency, contract risk, and reversal cost. | Giving only the price fails to answer what legal decides on. | 1 |
| **Verified limit needs owner** | If a verified limit blocks a required control, choose quantified impact, compliant alternatives, and a named owner who accepts residual risk. | Calling the limit temporary and letting engineering absorb it. Implicit risk transfer skips owner approval. | 1 |
| **Score every route** | If a sponsor favors one delivery route early, choose scoring every route against requirements before approval. | Choosing the incumbent cloud vendor first, because procurement outweighs identity and compliance gaps. | 1 |
| **Reset infeasible targets** | If a latency target cannot be met without quality loss, choose sharing the evidence and agreeing revised targets with sign-off. | Leaving the trade-off to sales alone. Sales may lack context, and sponsors and engineering share the decision. | 1 |
| **Trigger for changed traffic** | If a decision holds only under current traffic, choose naming the traffic level at which the decision changes. Fact: Traffic tripled nine months after launch. | Presenting the choice as settled. A later change then looks like a reversal. | 1 |
| **Store key details each request** | If guests repeat key facts in long chats, choose storing key details and sending them with every request. Fact: The design sends only the last 10 messages. | Raising the limit to 40 messages raises cost per call, and the room number can still fall outside. | 1 |
| **Cost grows with whole handbook** | If the whole handbook goes into every request, choose naming the daily question count where retrieval costs less. | Caching keeps costs low at any volume, but cached tokens still cost money on every request. | 1 |
| **Batch API discount and delay** | If a team asks what the Message Batches API saves, choose stating its 50 percent discount beside its delay risk. Fact: Batch processing costs 50 percent of standard API prices. | A short savings summary with a documentation link leaves out the delay risk and the batch limits. | 1 |

### D6.3 Feedback and expectation alignment

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Named triggers before launch** | If quality may drop, choose named review triggers, rollback criteria, and breach consequences written before launch. | Fixing problems as they arise, or calling AI errors not our problem, leaves no measured trigger. | 5 |
| **Per-class quality with dates** | If a team or vendor reports quality, choose measured quality per ticket class with an evaluation date. Fact: re-measure monthly. | Signing a guaranteed 99%, or repeating a slogan or one overall score, gives no measured term. | 4 |
| **Measured contract terms** | If a contract uses vague service or capability words, choose measurable terms with a primary metric, floor, eval set, and breach consequences. | Promising 100% precision, or keeping a vague phrase, turns into disputes when the customer reads a guarantee. | 3 |
| **Forecast cost at planned volume** | If volume will grow, choose multiplying unit cost by planned volume, then adding review labor, new stages, and a date. Fact: $0.06 x 10,000 tickets per day x 30 days = $18,000 per month / $500 per month for 1,000 chats, 200,000 chats per month. | A flat monthly forecast ignores growth, and a bigger pilot does not forecast production unit cost at scale. | 2 |
| **Edits as structured records** | If users edit outputs but nobody records the edits, choose storing each edit as a structured record linked to its draft. Fact: Clinicians edit about a third of every draft / Officers correct about a quarter of every letter. | A thumbs-down button or a wider complaint channel misses the corrections nobody writes down. | 2 |
| **Scheduled review of corrections** | If the same errors persist or corrections stay flat, choose a fixed review of recorded corrections that updates prompts and tests. Fact: The same three error types persisted for nine months / Accountants change about one category in ten, and that share has not dropped in a year. | Rewriting the prompt once, or emailing sample findings, never uses later corrections. | 2 |
| **Admin key for cost reads** | If a script reads usage or cost totals, choose an Admin API key, since workspace keys fail on these endpoints. Fact: The usage and cost endpoints accept Admin API credentials only. | A workspace API key looks sufficient for a script, but the usage and cost endpoints do not accept it. | 1 |
| **Read usage from live responses** | If a traffic spike must show within seconds, choose reading usage fields from each live response as it returns. Fact: Aggregate reports can lag each request by up to 5 minutes. | Polling usage endpoints every minute looks fast, but aggregate data can trail each request by up to 5 minutes. | 1 |
| **Rate limits per model** | If each model needs rate limits, choose limits on requests, input tokens, and output tokens per minute. | A per-minute spend limit looks like a burst control, but rate limits cap requests and tokens per minute. | 1 |
| **Trigger has not fired** | If the error rate sits below the review trigger, choose stating that the trigger has not fired. Fact: The review trigger is 450 errors per day for two consecutive days. | Pausing the pilot right away triggers a breach consequence that has not applied. | 1 |
| **Iterate on small drops** | If a precision miss is under 10 points, choose iterating on prompts and retrieval instead of rebuilding. Fact: The iterate rule applies to drops under 10 points. | Rebuilding the pipeline this week as the fix. | 1 |
| **Re-architect on large drops** | If a precision drop reaches 10 points or more after failed tuning, choose re-architecting, as the contract orders. Fact: Re-architect at a 10-point drop or after three failed iterations. | A third tuning round with a bigger prompt. | 1 |
| **Segment errors before consequences** | If an error trigger fires with no model change, choose segmenting errors by ticket type before any consequence. Fact: Pausing auto-routing costs 25,000 dollars a day. | Pausing auto-routing at once under the breach consequence. | 1 |
| **Staged release with gates** | If a rollout skips a pilot, choose a staged release with a pilot cohort and measured quality gates before wider release. Fact: 10,000 users, no pilot. | Full release on day one. That is the failure the staged path exists to prevent. | 1 |
| **Hand-picked samples mislead** | If a quality claim rests on hand-picked samples, choose a rerun on sampled live traffic and state the sample limits. | Picking 50 nicer chats makes the number look better than the system really is. | 1 |
| **Outcome metric not UI proxy** | If a metric rises from a UI change alone, choose outcome metrics such as resolution or reopen rate. | Saying bigger buttons are better mistakes a gameable proxy for quality. | 1 |
| **Adoption with failure signals** | If activation hides user friction, choose adoption and outcome measures balanced with failure signals and qualitative feedback. | Treating activation as proof of value, assuming users would not open an unhelpful product. | 1 |
| **Segmented expansion thresholds** | If expansion depends on feedback, choose metric owners, segmented thresholds, and predefined expand, redesign, or pause rules. | Delaying measurement until expansion finishes assumes a larger population makes every result definitive. | 1 |
| **Interview users before roadmap** | If a roadmap change lacks evidence, choose interviewing retained and departed users and stating measurable hypotheses first. | Building the most requested feature first. Request volume does not reveal why repeat use falls. | 1 |
| **Feed lessons into next phase** | If each phase should improve the next, choose feeding lessons, decisions, and owned follow-up actions into next-phase planning. | Archiving every deliverable in storage, since later teams can ignore the findings entirely. | 1 |
| **Recurring expectation reviews** | If expectations change through delivery, choose recurring reviews that record changes to scope, criteria, and commitments. | Collecting satisfaction ratings after each meeting, since high ratings can hide incompatible expectations. | 1 |

### D6.4 Architecture documentation

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Handoff package for operators** | If another team must build, run, or change a system alone, choose a handoff with decisions, interfaces, test gates, runbooks, and named owners. | A diagram, a demo, source code, or a runbook alone omits rationale, controls, and escalation owners. | 8 |
| **ADR holds the why** | If someone must understand or operate a past choice, choose the ADR with its date, alternatives, owner, and evidence. Fact: Three fields: decision and its date, alternatives and why each lost, owner. | Chat logs, meeting notes, code comments, or opinions do not record alternatives, owners, or evidence. | 6 |
| **Re-check assumptions when conditions change** | If conditions behind a past decision change, choose re-evaluating it against its listed assumptions and review criteria. Fact: six months / Team shrinks from 20 to 3. | Treating the decision as permanent, deleting its record, or redoing the old comparison ignores the changed conditions. | 6 |
| **Reason beside every setting** | If a setting, rule, or rejected option lacks its reason, choose recording the reason beside it where the team finds it. Fact: Retrieval cap is 12 documents per request. | A Slack thread, a locked value, or a change log records who changed it, not why. | 4 |
| **Restructure docs by operating need** | If operators need setup and repair steps, choose a separate section for them, organized by operating need before any split. Fact: 62 page design document. | Cutting rejected options, splitting by section, or shortening decisions keeps setup steps hidden. | 2 |
| **One owner keeps docs current** | If a shared document goes stale or nobody owns it, choose naming one owner who updates it on each system change. | Blaming the engineer or overwritten edits, or cutting edit access, leaves the document stale. | 2 |
| **Reopen thresholds as criteria** | If a successor must know when to reopen a decision, choose review criteria written as measurable reopen thresholds. Fact: Reopen if rerank cost doubles or precision drops 5 points. | Letting the successor pick the newest model, or citing original eval numbers, skips the reopen test. | 2 |
| **Exact model ID in record** | If a decision names a model, choose recording its exact model ID, its platform, and its deprecation date. Fact: From the 4.6 generation on, a dateless ID names one fixed snapshot. | A model family name looks stable, but it does not identify the snapshot that was measured. | 2 |
| **Light record for small decisions** | If a change is reversible with no trade-off, choose a light record with its date and owner, never no record. | A full ADR with a review meeting, or no record at all, misfits a small reversible change. | 1 |
| **Mark open items in handoff** | If a rule or vendor choice lacks sign-off, choose listing it as an open item in the handoff pack. Fact: Scores held past 30 days await legal review. | Listing a signed-off budget or routine tuning as open misstates what is settled. | 1 |
| **Retirement date and replacement** | If a retirement notice gives a date and a replacement, choose recording the date beside the ID and testing the replacement before that date. Fact: Every model ID has its own retirement schedule. | A dateless ID looks permanent, but it is a fixed snapshot that still follows its own retirement schedule. | 1 |
| **Supersede stale ADRs** | If an ADR no longer matches the code, choose a new ADR that supersedes it and links back. | Editing the old ADR in place to say removed erases the decision history. | 1 |
| **Prioritize ADRs by consequence** | If time allows only a few ADRs, choose the decisions with the largest cost, safety, or reversibility consequences. Fact: Time allows three ADRs this week, for 40 flags. | Writing a full 20-page ADR for all 40 flags. | 1 |
| **Curated decisions over transcripts** | If a handoff needs approved decisions, choose curated decisions and limits over raw transcripts and notes. | Full pilot transcripts and design notes leave approved and abandoned assumptions mixed together. | 1 |
| **Decision records plus guide** | If platform decisions are scattered and teams miss rules, choose decision records plus a versioned implementation guide. | One long platform design document goes stale, and busy readers skim past buried quota rules. | 1 |
| **Accountable approvers for risk** | If a committee must approve a system with residual risks, choose naming accountable approvers who accept each residual risk. | Separate briefings from each function, each giving its preferred design, leave no shared comparison. | 1 |
| **Tested sample request proves setup** | If a team cannot tell whether its setup works, choose a tested sample request with its expected label. | A settings table helps entry but does not show what a working setup returns. | 1 |

### D6.5 Lifecycle phases

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Runbook with escalation path** | If a system goes live or a new team or partner must run it alone, choose a runbook with named owners, escalation paths, rollback, and security response. | Vendor one-pager or unrestricted credentials. Marketing skips operations, and broad access breaks least privilege. | 4 |
| **Readiness evidence before real users** | If a prototype moves toward real users or production, choose a green eval set, load and security tests, instrumented watches, a runbook, rollback criteria, and named owners before expanding access. Fact: 96% on 50 clean cases. | Shipping on clean-case scores, demo polish, or sponsor excitement. Clean data hides typos and attacks. | 4 |
| **Named lifecycle owners** | If a shipped system has no named owner, choose owners for monitoring, iteration, and incidents, with escalation paths for future operators. | Demo videos, merged tests, or handed-over diagrams leave no owner. Promotion and merges are not ownership. | 4 |
| **Migrate before retirement date** | If a called model has a set retirement date, choose exporting usage by key and model, then planning the production switch well before that date. Fact: Anthropic does not move calls to the replacement model. Requests to a retired model fail. | Switching on the retirement date, or expecting calls to move to the replacement on their own. | 2 |
| **Return to discovery before monitoring** | If requirements or owners are missing, or discovery is still open, choose returning to discovery before building dashboards, alerts, or model changes. | Building dashboards and alerts first. They watch against no target, so the fix is only a proxy. | 2 |
| **Handoff packet with decisions** | If a new team must run a system without the builders, choose a handoff packet with the ADR set, owners, review criteria, and answers to why, how, and who. | A large slide deck with no named owner, or promising to answer chat forever. Volume without owners is not a handoff. | 2 |
| **Bounded pilot before expansion** | If baseline evidence is missing or a first workflow must be chosen, choose a bounded pilot that measures effort, quality, and reliability before expanding scope. | Automating research and recommendations together, or launching every workflow and counting adoption or prompt volume as success. | 2 |
| **Slice diagnostics before redesign** | If prompt fixes help some slices and harm others, choose slice diagnostics and explicit thresholds, then a bounded fix or controlled redesign with acceptance tests and rollback. | Replacing the whole system at once, or revising the global prompt after every complaint. Both skip the slice evidence. | 2 |
| **Separate workspace per environment** | If an environment needs its own rate limits or cost reports, choose a separate workspace for it, with its own keys. Fact: The Default Workspace cannot be renamed. | Renaming the Default Workspace, or adding an environment label to key names. Limits and reports stay in one workspace. | 1 |
| **Schedule commitment reviews** | If usage grows with no review scheduled, choose the team scheduling a dated review of every committed target. Fact: 3 second response target while usage grew from 40 to 900 staff. | Blaming uptime reporting, or expecting the client to raise a change request. Monthly visibility is not agreement. | 1 |
| **Named owner for stopping** | If a system has a fixed end date or bills to a shared cost center, choose a named owner who can stop it, written into the plan. Fact: Program has a fixed end date in its funding agreement. | Expecting the funding agreement or finance to end the service. An extension or cost review is not a retirement decision. | 1 |
| **Remove retired parameter, then test** | If a new API version rejects a sent parameter, choose removing that parameter from each request, then running the test gate before release. Fact: The new API version removes the parameter that causes the 400 error. | A retry with backoff looks like a standard fix. The parameter itself causes the 400 error on each request. | 1 |
| **Ship hotfix before process** | If production is down and a fix is ready, choose shipping the fix now, then writing the ADR and review afterward. | Blocking the hotfix until design review and ADR finish. Downtime grows while the process runs. | 1 |
| **Measure threshold before alerting** | If a threshold was guessed in a skipped design phase, choose measuring it from data, recording it in an ADR, then alerting. | Adding alerts on threshold crossings now. Alerts on a guessed number fire on fiction. | 1 |
| **Measured threshold, not complaints** | If errors cluster at a threshold, choose a measured threshold, and never raise it until complaints stop. | Raising the threshold until complaints stop. Complaint volume measures loudness, not the correct number. | 1 |
| **Right-size gates to team** | If gate reviews cost more than the changes they cover, choose light checks for small teams and full gates for production. | Keeping all four reviews because the process demands them. Review cost now outweighs the risk covered. | 1 |
| **Kill failed prototype** | If the prototype cannot do the core task, choose a kill decision and stop the readiness hardening. Fact: 20% on the happy path. | Continuing readiness hardening. Hardening a dead idea is waste. | 1 |
| **Expired experiment ends at build** | If an experiment passes its fixed end date with no users, choose implementation completion as the finish line. | Keeping on-call rotas for a throwaway test. That is process with nothing to protect. | 1 |
| **Green suite on handoff build** | If a handoff is made, choose a passing regression suite on the exact build being handed over. | Deleting the docs to travel light. That destroys the handoff packet. | 1 |
| **Evaluation gates per partner phase** | If a partner builds independently, choose evaluation gates that define the evidence required before each environment or capability advances. | Transferring the prototype repository, so the partner infers data flows and controls from code. | 1 |
| **Instructor-reviewed drafting first** | If automation safety is unproven and value must be shown, choose instructor-reviewed drafting, then expand only after measured value. | Publishing drafts automatically for low-enrollment courses. Enrollment does not measure factual risk. | 1 |
| **Value and risk thresholds** | If a pilot needs its next lifecycle decision, choose value and risk thresholds with cost and readiness gates. | Expanding everywhere because sponsor enthusiasm predicts adoption. Enthusiasm proves neither stable outcomes nor scale readiness. | 1 |
| **Dependency-mapped model migration** | If a model version nears retirement, choose dependency mapping, staged monitored traffic, rollback, then runbook updates. | Updating only the model name. A version change still alters the behavior of dependent workflows. | 1 |
| **Phased investment with evidence gates** | If funding depends on unproven assumptions, choose phased investment with evidence gates, owners, and fallback decisions. | Declaring the preferred architecture inevitable because pilot users showed strong enthusiasm. | 1 |
| **Carry forward evaluation baseline** | If a service passes through several delivery iterations, choose keeping the evaluation framework and reference cases and recording each change. | Handing off only the latest prompt and discarding its evaluation history at each phase. | 1 |
| **Eval suite gates prompt releases** | If a client must change prompts safely, choose a runbook and an evaluation suite with pass thresholds before each release. | A change log and small-step edits with production monitoring. These catch regressions only after customers see them. | 1 |
| **Scheduled need review** | If a system outlives its purpose and no one can name who would switch it off, choose a scheduled review point that decides its continued need. | Finance flagging unjustified costs. Cost is a symptom of a missing lifecycle decision, not the decision itself. | 1 |
| **Document retirement dependencies** | If a tool with live users is due for retirement, choose recording its dependencies and where each user moves. | Switching the assistant off immediately. Two live users lose it with no alternative offered. | 1 |
| **Unsigned item blocks approval** | If a handoff lists a supplier that procurement has not signed, choose treating that item as blocked until signing happens. | Assuming procurement signs before the slot. The team booked the slot on an outcome it does not control. | 1 |
| **Test replacement model early** | If a model has a retirement date and an evaluation set exists, choose running the evaluation set on the replacement model now. Fact: A deprecated model still works until its retirement date. | Moving all traffic to the replacement today. That puts untested behavior in front of every customer. | 1 |
| **Show open reviews separately** | If a handoff document states access as settled while a security review is open, choose a separate section for open reviews. | Adding dates and owners, which still reads as a decision, so IT never asks about the open review. | 1 |

## D7 Developer productivity and operational enablement

::: meta
Weight: 7%. 79 rules.
:::

```markmap
# D7 Developer productivity and operational enablement
## D7.1 Team configuration for Claude Code
### Org rules need managed settings
### Deny rule blocks reads
### Versioned shared plugin distribution
### Audited exception for one role
### Approved MCP allowlist
## D7.2 AI-assisted workflows
### Evidence before merging AI work
### Owner approval before staged rollout
### Failing test before the fix
### Verify AI claims before acting
### Cite files and run examples
## D7.3 Debugging and operational resolution
### Inspect effective config before code
### Runbook maps symptoms to checks
### Check external causes first
### Check context growth for latency
### Check routing first for cost
```

### D7.1 Team configuration for Claude Code

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Org rules need managed settings** | If an org rule must bind every team and repo with no exceptions, choose managed settings that no lower scope can override. Fact: Managed settings rank above user, project, and command line settings. Examples cite 10 teams, 200 developers, 900 engineers, and about 3,000 developers. | Committing the rule in project settings. Any repo editor can weaken it. | 18 |
| **Deny rule blocks reads** | If a rule must block a file read or tool call, choose a deny rule in the committed settings file. Fact: Examples cite a team of 30 people, and a note that failed twice. | A CLAUDE.md note saying not to read secrets. Notes can be ignored and never block the call. | 7 |
| **Versioned shared plugin distribution** | If shared skills, agents, or hooks must reach many teams and repos, choose a versioned plugin or Skill from a team marketplace. Fact: Example has 40 teams. | Recopying files from a wiki page. Manual copies caused the drift and still need everyone to notice. | 4 |
| **Audited exception for one role** | If a blanket control blocks one legitimate need, choose a documented and audited exception for that role or team. | Removing the deny rule for the whole team. Blanket sudo should stay denied. | 4 |
| **Approved MCP allowlist** | If developers would install MCP servers on their own, choose an allowlist of approved servers in managed settings with restricted scopes. | Trusting local stdio servers and disabling confirmation prompts. Local servers still gain privileges. | 4 |
| **Read-only subagent tools** | If a subagent must never write files or touch production, choose a tools field that lists Read and Grep only. | A CLAUDE.md line forbidding edits. A subagent without a tools field inherits every tool. | 3 |
| **Guidance files never enforce** | If a rule must always hold, choose settings or hooks that enforce it, and keep CLAUDE.md for workflow guidance only. | Bolding the rule in CLAUDE.md. Bold text enforces nothing and the model may ignore it. | 3 |
| **Team workflow in project settings** | If teams need build, test, or review workflow inside an org boundary, choose project settings and CLAUDE.md files in each repository. | Putting mandatory restrictions in CLAUDE.md. That file gives guidance, so it does not enforce policy. | 3 |
| **Shared conventions in CLAUDE.md** | If engineers repeat the same conventions or migration rules, choose version-controlled repository guidance such as a project root CLAUDE.md. Fact: Sessions start from the project root. | A project Skill loaded only when relevant, which may skip rules every task needs. | 3 |
| **Sandbox shell network access** | If a shell command must never reach a public host, choose an OS-level sandbox with a network domain allowlist, not a tool deny list. Fact: The sandbox proxy checks each host, for example with allowManagedDomainsOnly. Curl posted file contents from 14 machines. | Adding a Bash deny rule for npm install, which misses forms such as npm i and yarn add. | 2 |
| **Shared MCP declaration** | If one MCP server is configured differently across machines or scopes, choose one approved declaration in the shared config for everyone. | A separate server with separate tokens for each developer. Each machine then behaves differently. | 2 |
| **PostToolUse hook for edits** | If a check must run after every edit, choose a PostToolUse hook on Edit or Write that runs the linter or formatter. Fact: A PostToolUse hook with an Edit/Write matcher runs after every Edit or Write call. | Marking the line IMPORTANT in CLAUDE.md. Claude still reads it as context and may skip it. | 2 |
| **Local settings for exceptions** | If one person needs a temporary exception, choose an allow rule in their local settings file with an expiry and a recorded reason. Fact: Local settings stay out of git. | Editing the shared settings file for the day. Every developer loses the control until reverted. | 2 |
| **Subagent findings to main agent** | If a subagent gathers evidence for a change, choose a findings schema and let the main agent act on the findings. | Giving write access and asking it to read only. A request is not scoping. | 1 |
| **Keep tokens out of chat** | If credentials leak into chat transcripts, choose server-side credential handling and keep tokens out of prompts. | Keep pasting tokens because the search server works. A working leak is still a leak. | 1 |
| **Route tasks to cheap models** | If bulk tasks run on an expensive default model, choose routing each task to the cheapest model that is sufficient. | Trusting developers to pick cheaper models. Trust without a number is not a control. | 1 |
| **Monthly spend with owner** | If a team wants agent spend watched, choose a monthly spend number with an owner who reviews the actual spend. | Banning agent use for refactors. The ban removes the productivity the agents were bought for. | 1 |
| **Redact printed secrets** | If a secret must never be printed, choose a deny rule plus redaction hooks in committed shared settings. Fact: Example uses a 5-person team. | A CLAUDE.md note is guidance, not enforcement. | 1 |
| **Light guidance for nothing sensitive** | If the repo holds nothing sensitive, choose light CLAUDE.md guidance instead of enforced policy. | Full managed policies. Heavy controls on nothing to protect add overhead with no benefit. | 1 |
| **PreToolUse hook blocks calls** | If a check must decide before a tool runs, choose a PreToolUse hook that can block the call. | A memory file with team conventions. Conventions are advice and never run before a tool. | 1 |
| **Commit-point lint hook** | If a required step must run before every commit, choose a hook that runs the linter at the commit point. Fact: 31 of 214 commits arrived unformatted. | Moving the rule to the top of the memory file. Position changes the odds, not the guarantee. | 1 |
| **Tamper-resistant policy channel** | If a developer can edit the policy channel without admin rights, choose a tamper-resistant channel for locked deny lists. Fact: HKCU is a convenience default, not an enforcement channel. | Blaming the lowest priority of HKCU among managed sources. That ranking only settles conflicts between managed sources. | 1 |
| **Check timing against cadence** | If a daily sign-in script must deliver a change within one working day, choose treating the timing requirement as met. Fact: Policy change must reach every machine within one working day. | Assuming a sign-in script applies changes only at the next sign-in, so the deadline fails. | 1 |
| **Ask only on gray actions** | If developers approve prompts without reading, choose allowing safe actions, denying dangerous ones, and asking only on gray cases. Fact: Example has 40 permission asks per day. | Asking on every action. Attention runs out, and a risky ask hides among routine ones. | 1 |
| **Use built-in distribution first** | If the platform already ships a distribution mechanism, choose it over building a custom sync tool. | A nightly sync tool. The group then owns and maintains a capability the plugin system provides. | 1 |

### D7.2 AI-assisted workflows

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Evidence before merging AI work** | If AI output will merge, choose evidence that tests ran, a human inspected results, claims matched, and secrets were scanned. | Accepting the agent saying the fix works, or merging unrun tests. A claim is not evidence. | 4 |
| **Owner approval before staged rollout** | If owned code changes ship, choose code-owner approval, then a staged rollout with monitoring and a tested rollback plan. | Merging each change automatically once CI passes. Code-owner approval is skipped entirely. | 4 |
| **Failing test before the fix** | If a fix must be proven, choose a test that fails before the fix and passes after, with a focused diff. | Trusting the green CI run. A test that never failed may assert nothing. | 2 |
| **Verify AI claims before acting** | If an AI summary or draft drives an action, choose checking its claims against the source trace or rerunning the cited tests first. | AI summaries are always right. Trust without checking lets a wrong cause misdirect the response. | 2 |
| **Cite files and run examples** | If no test can check an agent claim, choose cited file paths for each claim and executed examples for behavior. | Accepting the summary with no evidence, since exploration cannot be checked. | 2 |
| **Deterministic tests gate changes** | If a change must pass lint or tests, choose deterministic CI or test gates, not agent claims or CLAUDE.md text. | Relying on CLAUDE.md alone. Project guidance cannot make a test pass or fail deterministically. | 2 |
| **Split broad change by owner** | If one broad change risks correlated defects, choose independent changes per service, each with focused and contract tests. Fact: The migration spans about 120 repositories. | One change set across all repositories. It is too large to review well and bypasses code owners. | 2 |
| **Track failed attempts in session** | If an agent repeats failed attempts within one session, choose tracking failed hypotheses and changed files so later steps avoid repeats. | Increasing the context window and resending the whole repository after every failed attempt. | 2 |
| **Plan mode before wide edits** | If a change spans many files or its cause is unknown, choose plan mode so the developer reviews before any edit. | Editing code right away seems faster, but the cause is unknown, so the fix may miss. | 1 |
| **Shared store for decisions** | If decisions or handovers must reach other sessions or people, choose a shared store that the agent reads and updates. | Blaming drifting prompt copies. Both engineers run the same prompt, and the settled rule was never recorded. | 1 |
| **Complete file set for negatives** | If a negative claim covers a whole flow, choose a check that the cited file set is complete before trusting it. | Trusting the claim from a partial file list. One uncited file can hide the retry logic. | 1 |
| **Block secrets at commit** | If secrets might reach commits, choose a pre-commit hook that scans the diff and blocks the commit on a hit, failing closed. | Scanning for keys after the merge. The key sits in history for months before the scan finds it. | 1 |
| **Scan pasted logs before sharing** | If an AI draft includes pasted logs, choose a secret scan before the draft is shared. | Trusting the assistant high confidence. Self-report is not verification. | 1 |
| **Gate merges on evidence** | If agent PRs keep getting reverted, choose evidence gates on merges, not a bigger model or faster merges. Fact: The team merges 30 agent PRs per month and reverts 9. | A bigger model that writes more lines per PR. More volume without evidence means more reverts. | 1 |
| **Measure agent revert rate** | If judging agent productivity, choose the revert rate on agent PRs after gates, since it shows surviving work. | Lines of code generated per week. Volume rewards activity and produces more reverts. | 1 |
| **Measure evidence share** | If judging whether agent work carries proof, choose the share of PRs with run logs and inspected results. | Hours the agent process ran. Runtime shows patience, not finished work. | 1 |
| **Match gate to revert cost** | If a gate costs far more than the revert it guards, choose merging the trivial change without the full gate. Fact: A revert takes ten seconds, and the gate takes twenty minutes. | Running the full evidence pipeline on a comment typo. The gate spends more time than any revert. | 1 |
| **Gain capped by coding share** | If the assisted step is a small share of elapsed time, choose expecting a small team-level gain. Fact: Coding is 34 percent of checkout time and 9 percent of billing time. | Blaming weaker prompts, since prompt quality varies. The coding share of elapsed time sets the ceiling. | 1 |
| **Fixed machine time gap** | If a wait is fixed machine time, choose to stop treating it as a staffing gap. Fact: The regression suite takes three days of machine time. | Adding a second tester to the regression suite. Staff cannot shorten a three day machine run. | 1 |
| **Fix review before scaling output** | If a rollout plan omits review changes, choose fixing the review process before scaling AI output. | Rolling out one new team each month. Slower pacing only delays the same review failure. | 1 |
| **Redesign review for AI code** | If review slows after AI raises code volume and the old checklist stays, choose a review step redesigned for AI output. Fact: Median open to merge time rises from 9 hours to 62 hours. | Blaming lower code quality from the assistant. Plausible-looking code is a judgment problem, not proof of bad code. | 1 |
| **Test command in CLAUDE.md** | If one command runs the unit tests, choose listing that command in CLAUDE.md so Claude Code runs tests until they pass. Fact: Claude Code reads CLAUDE.md at the start of every session. | Asking Claude Code to review its own changes line by line, which adds no new check. | 1 |
| **Restrict built-in tools in CI** | If a CI run must allow only some built-in tools, choose the --tools flag, not an allow list. Fact: The --tools flag restricts which built-in tools exist for the run. | An --allowedTools list looks like a restriction, but it only lets listed tools run without a prompt. | 1 |
| **Typed output with cost** | If a script needs one typed field and the cost of each run, choose JSON output with a schema and read structured_output and total_cost_usd. Fact: JSON output includes total_cost_usd for each run. | A pattern match on free text looks simple, but it gives no typed field and no cost value. | 1 |
| **Console API key sharing** | If a shared credential must not depend on one personal subscription, choose an API key created in the Claude Console. | An OAuth token from the setup command looks easy to share, but it ties access to one subscription. | 1 |
| **Org-level Actions secret** | If several repositories must share one stored credential, choose one organization-level Actions secret. | Setting use_bedrock to true looks like a shared credential switch, but the answer uses an Actions secret. | 1 |
| **Bounded multi-repo AI migration** | If AI edits span many repositories under engineering controls, choose repo-specific guidance, independent changes, deterministic tests, and code-owner approval before staged release. | One unrestricted session that auto-merges every change skips ownership, tests, and staged risk control. | 1 |

### D7.3 Debugging and operational resolution

| Concept | If the stem says, choose | Trap | Seen |
|------------------|----------------------------------------------|------------------------------|---|
| **Inspect effective config before code** | If behavior changes after configuration edits while app code is unchanged, choose inspecting effective configuration layers before editing code. Fact: Configuration layers are managed, user, or project rules. | Refactoring application code first. The change came from configuration, not from app code. | 4 |
| **Runbook maps symptoms to checks** | If on-call must resolve symptoms without the expert, choose a written runbook that maps each symptom to its first check. Fact: Mean time to resolve is 3 hours, with 2 hours of waiting. Pages arrive four to six times a month. | Adding the architect to the rotation. It cuts the wait but makes one person a single point of failure. | 3 |
| **Check external causes first** | If tool calls fail, choose checking credentials and scopes, then quota and throttling, then the tool contract. | Adding retries with no backoff. Retries amplify a throttled dependency and hide the real cause. | 3 |
| **Check context growth for latency** | If latency rises, choose checking context growth first, then cache decay and downstream slowdowns for each stage. Fact: Context grew from 12,000 to 90,000 tokens. | Upgrading to a larger model. The model is innocent here, and latency stays high. | 2 |
| **Check routing first for cost** | If cost rises, choose checking task routing first, before changing context size or caching. Fact: Example bill rises 3x with nothing shipped. | Dropping the grounding check to halve per-call cost. That breaks the quality floor. | 2 |
| **Reproduce before accepting a patch** | If a fault is not reproduced, choose deterministic reproduction and evidence that separates symptoms from cause before accepting any patch. | Accepting the first syntactically valid patch because urgency feels high. A valid patch can treat a symptom and leave the cause. | 2 |
| **Compare evals across reindex** | If quality drops after a corpus reindex, choose comparing evals before and after it, then checking retrieval before the prompt or model. Fact: Quality dropped 8 points in a week. | Retraining the model on new data. Retraining on a retrieval problem burns time and fixes nothing. | 1 |
| **Quality floor outranks cost** | If a cost cut would lower quality, choose keeping the quality floor, even when the bill stays high. | Switching every call to the smallest model. Quality was never checked, so the floor may break. | 1 |
| **Resume from plan checkpoint** | If a long agent run vanishes midway, choose resuming from the plan checkpoint written at each handoff. | Starting a fresh run from step one. Side effects may repeat, and the work runs twice. | 1 |
| **Trace shows finished steps** | If a lost run must show which steps finished, choose the run trace with completed tool calls and outputs. | A larger context window. It holds no record of the lost run. | 1 |
| **Runbook names one owner** | If on-call must escalate, choose a runbook that names one owner and the escalation path. | Only the vendor status page URL. It covers one suspect and names no owner. | 1 |
| **Novel failure pages architect** | If a failure matches no runbook entry, choose paging the architect now, then adding a new entry after the incident. | Following the closest runbook entry that does not match. A wrong checklist misleads with confidence. | 1 |
| **Update runbook after incidents** | If a stale runbook misled on-call, choose updating it after every incident, with the incident review as owner. | Freezing the runbook so it stays stable. A frozen runbook describes an old system with confidence. | 1 |
| **Per-stage cost breakdowns** | If cost must be debugged fast, choose per-tier and per-stage cost breakdowns that are set up in advance. | Debugging a single total by intuition. A total without stages hides the cause. | 1 |
| **Drift without code change** | If quality drops with no code change, choose checking prompt edits, model versions, and index or data changes against eval results. | Checking the vendor homepage. It is not on the runbook quality branch. | 1 |
| **Trace truncated answer causes** | If production answers end early while offline runs finish, choose tracing each route, fallback, output limit, and finish reason. Fact: The finish reason shows what ended generation. | Rewriting the system prompt for brevity first. The cause may be a limit or a fallback path. | 1 |
| **Review enforcing rule with owner** | If a central protection may cause a block, choose reviewing the effective rule with its owner before changing anything. | Temporarily disabling enterprise security software to see whether central protections cause the difference. | 1 |
| **Isolate versions before repair** | If several components changed together, choose isolated tests of each version combination, then repair the smallest faulty part. | Rewriting the global system prompt, which changes every request before diagnosis. | 1 |
| **Read-only diagnosis before repair** | If a repair must follow diagnosis, choose read-only inspection before reinstalling, deleting files, or rebuilding the environment. | Reinstalling Claude Code immediately. Reinstalling refreshes program files, but a persisted rule can still grant the access. | 1 |
| **Debug output before settings change** | If an MCP server disappears or a hook fails silently after a managed-settings rollout, choose debug output, server status, and hook exit codes first. | Removing managed settings to test. This weakens enterprise policy, even briefly, and the gap is easy to forget. | 1 |
| **Inspect MCP connection first** | If MCP tools are missing or denied for some users, choose inspecting connection, auth, discovered tools, and permissions before changing models. | Adding the server at every scope and permitting all MCP tools to remove diagnostic uncertainty. | 1 |
| **Exposure per engineer falls** | If the same pages spread across a much larger rotation, choose to expect slower resolution for each engineer. Fact: The rotation grows from 8 engineers to 30. | Expecting faster fixes because more people cover more symptoms. Exposure per engineer falls. | 1 |
| **Check scope before rollback** | If one bad output follows a recent prompt change, choose checking other outputs for the same fault before any rollback. | Reverting the prompt at once, which removes a change that may help other summaries. | 1 |
| **Use /usage for cost** | If cost rose and the first step needs per-session data, choose running /usage in each affected session before any model change. | A smaller model looks like the fastest cost fix, but it may miss the cause and can lower answer quality. | 1 |
| **Use /hooks to inspect** | If a hook does not run and no file may change, choose the /hooks command to view the hook configuration in the session. | A CLAUDE.md line asking Claude to run the hook looks like a fix, but guidance never starts a hook. | 1 |
| **Rewind undoes tracked edits** | If Claude tracked the edits, choose /rewind to undo them within the checkpoints the session keeps. | A double Esc press looks like a full undo, but rewind does not track Bash changes to files Claude never edited. | 1 |
| **Version control for Bash edits** | If a Bash command changed files Claude never edited, choose version control to revert those files. Fact: Parameter name: cleanupPeriodDays. | Setting cleanupPeriodDays to 90 looks like recovery, but it does not restore snapshots already deleted. | 1 |

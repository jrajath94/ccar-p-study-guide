## What the practice questions test most

::: meta
Source: 1349 practice questions, merged into 980 rules. The full list is in the practice revision notes.
:::

### F Foundations

| If the stem says | Choose | Trap |
|------------------------------|------------------------------|------------------------------|
| no user waits and work can finish within 24 hours | the Message Batches API. If a user waits for each reply, choose real time calls. | Batch for a waiting user looks cheaper, but results arrive late. Cache hit pricing covers only cached tokens. |
| a 429 response gives a retry-after value | waiting that long on each 429, then resending the same valid request. | A prompt telling the model to retry looks like a policy. Immediate retries add load while limits are exceeded. |
| a team needs a hard monthly spend cap | a new workspace for its keys with its own spend limit. | Usage reports or raised rate limits look like budget control, but neither stops spend. |
| a cheaper model needs repeat runs or staff fix outputs by hand | comparing total cost per finished output, with staff fix time added. | Lower price per token ignores repeat runs. Response time measures speed, not cost. |
| a monthly forecast must count input and output tokens at separate rates | the sum of each class times its rate, scaled by volume and days. | Input-only math looks simple, but output tokens have their own rate, so the figure runs low. |
| input tokens far outnumber output tokens | cutting the report context before trimming the short output. | Shortening the summary output. That saves at most 1,000 tokens of the 41,000 total. |
| capacity cannot finish all batch work | processing required work first and queueing optional work with preserved state until capacity returns. | Retrying every incomplete request at maximum concurrency. That adds rate-limit pressure and forces optional work to finish before essential results. |
| serial processing limits throughput across thousands of documents | request batching for compatible extraction work. | Truncating every contract to one context window. Schedules and amendments beyond that window hold required obligations. |

### D1 Solution design and architecture

| If the stem says | Choose | Trap |
|------------------------------|------------------------------|------------------------------|
| every run needs the same steps in the same order | a deterministic workflow, not an agent loop. | An autonomous agent loop. Its plan varies by run, so each trace differs. |
| tasks are independent of each other | parallel fan-out to workers, then one merge step before any dependent step. | One call with every input loses middle items. Chaining independent steps sums latency and invents a dependency. |
| a question asks for net value | savings over the period minus all recurring and one-time costs. | Monthly or per-unit difference alone. It ignores fixed, one-time, and run costs and the volume. |
| most inputs follow a fixed form and a few are open text | rules for the fixed cases and Claude for the open cases. | Sending every input to Claude or to staff. Full review cannot scale, and full model use skips the checks. |
| a hard rule must always hold | a code gate that blocks the action until the check passes. | A system prompt line. Prompt text is guidance, so the model can still skip the check and act. |
| steps are fixed and only a small share of cases or one step needs judgment | code for the fixed steps and an agent call for that judgment. | An agent loop for every case. It adds cost and variance where the steps are already known. |
| the steps cannot be listed in advance | an agent loop with a step cap and a stop rule. | A fixed workflow or one augmented call. Neither can plan steps that appear after each finding. |
| one lookup or search and one judgment answer the task | a single augmented model call with tool context. | A multi-step loop, chain, or coordinator for one lookup. Extra stages add cost and no planning. |

### D2 Claude models, prompting, and context engineering

| If the stem says | Choose | Trap |
|------------------------------|------------------------------|------------------------------|
| the same large stable prefix repeats across calls | prompt caching on that prefix and monitor cache reads. | Summarizing the shared content into a digest. It cuts cost but drops policy content that answers need. |
| most requests are simple but few carry high error cost | a cheap tier for simple ones and a stronger tier with a quality floor for risky ones. | Lowest-priced model for all traffic. Risky answers still need a stronger tier with a quality floor. |
| output must follow a fixed JSON shape or label list | a structured output schema, check the stop reason, and validate in code before use. | A prompt that asks for JSON only looks equal to a schema, but nothing constrains the text. |
| changing content sits before or inside a stable prefix | moving it after the cache breakpoint so the prefix stays identical. | Placing a changing block first, since any change at or before the breakpoint causes a cache miss. |
| zero-shot labels confuse overlapping or rare classes | few-shot examples at those boundaries with explicit criteria, tested on held-out requests. | Adding many common-label examples. That reinforces imbalance and never teaches the confusing boundaries. |
| a call loads far more context than the question needs | just-in-time retrieval of only the relevant items. | A larger window. It keeps loading the full set on every call and raises the bill. |
| a routine task needs fast, cheap answers | an efficient model with an evaluated acceptance check, escalating only the misses. | Choosing the most capable model from the start. Extra capability adds cost and latency without proven benefit. |
| request classes need different speed or capability | a separately evaluated model route for each class. | Using the most capable model for every request. It ignores strict latency and per-conversation cost budgets. |

### D3 Integration

| If the stem says | Choose | Trap |
|------------------------------|------------------------------|------------------------------|
| a large tool set fills context or costs tokens and each request needs few tools | progressive discovery that loads schemas on demand. | Rewriting descriptions or loading all schemas up front. Schema tokens still load on every call. |
| a tool that no current task needs stays in the config | removing it from the tool list, since logs do not remove risk. | Logging each call or keeping the idle tool. Logs watch the risk and leave the tool armed. |
| one run or request cannot be traced across hops, agents, or retries | one correlation ID passed through every hop and queue. | Adding more log lines per hop. Unlinked events stay unlinked and add only noise. |
| several teams or services in several languages need one capability | one MCP server that declares the tools once. | Direct clients for each consumer. Each copy duplicates the work and drifts apart. |
| access depends on a value the user types, selects, or can edit | scope from the verified identity checked in server code. | Trusting a chat name, dropdown, or profile field. A user claim convinces the model, not the lock. |
| two or more tools do the same job | one merged tool with one clear description and remove the rest. | Keeping both tools or renaming one. Both still split the choice and raise wrong-tool picks. |
| users or roles should see only some tools | exposing only the tools their role, tenant, or task permits. | Showing every tool with a warning, then rejecting forbidden calls. The model still sees and selects forbidden tools. |
| an audit must name who caused each action | a separate credential or verified identity for each caller on every request. | Logging a name beside a shared credential or key. A logged or typed name does not authenticate the actor. |

### D4 Evaluation, testing, and optimization

| If the stem says | Choose | Trap |
|------------------------------|------------------------------|------------------------------|
| a prompt or model effect must be isolated | a control and candidate arm split randomly, with each user kept in one arm. | Comparing this week with last week, or switching chats between prompts. Traffic mix and per-load switching confound the result. |
| an eval set omits real inputs | sampling recent production traffic, including messy, malformed, and long edge cases beside hard cases. | More clean cases, which stay blind to messy inputs. Blank screens and hourly rebuilds miss the real failure mix. |
| a check has one exact value or a clear pass rule | a code grader or deterministic assertion, and use a model grader only for judgment. | A model grader on exact values misses wrong amounts. Self-grading an agent's own trajectory is circular. |
| an LLM judge has no human-label check | calibrating it on a human-labeled sample before trusting its scores. | Tuning the judge prompt to lower scores, or trusting a cheap or repeated run. Consistency does not prove agreement with humans. |
| a named attack or risk could fool the system | adversarial cases crafted to trigger it, kept in a repeatable suite across releases. | Typical, training-set, or quarterly review cases. They miss crafted inputs and test nothing before release. |
| a model or prompt change needs limited exposure | stable canary cohorts with predefined thresholds and automatic rollback. | Moving all traffic at once or changing other parts mid-test. Full cutover removes rollback, and changes break attribution. |
| several metrics could move or disagree | one preregistered primary metric, passing bar, and stopping rule before the test. | Picking the winning metric after results, or counting improved metrics. Both let chance gains decide success. |
| an overall average hides one failing slice | monitoring each meaningful slice with its own thresholds and alerts. | Tracking only global accuracy, since stable averages seem to prove every segment is healthy. |

### D5 Governance, safety, and risk management

| If the stem says | Choose | Trap |
|------------------------------|------------------------------|------------------------------|
| review volume exceeds reviewer capacity | human review for uncertain, high-risk, or irreversible items and sampled review for low-risk items. | Gating every item or sampling at random. Capacity fails, or rare high-risk items skip review entirely. |
| a regulator or auditor asks for proof | the chain from requirement to control, owner, evidence, and review cadence. | A README note, a claim, encryption, a privacy notice, or a stronger model. None is a control with dated proof. |
| untrusted free text, uploads, or attachments reach the main model | a screening classifier that checks each input before the model reads it. | A stricter system prompt looks like a control, but injected text can still steer the model. |
| an irreversible or high-impact action needs sign-off | an approval step in code that holds the action until a human approves. | Log deletions after they happen. Logs record the loss but cannot restore a deleted record. |
| an aggregate score hides harm to a group | evaluating each group against its own floor or error rate, then fixing the cause. | Publishing aggregate accuracy or rates as proof. Aggregates balance out and hide the subgroup that lags. |
| a tool or agent holds more access than its task needs | scoping it to the minimum data, tools, or permissions. | Upgrading the model tier. A stronger model still has the same excess access. |
| a wrong action is irreversible or cannot be recalled | pre-action approval by a named qualified reviewer before the action runs. | Sampled post-action review or model confidence. Sampling finds the error after the action, and confidence never authorizes an irreversible step. |
| a model output could trigger a consequential action | a named human approval before that action runs, with the evidence shown. | Letting the model act on confidence, self-checks, or a cited source. Citations and confidence scores do not replace an accountable approval. |

### D6 Stakeholder communication and lifecycle management

| If the stem says | Choose | Trap |
|------------------------------|------------------------------|------------------------------|
| another team must build, run, or change a system alone | a handoff with decisions, interfaces, test gates, runbooks, and named owners. | A diagram, a demo, source code, or a runbook alone omits rationale, controls, and escalation owners. |
| a requirement uses a vague word such as fast, accurate, or responsive | a measurable threshold with an owner before design. | A tuned prompt, strict accuracy wording, or the largest model looks productive, but nobody measured the bar. |
| sponsors must choose between options | comparing value, cost, risk, reversibility, and service level for each option. | Showing SDK code, one preferred design, or an aggregate benchmark score hides the trade-offs sponsors weigh. |
| someone must understand or operate a past choice | the ADR with its date, alternatives, owner, and evidence. | Chat logs, meeting notes, code comments, or opinions do not record alternatives, owners, or evidence. |
| conditions behind a past decision change | re-evaluating it against its listed assumptions and review criteria. | Treating the decision as permanent, deleting its record, or redoing the old comparison ignores the changed conditions. |
| quality may drop | named review triggers, rollback criteria, and breach consequences written before launch. | Fixing problems as they arise, or calling AI errors not our problem, leaves no measured trigger. |
| a design choice is undecided and shapes the build | recording it as an open assumption or open item with an owner. | Trivia such as paint color, the Wi-Fi password, or a vendor mascot shapes no design, so it is not an assumption. |
| a request lacks agreed decisions, data sources, or outcomes | structured discovery before choosing a model, agent, or build. | A prototype, demo, or pilot started this week anchors scope before anyone defines the problem. |

### D7 Developer productivity and operational enablement

| If the stem says | Choose | Trap |
|------------------------------|------------------------------|------------------------------|
| an org rule must bind every team and repo with no exceptions | managed settings that no lower scope can override. | Committing the rule in project settings. Any repo editor can weaken it. |
| a rule must block a file read or tool call | a deny rule in the committed settings file. | A CLAUDE.md note saying not to read secrets. Notes can be ignored and never block the call. |
| shared skills, agents, or hooks must reach many teams and repos | a versioned plugin or Skill from a team marketplace. | Recopying files from a wiki page. Manual copies caused the drift and still need everyone to notice. |
| a blanket control blocks one legitimate need | a documented and audited exception for that role or team. | Removing the deny rule for the whole team. Blanket sudo should stay denied. |
| developers would install MCP servers on their own | an allowlist of approved servers in managed settings with restricted scopes. | Trusting local stdio servers and disabling confirmation prompts. Local servers still gain privileges. |
| AI output will merge | evidence that tests ran, a human inspected results, claims matched, and secrets were scanned. | Accepting the agent saying the fix works, or merging unrun tests. A claim is not evidence. |
| owned code changes ship | code-owner approval, then a staged rollout with monitoring and a tested rollback plan. | Merging each change automatically once CI passes. Code-owner approval is skipped entirely. |
| behavior changes after configuration edits while app code is unchanged | inspecting effective configuration layers before editing code. | Refactoring application code first. The change came from configuration, not from app code. |

## All exam traps in one place

### 1 Production Integration, Reliability, and Knowledge Grounding

| Trap | Right idea | Lesson |
|---|---|---|
| Writing a handler for web search | It is a server tool. Add one entry to tools. | L1 |
| Sending a `tool_result` back for web search | Not needed. Anthropic runs the search. | L1 |
| Reading only the first text block | Join every text block. | L1 |
| Writing `https://` in `allowed_domains` | Use bare domains. Subdomains are included. | L1 |
| Treating `pause_turn` as the end | Send the content back with the same tools. | L1 |
| Thinking dynamic filtering is an extra step | It is on by default for Claude 4.6 and later. | L1 |
| Assuming web search is free | Each search is billed on top of token costs. | L1 |
| Assuming every cloud platform offers web search | Not every cloud platform offers it. | L1 |
| Using one MCP server for all environments | One server per environment. The allowlist matches server and tool names. | L2 |
| Thinking `dontAsk` allows everything | `dontAsk` denies calls that would otherwise prompt. | L2 |
| Assuming a failed hook lets production release through | Production fails closed. The release is denied. | L2 |
| Letting the agent push to main | Writes arrive as a PR through branch protection. | L2 |
| Letting the agent release to production alone | The release manager authorizes through the change ticket. | L2 |
| Calling DORA the leading indicator | Triage share is leading. DORA is lagging. | L2 |

### 2 Advanced Agent Architecture and Orchestration

| Trap | Right idea | Screen |
|---|---|---|
| Thinking the subagent steps show in the main thread | Only the summary returns. Steps stay in a transcript file. | L1 |
| Treating the built-in types as custom | Built-in types are General purpose, Explore, and Plan. Custom types have your own prompt and tools. | L1 |
| Writing a vague subagent description | The description steers when it runs and what the input prompt says. | L2 |
| Skipping the output format | The output format gives stopping points. Without it, subagents run longer. | L2 |
| Giving a read-only subagent Edit or Write | Research subagents get Glob, Grep, and Read only. | L2 |
| Using an "expert" subagent | Expert personas add no real capability. | L3 |
| Splitting a bug fix into a pipeline | Dependent steps lose information in handoffs. Keep them in the main thread. | L3 |
| Using a subagent to run tests | The test runner pattern hides full output needed for debugging. | L3 |
| Vague tool descriptions | Specific descriptions. Vague ones cause misfires. | L4 |
| Thinking Claude runs the tool | Your code runs the tool. Claude only requests it. | L4 |
| Thinking every SDK needs Zod | The source shows the Zod helper for TypeScript. | L4 |
| Hand-writing JSON for many tools | The tool runner handles the loop and schemas. It is in beta. | L4 |
| Seeing a grader as the same agent | The grader runs in its own context window. | L5 |
| Using managed agents for every loop | Managed agents fit long loops. Use a manual loop for full control. | L6 |
| Opening the stream after the kickoff | Open the stream first. It delivers only later events. | L6 |
| Treating session.status_idle as finished | Check stop_reason type. requires_action needs your answer. | L6 |
| Caching shrinks the window | Caching lowers the cost of reuse. It does not shrink the window. | L7 |
| Memory tool stores data on Anthropic | You own the storage backend. Anthropic injects the instruction. | L7 |
| Compaction keeps every detail | Compaction is a summary and can lose details. | L8 |
| Written memory keeps live numbers | Keep durable facts. Look up changing details. | L8 |
| Answers come from one source only | Answers come from training, the conversation, and lookups. | L8 |
| Subagents see skills already invoked | They start fresh. They need the skills field or the Skill tool. | L9 |
| Plugin for a mandatory company rule | Use enterprise managed settings for rules that must hold. | L9 |
| Skills must be perfect before sharing | Pass the cases you care about. Name the gaps. | L10 |
| Changing many things in one round | Change one thing at a time. | L10 |
| Skill alone guarantees the policy | Skills are advisory. Add a hook and a PR check. | L11 |
| Approval prompt in a build hook | Approval belongs with the gates in Stage 5: Deploy. | L11 |
| Plugin only adds skills | Its hooks, agents, and MCP servers run too. Read them first. | L12 |
| Plugin settings.json sets any setting | Only the agent and subagent status line keys are honored. | L12 |

### 3 Observability and Production Monitoring

| Trap | Right idea | Lesson |
|---|---|---|
| Audit logs show what was said | Audit logs hold metadata only. For content, use the Compliance API. | L1 |
| Telemetry is the content record | The Compliance API is the record to rely on. Telemetry is optional. | L1 |
| Scope of an access key is fixed by role | Scope is chosen per key when the key is created. | L1 |
| Recording can start late with no gap | Gaps from a late start cannot be filled later. | L1 |
| Shorter retention brings back deleted content | Deleted content does not come back. | L1 |
| There is a zero-retention option | There is no zero-retention option. The shortest custom window is 30 days. | L1 |
| Compliance API returns content that retention removed | It cannot return chats, files, or local session transcripts that retention removed. | L1 |
| Separate data needs a shorter retention window | Full separation is an organization question, not a retention setting. | L1 |
| Metadata in telemetry is harmless | It includes members' email addresses and folder paths. Filter them if required. | L1 |
| A 1σ reading is an incident | The 1σ tier only logs. | L2 |
| 3σ lets Claude act freely | At 3σ, Claude may only open a PR or run a pre-approved runbook. | L2 |
| Detection uses a model to decide | Detection is deterministic. No model is involved. | L2 |
| A drift rule is a 3σ event | A drift rule counts as 2σ. | L2 |
| Claude Tag runs in Teams | Claude Tag is in public beta in Slack, per the source. | L2 |
| Agent fixes merge straight to the codebase | Fixes go through the normal PR review gate. | L2 |
| Most capable default model is the safe choice | It is the most expensive. Use a mid-range default. | L3 |
| Uncapped means no spend | Uncapped means unlimited. | L3 |
| Projects load like skills, on demand | Project context is present in each project conversation. | L3 |
| Analytics API sets member caps | The Analytics API reads usage. The Spend Limits API sets caps. | L3 |
| A repeated raise always means growth | It may mean the cap is set too low. Ask which. | L3 |
| Scheduled Cowork tasks stop when the owner leaves | They keep consuming on their cadence. | L3 |

### 4 Evaluation Engineering and Quality Assurance

| Trap | Right idea | Screen |
|---|---|---|
| --- | --- | --- |
| Adding --bare to speed up eval runs | Do not add it. It skips CLAUDE.md, skills, and hooks, which the suite tests. | L1 |
| The policy script passed, so the eval passed | Free text can still hold PII. Use the log check on the code behavior. | L1 |
| Checking how Claude names a variable in logs | The log check tests what the code logs, not the variable name. | L1 |
| Running evals only on code changes | Also run on any change to CLAUDE.md, skills, or hooks. | L1 |
| A lower threshold is always fine | Every eval passes in the example. A suite of 20 to 50 may set a lower threshold. | L1 |
| Production incidents need no eval | Each production incident gets an eval that stays as a regression test. | L1 |
| Claude sees the code of your tool | Claude sees only the definition and the results. | L2 |
| A one-line description is enough | Write at least three to four sentences. Say when not to use the tool. | L2 |
| Keep overlapping tools separate | Combine overlapping tools into one tool with parameters. | L2 |
| Change several parts to fix one failure | Change only the part at fault. Then rerun the eval. | L2 |
| Input examples can be loose | Each example must be valid against input_schema, or a 400 error. | L2 |

### 5 Runtime Guardrails and Production Security

| Trap | Right idea | Lesson |
|---|---|---|
| A CLAUDE.md rule means the step always runs. | It is a request. A hook is the guarantee. | L1, L2 |
| Exit code 1 blocks the tool call. | Exit 2 blocks. Exit 1 is a non-blocking error. | L2 |
| PostToolUse stops a bad call before it runs. | It fires after the tool ran. Use PreToolUse to stop it. | L2 |
| Re-inject context with PostCompact. | Use SessionStart with the compact matcher. | L2 |
| updatedInput adds one field. | It replaces the whole input object. Echo back unchanged fields. | L2 |
| Redacting a secret means blocking the call. | Redact with updatedInput. The command still runs. | L2 |
| Ask pauses a CI run for a human. | A non-interactive run denies the ask. | L3 |
| A project hook always runs. | allowManagedHooksOnly blocks project hooks. Put the gate in managed settings. | L3 |
| A deny rule on WebFetch stops shell network calls. | Only the sandbox domain allowlist blocks that egress. | L3 |
| Engineers can switch off a team gate. | Non-negotiable hooks go in managed settings. Engineers cannot change them. | L3 |
| Auto mode proves the code is correct. | The classifier checks intent. Run the tests in a stop hook. | L4, L5 |
| Bypass permissions is fine on a work laptop. | Use it only in an isolated container or VM. | L4 |
| Do not ask waits for approval. | It auto-denies anything that would prompt. | L4 |
| A clean summary means clean code. | Read the diff. Look for files outside the plan. | L5 |
| I write and maintain the MCP wrapper. | The provider publishes and maintains its MCP server. | L6 |
| MCP exposes only the tools I pick. | The default is all tools. Set default_config enabled to False. | L6 |
| A granted connector is usable by members. | The member gate must also be open. The member connects. | L7 |
| Older custom roles are narrow. | Older roles were set to "Always allow". Check each Connectors tab. | L7 |
| Write access needs the same sign-off as read. | Write needs the risk owner's sign-off. | L7 |
| Narrowing a connector costs nothing. | Narrowing breaks workflows. Announce access changes. | L7 |
| The member toggle and scope switches do the same job. | The toggle sets who can invoke. Switches set where it answers. | L8 |
| Claude Tag retries with another credential after a 401. | No fallback. The narrowest scope credential is final. | L8 |
| The Built-in Admin role can pair a workspace. | Pairing needs an Owner. | L8 |
| Turning off DMs keeps connectors out of channels. | Members' own connectors can still serve channel requests. | L8 |
| Disconnect removes one channel's data. | Disconnect deletes the whole workspace's Claude Tag data. | L8 |
| Removing a channel scope deletes shared workspace notes. | It does not reach them. Disconnecting the workspace does. | L8 |
| Respond automatically is an enforced boundary. | It is guidance. Use the enforced controls for a hard limit. | L8 |
| Spend can be capped per user. | Limits are per organization and per channel. | L8 |
| Full access gives full workspace search to guests. | Workspace search is unavailable while a guest is present. | L8 |
| Grid-shared channels get workspace bundles. | Only the Slack page settings reach them. | L8 |
| Legacy still answers in channels. | Legacy no longer answers in channels. Set version to New. | L8 |
| "Lesson 2" in the source is a lesson in these notes. | Source lesson numbers belong to the source course. | L7 |

### 6 Advanced Debugging and Incident Response

| Trap | Right idea | Lesson |
|---|---|---|
| Claude rolls back as soon as it finds the cause | Claude runs the rollback only after the on-call engineer approves in the thread | L1 |
| Admin settings do not matter for rollbacks | Admin access and permissions decide if Claude runs the rollback or writes it out | L1 |
| The dashboard routine posts every check | It posts only when something changed | L1 |
| Every escalation mentions a person | Only a P1 mentions a person, when instructions say so | L2 |
| Claude sends the customer reply | Claude drafts. An agent reviews and sends it from the support tool | L2 |
| Respond automatically off means Claude replies to everything | Off means Claude replies only when someone tags it in a thread | L2 |
| A correction changes the channel for good | Claude remembers the correction for the channel when asked | L2 |
| The plugin is required | The plugin is optional. The prompt works without it | L3 |
| One line names a person as the cause | Separate root cause from contributing factors. Use blameless language | L3 |
| Suspect deploys belong in the customer doc | Put them in an internal appendix. Keep the customer doc to impact and remediation | L4 |
| Impact can be a vague statement | Give a count of customers and a duration | L4 |

### 7 Agent Fleet Operations for Software Delivery

| Trap | Right idea | Lesson |
|---|---|---|
| A subagent is a second full session. | A subagent is a scoped helper inside one session. | L1 |
| Parallel sessions can edit the same files at once. | Tasks that share files run in one session, one after another. | L1 |
| A late CI signal is enough. | Give Claude a check it can run before a person sees the work. | L2 |
| A verifier subagent replaces the feedback loop. | The loop runs all task long. The verifier is one final check. | L2 |
| A review by Claude approves the PR. | A human code owner approves. Findings only inform. | L3 |
| Code Review pushes the fix for you. | It posts findings only. The engineer fixes and pushes. | L4 |
| A scheduled run posts a comment on its own. | It does not. Read the rollup in the log of the run. | L4 |
| -p runs with no CLAUDE.md. | Plain -p loads CLAUDE.md. Only --bare skips it. | L5 |
| Start with the Agent SDK for repeat work. | Start with cloud scheduled tasks. Drop down only if needed. | L5 |
| Use /compact with no instructions. | Add instructions after the command. | L6 |
| A goal can use any condition. | The evaluator reads only the transcript. The condition must show in output. | L6 |
| Turning on skills is enough. | Skills also need code execution on. | L7 |
| A stricter Publishing setting removes old skills. | It does not. Owners must remove them. | L7 |
| Routines stop when the setup person leaves. | They keep running. Anyone in the channel can stop them. | L8 |
| A quiet day means the routine failed. | The routine posts nothing when nothing needs attention. | L8 |

### 8 Cost and Latency Optimization at Scale

| Trap | Right idea | Screen |
|---|---|---|
| Pick the smartest model by default | Start with Haiku. Step up only when quality fails. | L1 |
| Fable is the default for hard work | Fable costs more than Opus. Reserve it for work worth that cost. | L1 |
| One model for every task | Route each task to its own model inside one endpoint. | L1 |
| Use max effort to be safe | Max uses many resources. Start at the default. | L2 |
| Effort makes the model know more | Effort sets how hard the model works. The model sets what it knows. | L2 |
| Ultracode is an effort level | Ultracode is a session-only setting that runs at xhigh. | L2 |
| Thinking text is always visible | On Opus 5 it stays hidden unless display is summarized. | L3 |
| Set a thinking budget on Opus 5 | Adaptive thinking has no token budget. Use effort. | L3 |
| Thinking helps simple tasks | Skip it for simple classification or extraction. | L3 |
| Caching always saves money | On Sonnet 5 the prefix needs 1,024 tokens. Otherwise nothing is cached, with no error. | L4 |
| input_tokens is the full total when caching | Add the cache read and cache creation tokens to input_tokens. | L4 |
| Programmatic calling for dependent calls | It helps lookups that do not depend on each other. | L4 |
| strict: true tools with programmatic calling | Not supported as of October 2026. | L4 |
| Read only the first tool_use block | Run every block. Return one result for each. | L5 |
| One message per tool result | Put all tool_result blocks in one user message. | L5 |
| Stop the loop on a tool error | Send the error back with is_error set to true. | L5 |
| Read the tool input at block start | The input is empty then. It arrives in delta events. | L6 |


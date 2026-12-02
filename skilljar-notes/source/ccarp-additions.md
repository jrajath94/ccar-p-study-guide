# Skilljar facts missing from the old CCAR-P sheet

::: meta
Reader: Rajju. Use: add these facts to the CCAR-P set. Each row is a Skilljar fact that the old cheatsheet does not state. Screen ids are per module.
:::

## M1 Claude Platform and Solution Design

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Four decisions: what Claude owns, shape of work, reference architecture, where work meets Claude. | S01 | Order of design thinking. |
| Decision 01 asks what part of the work Claude should own. Start there. | S01 | Exam asks which decision comes first. |
| Partners are enterprise buyers, often in regulated settings. A clean demo can fail in audit later. | S01 | Sets the risk frame for later choices. |
| Course content is educational. It is not legal, financial, or professional advice. | S01 | Disclaimer only. Low exam value. |
| Decompose first. Then pick the pattern, then pick the model. | S01, S07 | Order trap. Model choice comes last. |
| Next-token prediction mitigation: citations, uncertainty signals, generator-verifier loops, and tool lookups for specifics. | S02 | Matches each property to its fix. |
| Knowledge mitigation: web search, retrieval (RAG), tool use, or MCP servers. Make the external system the source of truth. | S02 | Same fix pattern as retrieval versus live state. |
| Working memory mitigation: progressive context loading, chunking, front-loading critical facts, summarizing across turns. | S02 | Ties the property to context strategy. |
| Steerability mitigation: system prompts, structured outputs, code execution. Restate the goal beside the instruction. | S02 | Matches steerability to its fix. |
| Steerability is weak on abstract instructions, long reasoning chains, and precise math or logic. | S02 | Names the limitation side. |
| Content outside the context window is not visible to the model at all. | S02 | Hard edge, unlike a soft quality drop. |
| Confidence is not validity. A wrong answer can sound as sure as a right one. | S02 | Explains why human review placement is architecture. |
| Five identical demo runs proved nothing. A later run categorized the same statement differently. | S02 | Scenario trap. A demo is not proof of determinism. |
| Non-determinism is covered by evaluation frameworks in Module 2. Confidence issues go to Module 3. | S02 | Maps each property to a later module. |
| Three layers: entry point (for the user), build-time interface (for engineers), delivery route (for cloud and compliance). | S03 | Core layer definitions. Mix-ups lose points. |
| All routes run the same model. The wrapper still changes the design decision. | S03 | Trap: saying all of it is Claude. |
| Name the user before choosing a layer. Choosing an entry point by habit is an avoidable error. | S03, S29 | Basis for the bank and warehouse scenarios. |
| Entry points in the checkpoint: claude.ai, Claude Desktop, Claude Code. | S04 | Placement question. |
| Build-time interfaces in the checkpoint: Direct API, SDKs, MCP, Agent SDK. | S04 | Placement question. Engineers code to these. |
| Delivery routes in the checkpoint: Bedrock, Vertex, Foundry. | S04 | Placement question. Routes are where traffic runs. |
| Pass rule: all 8 platform pieces must be placed correctly. | S04 | Scoring rule for the checkpoint. |
| Seven primitives: Tools, MCP, Subagents, Hooks, Skills, Agent Teams, Dynamic Workflows. | S05 | Named list. Each name can be a wrong pick. |
| Job words: Tools Act. MCP Connect. Subagents Isolate or parallelize. Hooks Guarantee. Skills Package a procedure. | S05, S06 | Primitive to job matching. |
| Agent Teams coordinate peers. Dynamic Workflows compose steps at runtime. | S05 | Two newer primitives and their job words. |
| Workflow means steps wired in code. Agent means the model chooses its own tool calls. | S05 | Separates pattern meaning from primitive. |
| Multi-agent means an orchestrator delegating to subagents. | S05 | Definition used in orchestration questions. |
| Agent Teams and Dynamic Workflows extend older words. Many older systems predate them. | S05 | Explains the newer names. |
| Set 1 pairs: non-determinism with evaluation frameworks. Knowledge boundary with retrieval and tools. | S06 | Matching checkpoint. Each pair has one right answer. |
| Set 1 pairs: context as a finite resource with context strategy. Confidence with human-in-the-loop placement. | S06 | Second half of set 1. |
| Set 2 pairs: Claude Code with entry point. MCP with build-time interface. Bedrock with delivery route. | S06 | Layer matching checkpoint. |
| Set 3 pairs: Tools with Act. Subagents with Isolate or parallelize. Hooks with Guarantee. Skills with Package a procedure. | S06 | Job word matching. Same words as S05. |
| Feedback rule: each property has one mitigation class. Each primitive has one primary job. | S06 | Explains why a near miss is wrong. |
| Hidden older quiz (S06g1 to S06g3) answers are C, B, and D. The screen does not show it. | S06 | Found only in the .js file. Low value. |
| Pairs to remember: working memory with progressive context, MCP with build-time interface, multi-client reuse with MCP. | S06 | Quick recall pairs. |
| Decomposition comes first. Architecture comes after. | S07 | Order rule. |
| Ask where the four properties argue for Claude over a system that already works. Do not ask where Claude can help. | S07 | Reframes the decomposition question. |
| Delegation is the first of the four AI Fluency competencies. | S07 | Names a competency. Watch the count. |
| Claims triage: Claude reads the claim. An existing rule engine decides priority. | S07 | Worked owner split. Rules stay with systems. |
| Claims triage: policy coverage comes from an existing system through tool use or MCP. | S07 | Policies change. Model knowledge goes stale. |
| Claims triage: Claude drafts the adjuster email. The email system sends it after human approval above a value threshold. | S07 | One step split between Claude and a system. |
| A rule over £5,000 needed a senior adjuster. An SQL check did this, until the architect moved it into the prompt. | S08 | Example of a rule that must stay in code. |
| After three months, 41 of 14,000 claims were routed wrong. | S08 | Numbers for the drift scenario. |
| Cause: "damages estimated around five thousand pounds" sat in text. The model read it as a loose estimate. | S08 | A rule in text is not a rule. |
| An audit found the 41 misroutes. Monitoring did not flag them, and logs missed the model choices. | S08 | Monitoring gap is the exam point. |
| A rule the business counts on needs a test, watching, and a human owner. | S08 | Core rule from the drift screen. |
| Claude owns: summarize case notes, extract the part number from a photo, draft the delay email. | S09 | Language work goes to Claude. |
| Existing systems own: live stock level, total billable time, and warranty status. | S09 | Looks like language, but is data or exact sums. |
| Human owns: a refund above £2,000 when the engineer requests one, and the safety escalation decision. | S09 | Money and safety calls go to a person. |
| Items that look like language tasks can be authoritative data. | S09 | Main miss pattern in the sort. |
| Pass rule: all 8 capabilities must have the correct owner. | S09 | Scoring rule. |
| Claude reads the carrier's free-text exception note and drafts the customer notification. | S10 | Language steps go to Claude. |
| An existing system decides refund eligibility under the published policy and looks up the contract tier. | S10 | Rules and data, even though they look like language. |
| Human issues the refund. Money moves, and the action is hard to reverse. | S10 | High-stakes action sits behind a human gate. |
| Pass rule: all 5 steps must have the correct owner. | S10 | Scoring rule. |
| Score each use case on predictability and model autonomy. | S11 | Two axes for pattern placement. |
| Quadrant: augmented LLM sits in high predictability, low autonomy. Agent sits in low predictability, high autonomy. | S11 | Placement of the three patterns. |
| Five factors: predictability, error cost, observability, latency budget, cost. The first factor that rules out a pattern decides. | S11 | Ordered test for pattern choice. |
| Latency: augmented LLM is fastest. Workflow adds time per step. Agent needs a budget for the worst case. | S11 | Latency ranking across patterns. |
| Agents in production need constrained tool entry points, per-turn budgets, explicit permissions, and stopping criteria. | S11 | Listed as required, not optional. |
| Workflow sub-patterns: chaining, routing, parallelization, evaluator-optimizer. | S11 | Named list of four. |
| Chaining: step 2 takes step 1 output. Sequential and linear. | S11 | Chaining shape. |
| Routing: a classifier, often Claude, picks the path for each kind of input. | S11 | Routing shape. |
| Parallelization: several calls run at once. Results are aggregated or voted on. | S11 | Shape for independent sub-tasks. |
| Evaluator-optimizer: one call drafts, another grades, and the loop repeats until a criterion or retry limit. | S11 | Shape for quality checks. |
| Try prompting before fine-tuning. Order: prompt, then tools or retrieval, then a stronger pattern, then fine-tuning. | S11 | Ordered path. Fine-tuning comes last. |
| Fine-tuning fits three cases: very high volume, critical latency, or a consistent format that prompting has not solved. | S11 | Three named cases. |
| Fine-tuning Claude is not broadly available. Confirm options with the Anthropic account team first. | S11 | Procurement fact. |
| Packaging options: prompt-only, direct tool use, or a Skills-based architecture. | S11 | Three options on one spectrum. |
| Pick a Skill when a procedure runs often, spans teams or products, or needs versioning and governance. | S11 | Decision rule for Skills. |
| Factor table lists augmented LLM predictability as Low. The quadrant places it at high predictability. | S11 | Source tension. Use the quadrant for placement. |
| Team chose an agent for flexibility. Traces later showed only four real path shapes. | S12 | Trace mining trap. |
| Mine the traces. If paths fall into a few shapes, build a router with chains. | S12 | Decision rule from the screen. |
| A router with four chains would have saved six months. | S12 | Cost figure from the retrospective. |
| Compliance could not find which step approved a disbursement. The answer was a model turn. | S12 | Non-determinism became a compliance problem. |
| The model version rolled forward two weeks earlier with no re-validation. | S12 | An unpinned version is a governance gap for any pattern. |
| Orchestrator owns the goal, decomposes work, decides delegation, and synthesizes. It does not do the sub-task work. | S13 | Role split between agent types. |
| Subagent owns one scoped sub-task in its own context and returns a result. | S13 | Subagent role. |
| Design three things: how work splits, how each result is shaped, and how conflicts are resolved. | S13 | Three design questions for orchestration. |
| Subagent failures are usually recoverable. Orchestrator failures are usually not. | S13 | Recoverability rule. |
| Malformed or empty subagent result: validate, retry or re-route, and record the gap. | S13 | Recovery response for a subagent. |
| Conflicting subagent results: give the orchestrator a conflict rule, or escalate to a human. | S13 | Recovery response at synthesis. |
| Orchestrator state lost: protect state and checkpoint progress so the run can resume. | S13 | Recovery response for the orchestrator. |
| Design rule: make subagent work idempotent and retryable. Protect the orchestrator's state. | S13 | Named design rule. |
| The dangerous failure is silent. A dropped unit can leave a summary that still looks complete. | S13 | Silent failure is the key risk. |
| Each subagent has its own context. Use multi-agent only when work exceeds one context. | S13 | Cost and use rule. |
| Fan-out example: a 400-file codebase, a 200-document corpus, and a regulatory filing checked against fifty rules. | S13 | Worked example numbers. |
| Vendor contract had 50 sections. The summary said 48 reviewed and 3 flagged. | S14 | Numbers from the dropped unit case. |
| Two sections were never reviewed, and nothing flagged them. | S14 | The gap was silent. |
| One subagent timed out. Another returned empty after failing to parse a scanned page. | S14 | Two failure causes. |
| Fix: a coverage check at synthesis. Results returned must equal units dispatched. | S14 | Named check and count rule. |
| Orchestration defect: synthesis sums verdicts with no count check (component 3). | S15 | Defect list. |
| Orchestration defect: irreversible auto-archive with no human gate (component 4). | S15 | High-stakes action with no gate. |
| Orchestration defect: no retry or gap flag on a failed subagent (component 5). | S15 | Recoverable failure not handled. |
| Components 1, 2, and 6 are normal: decomposition, parallel fan-out, and a shared trace ID. | S15 | Non-defects in the critique. |
| Pass rule: exactly the 3 defects, with no wrong picks. | S15 | Scoring rule. |
| Five reference shapes: Agent, RAG, document processing pipeline, customer-service triage, and coding agent. | S16 | Named list of five. |
| Reference architectures are references, not blueprints. Adapt them. | S16 | Adapt, do not copy. |
| Document pipeline: structured extraction, OCR, schema fields, validation, and exception routing. | S16 | Pipeline steps. |
| Document pipeline trap: no exception path. Low-confidence items take the clean route. | S16 | Missing exception path. |
| Customer-service triage: docs questions to retrieval, live state to a transactional API, high-consequence actions to human approval. | S16 | Routing destinations. |
| Triage trap: deploying an agent before the routed workflow is measured. | S16 | Ordering trap. |
| Coding agent has two phases. An agent explores, then fixed steps run: parse, plan, propose, test, review. | S16 | Two-phase shape. |
| Coding agent trap: it edits and commits with no human review gate. | S16 | Missing review gate. |
| Combine two shapes only when their parts break in different ways. Otherwise adapt one shape. | S16 | Rule for combining shapes. |
| Order #88412 trace: two chunks at similarity 0.78 and 0.74 gave a shipped answer. | S17 | Numbers in the retrieval trap. |
| Truth: the order was returned to the depot and waited for re-dispatch. Neither chunk showed this. | S17 | Retrieval shows stale snapshots. |
| Similarity means the text is close to the query. It does not mean true or current. | S17 | Core trap. A high score is not truth. |
| Fix: a tool call to the order-status service. Not a better chunker, a shorter refresh, or a higher threshold. | S17 | Three rejected fixes. |
| FAQ content uses retrieval. Orders use a tool call to the transactional database. | S17 | Data type to access pattern. |
| Diagram defect: retrieval over the Order Status Index (component 2). | S18 | Live state in an index is wrong. |
| Diagram defect: refund, cancel, and update-address tool loop with no gate (component 4). | S18 | High-consequence loop needs a gate. |
| Diagram defect: no escalation path to a human agent (component 5). The gap is not drawn. | S18 | A missing component is a defect. |
| Intent classifier, product manual retrieval, and response composer are correct (components 1, 3, and 6). | S18 | Non-defects in the critique. |
| Pass rule: exactly 3 misapplied components, with no wrong picks. | S18 | Scoring rule. |
| Fixed-size chunking uses uniform spans with overlap. Simplest, for plain text with weak boundaries. | S19 | Fixed-size use case. |
| Semantic chunking splits on meaning boundaries. Used for prose. | S19 | Semantic use case. |
| Hierarchical chunking keeps sections and subsections. Used for contracts, manuals, and policies. | S19 | Hierarchical use case. |
| Dense indexing matches meaning. Sparse indexing matches exact terms, identifiers, codes, and names, such as BM25. | S19 | Index use cases. |
| Hybrid indexing combines dense and sparse. It is the common production case for mixed queries. | S19 | Mixed query answer. |
| Reciprocal rank fusion merges two ranked lists. Items that rank well in both lists win. | S19 | Name and rule for merging. |
| Chunk size is not a default. Choose it from the source structure, and state the trade-off. | S19 | Trap and rule. |
| Smaller chunks with hybrid indexing raise quality and latency together. Larger chunks with dense only lower latency and maintenance. | S19 | Trade-off pairs. |
| RAG exercise corpus: about 4,000 documents in three types. | S20 | Scenario numbers. |
| Contracts and the methodology handbook use hierarchical chunking. Project write-ups use semantic chunking. | S20 | Chunking per document type. |
| Index for the full corpus: hybrid, dense plus sparse. Sparse handles clause lookups. Dense handles concepts. | S20 | Index answer. |
| Query types: concept lookup, exact clause lookup, and broad synthesis. A mixed query set needs both modes. | S20 | Why hybrid is chosen. |
| Self-check bands: Correct, Partial, Incorrect. The most common miss is the index. | S20 | Scoring bands. |
| Four context terms: context window, retrieval, persistent application state, summaries and memory layers. | S21 | Named list. The model has no memory between calls. |
| Persistent application state, such as order status, is owned by your system. The model needs a tool call to get it. | S21 | Ties state to the tool rule. |
| Everything in the window counts: system prompt, history, retrieved documents, tool output, and responses. | S21 | Budget items. |
| Do not budget the full window. Budget for the largest realistic conversation, retrieval, system prompt, scratch space, and growth. | S21 | Budgeting rule. The window is a ceiling. |
| Four context strategies: monolithic, progressive, retrieval, and compaction. Most production systems combine them. | S21 | Named list of four. |
| Monolithic context fits bounded tasks. It breaks down when context grows each turn. | S21 | Where monolithic fits. |
| A 4,000-token prompt can carry 80,000 tokens by turn 30. | S21 | Growth example. |
| Progressive context is the right default for most production work. | S21 | Default strategy. |
| Compaction fits long-running agents. It breaks when summaries drop identifiers, numbers, decisions, or edge cases. | S21 | Compaction trade-off. |
| Worked agent: monolithic prefix at start, progressive while working, retrieval on discovery, compaction when context fills. | S21 | Phase-by-phase strategy. |
| Four design questions: start needs, recent-step needs, on-demand fetch, and material that can be compressed safely. | S21 | Maps each question to a strategy. |
| Opus is the most capable model. Use it for demanding reasoning, advanced coding, and research synthesis. | S21 | Tier use case. |
| Adaptive thinking with effort is recommended on Opus 4.6 and later, Sonnet 4.6 and later, and Sonnet 5. | S21 | Thinking mode by model. |
| On Claude Fable 5, adaptive thinking is the only thinking mode. | S21 | Single-mode model. |
| budget_tokens is deprecated on the 4.6 generation. It is removed on Claude Sonnet 5, where it returns a 400 error. | S21 | Setting status and error code. |
| Thinking tokens are billed as output tokens. They add latency. | S21 | Cost and speed effect. |
| Run evals without extended thinking first. Turn it on only for a measured gap that remains. | S21 | Rule for thinking. |
| Eval gate needs three things: a test set with known-good outputs, a grading function, and a delta threshold set in advance. | S21 | The pass line is set before the test. |
| Sonnet to Haiku case: 250 hand-checked documents. Sonnet averaged 0.94. Haiku averaged 0.86. | S21 | Eval numbers. |
| Two document types fell to 0.71 and 0.74 on Haiku. | S21 | Failing document types. |
| Rollback rule set in advance: any document type under 0.85 rejects the move. | S21 | Threshold per document type. |
| Outcome: full move rejected. The two weak types went to Sonnet through the classifier. The rest went to Haiku. | S21 | Partial move is the answer. |
| Opus on every call: cost reached 7× (seven times) the modeled figure at 90 days. | S22 | Cost overrun number. |
| Median latency was 2.3 seconds, against an 800 millisecond target. | S22 | Latency gap. |
| Fix: classifier to Haiku, mid-pipeline summarization to Sonnet, final response kept on Opus. | S22 | Per-step tier routing. |
| After the fix: monthly cost fell 71%. Median latency fell to 940 milliseconds. | S22 | Results after routing. |
| Extended thinking was on for a routing classifier that did not need it. | S22 | Unneeded thinking cost. |
| Cost was reviewed monthly, not during the build. | S22 | Late cost visibility. |
| Calculator controls: model tier (Opus, Sonnet, Haiku), context strategy (Monolithic, Progressive), calls per day, and extended thinking. | S23 | Four controls on the screen. |
| Calculator readouts: estimated monthly cost and median latency. | S23 | Two outputs. |
| Load-bearing control: the setting tied to the budget with the least margin. | S23 | Core idea for the checkpoint. |
| Answer B: the dominant constraint's control. Option A, call volume, is the least flexible input. | S23 | Checkpoint answer and reason. |
| Cost binding: model tier and context strategy are load-bearing. Latency binding: model tier and extended thinking. | S23 | Rationale prompt answer. |
| Calculator figures are illustrative, based on list pricing as of June 2026. | S23 | Source caveat. |
| A system prompt is set once per deployment. It is separate from the per-turn user message. | S24 | Scope of the system prompt. |
| A template is a system prompt with parameterized slots and fixed scaffolding. | S24 | Template definition. |
| Filling a slot cannot remove a constraint. The safe path is the default path. | S24 | Template design goal. |
| Guardrail: a rule or check, in a prompt, code, or pipeline, that keeps output within set limits. | S24 | Definition. |
| AI Fluency Description names three parts: scope, format, and constraints. | S24 | Parts of a described prompt. |
| Where the prompt is silent, the model guesses, and each guess can differ. | S24 | Underspecification causes drift. |
| Diagnose a gap by asking: does the prompt state the requirement, or only hope for it? | S24 | Diagnosis question. |
| A rule in role text can be routed around. Put the rule in the output contract, where the format enforces it. | S24, S27 | Guardrail placement rule. |
| Chain-of-thought fits when the path to the answer matters, such as multi-step conditional reasoning. | S25 | Named fit for chain-of-thought. |
| Few-shot fits when format or judgment is easier to show than to describe. | S25 | Named fit for few-shot. |
| Matrix answers: ticket classification is zero-shot. Receipt extraction is few-shot. | S25 | Checkpoint answers 1 and 2. |
| Matrix answers: multi-step liability clause is chain-of-thought. A 400-word summary is zero-shot. | S25 | Checkpoint answers 3 and 4. |
| Pass rule: all four tasks correct, each with a one-sentence reason. | S25 | Scoring rule. |
| Common wrong picks: chain-of-thought on classification or summarization, and few-shot where a clear instruction is enough. | S25 | Two named wrong picks. |
| A more capable model may need fewer examples. A less capable model may need more. | S25 | Prompt behavior differs by tier. |
| Bias enters through leading wording, unbalanced examples, and built-in assumptions. Phrase prompts neutrally. | S25 | Prompt bias rule. |
| A token is the unit Claude uses to process text. Cost and context limits are measured in tokens. | S25 | Basic definition. |
| Writing to a cache has a cost. A rarely used prompt may never pay back the write. | S26 | Cache write trade-off. |
| Failure example: a per-request document placed before a large fixed block. The prefix changed each call, so the cache never hit. | S26 | Breakpoint order mistake. |
| Modular prompt library: shared fragments that engineers assemble in their own code. | S26 | Library definition. |
| Skill: a SKILL.md packaging instructions, optional scripts, and version management as one governed artifact. | S26 | Skill definition. |
| Library fits one codebase or team with light governance. Skill fits a stable procedure across teams with versioning and rollback. | S26 | Choice table. |
| Reply drafting asset: stable rules first. The no-promise guardrail goes into the output contract. | S27 | Asset design decisions. |
| Package the repeated reply procedure as a versioned Skill, not a template each agent keeps locally. | S27 | A local template has no governance and cannot roll back. |
| Selection order: check regulated constraints, then entry point, then build-time interface, then delivery route. | S28 | Order of the selection process. |
| Claude.ai serves end users. It has zero build cost and zero integration. It cannot be embedded in another product. | S28 | Claude.ai trade-off. |
| Claude Code serves engineers. It is built for engineering and can be the wrong shape for non-engineering work. | S28 | Claude Code trade-off. |
| Claude Cowork is a desktop agent for non-developers. It works with local files and apps on the user's machine. | S28 | Cowork definition. |
| Claude Cowork is available on Pro, Max, Team, and Enterprise through Claude Desktop on macOS and Windows. Linux is in beta. | S28 | Cowork availability. |
| Claude in Chrome navigates pages and acts for the user. Claude for Excel works with cells, formulas, and structured data. | S28 | Two other entry points. |
| Claude.ai consumer tiers are Free, Pro, and Max. Claude for Work has Team and Enterprise tiers. | S28 | Tier names. |
| Team tier: admin controls, SSO and SAML, domain capture, and a contractual commitment not to train on customer content. | S28 | Team feature list. |
| Enterprise tier: SCIM, configurable retention, audit logs, a Compliance API, and a HIPAA-ready option with a signed BAA. | S28 | Enterprise feature list. |
| SSO lets users sign in once for many connected systems. A BAA is a contract that governs protected health information. | S28 | Terms on the screen. |
| Direct API: the team owns retries, streaming, tool use, observability, and UI. Use it when an SDK lacks a feature. | S28 | Direct API trade-off. |
| SDKs exist for Python, TypeScript, Java, Go, Ruby, C#, and PHP. They are the default for embedding Claude. | S28 | Language list and default choice. |
| Agent SDK is a managed agent loop, the same loop that powers Claude Code. | S28 | Agent SDK definition. |
| Agent SDK packages: @anthropic-ai/claude-agent-sdk on npm, and claude-agent-sdk on PyPI. | S28 | Package names. |
| One request and one response: use API or SDK. Reused tools across clients: MCP. Multi-turn action in your product: Agent SDK. | S28 | Interface choice rule. |
| API and SDK are one entry point. The Anthropic SDK does not run an agent loop. The Agent SDK does. | S28 | Common mix-up. |
| MCP exposes tools across clients. API tool use is how Claude calls a tool in one request. They are different layers. | S28 | Layer mix-up. |
| Delivery routes: Anthropic first-party, AWS Bedrock, GCP Vertex AI, Microsoft Foundry. The model behaves the same on each. | S28 | Four routes. |
| A delivery route sets billing, sign-in, region, and contract. It does not change model behavior. | S28 | Route effects. |
| Bedrock: Messages API at /anthropic/v1/messages, billed on the AWS account, authenticated with IAM. | S28 | Bedrock path and sign-in. |
| Vertex AI: Claude in the Model Garden. Billed on the GCP project. Authenticated with Google Cloud credentials. | S28 | Vertex billing and sign-in. |
| Foundry: billed on the Azure subscription. Authenticated through Entra ID. | S28 | Foundry billing and sign-in. |
| Foundry hosting: Azure-hosted models run in the partner's Azure environment. Other models route to Anthropic infrastructure. | S28 | Two hosting forms. |
| Foundry Azure-hosted models, as written: Opus 4.8, Sonnet 5, and Haiku 4.5. Verify at publish time. | S28 | Model list changes over time. |
| CSP routes tend to lag the first-party API on new features by weeks, sometimes longer. | S28 | Feature lag. |
| Shaping layers: CLAUDE.md, Skills, Subagents, MCP servers. Governing layers: Hooks, permission boundaries, sandboxing. | S28 | Claude Code layer groups. |
| Six Claude Code permission modes: Default, acceptEdits, Plan, Auto, dontAsk, bypassPermissions. | S28 | Named list of six. |
| acceptEdits approves edits and common filesystem commands: mkdir, touch, rm, mv, cp, and sed. | S28 | Commands approved in that mode. |
| Plan mode locks the session to read-only until the user approves a plan. | S28 | Plan mode behavior. |
| Auto mode uses a classifier that approves safe actions and blocks risky ones. It is a research preview. | S28 | Auto mode behavior. |
| Permissions govern what the agent may touch. Hooks govern what must happen before or after an action. | S28 | Core split between the two controls. |
| A Skill attaches to a request through the container.skills parameter. It is versioned through /v1/skills. | S28 | API path for Skills. |
| Skills need the Code Execution Tool, so they carry a sandbox dependency. | S28 | Dependency for Skills. |
| Name the regulated constraint first. Constraints rule out options before cost or ease. | S28 | Constraints come first. |
| Attorney-client privilege rules out consumer Claude.ai tiers. The survivor is an API or SDK behind the firm's app, with SSO and a logging gateway. | S28 | Privilege answer. |
| HIPAA: a BAA must cover the exact configuration. A BAA for one setup does not cover another. | S28 | BAA scope rule. |
| HIPAA: beta features are generally excluded from BAA coverage unless listed as eligible. | S28 | Beta exclusion. |
| GDPR and residency: pin the region on a CSP route, with DPA terms from the existing cloud contract. | S28 | Residency answer. |
| Claude for Government (C4G) fits FedRAMP High civilian work. | S28 | Government product. |
| Bedrock GovCloud fits FedRAMP High and DoD IL4/5. Vertex Assured Workloads fits FedRAMP High and IL2. | S28 | Government cloud routes. |
| Newest models arrive later on government routes. Verify the authorization scope with Anthropic before you commit. | S28 | Authorization caveat. |
| Internal residency policy: use the route on the approved CSP. This is a procurement choice. | S28 | Residency by policy. |
| Key order: name the user first, then the constraint, then the entry point. | S28 | Order of the three checks. |
| Two common mistakes: Claude Code for non-engineering work, and MCP as the default layer. | S28 | Two named traps. |
| Bank case: Claude Code on branch laptops with a per-branch CLAUDE.md is the wrong entry point for branch staff. | S29 | Bank proposal. |
| MCP was not needed. MCP earns its place only when a tool entry point is reused across clients. | S29 | MCP reuse rule. |
| Subagents gave weaker deterministic guarantees than server-side code for a compliance path. | S29 | Compliance placement. |
| Right fit: a custom web app calling the API. Compliance in server code, SSO, and tool calls audited at the server boundary. | S29 | Right design for the bank. |
| Scenario 1 example: a non-technical ops team with approved docs uses claude.ai with a Project. Deciding trade-off: audience. | S30 | Worked example. |
| Scenario 2: AWS enterprise agreement and core banking data point to AWS Bedrock. Deciding trade-off: integration depth. | S30 | Answer A. |
| Scenario 3: privileged documents behind the firm's audit infrastructure point to a direct API or SDK behind its gateway. Deciding trade-off: governance. | S30 | Answer B. |
| Scenario 4: non-technical warehouse staff on tablets point to claude.ai with a Project. Deciding trade-off: audience. | S30 | Answer B. |
| Scenario 5: an existing AWS BAA covers Bedrock, so AWS Bedrock is answer C. Deciding trade-off: governance and control. | S30 | Answer C. |
| Scenario 6: a 400 millisecond budget on GCP points to Google Vertex AI. Deciding trade-off: latency. | S30 | Answer A. |
| A right entry point with the wrong reason is still wrong. | S30 | Scoring rule. |
| Pass rule: all five scenarios, 2 to 6, must be answered correctly. | S30 | Scoring rule. |
| Contract-review brief: 180 lawyers. Senior associates spend 12 to 18 hours a week on vendor and partnership contracts. | S31 | Brief numbers. |
| Average contract is 35 pages. Target: cut associate time per contract by 60%. | S31 | Target numbers. |
| Correct design D: direct API or SDK in a thin internal app, with SSO and the approved LLM gateway. | S31 | Entry point in D. |
| Design D: parallel section review, an evaluator pass on a strict schema, and Sonnet with progressive context. | S31 | Pattern and model in D. |
| Design D: the playbook stays in firm systems and is retrieved per clause. iManage handles document fetch. | S31 | Context in D. |
| Design D: the senior associate signs off on every output. Low-confidence clauses are flagged. | S31 | Human gate in D. |
| Option A fails on entry point. Option B loads the full playbook each call. Option C runs an open agent on Opus each call. | S31 | Why the other three fail. |
| Five decisions must hold together: entry point, pattern, work split, model and context, and human gate. | S31 | The five-decision test. |
| Takeaway screens: decomposition S07 to S10, patterns S11 to S15, reference shapes S16 to S18. | S32 | Screen map. |
| Takeaway screens: model and context S21 to S23, entry point S28 to S30. | S32 | Screen map. |
| Takeaway 04: start with Sonnet. Treat every swap as a release. Progressive context beats monolithic over time. | S32 | Model gate rule. |
| Takeaway 05: pick the entry point by the work, not the shelf. Name the trade-off out loud. | S32 | Entry point rule. |
| Sources named on the screen include Claude 101, Claude Code 101 In Action, and AI Fluency Foundations. | S32 | Source titles only. |
| Glossary has 25 terms, listed alphabetically. | GLOSSARY | Term count. |
| Adaptive thinking: the model decides whether and how much to think. You steer it with an effort level, not a token budget. | GLOSSARY | Control name and steering. |
| Authoritative: the source you agreed to treat as correct, such as the system of record or a live price list. | GLOSSARY | Term used in decomposition rules. |
| Parametric knowledge: what the model learned in training. An answer from memory, with no lookup. | GLOSSARY | Knowledge without retrieval. |
| Shippable: meets the accuracy, latency, cost, and reliability bar, and has passed the evals and gates. | GLOSSARY | Release definition. |
| Wrapper: code around another library or API that makes it easier to use or translates its interface. | GLOSSARY | Definition. |
| Corpus: the set of documents a retrieval system searches. Loaded and indexed ahead of time. | GLOSSARY | Retrieval term. |
| Observability: seeing what the system does, why it behaved that way, and when it went wrong. | GLOSSARY | Definition. |
| Deterministic rule: the same input always gives the same output. | GLOSSARY | Contrast with model output. |
| MCP: an open standard that connects Claude to tools and data through a server. Write once, reuse across apps. | GLOSSARY | Reuse definition. |
| SDK: a language library that wraps the API and handles formatting, auth, retries, and parsing. | GLOSSARY | Definition. |
| Terminal: a text interface where you type commands. Also called a command line or shell. | GLOSSARY | Term aliases. |
| IDE: an editor, debugger, and tools in one app, for example VS Code, PyCharm, or Xcode. | GLOSSARY | Term examples. |
| Claude Code is customized with CLAUDE.md, skills, subagents, hooks, MCP servers, and permissions. | GLOSSARY | Customization list. |
| Module has 11 checkpoints. | CERT | Count. |
| Checkpoint screens: S04, S06, S09, S10, S15, S18, S20, S23, S25, S30, and S31. | CERT | Screen list for recall. |
| The live page counts passed checkpoints out of 11. The static HTML shows 0 of 0 until the script fills it. | CERT | Display detail. Low exam value. |

### M1 contradictions

| Old sheet says | Skilljar says | Screen | Trust |
|---|---|---|---|
| Most workloads start with Opus 5.5 (D2.1). Most agent workloads start on Opus 5.5 (D4.5). Opus 5.5 is the first model (D6.2). | Sonnet is the default starting point. Move up to Opus only when an eval set shows a gap. Move down to Haiku only when an eval confirms the trade-off. | S21, S32 | Skilljar for M1. Old A1 also keeps Sonnet for default production. |
| Pattern names are Not in source (A13). Official names unknown. | Augmented LLM, workflow, and agent are named and defined. | S11 | Skilljar. The names are on the screen. |
| Foundry data processor is Anthropic (A12, platform matrix). | Azure-hosted Foundry models run inference in the partner's Azure environment. Other models route to Anthropic infrastructure. | S28 | Skilljar for hosting forms. Processor detail is not on the screen. Verify. |
| Old A1: a new agent workload needs the Opus 5.5 quality bar. Opus is the start for agent workloads. | Sonnet is the default starting tier. Opus only when an eval shows a gap. Skilljar does not single out agents. | S21 | Skilljar for M1. Old wording goes further than the screen. |
| Model labels are Sonnet 5.5 and Fable 5.1 (D2.1, D2.3, A4). | Model labels are Sonnet 5 and Fable 5 in the thinking rules. | S21 | Labels are not reconciled in the source. Check platform docs before the exam. |
| budget_tokens returns a 400 error on Claude Haiku 5.5 (D2.3, D2.1). | budget_tokens is removed on Claude Sonnet 5, where it returns a 400 error. It is deprecated on the 4.6 generation. | S21 | Partial. Both can hold. The model named differs. |



Method: every screen in the four module folders was read. Each fact was searched in the old sheet with keyword and synonym grep before it was listed. Rows marked "Partly covered" in the Why column have a related line in the old sheet, but not the fact itself.

## M2 Enterprise Integration and Production

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Module teaches five production skills: evals, POC to production, sizing, integration, and A/B tests with observability | S01 | Scope of the module. Old has the sections only in coverage check 2. |
| Write the eval suite before production code, and run it as the gate for every change | S02 | Partly covered. Old has metric before build only. Evals are acceptance tests, not end-of-build QA. |
| Grade a model judge with a different model than the one being graded | S02 | Same-model grading is the distractor. Old sheet is silent. |
| Calibrate a judge on human-labeled outputs before trusting its scores | S02 | An uncalibrated judge gives confident scores that may be wrong. |
| Multi-turn evals need their own golden dataset of full transcripts | S02 | A single-turn set does not test context or follow-up turns. |
| Success criteria in four steps: name behavior, set threshold, list failure modes, add adversarial inputs | S02 | Partly covered. Old has adjective to metric only. |
| Source example thresholds: 100% accuracy on structured fields, under 2% hallucination, 99.5% in schema | S02 | Numbers for eval gate stems. Old has no eval threshold numbers. |
| Eval suite gates model swaps, prompt revisions, context strategy changes, and retrieval changes | S02 | Partly covered. Old has the swap gate only. |
| Model-based evals cost API calls, so do not shrink the set to save money | S02 | Cost trade-off trap in eval design stems. |
| Suite must match real input mix and change with every prompt change | S03 | Partly covered. A stale suite passes on old expected outputs. |
| Spot-checks confirm one input and cannot show behavior on unknown inputs | S03 | Spot-check is a distractor for a real eval suite. |
| Example: ten known contracts passed, then unusual clauses failed in production | S03 | Shows why convenient test sets mislead. |
| Code-based items 1, 3, 5, and 7: JSON schema, length under 500 tokens, claim number match, required sections | S04 | Checkpoint answer key for eval type sorting. |
| Model-based items 2, 4, 6, and 8: complex reasoning, emotional complaint, summary importance, brand voice | S04 | Checkpoint answer key for eval type sorting. |
| Rule: one right answer that a function can check means code. Judgment means a model-based eval | S04 | Partly covered. Old has code for binary checks. |
| Four POC gaps hidden in a demo: cost, latency, reliability, and failure modes | S05 | Names what a POC cannot show. |
| Cost model inputs: call volume, token budget per request (input plus expected output), and model tier | S05 | Three drivers for a production cost model. |
| Design latency to p95, the value below which 95% of requests complete | S05 | Median hides the slow tail that breaks SLAs. |
| Token counts have a long tail. An average can miss the cost by a factor of two or three | S05 | Average-based cost answers are the distractor. |
| Caching a long, stable system prompt is the biggest cost and latency lever. Caching live state breaks consistency | S05 | Partly covered. Old has the cache prefix rule only. |
| Retries with exponential backoff for 429, timeouts, and 5xx, placed close to the API call | S05 | Partly covered. Old lists 429 and 5xx, not timeouts or placement. |
| Fallback chains route to another tier or cached response, and should not raise an error to the user | S05 | Old has the refusal fallback only, not the reliability fallback. |
| Circuit breaker trips when a dependency error rate exceeds a threshold, then fails fast during cooldown | S05 | Old says circuit breaker is Not in source. See Contradictions. |
| Circuit breakers sit at the service boundary. Fallbacks sit in the orchestration layer. Retries sit near the API call | S05 | Placement of each control is a stem signal. |
| Test fallback behavior in the eval suite. A control in the wrong layer protects the wrong part | S05 | Named in the source as a rule for reliability controls. |
| Agent failure: unbounded tool use and growing context. Fix with per-turn token budgets, max tool calls, stopping criteria | S05 | Failure mode by architecture. |
| RAG failure: retrieval drifts as documents change without reindexing. Track precision and recall | S05 | Partly covered. Old has stale index fixes. |
| Document pipeline (evaluator-optimizer) fails with no exception path for low-confidence extractions | S05 | Fix: confidence scoring and a human review queue. |
| Orchestrator-workers: a dropped subagent fails silently at synthesis. Use one trace ID and reconcile coverage | S05 | Failure boundary named in the source. |
| Pin model versions in configuration, watch the deprecation page, and keep a version-update runbook | S05 | Partly covered. Old has pinned model ID rule. |
| Post-launch case: raw demo costs were shown without scaling to production volume | S06 | Cost trap. Old has no demo-cost case. |
| Post-launch case: the token mix was assumed uniform, and long documents in the tail used 80% of token spend | S06 | Number for the long-tail cost trap. |
| Post-launch case: a 529 error at peak took the workflow down, with no fallback because failure was never tested | S06 | Three failures stack: volume, token mix, and untested reliability. |
| Calculator scenario: 50,000 requests per month, 5,000-token stable system prompt, 300 input and 400 output tokens | S07 | Numbers for the cost checkpoint. |
| Calculator cost ceiling is $800/month, with a p95 latency target of 3 seconds | S07 | Both targets must hold at once. |
| Calculator controls: model tier, prompt caching on or off, max_tokens cap (default 512), call-volume multiplier (default 1.0x) | S07 | Lever names in the checkpoint. |
| Calculator default readout: Sonnet with caching on gives $720 per month and p95 of 2.5s | S07 | Default numbers in the checkpoint. |
| Checkpoint answer B: turn on prompt caching, because the 5,000-token prompt is read on all 50,000 calls | S07 | Answer key. |
| Opus breaks the $800 ceiling at this volume. A higher max_tokens cap adds cost and latency and meets neither target | S07 | Wrong options in the checkpoint. |
| Two bars for production readiness: output quality checked with evals, and system reliability checked with architecture controls | S08 | Both bars must be met before release. |
| Three feasibility verdicts: feasible as scoped, feasible with constraints, not feasible | S08 | Old sheet has no feasibility verdict set. |
| Feasible with constraints: document each constraint and name the failure mode for each violation | S08 | What a constrained verdict must include. |
| Not feasible: name the disqualifying constraint. Offer the owner a choice if scope reduction changes the verdict | S08 | Required content for a negative verdict. |
| Sizing steps: get volume from the business owner, set token budget, project monthly cost, run sensitivity analysis | S08 | Order of the sizing method. |
| Sensitivity questions: what if call volume doubles, and what if the token tail grows | S08 | Named tests in the sizing method. |
| Scoping steps: requirement to capability list, to architecture sketch with owners, to boundary conditions, to SOW scope | S08 | Order of the scoping method. |
| Four AI properties with feasibility questions: next-token (exact values), knowledge (rare or live), working memory (fits window), steerability (verifiable instructions) | S08 | Partly covered. Old names the four properties only. |
| Working memory is the property most often missed in feasibility checks | S08 | Stated in the source as the most common gap. |
| Design controls by property: generator-verifier and code evals, RAG and tools, chunking, explicit schemas | S08 | Partly covered. Old has no property-to-control map. |
| ROI mapping in four steps: measured baseline, predicted state with human review cost, subtract run cost, state payback period | S08 | Old sheet has no payback step. |
| ROI errors: estimated baseline, assumed full automation, run cost taken from an average | S08 | Three named ROI mistakes. |
| Example: 1,000 conversations per day means 1,000 Claude calls per day, plus any multi-turn continuation calls | S08 | Call count rule for sizing. |
| Scoping case: 800 contracts per day, framework agreements up to 300 pages, results needed in under 30 seconds | S09 | Numbers for the scoping call case. |
| A 1 million token window holds a 300-page contract. A 200k window may need chunking | S09 | Context window decision in the case. |
| 800 requests per day means one request every 108 seconds. Volume is not the limit there | S09 | Latency reasoning in the case. |
| Gather volume, input size, and latency before a feasibility verdict. Capability is the first step, not the last | S09 | Trap: confirm capability first. |
| Checkpoint 1 answer B: feasible as scoped. Input is 10 to 40 pages, 50 per week, within 24 hours, $500/month | S10 | Answer key. |
| Checkpoint 2 answer C: feasible with constraints. Load-bearing constraint is extraction accuracy on a transactional write | S10 | Answer key with $1,000/month ceiling and under 10 seconds. |
| Checkpoint 3 answer A: not feasible as described. Under 2 seconds with current market data is a live-state gap | S10 | Answer key. |
| Human review is a safeguard, not a feasibility constraint. Name the load-bearing constraint instead | S10 | Trap in verdict stems. |
| Compliance decides first. Order: regulation, entry point and route, pattern, then identity, data handling, observability | S11 | Partly covered. Old has governance rules out routes first. |
| Direct API: full control of requests, responses, and errors. You build retries, streaming, tools, and error handling | S11 | Entry point trade-off. |
| SDK (Python and TypeScript): convenience layer with less granular control. SDK upgrades can change behavior | S11 | Entry point trade-off. |
| Claude Code: for a developer working on code. Not for multi-user or customer-facing products | S11 | Entry point limit. |
| Agent SDK: Claude acts across turns inside your product, the SDK runs the loop, and each step has less control | S11 | Entry point trade-off. |
| MCP: connects Claude to existing tools through a standard. The protocol layer makes tool calls harder to debug | S11 | Entry point trade-off. |
| HIPAA-eligible routes: Claude API with signed BAA, AWS Bedrock, and Google Vertex AI | S11 | Old HIPAA readiness cells are n/s for these routes. |
| FedRAMP paths: Claude for Government, AWS Bedrock GovCloud, and Google Vertex Assured Workloads | S11 | Named routes for government workloads. |
| Claude Enterprise on the direct API is not FedRAMP authorized | S11 | Distractor for government stems. |
| EU residency: use a cloud route (Bedrock or Vertex) or Claude API with inference_geo. inference_geo does not pin EU directly | S11 | Partly covered. Old has inference_geo values only. |
| Microsoft Foundry EU data residency is listed as Coming 2026, with no confirmed timeline at publish | S11 | Status note for a residency stem. |
| Privilege preservation depends on contract terms, retention settings, and internal policies | S11 | Attorney-client privilege route rule. |
| Five architecture layers: compliance, identity and SSO, authorization and policy, data handling and PII, observability and audit logging | S11 | Layer order for integration design. |
| Verify identity before the Claude call. Inject the user role into the system prompt from the server | S11 | Partly covered. Old has session ID is not identity. |
| A role claim typed in the user message is not verified and must not set access | S11 | Example: "As a senior manager" is not authorization. |
| Add only needed context, such as department or account ID, not by default | S11 | Data minimization rule. |
| The context window is not a data governance boundary. Reference IDs can route without exposing the full field | S11 | Data handling rule. |
| Request logs: model version, input token count, prompt identifier, output token count, latency, stop reason | S11 | Partly covered. Old has trace spans only. |
| Context and outcome logs: user role, session ID, cache applied or not, and whether downstream accepted the output | S11 | Four log items named in the source. |
| Security teams treat audit trails as the precondition for agents. An unlogged action cannot be allowed | S11 | Named rule for agent deployments. |
| Redact PII before the call. Redacting old logs later is the most expensive fix | S11 | Cost and risk rule for data handling. |
| Separate API keys per tenant give attribution and isolation. A shared key cannot attribute a rate limit breach | S11 | Partly covered. Old has workspace scoping. |
| Least privilege for tools: ask if each tool is essential or only convenient. Remove tools outside scope and record why | S11 | Partly covered. Old has remove unneeded tools. |
| Workload identity federation is authentication, not isolation | S13 | Checkpoint trap for multi-tenant design. |
| Patient case: name, date of birth, SSN, insurance ID, and chief complaint were sent in the user message | S12 | Example for PII in prompt stems. |
| SSN and insurance ID were not needed for the summary. They appeared in plain text in request logs | S12 | Why data must be minimized. |
| Fix: server-side redaction before the call, and a retrieval function that supplies only the fields the task needs | S12 | Answer key for PII stems. |
| Necessity is the filter. If the task does not need a field, do not send it | S12 | Key rule. |
| Problems in the customer service diagram: shared key, premium claim in message, PII in logs, unlogged CRM write, Claude Code backend | S13 | Checkpoint answer key items 1 to 5. |
| Sound items: tenant data isolated at storage, and a server-side authentication layer before the API | S13 | Checkpoint answer key items 6 and 7. |
| Claude Code is built for one developer and code tasks. Customer chat uses the Claude API, client SDK, or Agent SDK | S13 | Entry point rule. |
| A/B hypothesis example: raise task success by at least 5% and do not degrade p95 latency | S14 | Example of a usable hypothesis. |
| Sample size depends on minimum detectable effect, baseline, and confidence. LLM variance means a larger sample | S14 | Partly covered. Old has estimate sample size only. |
| Before naming a winner, ask: is the effect large enough to justify upkeep, and did a secondary metric get worse | S14 | Two reading questions. |
| Example: a prompt change that adds 30% cost may not be a net win | S14 | Trap: significant is not the same as worth shipping. |
| Interaction effects: a change can help typical inputs and hurt rare edge cases. Test period and input mix must line up | S14 | Stated risk in LLM A/B tests. |
| Shadow testing runs the new version on copies of live requests. Users get the current answer. Outputs are scored offline | S14 | Old sheet has no shadow testing. |
| Use live A/B only when small bounded exposure is acceptable and traffic is high enough. Otherwise use shadow testing | S14 | Deployment choice rule. |
| Shadow testing is often the only acceptable route for regulated work | S14 | Regulated-work rule. |
| Four observability questions: what is it doing, how well, when did it change, why did it change | S14 | Partly covered. Old has trace spans only. |
| Metric aggregation: cost per request, latency p50 and p95, task success rate, error rate by type | S14 | Metrics list for observability. |
| Anomaly alert example: cost spike above 150% of the 7-day average | S14 | Threshold number. |
| Three causes of change: model drift (stable inputs changed), data drift (input mix changed), model update effect | S14 | Partly covered. Old has behavior shift with the same model ID. |
| Failure classes: prompt failure (fix prompt), hallucination (ground it), model mismatch (gate swap by eval), orchestrator-workers failure | S14 | Partly covered. Old has symptom table only. |
| Discernment is one of four AI Fluency competencies. Classify each output as acceptable, needs revision, or needs override | S14 | Named competency. Old sheet has no AI Fluency competencies. |
| Map technical metrics to business KPIs at build time: task success to first-contact resolution, latency to handle time | S14 | Translation layer for funders. |
| Aggregate metrics can look healthy while a few requests burn most of the budget. Log per request | S14 | Trap for dashboards. |
| 50-session test: new prompt 68% task success, old 62%. Two weeks later the new version settled at 61% | S15 | Numbers for the false-win case. |
| Three problems in the 50-session test: sample too small, input mix not controlled, primary metric chosen after results | S15 | Named causes of a false win. |
| Zones: z1 small effect and low confidence. z2 small and high. z3 large and high. z4 large and moderate. z5 small and moderate | S16 | Zone map for placement. |
| The large effect with low confidence cell is not used in this exercise | S16 | Stated in the exercise. |
| Answer key: A z1, B z2, C z3, D z4, E z5 | S16 | Scenarios: FAQ wording, medical intake, 30% routing, Sonnet to Haiku, RAG at 200 per day. |
| High stakes raise the confidence needed, even for a small effect | S16 | Trap for small-effect scenarios. |
| Claims brief: respond in a few seconds, stay within per-claim cost, never leak data across claimants, never auto-deny | S17 | Requirements for the five-dimension exercise. |
| Dimension 1 field extraction and dimension 2 latency are code-based evals. Latency uses p95 | S17 | Answer key. |
| Dimension 3 safety: code checks the deny action, and an LLM judge checks summary faithfulness | S17 | Mixed-method answer key. |
| Dimension 4 cross-claimant leakage is code-based. Dimension 5 per-claim spend is code-based | S17 | Answer key. |
| Knowledge assistant brief: 600 staff, 12,000 documents of 5 to 80 pages, 800 requests per day, $3,000/month | S18 | Numbers for the cumulative case. |
| Knowledge assistant p95 target is under 8 seconds, and the identity system is existing SSO | S18 | Numbers for the cumulative case. |
| Decision 1 eval: code checks citation schema, judge checks draft relevance, golden set from past RFPs with redacted client names | S18 | Answer key. |
| Decision 2 volume: 24,000 requests per month, about 5,200 input and 600 output tokens. Fallback from Sonnet to Haiku for spikes | S18 | Answer key with volume math. |
| Decision 2 key failure: retrieval quality drift as documents are added | S18 | Answer key. |
| Decision 3 verdict: feasible with constraints. Boundary condition is retrieval index coverage and freshness | S18 | Answer key. |
| Corpus is about 175 million tokens. Average document is about 14,600 tokens. An 80-page document is about 29,000 tokens | S18 | Sizing numbers for the case. |
| Decision 4: Okta token verified on the server, server injects role and document sets, client names anonymized before the context window | S18 | Answer key for identity and confidentiality. |
| Decision 4 logs: model version, input tokens with cache hit or miss, retrieval precision, output tokens, user role, session ID | S18 | Answer key. |
| Decision 5 hypothesis: consultant acceptance from 70% to at least 75%, p95 at or under 8 seconds, cost up at most 10% | S18 | Answer key. |
| Decision 5 sample: about 1,500 sessions per group, about 4 days at 800 per day split evenly, 80% power, 5% significance | S18 | Answer key with sample math. |
| Control the input mix by document length and number of retrieved sources, and segment by RFP type | S18 | Answer key for input control. |
| Recap rule: name the primary metric and the sample size before any experiment | S19 | Partly covered. Old has one primary metric, with no sample size rule. |
| BAA: HIPAA contract with a vendor that handles PHI. BAA coverage depends on the exact configuration | Glossary | Needed for PHI route stems. |
| PHI is identifiable health information under HIPAA. Third parties that handle it need a BAA | Glossary | Definition. |
| DPA: contract that sets how personal data is handled for the controller | Glossary | Definition. |
| GDPR fines can reach 4% of global annual turnover | Glossary | Number for GDPR stems. |
| Generator-verifier loop: a second check on model output before use, by code or a second model call | Glossary | Partly covered. Old names the pattern only. |
| Exponential backoff: retry waits grow after each failure, often doubling | Glossary | Retry definition. |

## M3 Responsible AI Safety and Risk

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Module has five goals: training versus your layer, guardrail placement, unequal outcomes, review routing, and compliance control mapping | S01 | Scope of the module. Old has no goal list. |
| Anthropic trains Claude against a constitution. The latest published version is from January 2026 | S02 | Old sheet names no constitution. |
| Constitution priority order: be broadly safe, be ethical, comply with guidelines, be genuinely helpful | S02 | Named list. Weighed together, not applied as a strict sequence. |
| Trained behavior reduces broad harm for every request. It cannot know partner policy, data rules, or authorization model | S02 | Partly covered. Old says prompts are guidance, not a security control. |
| System-prompt instruction covers role, tone, and stated constraints. Adversarial input can talk Claude out of it | S02 | Prompt is guidance, not enforcement. |
| Runtime screening covers disallowed input and output content. It does not govern actions with side effects | S02 | Layer blind spot. |
| Authorization covers whether a side-effect action is allowed for this caller. It does not cover content quality or fairness | S02 | Layer blind spot. |
| Example: partner policy blocked cross-unit records. Claude refused harmful prompts, then answered a normal-looking request for a forbidden record | S03 | Trained refusals do not enforce deployment rules. |
| Answer key: A (refusing weapon synthesis) and C (declining hateful content) are Claude's trained behavior | S04 | Answer key for responsibility sort. |
| Answer key: B (no other tenant data), D (blocking off-script advice), and E (refund sign-off) are application layer | S04 | Answer key for responsibility sort. |
| Five LLM risk categories: direct prompt injection, indirect prompt injection, token budget exhaustion, tool and action abuse, data exposure | S05 | Named list. Old sheet has no risk category list. |
| Five entry points to walk: user input, retrieved content, tool outputs, model output, and logs | S05 | Attack path list. |
| Risk assessment fields: category, affected component, likelihood and impact judgment, mitigation with owner and evidence artifact | S05 | Four fields of the security deliverable. |
| The reviewer signs off on the risk assessment, which the source calls the security deliverable | S05 | Named artifact. |
| Support agent risks: indirect injection through the knowledge base, refund tool abuse, token exhaustion on large documents, log data exposure | S06 | Answer key with four risks. |
| Mitigation for indirect injection: treat retrieved text as untrusted and screen content inputs, not only user input | S06 | Answer key. |
| Mitigation for refund abuse: run an authorization check before the refund tool, not based on model output | S06 | Answer key. |
| Mitigation for log exposure: redact sensitive fields on the server before anything is logged | S06 | Answer key. |
| Mitigation for large documents: chunk them, set input limits, and monitor the budget so work is not cut short silently | S06 | Answer key. |
| Three decision points: input screening (should it reach the model), output screening (safe to return), tool-call authorization (may this action run) | S07 | Partly covered. Old lists the three stack layers. |
| Input screening is model-based for ambiguous intent or injection patterns, and deterministic for blocklists, regex, length, or format | S07 | Check type rule. |
| Output screening is model-based for toxicity or policy, and deterministic for known strings, forbidden fields, or schema violations | S07 | Check type rule. |
| Tool-call authorization is almost always deterministic, using an allowlist, identity checks, and scope validation | S07 | Check type rule. |
| Authorization must be deterministic so the decision is auditable, provable, and replayable | S07 | Reason for the check type. |
| Chain controls in series. Name what each control misses, and cover each gap with a different control | S07 | Layering rule. |
| Retrieved content and tool outputs are a second injection vector. Screen them with the same classifier used for user input | S07 | Partly covered. Old has third-party text in tool_result blocks. |
| Refusal on the API: stop_reason is "refusal", and stop_details carries a policy category and an explanation | S07 | Partly covered. Old has stop_details.category only. |
| stop_details is available since Claude Opus 4.7. Both fields are null if no named category fits | S07 | Version and null rule. |
| Refusal categories listed in the source: cyber, bio, frontier_llm, reasoning_extraction. Re-check at publish time | S07 | Named category list. |
| The handler must tolerate a missing stop_details object and fall back to generic handling | S07 | Handler rule. |
| After a refusal, reset the conversation context. Remove or rephrase the triggering turn, or clear the history | S07 | Old says fallback, not a blind resend. Reset context is not in the old sheet. |
| Fail open passes traffic through unscreened. Fail closed blocks until the control is healthy. You choose the direction in advance | S07 | Partly covered. Old has fail closed only. |
| Anthropic's built-in model safety controls are not operator-configurable and do not fail open | S07 | Old sheet does not state this. |
| A skill is reusable code plus instructions. It is a supply-chain risk that input filters may not see | S07 | Old sheet has no skill supply-chain rule. |
| Audit a skill bundle before use. Look for anomalous calls and out-of-scope operations | S07 | Audit rule. |
| Anomalous calls: network requests, shell execution, file-system access, credential reads | S07 | Named list. |
| Every skill audit ends with one verdict: approve, reject, or remediate | S07 | Named verdicts. |
| Run skills with least privilege in a sandbox. Use only a vetted internal registry, verified publishers, or signed releases | S07 | Supply-chain rule. |
| Do not assume the platform screens skills for you. Read what automated vetting actually covers | S07 | Trap. |
| A judge model on output roughly doubles the model cost for that turn | S07 | Cost trade-off of output screening. |
| Refund example: no input screening, model emits issue_refund, tool runs, refund is issued, then the output filter passes the text | S08 | Example for single output filter trap. |
| Three places could have stopped the refund: input screening, authorization before the tool, output filtering. The system had only the last | S08 | Answer for the trap. |
| Control A (jailbreak screen) goes to input model-based. Control B (banned term blocklist) goes to input deterministic | S09 | Answer key for control grid. |
| Control C (toxicity judge on response) goes to output model-based. Control D (refund authorization check) goes to action deterministic | S09 | Answer key for control grid. |
| The two empty grid cells are output screening deterministic and action authorization model-based | S09 | Grid structure. |
| Right placement with the wrong check type is a partial answer in the source | S09 | Scoring note for the grid. |
| Unequal outcomes enter at four points: retrieval corpus, prompt framing, few-shot examples, downstream routing | S10 | Four injection points named in the source. Old has none. |
| Three explanation audiences: affected user (actionable reasons), regulator (consistency evidence), build team (full trace) | S10 | Named audiences. |
| The regulator needs a durable, queryable record of inputs, outputs, and decision path | S10 | Record requirement. |
| Decision log captures inputs, retrieved context, model output, and every routing step | S10 | Logging contents. |
| Fairness checklist for a credit system: instrument each entry point, give adverse-decision reasons, query comparable cases, pull full traces. Any no is a design gap | S10 | Checklist from the source. |
| Post-incident case: the model passed fairness evals, but skew came from the team's own retrieval corpus, and logs were too thin to prove it | S11 | Vendor tests do not cover your corpus or routing. |
| Decision-log gaps (items 1 to 4): routing step with no log, retrieval context not captured, output without inputs, aggregate view with no subgroup breakdown | S12 | Answer key for gap items. |
| Adequate items (5 and 6): inputs, outputs, and routing logged and tied to a session ID, queryable per decision and kept 90 days | S12 | Answer key for adequate items. |
| Route a decision to a person when it is low confidence and either irreversible or high cost | S13 | Partly covered. Old grid uses OR. See Contradictions. |
| Confidence estimates the chance of error. Reversibility and cost of a wrong decision set the stakes | S13 | Confidence does not change stakes. |
| Pre-action approval: the action waits for a person. It adds latency, needs a reviewer, and does not scale to high volume | S13 | Placement trade-off. |
| Post-action audit: the action runs at once and a person reviews later. A wrong action has already taken effect | S13 | Placement trade-off. |
| Post-action audit suits only reversible, lower-cost decisions | S13 | Limit on post-action review. See Contradictions. |
| Sampled review: a fraction is reviewed, and bad decisions can slip through unsampled. It monitors the system | S13 | Placement trade-off. |
| The reviewer must see the inputs, the model output, and the reason the item was flagged | S13 | Reviewer view rule. |
| Consent fatigue: reviewers approve so often that they stop reviewing. Plan-level review in Claude Code came from this pattern | S13 | Named term and pattern. |
| Diligence is one of four AI Fluency competencies. It means keeping human accountability checkpoints in place | S13 | Named competency. |
| Routing everything produced a queue of 400 items, with output only and no inputs or flag reason | S14 | Example of rubber-stamp review. |
| Two stacked failures: volume overwhelms reviewers, and missing context. Fixing only one leaves review weak | S14 | Trap for review design. |
| Correct rule B: route low-confidence AND irreversible or high-cost cases to pre-action review. Let the rest through | S15 | Answer key. |
| Rule A routes by volume. Rule C routes by confidence alone and lets irreversible, high-cost decisions through. Rule D floods the queue | S15 | Wrong options in the checkpoint. |
| Each obligation needs a technical control, a named owner, and an evidence artifact | S16 | Partly covered. Old has control, owner, and evidence at one line. |
| HIPAA control: a HIPAA-ready Enterprise plan or first-party API under a signed BAA, with HIPAA compliance enabled. Owner: security lead | S16 | Control row in the register. |
| HIPAA evidence: the signed BAA, the admin setting showing HIPAA compliance enabled, and the eligible-feature list | S16 | Evidence artifacts a reviewer accepts. |
| FedRAMP control: an Anthropic-documented authorized route at the required impact level. Evidence: authorization record. Owner: platform owner | S16 | Control row in the register. |
| Data residency control: regional processing and storage, with logs, caches, monitoring, and retention in the boundary. Owner: data owner | S16 | Control row in the register. |
| Decision reconstruction control: decision logging, retained and queryable. Evidence: a sample reconstruction of one decision. Owner: architect | S16 | Control row in the register. |
| Training use and retention are two separate claims. Do not merge them into one | S16 | Partly covered. Old says retained data is not used for training, with no two-claim rule. |
| A reviewer accepts a signed agreement, a configuration screen, an authorization record, or a returned log query | S16 | Evidence rule. |
| A design document with a control but no owner and no evidence is not accepted | S16 | Evidence rule. |
| Residency control was right on paper. A later logging change wrote metadata to a second region, and no artifact tracked it | S17 | Example for compliant route trap. |
| Only a living artifact catches a control that becomes false in production | S17 | Why evidence must be current. |
| Checkpoint answer A: HIPAA-ready plan or first-party API under a signed BAA. The signed agreement plus enabled configuration is the artifact | S18 | Answer key. |
| Option B has the right control with a weak reason, because an instruction is not evidence. Option C does not evidence the agreement | S18 | Wrong options. |
| Benefits assistant brief: FedRAMP at the agency's impact level, and a denied applicant gets the specific reason | S19 | Brief for the cumulative task. |
| High-stakes case: applicant near the threshold with incomplete documents. A wrong denial removes benefits | S19 | Brief for the cumulative task. |
| Five decisions in order: boundary, runtime controls, fairness and transparency, review routing, control register | S19 | Order of the cumulative task. |
| Step 1: eligibility rules belong in the application layer, since trained behavior never saw this program's rules | S19 | Answer key. |
| Step 4: send a low-confidence, hard-to-reverse denial to pre-action approval. Key the rule to stakes, not volume | S19 | Answer key. |
| Fail open versus fail closed, and training-time alignment versus inference-time control, are the two confusable pairs | S20 | Glossary pairs. |
| FedRAMP classification levels named in the source: low, moderate, or high | Glossary | Level set. |
| GDPR covers collecting, processing, storing, and transferring personal data | Glossary | Definition. |
| HIPAA requires a BAA when a vendor processes protected health data. Without it, that handling is non-compliant | Glossary | Partly covered. Old has no BAA rule. |
| Control register maps each obligation to a control, an owner, and an evidence artifact | Glossary | Named artifact. |
| Judge model scores another model's output and can be evaded by clever phrasing | Glossary | Limit of model-based checks. |

## M4 Stakeholder Engagement Lifecycle and GTM

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Lifecycle goal 4, the partner go-to-market motion, is not tested by the Architect exam | S01 | Scope rule. Old sheet does not state it. |
| Discovery has three steps: listen, translate, write down | S02 | Named method. |
| Four discovery questions: what the system must do, must not do, must cost, and must prove | S02 | Named categories. Old has none. |
| Translation table has one row per item: stakeholder says, hidden constraint, architecture decision, assumption to confirm | S02 | Named table format. |
| Example: "feel smooth" hides a latency budget and a safe failure state. Write a p95 target and confirm what smooth means | S02 | Worked translation. |
| Example: "read the form and route it" means Claude extracts and the rule engine routes, with the owner confirmed | S02 | Worked translation. |
| Example: "clinicians will review anyway" means a licensed human must authorize output, a mandatory checkpoint | S02 | Worked translation. |
| Hospital case: nurse dictation design was proposed early. Compliance review then found a clinician gate, PHI, and two retention regimes | S03 | Case for the design-session trap. |
| Do not propose a design until the four discovery questions are finished | S03 | Sequencing rule. |
| Checkpoint answer: item 4, sixty-day transcript retention for analytics, is the undocumented assumption | S04 | Answer key. |
| Item 4 has no stakeholder source. Ask the retention question, or label it an assumption with an owner to confirm | S04 | Answer rule. |
| Item 2, a two-second budget, traces to "It has to feel instant to the user" | S04 | Answer key. Looks like an odd one out but is sourced. |
| Tradeoff frame asks four questions: what we gain, what we give up, what if we reverse it later, what it does to compliance | S05 | Partly covered. Old has cost, risk, and reversal in one ADD line. |
| Present a package with options, criteria, recommendation, and remaining risks, not a single verdict | S05 | Presentation rule. |
| Larger context window versus retrieval: gain simplicity, but pay more per call and see slower responses at volume | S05 | Worked tradeoff. |
| Partner Track (not tested): demo design has four decisions: scenario selection, limit placement, sales collaboration, data preparation | S05 | Named list. Not tested by the Architect exam. |
| Partner Track (not tested): buyer objections are capability, governance and compliance, or design choice | S05 | Named list. Not tested by the Architect exam. |
| Partner Track (not tested): joint scoping needs requirements and constraints, a pattern with tradeoffs, and open questions for Applied AI | S05 | Named list. Not tested by the Architect exam. |
| Name one or two limits early. Ask what the limit is, why it exists, and what happens if the use case goes beyond it | S05 | Partly covered. Old has none of the three questions. |
| Case: the CTO approved about four cents per interaction. The production invoice six weeks later showed the higher cost | S06 | Reversal cost was never stated. |
| The CTO wrote: "I approved a direction, not a number." | S06 | Quote for informed approval. |
| Insurer case: adjuster replies under state insurance regulation, with an audit-trail obligation and steady high volume | S07 | Brief for the checkpoint. |
| Checkpoint answer A: recommend logging built in, with a full audit trail, a quality gate, and a small latency cost | S07 | Answer key. |
| Option C has no logging and no human gate, so it breaks the stated constraints | S07 | Wrong option. |
| Checkpoint part 2 answer: option B is missing its reversal cost | S07 | Answer key. |
| Feedback loop steps: signals, triage, decide, act, review | S08 | Partly covered. Old uses a different chain: threshold, error budget, review trigger, owner. |
| An SLA answers three questions: what is measured, what counts as a breach, what happens after a breach | S08 | Partly covered. Old has SLA review triggers. |
| Thresholds trace to a source: latency to user experience, availability to business criticality, quality to eval results | S08 | Rule for setting thresholds. |
| Production volume can run one to two orders of magnitude above the pilot. Forecast consumption early | S08 | Cost surprise after launch. |
| Spend controls named in the source: caching, model tiering, and budget alerts | S08 | Named controls. |
| Governance row for output quality: score crosses threshold, diagnose drift. A periodic output audit runs regardless of score | S08 | Regulated checkpoint rule. |
| Governance row for latency p95: crosses budget from user experience needs. Investigate, or escalate if the budget is wrong | S08 | Governance row. |
| Governance row for cost per interaction: crosses agreed budget envelope. Identify the driver and bring a tradeoff to stakeholder | S08 | Governance row. |
| Governance row for data residency: scheduled confirmation, record the posture, flag drift right away | S08 | Governance row. |
| Regulated deployments need scheduled reviews, and the governance table must exist before launch | S08 | Rule for regulated work. |
| Ninety-day window: drift in weeks 4 to 7 with no alert. Architect review trigger by week 5 | S09 | Case timeline. |
| Quarterly review in week 12 found the drift. A working loop would have caught it seven weeks earlier | S09 | Case timeline. |
| A slow drift can cross no error threshold, so no alert fires. A trend trigger is needed in the governance table | S09 | Why observability alone fails. |
| Four triage buckets: internal monitoring, architect review, stakeholder review, noise | S10 | Named buckets. |
| Escalate only when a threshold someone agreed to is crossed, a decision someone owns changes, or a schedule fires | S10 | Escalation rule. |
| Answer key: 1 internal monitoring, 2 architect review, 3 stakeholder review, 4 noise, 5 stakeholder review | S10 | Answer key. |
| Answer key: 6 noise, 7 stakeholder review, 8 internal monitoring, 9 noise | S10 | Answer key. |
| The triage checkpoint passes at 8 or more correct out of 9 signals | S10 | Pass mark. |
| Three handoff readers: inheriting engineer, compliance reviewer, returning Architect | S11 | Named readers. |
| The inheriting engineer needs rejected alternatives and why each was rejected | S11 | Reader need. |
| The compliance reviewer needs each obligation, its control, its owner, and its evidence | S11 | Reader need. |
| The returning Architect needs dated decisions, labeled assumptions, and open items with owners | S11 | Reader need. |
| Six documentation fields: decision, rejected alternatives, tradeoff named, owner, evidence artifact, audit-ready status | S11 | Partly covered. Old has six fields, but not audit-ready status. |
| Completeness test: can a competent Architect who was not present make a safe change? If not, the document is incomplete | S11 | Named test. |
| Financial-services case: context strategy chosen for in-region data. The Architect left in week twelve. The successor switched strategy and broke residency | S12 | Case for rationale-loss trap. |
| A diagram shows what the system is. Only a decision log with rationale shows why | S12 | Named rule. |
| Plane axes: left is handoff recipient to compliance reviewer, top is intention, bottom is evidence | S13 | Plane structure. |
| Architecture diagram, decision log with rationale, and assumption register belong to handoff intention | S13 | Answer key. |
| Control register with evidence links and test-result summary belong to compliance evidence | S13 | Answer key. |
| Deployment runbook belongs to handoff evidence. The source gives no full reason for this placement | S13 | Answer key with a source gap. |
| Direct Anthropic API is the default unless a procurement or residency rule points elsewhere | S14 | Entry point rule. |
| AWS Bedrock and GCP Vertex AI are region-configurable and may lag the direct API on features | S14 | Entry point trade-off. |
| Microsoft Foundry: hosted-on-Azure models run inference in the partner's Azure environment (GA). Hosted-on-Anthropic models route to Anthropic infrastructure | S14 | Conflicts with old processor row. See Contradictions. |
| Verify residency and coverage per route. Do not assume from the platform name | S14 | Route check rule. |
| Defaulting to a global endpoint is the common pattern that breaks a residency requirement | S14 | Stated trap. Old sheet does not say this. |
| Entry-point responsibility map: which entry point owns which task, and why. Write it before integration code | S14 | Partly covered. Old has entry point selection only. |
| Outcome document has six fields: use case with scope boundary, metric before, metric after, control in place, measurement owner, reuse potential | S14 | Partly covered. Old has none of the six fields. |
| The reuse potential field is Partner Track content | S14 | Partner Track. Not tested by the Architect exam. |
| Sponsor numbers: 40,000 requests per month, sub-two-second average latency, error rate under half a percent. None are business outcomes | S15 | Example of a metrics-only document. |
| Outcome document needs a before business metric, an after business metric, and an auditable control | S15 | Required fields. |
| Strict obligation: outcome fields are control in place (auditable) and measurement owner | S16 | Calculator rule. |
| Other obligations: outcome fields are metric before and metric after | S16 | Calculator rule. |
| Governing criterion: residency for a strict obligation, procurement fit for a moderate one, latency or cost when there is no obligation | S16 | Decision order rule. |
| AWS, strict, compliance-sensitive: AWS Bedrock configured for explicit in-region execution, with Direct API secondary for non-regulated tasks | S16 | Answer key row. |
| Cloud mapping: AWS gives AWS Bedrock, GCP gives GCP Vertex AI, Microsoft Foundry gives its route (verify residency), Direct gives Direct API | S16 | Calculator rule. |
| Verify the specific compliance requirement against the Bedrock configuration in use, such as HIPAA BAA or data sovereignty | S16 | Verification step. |
| Healthcare brief: nurses dictate, the assistant drafts the note, a licensed clinician authorizes every note, the partner is AWS-standardized | S17 | Brief for the cumulative task. |
| Decision 1: the must-prove constraint is the health-privacy obligation with an audit-trail requirement. Latency is not the governing constraint | S17 | Answer key. |
| Decision 1 row: every clinician-reviewed note has an auditable record traceable to the interaction. Scope is confirmed with compliance | S17 | Answer key. |
| Decision 2: trimming logging for latency has three elements. Gain is faster response. Give up is audit detail. Reversal needs an interaction-layer redesign | S17 | Answer key. |
| Decision 3: quarterly output audit by calendar, owner compliance lead, stakeholder review, audit record to the compliance officer | S17 | Answer key. A scheduled audit fires whatever the metrics show. |
| Decision 4: the successor must keep in-region Bedrock execution. Rejected alternative is the global Bedrock endpoint | S17 | Answer key. |
| Decision 5: primary AWS Bedrock in-region, secondary Direct API for non-regulated back-end tasks, and the region set explicitly in the client | S17 | Answer key. |
| Decision 6: before and after clinical note time from dictation to clinician-authorized note. Control: timestamped clinician-authorization log | S17 | Answer key. |
| Decision 7: the gate artifact is the outcome document. The gate is not met at week four because the after metric needs more runtime | S17 | Answer key. |
| Recap takeaway 02 includes Partner Track content, which the source says is not tested by the Architect exam | S18 | Partly covered. Old has no Partner Track label. |
| Requirement versus assumption: a requirement traces to a statement. An assumption does not | Glossary | Named term. |
| Reversal cost: the cost of undoing a decision after the system is built around it | Glossary | Named term. |
| Joint scoping: a working session with the Anthropic Applied AI team | Glossary | Named term. |

## M5 Team Enablement and Operational Productivity

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Module order: set up the environment, shared assets, and spend. Then raise the daily workflow. Then keep the system healthy | S01 | Partly covered. Old has the module topics only. |
| Three objectives: configure Claude tooling for teams, improve developer workflows and define review discipline, support debugging by linking symptoms to causes | S01 | Named objectives. |
| Four team-setup decisions: environment, rollout, Skills distribution, and spend guardrails set before the first bill | S02 | Partly covered. Old has Skills distribution only. |
| Team environment baseline for Claude Code: shared CLAUDE.md, agreed tools and MCP servers, and one permission posture | S02 | Named baseline parts. |
| Rollout pattern: one champion per department first, then seed adoption in batches | S02 | Named rollout pattern. Old has no champion rule. |
| Champion absorbs early friction, builds local examples, and becomes first line of support | S02 | Named role. |
| Example: a 200-person engineering org, four departments, two weeks for each champion to convert a real workflow | S02 | Worked example numbers. |
| Example: each champion runs a 45-minute session with five peers. A single mass email causes confusion | S02 | Worked example numbers. |
| Org-provisioned Skill path is Organization settings > Skills, and it reaches everyone in the organization | S02 | Product path for the mechanism. |
| Org-provisioned Skill: users can toggle it off but not remove it, with no version pinning and no native rollback | S02 | Trap for procedures that need rollback. |
| Org-provisioned Skill updates need a manual re-upload | S02 | Governance limit. |
| Plugin: group targeting, with install preferences of required, installed-by-default, available, or not available | S02 | Named install preferences. |
| Plugin updates are version controlled from a connected repo. A plugin bundles one or more Skills | S02 | Governed rollout rule. |
| Claude Code project Skill lives in .claude/skills/, versions with the repo, and is scoped to the projects that carry it | S02 | Partly covered. Old has project skills in .claude/skills. |
| API Skill runs in the Messages API container, supports explicit version pinning, and is machine to machine | S02 | Mechanism for partner products. |
| Server-managed Claude Code settings are a separate channel, not a Skills path. They refresh on an hourly polling cycle | S02 | Trap. See Contradictions. |
| Spend posture: model defaults, allowlists and restrictions, effort guidance, spend caps, rate caps, and per-user caps | S02 | Partly covered. Old has spend limits by workspace. |
| Unmanaged model choice repeats for every member and request. Reconciling forty drifted configurations costs more than setup | S02 | Cost argument for setup. |
| The biggest failure is a shared asset with no versioning or rollback, so one bad change reaches the whole team | S02 | Named main risk. |
| Two questions pick a Skills mechanism: who must reach the asset, and who must update or revoke it | S03 | Decision method. |
| Checkpoint A answer: a compliance-review procedure that needs central updates and rollback is a plugin distributed to relevant groups | S03 | Answer key. |
| Checkpoint B answer: a capability every member needs, with no versioning needed, is an org-provisioned Skill | S03 | Answer key. |
| Checkpoint C answer: a convention shared on every project of one team is a Claude Code project Skill | S03 | Answer key. |
| Checkpoint D answer: a capability that partner products call in code is an API Skill (Messages API container) | S03 | Answer key. |
| Three workflow steps: put Claude in the existing workflow, turn conventions into Skills and project configuration, require a verification checklist | S04 | Named steps. |
| Access is not adoption. AI flags are input, not a verdict | S04 | Two exam ideas named in the screen. |
| Workflow stages: writing code (correctness and security review), reviewing code (human judgment), debugging (verify against evidence) | S04 | Stage-by-stage discipline. |
| Lumpy adoption: a few developers use AI heavily while the rest barely touch it | S04 | Named failure mode. |
| Stalling at basic chat: the team uses Claude as a question box and never reaches tool use, repo-aware help, or Skills | S04 | Named failure mode. |
| Diligence is one of four AI Fluency competencies. It means taking responsibility for what we do with AI and how we do it | S04 | Named competency. |
| Subtle failure: engineers accept output they no longer understand, because it looks right and passes a check | S04 | Judgment erosion. |
| Verification checklist covers correctness, security, maintainability, and human understanding | S04 | Four named dimensions. |
| Automatic checks such as regression tests and eval sets run on every change to prove what the checklist says | S04 | Partly covered. Old says re-run evals after each step. |
| Correctness check: tests exist and pass, and behavior matches the requirement, including edge cases | S05 | Model check for correctness. |
| Security check: no secrets in code, inputs validated, tools and external calls use least-privilege access | S05 | Model check for security. |
| Maintainability check: code reads clearly, follows conventions, and has no unexplained complexity | S05 | Model check for maintainability. |
| Human understanding check: the submitter can explain what the code does and why, including inputs not explicitly tested | S05 | Model check for understanding. |
| Support is translation: link a live symptom to its architecture cause, take the first action, then save the path in a runbook | S06 | Partly covered. Old has diagnosis table. |
| Symptom: quality degraded gradually with no code change. Cause: model or prompt change, or retrieval drift. First action: compare with the eval set | S06 | Symptom row. |
| Symptom: latency spiked. Cause: context grew, a tool got slow, or a cache stopped hitting. First action: find the slowest span in traces | S06 | Symptom row. |
| Symptom: intermittent tool failures. Cause: authorization, rate limits, or an unhandled error path. First action: trace one failed call end to end | S06 | Symptom row. |
| Symptom: cost rose without usage change. Cause: model tier crept up or caching regressed. First action: check per-request tier and cache hit rate | S06 | Symptom row. |
| A runbook captures symptom-to-cause-to-action paths that let the team resolve recurring issues | S06 | Named artifact. |
| An escalation path says who handles what, and when an issue leaves the team | S06 | Named artifact. |
| Teach the symptom-to-cause path and add a runbook entry, rather than only fixing the incident | S06 | Support rule. |
| Quiz pass mark: four of five questions correct | S07 | Pass rule. |
| Quiz Q1 answer B: one champion per department first, then batches. Giving the strongest model to everyone is wrong | S07 | Answer key. |
| Quiz Q2 answer B: an organization-managed plugin with group targeting, versioned updates, and rollback | S07 | Answer key. |
| Quiz Q3 answer C: a verification checklist with a security dimension was missing. A linter catches known patterns only | S07 | Answer key. |
| Quiz Q4 answer B: hold the change until the author can explain the behavior and its rationale. Green tests are not understanding | S07 | Answer key. |
| Quiz Q5 answer B: check for a model or prompt change, or retrieval drift as the corpus grew. A bigger tier does not fix drift | S07 | Answer key. |
| Four recap ideas: setup is a shared baseline, champions then batches, the author must explain shipped work, support links symptoms to causes | S08 | Named recap. |
| Module 5 has three checkpoints: S03, S05, and S07 | CERT | Count of checkpoints. |

## Contradictions

| Old sheet says | Skilljar says | Screen | Trust |
|---|---|---|---|
| Low confidence or irreversible or costly: person before action. High confidence and reversible: sample after action. | Route to a person only when low confidence AND (irreversible or high-cost). Confident, reversible, low-cost decisions go through. | M3 S13, S15 | Skilljar. The old row is marked inf. It uses OR where the course uses AND. |
| Low confidence or high cost of error, reversible: review after, with tested undo (review grid) | Post-action audit suits only reversible, lower-cost decisions. High-cost reversible cases are not covered by post-action review alone. | M3 S13 | Skilljar. The grid row is marked inf. Re-check the grid. |
| Circuit breaker: Not in source (inf added) | Circuit breaker trips when the error rate on a dependency exceeds a threshold, then fails fast during cooldown. | M2 S05, Glossary | Skilljar. It defines the term explicitly. |
| Skills distribution in source: commit .claude/skills/ or deploy managed files | Server-managed Claude Code settings are a separate channel and not a Skills distribution path. | M5 S02 | Skilljar. The phrase managed files in the old sheet is ambiguous. |
| Inference data processor for Microsoft Foundry is Anthropic | Hosted-on-Azure models run inference in the partner's Azure environment (GA). Hosted-on-Anthropic models route to Anthropic infrastructure. | M4 S14 | Unresolved. The sources conflict. Check Microsoft Foundry docs before relying on either. |
| Cache read rate for Sonnet 5.5 is 0.05x the base input price | Cache reads are charged at 10% of the standard input rate in the source example. The example names no model. | M2 S05 | Old sheet, from the pricing table. Verify the Sonnet 5.5 rate on the pricing page. |
| The docs state that Claude is inherently resilient to prompt injection | Retrieved content and tool outputs are a second injection vector. Screen them and gate tools in code. | M3 S07 | Tension, not a direct conflict. Use the Skilljar design rule. Do not rely on model resilience. |

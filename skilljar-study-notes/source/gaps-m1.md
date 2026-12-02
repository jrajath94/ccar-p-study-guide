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

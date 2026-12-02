# CCAR-P final cheatsheet: validation report

Reader: Rajju. Use: confirm that the printed sheet covers the exam before the December 3, 2026 exam.

## Result

- All 38 objectives in exam guide v1.1 map to a section. 9 sections got an added line to match the guide wording.
- All 24 learning objectives of the 5 Skilljar prep modules map to a section. 4 topics have detail that is Not in source.
- All 42 units, 110 components, 122 stem patterns, and 579 unique key facts (626 before duplicates were removed) are in the sheet.
- 19 ambiguous points have a written resolution (sheet page 34).
- Text check: no em dash, no en dash, no semicolon, no banned word in the PDF text.
- PDF metadata: Author set to "Author". Title, Creator, Producer blank. Clear metadata again locally before you share a file.

## Which exam version applies

| Exam date | Guide | Applies to you |
|---|---|---|
| Through December 6, 2026 | v1.1, effective November 2026 | Yes |
| December 7, 2026 or later | Updated guide | No |

## Coverage 1: exam guide v1.1 objectives

| ID | Objective | Sheet page | Status |
|---|---|---|---|
| D1.1 | Translate business problems into Claude-based AI solutions | 11 | Covered |
| D1.2 | Design end-to-end architectures (input, processing, output, feedback loops) | 11 | Covered. Feedback loop line added (Inf) |
| D1.3 | Select appropriate architectural patterns (workflow, agentic, augmented LLM) | 11 | Covered. Guide pattern names added |
| D1.4 | Design multi-agent systems and orchestration strategies | 12 | Covered |
| D1.5 | Apply decomposition techniques for complex problem solving | 12 | Covered |
| D1.6 | Align solutions to business value pillars (efficiency, transformation, productivity, cost, performance SLAs) | 13 | Covered. Value pillars added |
| D2.1 | Select appropriate Claude models based on trade-offs | 14 | Covered |
| D2.2 | Design system prompts, templates, and guardrails | 14 | Covered |
| D2.3 | Apply prompt engineering techniques (zero-shot, few-shot, chain-of-thought) | 15 | Covered. Zero-shot to chain-of-thought ladder added |
| D2.4 | Optimize context windows and manage token usage | 15 | Covered |
| D2.5 | Implement prompt reuse strategies (caching, modular prompts, Skills) | 16 | Covered. Modular prompts and Skills linked to D3.8 |
| D3.1 | Evaluate tool/agent configuration for capability bloat | 17 | Covered |
| D3.2 | Analyze authentication and authorization requirements to identify security gaps | 17 | Covered |
| D3.3 | Evaluate accuracy-latency trade-offs and justify configuration decisions | 18 | Covered |
| D3.4 | Analyze observability challenges and select monitoring strategies at scale | 18 | Covered |
| D3.5 | Design a RAG pipeline with appropriate chunking and indexing strategies | 19 | Covered |
| D3.6 | Apply retrieval strategies matched to data shape and query pattern | 19 | Covered |
| D3.7 | Evaluate connection protocols and select the appropriate integration mechanism (MCP, API/CLI, agent-to-agent) | 20 | Covered. Agent-to-agent: Not in source. Inference line added |
| D3.8 | Evaluate progressive discovery vs. monolithic context strategy | 20 | Covered |
| D4.1 | Define evaluation metrics (accuracy, latency, cost, safety, security) | 22 | Covered |
| D4.2 | Design evaluation datasets and test frameworks using mixed methodologies | 22 | Covered |
| D4.3 | Conduct A/B testing and iterative improvements | 22 | Covered |
| D4.4 | Diagnose system issues (prompt failure, hallucinations, model mismatch) | 23 | Covered. Model mismatch line added (Inf) |
| D4.5 | Optimize token usage, latency, and cost-performance trade-offs | 23 | Covered |
| D4.6 | Monitor system performance using logging and observability tools | 24 | Covered |
| D5.1 | Implement guardrails and safety controls | 25 | Covered |
| D5.2 | Identify risks, limitations, and failure modes of LLM systems | 25 | Covered |
| D5.3 | Apply human-in-the-loop validation strategies | 26 | Covered |
| D5.4 | Ensure compliance with regulations (e.g., GDPR, HIPAA, FedRAMP) | 26 | Covered. GDPR, HIPAA, FedRAMP duties: Not in source |
| D5.5 | Address ethical AI considerations (bias, fairness, transparency) | 27 | Covered. Unequal outcomes and explanations added |
| D6.1 | Conduct structured discovery and requirement gathering | 29 | Covered |
| D6.2 | Communicate architectural decisions and trade-offs | 29 | Covered |
| D6.3 | Manage stakeholder feedback loops and expectation alignment (including SLAs) | 29 | Covered |
| D6.4 | Document architectures and provide implementation guidance | 30 | Covered |
| D6.5 | Support lifecycle phases (discovery, design, handoff, monitoring, iteration) | 30 | Covered |
| D7.1 | Configure Claude tools and environments for teams (e.g., Claude Code) | 32 | Covered |
| D7.2 | Improve developer workflows using AI-assisted tooling | 32 | Covered |
| D7.3 | Support debugging and operational issue resolution | 33 | Covered |

Foundation units F1 to F4 (pages 8 to 9) are not guide objectives. They hold cost, model, error, and identity basics that the domain items use.

## Coverage 2: Skilljar prep course modules

| Module | Sheet sections | Open items |
|---|---|---|
| Claude Platform and Solution Design (238 min) | D1.1, D1.3, D2.1, D2.4, D3.6, D3.7, platform matrix | The four properties of generative AI: Not in source. Customization per entry point layer: partial. |
| Enterprise Integration and Production (158 min) | F1, F3, F4, D1.6, D3.2, D3.4, D3.7, D4.1 to D4.3, D5.2, D5.4 | Circuit breakers: Not in source, inference line added. A/B sample size method: inference line added. |
| Responsible AI, Safety and Risk for Architects (114 min) | Safety stack page, D2.2, D5.1 to D5.5, D6.4 | None. |
| Stakeholder Engagement, Lifecycle and GTM (178 min) | D6.1 to D6.5, platform matrix | GTM demo, objection handling, and joint scoping with Anthropic Applied AI: Not in source beyond the objective text. |
| Team Enablement and Operational Productivity (45 min) | D7.1 to D7.3, diagnosis table | Rollout pattern detail: Not in source. |

Source for Skilljar rows: the public module pages of the prep course (learning objectives). The lesson pages need a sign-in. They are not checked line by line.

## Contradictions found and how the sheet resolves them

- Start model: "most workloads start with Opus 5.5" (D2.1, D4.5) against "start with Haiku 5.5" (D1.1, D1.6 cost lines). Resolution: Opus 5.5 sets the quality bar for a new agent workload. A stem with a measured floor and cost pressure wants the lowest tier that clears the floor. Ambiguity A1.
- Hook exit 2 "blocks before permission rules run" (D7.1) against "a deny rule in any scope blocks" (D7.1). Resolution: No conflict. Both block. A hook allow never overrides a deny. Ambiguity A2.
- Tool search thresholds: 10 or more tools, 10k definition tokens, 10 percent of the window, 30 to 50 tools. Resolution: Each number belongs to a different context. Ambiguity A3 and the numbers page list them apart.
- "Forced tool use works with adaptive thinking" against "Opus 5.5, Sonnet 5.5, Fable 5.1 reject it" (D2.3). Resolution: The reject list wins for those models. Haiku 5.5 is unclear in the source, so the sheet says not to rely on forced tool use. Ambiguity A4.
- "Temperature 0 still varies" (F1) and "API version 2026-10-21 removes temperature" (D6.5). Resolution: No conflict. Consistency comes from a pinned ID, schemas, code checks, and evals. Ambiguity A5.
- Workspace bound to one AWS region (D3.2) against "workspace geo not configurable on Claude Platform on AWS" (D5.4). Resolution: The region binds IAM and storage. It does not pin inference. Set inference_geo per request. Ambiguity A19.

## Not in source (do not rely on these in the exam)

- The four properties of generative AI (Skilljar module 1 wording).
- Agent-to-agent protocol detail.
- Circuit breaker thresholds.
- GDPR, EU AI Act, and FedRAMP article-level duties.
- GTM demo and objection handling method.
- Team rollout pattern detail.
- A penalty rule for wrong answers, and whether the exam lets you flag items for review.
- Per-platform rows marked n/s in the platform matrix.

## Files

| File | Use |
|---|---|
| cheatsheet-2up-letter.pdf | Print this. US Letter landscape, two pages per side, 18 sides. Print double-sided, flip on short edge. |
| cheatsheet-2up-a4.pdf | Same layout on A4. |
| cheatsheet.pdf | 36 single half-letter pages for screen reading or a custom print setup. |
| cheatsheet.html | Source page. |
| validation.md | This report. |

## Update, 2 December (redesign and Module 1 facts)

| Change | Detail |
|---|---|
| Fonts | Poppins for headings and labels. Lora for body text. Anthropic Sans is not available. |
| Text | Body text is justified. No em dash, no en dash, no semicolon. |
| Mindmaps | Each domain page opens with a mindmap: domain, units, components. |
| Recall grid | New page set: cue column and rule column. Cover the rule column to self-test. |
| A1 start model | Skilljar Module 1 says Sonnet is the default start tier. A1 now gives the exam rule for each stem type. |
| Four properties | Now covered from Module 1: next-token prediction, knowledge, working memory, steerability. |
| Pages | 41 half-letter pages. 21 sheets in each 2-up file. |

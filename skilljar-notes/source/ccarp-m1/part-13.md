## Module Complete

### CERT · Module Complete

::: doll
**Layer 1. The idea.** The module ends here. It sets the platform choices that the next modules build on.

**Layer 2. Why.** Later design choices depend on these platform decisions.

**Layer 3. How.** The screen shows the module list. M1 is this module. M2 is next.

**Layer 4. Exam edge.** The live page counts passed checkpoints out of 11. The static HTML says 0 of 0 until the script fills it.
:::

**Checkpoints in this module (11).**

| Screen | Checkpoint |
|---|---|
| S04 | Place each piece in its layer |
| S06 | Match the primitive to the job |
| S09 | Sort the field-service capabilities |
| S10 | Decompose the request |
| S15 | Critique the orchestration design |
| S18 | Critique the diagram |
| S20 | Design the RAG pipeline (exercise) |
| S23 | Cost and latency calculator |
| S25 | Technique-selection matrix |
| S30 | Pick the entry point |
| S31 | Contract-review system assembly |

**Module path (from the screen).**
- M1: Claude Platform & Solution Design. This module.
- M2: Enterprise Integration & Production. Up next. Deployment patterns, integration, and production reliability.
- M3: Responsible AI, Safety & Risk. Safety frameworks, risk, and governance.
- M4: Stakeholder Engagement, Lifecycle & Go-to-Market.
- M5: Team Enablement and Operational Productivity.

Screen text, short form: the decisions at the platform layer set the ceiling for everything built above it.

---

## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Picking a model first. | Decompose first. Then pick the pattern, then the model. | S01, S07 |
| Calling all work Claude work. | Split work into Claude, existing systems, and humans. | S07 |
| A clean demo proves determinism. | The four properties are present anyway. Test the variable output. | S02 |
| Saying all layers are the same model, so any layer works. | Entry point, build-time interface, and delivery route are different layers. | S03 |
| Claude Code for a branch or bank staff. | The entry point follows the user. Staff need a banking UI, not a terminal. | S03, S29 |
| Moving a deterministic rule into the prompt. | Keep the rule in code or a rules table. Test and own it. | S08 |
| Agent as the safe default when unsure. | Use an agent only when steps cannot be listed in advance. | S11, S12 |
| Agent for flexibility you never use. | Mine the traces. If paths are few, build a router with chains. | S12 |
| Multi-agent by default. | Use it only when work exceeds one context. Use the fewest agents. | S13 |
| Summary looks complete, so it is. | Check that results returned equal units dispatched. | S14 |
| Human approval added after launch. | Place the gate in the orchestration design before irreversible actions. | S13 |
| Retrieval for order status. | Use a tool call to the system that owns live state. | S16, S17 |
| Higher similarity means a truer answer. | Similarity means close to the query. It does not mean current or correct. | S17 |
| Hybrid index always. | Choose the index by the query mix. Hybrid when the mix is varied. | S19, S20 |
| Chunk size by default. | Choose chunking by the source's structure. | S19 |
| Opus on every call. | Start with Sonnet. Move up or down only by eval. | S21, S22 |
| Picking Haiku with no test. | Only move down when an eval confirms the quality is acceptable. | S21 |
| Setting the pass line after the test. | Set the delta threshold before the eval runs. | S21 |
| Extended thinking on by default. | Run evals without it first. Turn it on only for a measured gap. | S21 |
| Monolithic context for long chats. | Progressive is the default. Use compaction for long runs. | S21 |
| Dynamic content first in a prompt. | Put fixed content first. Put dynamic content last, after the breakpoint. | S26 |
| Chain-of-thought for every task. | Use the lightest technique that meets the need. | S25 |
| A rule in the role text. | Put the rule in the output contract, so the format enforces it. | S24, S27 |
| MCP as the default integration. | Use MCP when two or more clients reuse the same tools. | S28, S29 |
| Consumer Claude.ai for privileged work. | Route through an API or SDK behind the firm's own gateway. | S28, S30 |
| Any route with a BAA is fine. | The BAA must cover the exact configuration in use. | S28, S30 |
| "SDK" means one thing. | The Agent SDK runs the agent loop. The Anthropic SDK does not. | S28 |
| Fine-tuning as a first fix. | Optimize the prompt first. Then add tools or retrieval. Then a stronger pattern. Fine-tuning last. | S11 |
| Choosing a delivery route by model quality. | The model behaves the same on each route. Choose by the cloud commitment. | S28 |

---

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Screens in this course | 34 | Course structure |
| Checkpoints | 11 | CERT |
| Four properties | Next-token prediction, Knowledge, Working memory, Steerability | S02 |
| Four decisions before building | What Claude owns, shape of work, reference architecture, where work touches Claude | S01 |
| Learning goals | 6 | S01 |
| Layers | 3: entry points, build-time interfaces, delivery routes | S03 |
| Primitives | 7: Tools, MCP, Subagents, Hooks, Skills, Agent Teams, Dynamic Workflows | S05 |
| Pattern choices | 3: augmented LLM, workflow, agent | S11 |
| Workflow sub-patterns | 4: chaining, routing, parallelization, evaluator-optimizer | S11 |
| Pattern factors | 5: predictability, error cost, observability, latency budget, cost | S11 |
| Reference architectures | 5: Agent, RAG, document processing pipeline, customer-service or ticket triage, coding agent | S16 |
| Chunking approaches | 3: fixed-size, semantic, hierarchical | S19 |
| Indexing strategies | 3: dense, sparse, hybrid | S19 |
| Context strategies | 4: monolithic, progressive, retrieval, compaction | S21 |
| Model tiers | 3: Opus, Sonnet, Haiku. Default is Sonnet. | S21 |
| Permission modes | 6: Default, acceptEdits, Plan, Auto, dontAsk, bypassPermissions | S28 |
| Delivery routes | 4: Anthropic first-party, AWS Bedrock, GCP Vertex AI, Microsoft Foundry | S28 |
| Build-time interfaces | 4: Direct API, SDKs, MCP, Agent SDK | S28 |
| End-user entry points on screen | 5: Claude.ai, Claude Code, Claude Cowork, Claude in Chrome, Claude for Excel | S28 |
| Glossary terms | 25 | GLOSSARY |
| Working memory error (prompt too long) | 400 invalid_request_error | S02 |
| Working memory error (bytes) | 413 request_too_large | S02 |
| Working memory stop reason (ceiling) | model_context_window_exceeded | S02 |
| Prompt size example | 4,000-token prompt can carry 80,000 tokens by turn 30 | S21 |
| Claims threshold | Over £5,000 needs a senior adjuster | S08 |
| Claims processed and misroutes | 14,000 claims, 41 routed incorrectly | S08 |
| Refund approval threshold | Over £2,000 | S09 |
| Sections in the vendor contract check | 50 sections, 48 reviewed, 3 flagged, 2 never reviewed | S14 |
| Retrieval similarity scores | 0.78 and 0.74 | S17 |
| Order in the trace | Order #88412 | S17 |
| Eval set size | 250 documents | S21 |
| Sonnet score | 0.94 average | S21 |
| Haiku score | 0.86 average | S21 |
| Failing document type scores | 0.71 and 0.74 | S21 |
| Rollback threshold | Any document type below 0.85 rejects the move | S21 |
| Cost overrun | 7× (seven times) the modeled figure | S22 |
| Latency before and target | 2.3 seconds median, against 800 milliseconds | S22 |
| Cost cut after changes | 71% monthly | S22 |
| Latency after changes | 940 milliseconds median | S22 |
| Corpus size | About 4,000 documents | S20 |
| Retrospective length | 90 days | S12 |
| Version roll-forward | Two weeks earlier, no re-validation | S12 |
| Pipeline age in worked case | Six months | S21 |
| Subagent fan-out example | 400-file codebase, 200-document corpus, fifty rules | S13 |
| Entry-point latency example | 400 milliseconds | S30 |
| Brief: lawyers | 180 | S31 |
| Brief: time spent per week | 12 to 18 hours | S31 |
| Brief: contract length | 35 pages | S31 |
| Brief: time cut target | 60% | S31 |
| Brief: options | 4 (A, B, C, D). Correct is D. | S31 |
| Calculator prices | Not in source on screen. Verify at docs.claude.com. | S23 |
| Foundry models (as written) | Opus 4.8, Sonnet 5, Haiku 4.5 | S28 |
| AI Fluency competencies | Four. Delegation and Description are named. | S07, S24 |
| Shaping and governing layers | Shaping: CLAUDE.md, Skills, Subagents, MCP. Governing: Hooks, permissions, sandboxing. | S28 |

---

## Self-test

Answer each question from memory. Check the answers below.

1. What are the four decisions before building?
2. Name the three owners of work in decomposition.
3. Name the three delegation tests.
4. Which factor decides the pattern when it rules out one?
5. Which pattern is one model call with no branching?
6. What does a coverage check compare?
7. Which mechanism serves live order status?
8. Which chunking fits section-numbered contracts?
9. Which index fits queries that mix exact codes and concepts?
10. What is the default model tier?
11. When must the delta threshold be set?
12. Which error code means the prompt is too long for the token limit?
13. Which strategy summarizes old exploration in a long agent run?
14. Where does dynamic content go in a cached prompt?
15. Which layer is MCP?
16. Which constraint rules out consumer Claude.ai for privileged documents?
17. Which permission mode suits locked-down CI?
18. Which layer runs deterministic gates the agent cannot skip?
19. What is the load-bearing control?
20. Which SDK runs the agent loop?

### Answers

1. What Claude owns. The shape of the work. The reference architecture. Entry point, model, and context strategy.
2. Claude, existing systems, and humans.
3. Reversibility, stakes, and accountability.
4. The first factor that rules out a pattern decides.
5. The augmented LLM.
6. Results returned against units dispatched.
7. A tool call to the system that owns the live state.
8. Hierarchical chunking.
9. Hybrid index, dense plus sparse.
10. Sonnet.
11. Before the eval runs.
12. 400 invalid_request_error.
13. Compaction.
14. After the breakpoint, last. Fixed content goes first.
15. A build-time interface.
16. Attorney-client privilege.
17. dontAsk.
18. Hooks.
19. The setting tied to the budget with the least margin.
20. The Agent SDK.

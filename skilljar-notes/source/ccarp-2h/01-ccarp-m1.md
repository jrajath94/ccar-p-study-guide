## M1 Claude Platform and Solution Design


```markmap
# Claude Platform and Solution Design
## Decide first
### Claude, systems, or humans
### Four properties shape design
## Pick the shape
### Augmented call, workflow, agent
### Five factors decide
## Wire it up
### Reference architectures, retrieval for docs only
### Tool call for live state
## Model and context
### Sonnet default, eval gates swaps
### Progressive context, compaction, caching
## Route it
### Entry point, interface, delivery route
### Regulated constraints first
```

### Decomposition (S07 to S10)

| Concept | What to pick or do | Trap |
|---|---|---|
| Three owners | Claude for language work. Systems for rules and live data. Humans for judgment and approvals. | Giving everything to Claude. |
| Delegation test | Reversibility, stakes, accountability. | Asking "can Claude do it?" instead. |
| Deterministic rule | Keep it in code or a rules table. Test and own it. | Moving a threshold into the prompt. |

### Platform and primitives (S03 to S06)

| Concept | What to pick or do | Trap |
|---|---|---|
| Entry point | Chosen for the user and the work. | Claude Code for non-engineers. |
| Build-time interface | Chosen for the engineers. API, SDKs, MCP, Agent SDK. | Calling MCP the default. |
| Delivery route | Chosen for cloud commitments and compliance. | Picking by model quality. The model is the same. |
| Seven primitives | Tools (Act), MCP (Connect), Subagents, Hooks (Guarantee), Skills, Agent Teams, Dynamic Workflows. | Heavier primitive than the job needs. |

### How Claude behaves (S02)

| Concept | What to pick or do | Trap |
|---|---|---|
| Four properties | Next-token prediction, knowledge, working memory, steerability. Each has a mitigation. | A clean demo proves determinism. |
| Context edge | 400 invalid_request_error, 413 request_too_large, model_context_window_exceeded. | Ignoring the window ceiling. |

### Pattern selection (S11 to S15)

| Concept | What to pick or do | Trap |
|---|---|---|
| Augmented LLM | One call. Steps not branched by the model. | Adding agency you do not need. |
| Workflow | Steps in your code. Errors and logs are visible. | Using an agent when steps are known. |
| Agent | Model picks steps. Needs turn budget and stop rules. | Agent as the safe default. |
| Multi-agent | Orchestrator plus subagents. Only when work exceeds one context. | Fan-out with no coverage check. |

### Reference architectures (S16 to S18)

| Concept | What to pick or do | Trap |
|---|---|---|
| Five shapes | Agent, RAG, document pipeline, routing triage, coding agent. | Copying a shape without adapting it. |
| Retrieval | Stable documents, manuals, policies. | Order status or stock from an index. |
| Tool call | Live state owned by a system. | Similarity treated as truth. |
| Human path | Gate before high-consequence actions. Escalation route. | A missing escalation path. |

### RAG pipeline (S19 to S20)

| Concept | What to pick or do | Trap |
|---|---|---|
| Chunking | Hierarchical for contracts and manuals. Semantic for prose. Fixed-size for plain text. | A default chunk size. |
| Indexing | Dense for meaning. Sparse for codes and names. Hybrid for mixed queries. | Dense only, which misses exact codes. |
| Merge | Reciprocal rank fusion. | Skipping the merge step. |

### Model and context (S21 to S23)

| Concept | What to pick or do | Trap |
|---|---|---|
| Model tier | Start with Sonnet. Opus or Haiku only by eval. | Opus everywhere. |
| Context strategy | Progressive by default. Compaction for long runs. Monolithic for bounded tasks. | Monolithic for long chats. |
| Extended thinking | Evals first. Turn on only for a measured gap. | Thinking on by default. |
| Eval gate | Test set, grading function, delta threshold set before the test. | Threshold set after the test. |

### Prompting (S24 to S27)

| Concept | What to pick or do | Trap |
|---|---|---|
| System prompt | Role, scope, constraints, output contract. | Rules only in the role text. |
| Technique | Zero-shot first. Few-shot for format. Chain-of-thought for multi-step logic. | Chain-of-thought for every task. |
| Caching | Fixed content first. Dynamic content last. | Dynamic content first, so the cache never hits. |
| Reuse | Library for local code. Versioned Skill for shared, governed procedures. | Copied prompts that drift. |

### Entry points and governance (S28 to S30)

| Concept | What to pick or do | Trap |
|---|---|---|
| Constraints first | Privilege, HIPAA, GDPR, FedRAMP, residency rules out options first. | Ranking options before constraints. |
| Claude.ai | End users. Zero integration. | Embedding it in a product. |
| Claude Code | Engineers. Shaping: CLAUDE.md, Skills, Subagents, MCP. Governing: Hooks, permissions, sandboxing. | Using it for bank staff. |
| API or SDK | One request, one response. SDK is the default. | Raw HTTP without a reason. |
| Agent SDK | Multi-turn agent inside your own product. | Confusing it with the Anthropic SDK. |
| BAA | Must cover the exact configuration. | Assuming any BAA covers any route. |

### Assembly (S31 to S32)

| Concept | What to pick or do | Trap |
|---|---|---|
| Five decisions | Entry point, pattern, work split, model and context, human gate. | A right answer on four decisions only. |
| Takeaways | Decompose first. Pattern equals autonomy. Reuse reference shapes. Sonnet and eval. Entry point by work. | Shelf-first choices. |

### Decision rules

1. If the step is language work, then give it to Claude.
2. If the answer is a fixed rule or live data, then use the existing system.
3. If the call is high stakes or hard to reverse, then put a human gate before it.
4. If one request gives one response, then use the API or SDK.
5. If the same tools serve two or more clients, then use MCP.
6. If Claude must act over many turns in your product, then use the Agent SDK.
7. If the steps can be listed in advance, then use a workflow, not an agent.
8. If the task is one call with a clear output, then use an augmented LLM.
9. If a factor rules out a pattern, then the first such factor decides.
10. If the content is stable reference text, then use retrieval.
11. If the content is live state, then use a tool call to the owning system.
12. If the documents have section numbers, then use hierarchical chunking.
13. If the documents are long prose, then use semantic chunking.
14. If queries mix exact codes and concepts, then use hybrid indexing.
15. If you are choosing a model, then start with Sonnet.
16. If Sonnet misses the bar in an eval, then consider Opus for that step only.
17. If Haiku passes the eval for a step, then use Haiku for that step.
18. If the eval has no threshold yet, then set it before running the test.
19. If a conversation grows each turn, then use progressive context and compaction.
20. If the prompt is cached, then put fixed content first and dynamic content last.
21. If a rule must hold, then put it in the output contract.
22. If a repeated procedure needs governance, then package it as a versioned Skill.
23. If a privileged document is involved, then route through the firm's own gateway.
24. If the entry point is needed by non-engineers, then do not choose Claude Code.
25. If the cloud contract already exists, then use that cloud's delivery route.

### Checkpoint answers

| Screen | Question in 10 words | Answer |
|---|---|---|
| S04 | Place 8 platform pieces in three layers. | Entry point: claude.ai, Claude Desktop, Claude Code. Build-time: Direct API, SDKs, MCP, Agent SDK. Delivery route: Bedrock, Vertex, Foundry. |
| S06 | Match properties, pieces, and primitives. | Set 1: evaluation, retrieval and tools, context strategy, human-in-the-loop. Set 2: entry point, build-time, delivery route. Set 3: Act, Isolate, Guarantee, Package. |
| S09 | Sort 8 field-service capabilities by owner. | Claude: summarize, extract, draft email. Systems: stock, billable time, warranty. Human: refund over £2,000, safety escalation. |
| S10 | Pick owner for 5 logistics steps. | Claude: read note, draft notice. Systems: refund eligibility, contract tier. Human: issue refund. |
| S15 | Pick 3 orchestration defects. | Components 3, 4, and 5: synthesis sums, ungated auto-archive, no retry or gap flag. |
| S18 | Pick 3 misapplied routing components. | Components 2, 4, and 5: retrieval for order state, unguarded tool loop, missing escalation. |
| S20 | Chunk and index the 4,000-document corpus. | Contracts and handbook: hierarchical. Write-ups: semantic. Index: hybrid dense plus sparse. |
| S23 | Which setting breaks a budget first when relaxed? | B: the dominant constraint's control, such as model tier or extended thinking. |
| S25 | Pick zero-shot, few-shot, or chain-of-thought for 4 tasks. | Zero-shot, few-shot, chain-of-thought, zero-shot. |
| S30 | Pick entry point and deciding trade-off, 5 scenarios. | 2 A Bedrock. 3 B Direct API behind firm gateway. 4 B claude.ai with a Project. 5 C Bedrock with existing BAA. 6 A Vertex AI. |
| S31 | Pick the correct law firm architecture. | Option D: direct API in SSO app, parallel review, evaluator pass, Sonnet, senior associate sign-off. |

## Model and Context Strategy

### S21 · Model, Context Window, and Context Strategy

::: doll
**Layer 1. The idea.** Three choices set the cost at scale: the model, how much context you use, and progressive or monolithic context.

**Layer 2. Why.** These choices repeat on every request. Small waste becomes large cost in production.

**Layer 3. How.** Start with Sonnet. Measure every model move with an eval. Budget context below the ceiling. Mix strategies by phase.

**Layer 4. Exam edge.** Context strategy and context sizing are separate decisions. Do not treat them as one.
:::

**Four terms that are easy to mix up.**

| Term | Meaning in the source |
|---|---|
| Context window | The model's active attention space. Anything outside it does not exist to the model. It resets between calls unless the app manages continuity. |
| Retrieval | External knowledge pulled at query time. It adds to the window. It does not replace it. |
| Persistent application state | Owned by your system. Order status, user records, balances. The model needs a tool call to get it. |
| Summaries and memory layers | App-managed continuity across turns or sessions. The model has no native memory between calls. |

**Model selection.** The Claude family is Opus, Sonnet, and Haiku.
- Opus: the most capable model. For demanding reasoning, advanced coding, and research synthesis.
- Sonnet: the default starting point.
- Haiku: move down to it only when an eval confirms the quality trade-off is acceptable.

```mermaid
flowchart LR
  A[Start with Sonnet] --> B[Eval shows Sonnet below bar]
  B --> C[Move up to Opus]
  A --> D[Eval confirms quality is acceptable]
  D --> E[Move down to Haiku]
```

**Context sizing.** The window is measured in tokens. Tokens per character vary by model, tokenizer, and language. Measure, do not estimate. Every response reports actual counts in its usage field. Everything in the window counts: system prompt, history, retrieved documents, tool output, and responses.

Do not budget the full window. Budget for the largest realistic conversation, plus retrieval, system prompt, scratch space, and growth. The window is a ceiling, not a target.

**Context strategy spectrum.** Four strategies. Most production systems combine them.

| Strategy | Where it earns its place | Where it breaks down |
|---|---|---|
| Monolithic: all required context in one prompt | Bounded tasks with predictable input size. Stable prefixes for prompt caching. Single-shot Q and A. Reasoning that needs all material at once. | Conversations or tool loops where context grows each turn. Cost and latency grow with input. Quality can drop on long context before the hard limit. |
| Progressive: carry forward only what the next step needs | Multi-turn dialogue. Agent loops that depend on recent state. Staged workflows. The right default for most production work. | Long-range coherence across full history. Decisions that depend on detail dropped earlier. Caching is harder when carried context changes. Replaying step N is hard. |
| Retrieval (RAG): fetch relevant chunks at query time | Knowledge too large for the window. Sources that change faster than the prompt is redeployed. Citation is required. | Synthesis across many documents scored one by one. Chunks that split tables or arguments. Recall misses. Retrieval needs its own evals. |
| Compaction: summarize or compress accumulated context | Long-running agents where the full transcript is wasteful. Phase changes that can checkpoint. Sessions near the limit. | Summaries that drop exact identifiers, numbers, decisions, or edge cases. The summarizer is a model call with its own risk. Compaction is mostly one-way. |

**Worked example. Long-running coding agent.**

| Phase | What happens | Strategy |
|---|---|---|
| Session start | Load the task and the few files the user named. | Monolithic prefix. Small and stable. Good for caching. |
| Active work | Each tool call adds to the working context. | Progressive. The latest additions matter most. |
| Discovery | The agent needs a file it did not load. It searches and pulls matches. | Just-in-time retrieval. |
| Context filling | Early exploration takes space. Conclusions matter, raw output does not. | Compaction. Keep what was tried and learned. |

Four design questions from the source:
- What does the model need at the start? Drives the monolithic baseline.
- What does it need from recent steps? Drives the progressive window.
- What might it fetch on demand? Drives the retrieval layer.
- What older material can be compressed safely? Drives the compaction policy.

**Extended thinking.** A per-request capability. The model reasons in thinking tokens before the answer.
- On Claude Opus 4.6 and later, Claude Sonnet 4.6 and later, and Claude Sonnet 5, adaptive thinking with the effort parameter is recommended.
- On Claude Fable 5, adaptive thinking is the only thinking mode.
- The budget_tokens setting is deprecated on the 4.6 generation. It is removed on Claude Sonnet 5, where it returns a 400 error.
- Verify model support on platform.claude.com at publish time.
- Thinking tokens are billed as output tokens. They add latency.

Rule from the source: run evals without extended thinking first. Turn it on only when a measured accuracy gap remains after the prompt work.

**Eval gate for every model change.** A swap is a code deployment. Three things are needed:
1. A curated test set with known-good outputs that covers real traffic.
2. A grading function. Model-graded against a rubric, or programmatic.
3. A delta threshold set in advance. Set it before the eval runs.

**Worked case. Sonnet to Haiku, done well.**
- Team: a document-intelligence pipeline on Sonnet for six months. The budget was spent. They wanted Haiku.
- Eval set: 250 documents, hand-checked, stratified by document type.
- Result: Sonnet averaged 0.94. Haiku averaged 0.86. Two document types fell to 0.71 and 0.74.
- Rollback rule, set in advance: any document type under 0.85 rejects the move.
- Outcome: the full move was rejected. Salvage: route those two types to Sonnet through the existing classifier. Route the rest to Haiku.

::: trap
**Watch out.** Thinking that no choice is a neutral choice. Not picking a model means you get the most expensive one by default.
:::

::: key
**Remember.** Set the pass line before the test. Writing it after is writing the acceptance criteria after the build.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Monolithic context is the silent budget killer. A 4,000-token prompt can carry 80,000 tokens by turn 30.
- Complexity: A model swap looks like one config line. It changes the whole product. Treat it as a release.
- Risk: No eval set means no rollback signal. A regression you find in production was never detected.

---

### S22 · Opus Everywhere and a 7× Cost Overrun

Watch out. The team used Opus on every call. Ninety days after launch, the cost was 7× (seven times) the modeled figure.

::: doll
**Layer 1. The idea.** Default to the best model, and you pay for the best model on every step.

**Layer 2. Why.** No model-tier decision was made. The default became the most expensive choice.

**Layer 3. How.** Build an eval set after the fact. Route each step to the tier its eval supports. Keep Opus only where it earns its place.

**Layer 4. Exam edge.** An eval set is the only thing that makes a model-tier choice defensible.
:::

**Symptoms at 90 days.**
- Monthly cost: 7× (seven times) the original modeling figure.
- User-facing median latency: 2.3 seconds, against an agreed 800-millisecond target.
- Customer satisfaction: no change from baseline.

**Causes.**
- Every call used Opus. No per-step model choice existed.
- The architecture document had no model-tier decision at any step.
- Cost was reviewed monthly, not during build.
- Extended thinking was on for a routing classifier that did not need it.

**What changed.**

```mermaid
flowchart LR
  A[Classifier moved to Haiku] --> B[Mid pipeline summarization moved to Sonnet]
  B --> C[Final response kept on Opus]
```

**Results.** Monthly cost fell 71%. Median latency fell to 940 milliseconds. Customer satisfaction did not change.

**Three failure mechanisms.**
- No deliberate choice is itself a choice. The system took the most expensive default.
- Cost visibility lagged the build by weeks.
- No eval set existed. The team had nothing to argue for a cheaper choice.

::: trap
**Watch out.** "Use the best available model" as a build default. Right idea: choose the tier per step, with an eval.
:::

---

### S23 · Cost and Latency Calculator

Checkpoint. Use the calculator to find a setting that meets both the cost ceiling and the latency budget. The two cannot be traded against each other. More than one valid setting exists. The calculator does not score you.

::: doll
**Layer 1. The idea.** Cost and latency are two limits. Both must pass together.

**Layer 2. Why.** Relaxing one setting can break the other budget first.

**Layer 3. How.** Set the model tier, context strategy, calls per day, and extended thinking. Read the cost and latency readouts. Find the setting that breaks first when relaxed.

**Layer 4. Exam edge.** Name the load-bearing control: the setting tied to the budget with the least margin.
:::

**Controls on the screen.**

| Control | Options |
|---|---|
| Model tier | Opus, Sonnet, Haiku |
| Context strategy | Monolithic, Progressive |
| Calls per day | A number you type |
| Extended thinking | Off, On |

**Readouts.** Estimated monthly cost. Median latency.

The screen says its figures are illustrative, based on published list pricing as of June 2026. Verify current pricing at docs.claude.com.

::: check
**Checkpoint.** Which single setting, if relaxed, would breach a budget first?

**Answer.** B. The dominant constraint's control. For example, if latency is tight, the model tier or extended-thinking setting that drives latency.

**Why.** The load-bearing control is tied to whichever budget has the least margin. Option A is wrong because call volume is usually the least flexible input, not the control that moves the budget. Option C is wrong because the two budgets are not independent. Relaxing any setting can break one of them.
:::

**Rationale prompt (model answer from the source).** Name the dominant constraint and the load-bearing setting in 2 to 3 sentences.
- If latency is binding: the model tier and extended-thinking setting are load-bearing.
- If cost is binding: the model tier and context strategy are load-bearing.
- Naming the control is what makes the setup defensible.

Not in source: the calculator's internal price values and formulas are not shown on screen.

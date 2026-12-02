## Pattern Selection

### S11 · Pattern Selection

::: doll
**Layer 1. The idea.** Three patterns: augmented LLM, workflow, and agent. Each gives the model a different amount of control.

**Layer 2. Why.** The pattern decides who controls the steps: your code or the model. Control affects cost, risk, and audit.

**Layer 3. How.** Score each use case on two axes: predictability and model autonomy. Then walk five factors in order. The first factor that rules out a pattern decides.

**Layer 4. Exam edge.** An agent is not the safe default. Use one only when the steps cannot be written in advance.
:::

**The three patterns.**

| Pattern | Who holds the steps | Use when |
|---|---|---|
| Augmented LLM | One model call. Your code wires the call. Tools, retrieval, or extended thinking can be added. | The task is well defined, the output can be checked, and one pass is enough. |
| Workflow | Your code. You name the steps and orchestrate them. Each step may or may not call Claude. | Error cost is real, you need to observe the work, and the steps are known in advance. |
| Agent | The model. You give a goal and tools. The model picks its own sequence. | The path cannot be listed in advance, and an unexpected output is acceptable and recoverable. |

```mermaid
quadrantChart
  title Predictability and autonomy
  x-axis Low predictability to High predictability
  y-axis Low autonomy to High autonomy
  quadrant-1 High both
  quadrant-2 Agent corner
  quadrant-3 Low both
  quadrant-4 Augmented LLM corner
  Augmented LLM: [0.85, 0.15]
  Workflow: [0.55, 0.45]
  Agent: [0.15, 0.85]
```

The source places augmented LLMs in the high-predictability, low-autonomy quadrant. Workflows sit in the middle band. Agents sit in the high-autonomy, low-predictability corner.

**Agents in production.** Use constraints. The source lists these as required, not optional:
- Constrained tool entry points.
- Per-turn budgets.
- Explicit permissions.
- Stopping criteria.

Claude Code is the source's example. It explores a codebase and decides what to read next. Non-deterministic failures also concentrate here.

**Workflow sub-patterns.** A workflow can take four shapes.

```mermaid
mindmap
  Workflow sub patterns
    Chaining
    Routing
    Parallelization
    Evaluator optimizer
```

| Sub-pattern | Shape | When it earns its place |
|---|---|---|
| Chaining | Step 2 takes step 1's output. Sequential and linear. | Stages with clear handoffs, such as extract, then classify, then summarize. |
| Routing | A classifier, often Claude, picks the path. | Inputs vary in kind, and each kind needs different handling. |
| Parallelization | Several model calls run at once. Results are aggregated or voted on. | Sub-tasks are independent. Example: reviewing distinct sections of a long document. |
| Evaluator-optimizer | One call drafts. Another call grades it. The loop repeats until a criterion or retry limit. | Quality can be verified, but one attempt is not reliable enough. |

The patterns can be combined. Choose the simplest one that meets the error and observability needs. Revisit it with production data.

**Five factors, in sequence.** For each factor, ask whether it rules out a pattern. The first factor that rules out a pattern is the deciding one.

| Factor | Question | Augmented LLM | Workflow | Agent |
|---|---|---|---|---|
| Predictability | Can you list the steps in advance? | Low: single bounded task. | Low: you wrote the path. | High: trajectory is unpredictable by design. |
| Error cost | What does a wrong answer cost? | Medium: exposed to output without step guards. | Low: deterministic guards sit between steps. | High: exposed across many turns. |
| Observability | Can ops see what happened and why? | Medium: easy to log, opaque inside. | Low: steps log like code. | High: transcript-like. Most tools do not alert on it. |
| Latency budget | What is the user-visible deadline? | Low: fastest in standard setups. | Medium: predictable, adds time per step. | High: budget for the worst case, not the median. |
| Cost | What is the per-request token cost? | Low: fewest tokens. | Medium: scales with step count. | High: loops, retries, and growing context add up. |

::: trap
**Watch out.** Treating the agent as the safe or modern default. Right idea: an agent is right only when the steps truly cannot be known upfront.
:::

**Try prompting before fine-tuning.** Follow this order.

```mermaid
flowchart LR
  A[Optimize the prompt] --> B[Add tool use or retrieval]
  B --> C[Move to a stronger pattern like evaluator optimizer]
  C --> D[Only then consider fine tuning]
```

Fine-tuning fits only in three cases:
- Very high volume, where inference cost is the real limit.
- Latency is critical, and a smaller specialized model beats a prompted general one.
- The output needs a consistent format, and prompting has not solved it.

Fine-tuning Claude is not broadly available. Confirm options with the Anthropic account team first.

**Packaging options (a separate choice).** Choose how the capability is packaged. Three options sit on a spectrum:
- Prompt-only: instructions alone.
- Direct tool use: the model calls functions in your code.
- Skills-based architecture: a versioned, reusable Skill that packages the procedure, instructions, and scripts.

Pick a Skill when the same procedure runs often, must be shared across teams or products, or must be versioned and governed.

::: key
**Remember.** The five factors are predictability, error cost, observability, latency budget, and cost. The first one that rules out a pattern decides.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Agents are not automatically more costly. Context growth and call count drive cost. Design matters more than the label.
- Complexity: Workflows fail in code. Agents fail in a bad decision across turns. That is harder to spot.
- Risk: An agent can do anything its tools allow. Keep the tool entry point as narrow as the task allows.

---

### S12 · Flexibility Versus Non-Determinism

Watch out. A team chose an agent for flexibility. The 90-day retrospective shows the cost.

::: doll
**Layer 1. The idea.** An agent was picked because the task felt open-ended, not because it needed one.

**Layer 2. Why.** Unclear structure is different from unknowable steps. If you can write the steps in code, use a workflow.

**Layer 3. How.** The team added guardrail tools inside the agent loop. Traces later showed only four real paths. Compliance could not find the step that approved a disbursement.

**Layer 4. Exam edge.** Unpinned model versions are a governance gap. They would hurt any pattern, not just agents.
:::

**The three quotes, in short form.**
1. The team chose an agent so as not to constrain it early. By month two it had rebuilt the workflow inside the loop, without the logging.
2. Compliance asked which step approved the disbursement. The answer was a model turn. The model version had rolled forward two weeks earlier with no re-validation.
3. Trace mining showed four path shapes. A router with four chains would have saved six months.

**What broke, in order.**
- The team optimized for unknown future flexibility, not the known present shape.
- Non-determinism became a compliance problem. The agent gave no discrete step to point to.
- The model version was unpinned. That gap is a model-governance problem. It applies to any pattern.

```mermaid
flowchart TB
  A[Pick agent for flexibility] --> B[Add guardrail tools]
  B --> C[Rebuild workflow inside the loop]
  C --> D[Traces show four paths]
  D --> E[Router with four chains would fit]
```

::: trap
**Watch out.** "An agent is the safe choice when unsure." Right idea: when the steps are known, extra flexibility costs tokens, latency, and audit gaps.
:::

::: key
**Remember.** Mine the traces. If paths fall into a few shapes, build a router with chains.
:::

---

### S13 · Multi-Agent Systems and Orchestration

::: doll
**Layer 1. The idea.** An orchestrator plans and combines. Subagents each do one scoped sub-task.

**Layer 2. Why.** Some work is too large or too varied for one context.

**Layer 3. How.** Design three things: how work is split, how each result is shaped, and how conflicts are resolved. Add gates before risky actions.

**Layer 4. Exam edge.** Subagent failures are usually recoverable. Orchestrator failures are usually not. Protect the orchestrator's state.
:::

**Two roles.**

| Role | Owns | Does not do |
|---|---|---|
| Orchestrator | The goal. Decomposes the work, decides what to delegate, and synthesizes results. | The sub-task work itself. |
| Subagent | One scoped sub-task in its own context. Returns a result. | The overall goal or the synthesis. |

**Fan-out example.** A parent faces a 400-file codebase to audit, a 200-document corpus to summarize, and a regulatory filing to check against fifty rules.

```mermaid
flowchart TB
  A[Large work item] --> B[Orchestrator splits into units]
  B --> C[Subagent one]
  B --> D[Subagent two]
  B --> E[Subagent n]
  C --> F[Orchestrator synthesizes]
  D --> F
  E --> F
  F --> G[Single deliverable]
```

Independent units run in parallel. Each subagent works in a clean context sized to its unit.

**Error recovery.** Ask: where is each failure recoverable?

| Failure | Where it lands | Design response |
|---|---|---|
| A subagent returns a malformed or empty result. | Subagent boundary. Recoverable. | Validate each result. Retry or re-route. Record the gap instead of failing the run. |
| Two subagents return conflicting results. | Synthesis step. Recoverable. | Give the orchestrator a conflict rule, or escalate to a human. |
| The orchestrator loses the goal or synthesis state. | Orchestrator. Often not recoverable. | Protect state. Checkpoint progress so the run can resume. |
| Traces fragment across agents. | Observability. Cross-cutting. | Propagate a shared trace identifier. |

Design rule from the source: make subagent work idempotent and retryable. Protect the orchestrator's state.

**Human checkpoints.** Place a gate before any irreversible or high-stakes action a subagent would take on its own. Sample lower-stakes actions instead of gating each one.

::: key
**Remember.** The dangerous failure is the silent one. A subagent drops a unit, and the summary still looks complete.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Each subagent has its own context. The orchestrator pays to synthesize. Use it only when work exceeds one context.
- Complexity: Each agent is another failure boundary. Use the fewest agents that meet the need.
- Risk: Validate coverage. Do not assume it.

---

### S14 · When Fan-Out Hid a Dropped Unit

Watch out. A compliance team checked a 50-section vendor contract. The summary looked complete. It was not.

::: doll
**Layer 1. The idea.** The summary said "48 sections reviewed, 3 flagged." Two sections were never reviewed.

**Layer 2. Why.** No check compared results returned with units sent. Nothing owned the subagent boundary.

**Layer 3. How.** One subagent timed out and returned nothing. Another failed to parse a scanned page and returned an empty result.

**Layer 4. Exam edge.** The fix is a coverage check at synthesis. Results returned must equal units dispatched.
:::

**What broke.**
- No coverage check at synthesis. The orchestrator summed what it received.
- A recoverable failure was never recovered. Nothing retried the unit or flagged the gap.
- Confident synthesis over incomplete work. The fluent summary hid the gap.

```mermaid
flowchart LR
  A[50 units dispatched] --> B[48 results returned]
  B --> C[Summary says 48 reviewed]
  C --> D[Two units missing and unflagged]
```

::: trap
**Watch out.** Assuming completeness. Right idea: check that units returned equal units dispatched, before anyone reads the summary.
:::

::: key
**Remember.** Fan-out needs a count check. Returned results must equal units dispatched.
:::

---

### S15 · Critique the Orchestration Design

Checkpoint. A draft multi-agent design fans a document-classification job out to subagents. Six components are listed. Select exactly 3 with a control or failure-boundary defect. The pass rule is exactly the 3 correct items with no wrong picks.

::: check
**Checkpoint.** Select the 3 components that carry a control or failure-boundary defect.

**Answer.** Components 3, 4, and 5.

| Component | Defect? | Why |
|---|---|---|
| 1. Orchestrator decomposes the corpus into per-document units | No | Normal decomposition. Not a defect. |
| 2. Subagents run in parallel, each returns a verdict | No | Normal fan-out. Not a defect. |
| 3. Synthesis sums returned verdicts into a report | Yes | No coverage check. Missing results go unnoticed. |
| 4. Irreversible action (auto-archive) taken with no human gate | Yes | High-stakes, irreversible action has no gate. |
| 5. No retry or gap-flag on a failed subagent | Yes | A recoverable failure is not recovered or flagged. |
| 6. Shared trace ID propagated to every subagent | No | Good practice. It helps observability. |

**Why (summary).** The defects sit where a failure or high-stakes action crosses a boundary unseen.
:::

Feedback on a miss: the defect most often missed is the synthesis step. Summing verdicts without a count check lets gaps through.

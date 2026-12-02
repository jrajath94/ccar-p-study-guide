## A/B and Obs

### S14 · A/B testing and observability at scale

::: doll
**Layer 1. The idea.** Observability shows if the system is healthy. A/B tests show if a change helps.

**Layer 2. Why.** Without both, you fly blind or ship changes you cannot measure.

**Layer 3. How.** Set a hypothesis, a primary metric, and a sample size. Split traffic. Read the result with care. Log per request.

**Layer 4. Exam edge.** Significant does not mean large enough to matter. Check secondary metrics too.
:::

**A/B test parts.** An A/B test for Claude has the same parts as any experiment. LLM outputs are probabilistic, so results are noisier.

| Component | What it requires | What goes wrong when it is missing |
|---|---|---|
| Hypothesis | A specific, falsifiable statement. Names the treatment, the metric direction, and any secondary constraints. | Any result can look like a win. |
| Treatment and control assignment | Random assignment. Consistent for each user or session. | Groups are not comparable. |
| Primary metric | One metric, set before the test runs. | Choosing the metric after results is outcome-shopping. |
| Sample size | Based on minimum detectable effect, baseline, and confidence. LLM variance means a larger sample. | Noise looks like a real effect. |

**A usable hypothesis.** The source example: replacing a summarize instruction with an extract-three-action-items instruction. It should raise task success rate by at least 5%. It must not degrade latency p95.

**Reading results without overclaiming.** Ask two questions before you declare a winner.

1. Is the effect large enough to justify the overhead of maintaining the new version?
2. Did any secondary metric get worse?

The source example: a prompt change that adds 30% cost may not be a net win.

LLM tests also have interaction effects. A change can help typical inputs and hurt rare edge cases. Test period and input mix must line up.

**Live A/B test or shadow test.** Shadow testing runs the new version on copies of live requests. Users only get the current answer. The new outputs are logged and scored offline.

```mermaid
flowchart TD
  A[Deployment choice] --> B[Can a small bounded exposure be accepted]
  B --> C[Yes and traffic is high enough]
  C --> D[Live AB test]
  B --> E[No or traffic is too low]
  E --> F[Shadow testing]
```

- Live A/B test: a small, bounded exposure is acceptable. Traffic is high enough. You see real user signals.
- Shadow testing: one bad output is too risky, or traffic is too low. You lose downstream user signals.

For regulated work, shadow testing is often the only acceptable route.

::: key
**Remember.** Shadow testing uses real traffic with no user exposure to the new version.
:::

**Observability at scale.** Four questions. Each one needs its own layer.

```mermaid
mindmap
  Four observability questions
    What is the system doing
    How well is it performing
    When did it change
    Why did it change
```

| Layer | What it does |
|---|---|
| Request-level tracing | Each request records model, model version, token counts, latency, stop reason, and tool calls. |
| Metric aggregation | Cost per request, latency p50 and p95, task success rate, error rate by type. Per-request breakdown matters. |
| Anomaly detection | Alerts on thresholds. Example: a cost spike above 150% of the 7-day average. Drift needs periodic comparison. |
| Change attribution | Separate model drift, data drift, and model update effects. Each has a different fix. |

**Three causes of change.**

- Model drift: behavior on stable inputs changed.
- Data drift: the input distribution changed.
- Model update effect: a new model version behaves differently on existing inputs.

**Failure taxonomy.** Classify the failure before you attribute the change.

| Failure class | What it is | Fix |
|---|---|---|
| Prompt failure | The instruction was ambiguous, and the model filled the gap. | Fix the prompt. |
| Hallucination | Confident content not grounded in input or a reliable source. | Ground it with retrieval, tools, or verification. Stronger instructions will not fix it. |
| Model mismatch | Wrong tier for the task, or swapped without re-evaluation. | Select the model, gated by an eval. |
| Orchestrator-workers failure | A recoverable subagent failure looks different from an unrecoverable orchestrator failure. | Trace across the orchestrator and subagents. |

**Discernment.** Discernment is one of four AI Fluency competencies. It means judging output quality. Classify each output as acceptable, needs revision, or needs override. Feed that back into evals and monitoring.

**Business translation layer.** Funders read KPI dashboards, not traces. Map technical metrics to business metrics at build time. Example: task success rate maps to first-contact resolution. Latency maps to handle time.

**Cost, complexity, risk.**

- Cost: A test without a pre-set primary metric can always find a win. Underpowered tests give false positives.
- Complexity: Add instrumentation before the first incident. Later reconstruction is harder.
- Risk: Aggregate metrics can look healthy while a few requests burn most of the budget.

::: trap
**Watch out.** The tempting idea: a significant result means ship it. The right idea: check the effect size and the secondary metrics first.
:::

::: trap
**Watch out.** The tempting idea: dashboards show everything. The right idea: aggregate metrics hide the few requests that cost the most. Log per request.
:::

::: trap
**Watch out.** The tempting idea: an A/B test is always the right test. The right idea: when one bad output is too risky, use shadow testing.
:::

### S15 · Watch Out: 50-session winner

::: doll
**Layer 1. The idea.** A small comparison with a metric picked after the fact is not evidence.

**Layer 2. Why.** A 50-session check takes an afternoon. A proper test takes days or weeks. The shortcut looks like a result.

**Layer 3. How.** Use a sample size calculation. Control the input mix. Set the primary metric in advance.

**Layer 4. Exam edge.** Three problems, and any one of them can void the result.
:::

**The case.** A team tested a revised system prompt. They ran 50 new sessions and 50 old sessions. Task success was 68% on the new version and 62% on the old version. They declared a winner and deployed.

Two weeks later, the new version settled at 61%. The 6-point gain was gone.

**What broke.** Three problems. Any one of them was enough.

1. The sample was too small. A 6-point gap on a noisy metric needs hundreds of sessions per group.
2. The input mix was not controlled. The treatment group had fewer edge cases.
3. The primary metric was not set in advance. The team chose the metric that moved the right way.

::: example
**Example.** Fifty sessions per group looked like a win. The sample was too small to tell signal from noise.
:::

::: trap
**Watch out.** The tempting idea: a quick comparison that looks positive is a test. The right idea: it is a confirmation check. It needs sample size, input control, and a pre-set metric.
:::

::: key
**Remember.** Set the primary metric before the test. Pick the sample size before the test.
:::

### S16 · Checkpoint: Experiment-design plane

::: doll
**Layer 1. The idea.** Place each scenario by its expected effect size and the confidence it needs.

**Layer 2. Why.** The zone sets the posture and the minimum sample size.

**Layer 3. How.** Read each axis on its own. First effect size. Then confidence needed, driven by the cost of a wrong call.

**Layer 4. Exam edge.** A small effect can still need high confidence when the stakes are high.
:::

**The plane.** The horizontal axis runs from small effect (left) to large effect (right). The vertical axis runs up from low confidence to high confidence. The zone labels are below.

| Zone id | Zone label |
|---|---|
| z1 | Small effect · Low confidence |
| z2 | Small effect · High confidence |
| z3 | Large effect · High confidence |
| z4 | Large effect · Moderate confidence |
| z5 | Small effect · Moderate confidence |

The "Large effect · Low confidence" cell is not used in this exercise.

```mermaid
flowchart TD
  A[Read the effect size] --> B[Read the confidence needed]
  B --> C[Place the scenario in one zone]
  C --> D[Zone sets the sample size]
```

::: check
**Checkpoint.** Place 5 scenarios on the plane. Each item gives the zone and the reason.

**Answer.** A is z1. B is z2. C is z3. D is z4. E is z5.

**Why.** The table gives the reason for each placement.

| Item | Short scenario | Zone | Why |
|---|---|---|---|
| A | Minor wording change in a low-stakes FAQ chatbot. | z1 Small effect · Low confidence | The effect is unlikely to be large. Being wrong costs little. A small, fast comparison fits. |
| B | Prompt change for a medical intake summarizer where an error could delay treatment. | z2 Small effect · High confidence | A small, lucky sample is not enough. The cost of a wrong call drives the confidence needed. |
| C | New classification category expected to capture 30% of routing volume. | z3 Large effect · High confidence | The change affects a large share of requests. High confidence is required before shipping. |
| D | Switching Sonnet to Haiku on a simple formatting task to save cost. | z4 Large effect · Moderate confidence | The cost effect is large and easy to measure. Quality is the risk to monitor. |
| E | Small change to the retrieval prompt in a RAG system at 200 requests per day. | z5 Small effect · Moderate confidence | Effects are subtle and spread out. At 200 per day, a small effect takes longer to detect. |
:::

::: trap
**Watch out.** The tempting idea: a small effect means low confidence. The right idea: high stakes raise the confidence needed, even for a small effect.
:::

::: key
**Remember.** Effect size and confidence are two separate axes. Place each on its own.
:::

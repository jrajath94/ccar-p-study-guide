## Fairness

### S10 · Where unequal outcomes enter

::: doll
**Layer 1. The idea.** Unequal outcomes enter a system at four named points.

**Layer 2. Why.** Runtime checks block disallowed outputs. They miss an output that passes every check yet treats people differently.

**Layer 3. How.** Find the four injection points. Log each decision with its inputs, context, output, and routing. Explain each decision to three audiences.

**Layer 4. Exam edge.** Fairness is not one property of the model. It is an architecture property you can instrument.
:::

Fairness enters at four common points in a Claude system.

```mermaid
mindmap
  Unequal outcomes
    Retrieval corpus
    Prompt framing
    Examples in few shot prompting
    Downstream routing
```

- Retrieval corpus: it can over-represent or under-represent groups.
- Prompt framing: it can encode an assumption that pushes outcomes one way.
- Examples: few-shot examples can carry the same skew as the corpus.
- Downstream routing: output routing can send some groups down different paths.

Each point is something you can inspect.

#### Who asks decides what you must explain

| Audience | What they need | What you must capture |
|---|---|---|
| Affected user | A clear explanation of why a decision affecting them was made. Terms they can act on. | The inputs that drove the decision, and the reason, in a digestible form. |
| Regulator | Evidence that comparable cases are treated consistently. A decision that can be reconstructed on demand. | A durable, queryable record of inputs, outputs, and decision path. |
| Build team | Enough detail to find why a flagged decision went wrong. | The full trace: prompt, retrieved context, model output, and every routing step. Tied to observability. |

#### Decision logging makes explanations possible

Capture these for each decision.

- The inputs that drove it.
- The retrieved context.
- The model output.
- The routing it went through.

```mermaid
flowchart LR
  A[Inputs] --> B[Retrieved context]
  B --> C[Model output]
  C --> D[Routing steps]
  D --> E[Decision log]
  E --> F[Explain one decision later]
```

This is the same observability from the production work. The question is different. The instrumentation is the same, but retention and query paths differ.

#### Fairness and transparency checklist

Use this checklist for a credit-decision support system.

1. Which of the four entry points could skew this outcome? Is each one instrumented?
2. For an adverse decision, can you produce the inputs and the reason in terms the applicant can act on?
3. If a regulator asks about comparable applicants, can you query the log and answer?
4. Can your team pull the full trace for any flagged decision?

A "no" anywhere is a design gap.

#### Discernment

- Discernment is one of the four AI Fluency competencies. The source names this one.
- It means evaluating AI outputs. Judge if an output is acceptable, needs revision, or needs override.
- For fairness, a reviewer must spot a skewed or unjustified outcome. A transparency record makes that possible.

#### Cost, complexity, risk, and data handling

- Cost: decision-level logs add storage and a query path. Cost grows with traffic.
- Complexity: four entry points and three audiences need more design than one audit log.
- Risk: the average can look fine while one subgroup is harmed. An unlogged point can hide unfairness.
- Data handling: in HIPAA or GDPR contexts, logged inputs hold sensitive personal data. Apply minimization, retention limits, and access controls. Map the log as a control in the compliance register.

::: key
**Remember.** Name the four injection points. Log so each decision can be explained.
:::

::: trap
**Watch out.** "Fairness is a model property." The right idea: fairness enters at points you control.
:::

### S11 · Watch Out: fairness as vendor's problem

::: doll
**Layer 1. The idea.** Fairness is not only the model vendor's job.

**Layer 2. Why.** The vendor tests the model. You own the retrieval corpus and the routing. Skew can enter there, where nobody tests.

**Layer 3. How.** A team used a model that passed its fairness evaluations. The skew came from their own corpus. They had no decision log, so they could not prove it.

**Layer 4. Exam edge.** Fairness and explainability are architecture requirements. Instrument the points where skew can enter.
:::

::: example
**Example.** An architect said in a post-incident review: "We assumed fairness was the model's job. The skew was in our retrieval corpus, and we had logged so little that we could not prove it."
:::

```mermaid
flowchart TD
  A[Model passed fairness evals] --> B[Team assumes vendor owns fairness]
  B --> C[Corpus over represents some cases]
  C --> D[No decision log]
  D --> E[Cannot explain or rule out the source]
```

The regulator asked one question. Where did the skew come from? The team could not answer it.

::: trap
**Watch out.** "The model passed its fairness tests, so we are fair." The right idea: instrument each point where skew can enter.
:::

### S12 · Critique the decision-logging design

::: doll
**Layer 1. The idea.** Find the parts of a decision flow with weak transparency.

**Layer 2. Why.** A decision you cannot reconstruct cannot be explained to users, regulators, or your team.

**Layer 3. How.** Six components are shown. Four are gaps. Two are adequate. Select all the gaps.

**Layer 4. Exam edge.** An aggregate dashboard can hide harm in one subgroup, even when every decision is logged.
:::

::: check
**Checkpoint.** Select every gap in the decision-logging sketch.

**Answer.** Gaps: items 1, 2, 3, and 4. Adequate: items 5 and 6.

| Item | Status | Why it matters |
|---|---|---|
| 1. A routing step sends some cases down a different path with no log entry | Gap | A regulator cannot be shown that comparable cases were treated consistently. |
| 2. A retrieval step whose returned context is not captured | Gap | An affected user cannot be told what drove the decision. |
| 3. A model output stored without the inputs that produced it | Gap | The build team cannot replay the decision to find what went wrong. |
| 4. An aggregate accuracy dashboard with no per-subgroup breakdown | Gap | Harm in one group stays hidden behind a healthy average. |
| 5. Inputs, outputs, and routing all logged and tied to a session ID | Adequate | Instrumentation is complete for this step. |
| 6. Log queryable per decision and retained for 90 days | Adequate | The log can be queried per decision and is kept for 90 days. |

**Why.** Item 4 is the one people miss. The top wrong answer is 1, 2, and 3 only. The source calls this a partial answer. Flagging items 5 or 6 is also wrong.
:::

## Wrap-up

### S19 · Cumulative: responsible deployment

::: doll
**Layer 1. The idea.** Make five linked decisions for one public-sector benefits assistant.

**Layer 2. Why.** Each decision sets the conditions for the next. A weak early choice narrows what later choices can do.

**Layer 3. How.** Work in order: boundary, runtime controls, fairness and transparency, review routing, control register. Use the brief's framework, rules, and high-stakes case.

**Layer 4. Exam edge.** A domain rule left in trained behavior at step 1 cannot be recovered later.
:::

The source stack, in order:

1. Trained behavior shapes baseline safety. Your policy holds domain rules. Runtime controls enforce them.
2. Runtime screening and authorization stop disallowed content and unpermitted actions.
3. Fairness and transparency controls work at the source of skew. They depend on logging.
4. Review routing sends high-stakes decisions to a person, by stakes. It depends on the same logging.
5. The control register ties each obligation to a control, an owner, and an evidence artifact.

```mermaid
flowchart TD
  A[Brief public sector benefits assistant] --> B[1 Set the boundary]
  B --> C[2 Place runtime controls]
  C --> D[3 Specify fairness and transparency]
  D --> E[4 Define human review routing]
  E --> F[5 Build the control register]
```

#### The brief

- Framework: FedRAMP at the agency's required impact level. Plus the rule that a denied applicant gets the specific reason.
- High-stakes, low-confidence case: an applicant near the threshold with incomplete documents. A wrong denial removes benefits.
- Skew-prone output: the recommendation, and the reason attached to a denial.
- Data: applicant fields, agency records retrieved at decision time, and derived features.

::: check
**Checkpoint.** Make five decisions for the benefits assistant brief.

**Answer.**

| Step | Decision |
|---|---|
| 1. Boundary | Eligibility rules belong in the application layer. Trained behavior never saw this program's rules. |
| 2. Runtime controls | Place input screening, output screening, and tool-call authorization. Pick model-based or deterministic at each. Fail closed. |
| 3. Fairness and transparency | Name which injection points could skew the outcome: corpus, prompt framing, examples, or routing. Build decision logging once. |
| 4. Review routing | Route by confidence, reversibility, and cost. Send a low-confidence, hard-to-reverse denial to pre-action approval. Key the rule to stakes, not volume. |
| 5. Control register | Map each FedRAMP obligation to a control, an owner, and the evidence a reviewer accepts. |

**Why.** Strong answers name the injection points, the failure direction, the routing variables, and the evidence artifact. Weak answers describe a general concept without applying it to this deployment. The source says the answer must match the brief and its high-stakes case.
:::

::: key
**Remember.** Steps build on each other. A weak step 1 cannot be fixed later.
:::

::: trap
**Watch out.** Writing general concepts with no link to this brief. The right idea: apply each layer to the denial case and the FedRAMP obligations.
:::

### GLOSSARY · Glossary

::: doll
**Layer 1. The idea.** The key terms of this module, in alphabetical order.

**Layer 2. Why.** Exam questions use these terms. Know what each one means.

**Layer 3. How.** Each term has a short meaning in the table below.

**Layer 4. Exam edge.** Two pairs are easy to mix up: fail open vs fail closed, and training-time alignment vs inference-time control.
:::

| Term | Meaning |
|---|---|
| BAA (Business Associate Agreement) | A HIPAA contract. It lets a vendor process protected health data for a covered entity. Without it, handling that data is non-compliant. |
| Consent fatigue | Oversight breaks down when people approve too many actions. They approve almost everything without review. |
| Constitution | The written document Anthropic uses in training. It sets a priority order. It does not encode one deployment's domain policy. |
| Control register | A table that maps each obligation to a control, an owner, and an evidence artifact. |
| Data residency | Data is processed and stored in a named region. Copies in logs and caches count too. |
| Decision logging | Capturing inputs, retrieved context, output, and routing for each decision. Keyed so one decision can be replayed. |
| Evidence artifact | Proof a reviewer accepts that a control is live. A claim in a design document is not proof. |
| Fail open vs fail closed | How a guardrail behaves when it errors. Fail open passes traffic through. Fail closed blocks until healthy. |
| FedRAMP | A classification (low, moderate, or high) that sets security controls for US government workloads. |
| GDPR | The EU data protection law. It covers collecting, processing, storing, and transferring personal data. |
| HIPAA | A US law that sets standards for protecting health information. It requires a BAA when a vendor processes PHI. |
| Human in the loop routing | Sends decisions to a person by confidence, reversibility, and cost. Not by volume. |
| Injection point (fairness) | A place where unequal outcomes can enter: the corpus, prompt framing, examples, or routing. |
| Input screening | A check before the model call. It decides if a request reaches the model. |
| Judge model | A model that scores another model's output, for qualities like toxicity. It can be evaded. |
| Output screening | A check before the response reaches the user. Uses a model or a validator. |
| Tool-call authorization | A check before any side-effect action. Should be deterministic: an allowlist plus identity and scope. |
| Training-time alignment vs inference-time control | Training-time alignment is built into the model. Inference-time control is screening and authorization you add at request time. |

```mermaid
mindmap
  Glossary terms
    Safety layers
      Constitution
      Training time alignment
      Inference time control
    Guard checks
      Input screening
      Output screening
      Tool call authorization
      Judge model
      Fail open vs fail closed
    Oversight
      Decision logging
      Injection point
      Human in the loop routing
      Consent fatigue
    Compliance
      BAA
      HIPAA
      GDPR
      FedRAMP
      Data residency
      Control register
      Evidence artifact
```

### S20 · Recap

::: doll
**Layer 1. The idea.** Five ideas hold across the whole module.

**Layer 2. Why.** Each idea blocks one failure from this module.

**Layer 3. How.** Build layers. Guard three points. Instrument fairness. Route by stakes. Evidence every control.

**Layer 4. Exam edge.** Each trap in this module breaks one of these five ideas.
:::

```mermaid
mindmap
  Five ideas
    Safety is layers
    Three points and fail closed
    Instrumented not assumed
    Route by stakes
    Evidence proves the control
```

| # | Idea | Short form |
|---|---|---|
| 1 | Safety is a stack of layers | Training covers broad harm. Your layer covers your rules. Name the blind spot of each layer. |
| 2 | Three control points, one failure direction | Input screening, output screening, and tool-call authorization answer different questions. Fail closed for risky decisions. |
| 3 | Fairness and transparency are instrumented | Unequal outcomes enter at points you control. Log each decision so it can be reconstructed. |
| 4 | Route review by stakes | Confidence, reversibility, and cost decide which decisions a person reviews. |
| 5 | Compliant route plus evidenced controls | Each obligation needs a control, an owner, and a living evidence artifact. |

The source says the next module moves from building to handing off and stewarding the deployment. The control register and the layered boundary become the baseline for that handoff.

Sources listed in the source:

- Building with the Claude API (Skilljar Course 4). Used for model graders, tool-call mechanics, structured outputs, and the evaluator pattern.
- platform.claude.com/docs. Used for content moderation, the guardrails guide, streaming refusals, and structured outputs.
- anthropic.com. Used for the January 2026 constitution and current safety posture.
- Anthropic Trust Center and Privacy Center. Used for HIPAA, FedRAMP, and data-residency posture.
- Architect M1 and M2 storyboards. Used as references for earlier topics.

The source closes with this line: control design, evidence collection, owner assignment, and audit readiness.

## Discovery

### S02 · A discovery call is structured elicitation

::: doll
**Layer 1. The idea.** Discovery is a structured interview that ends with written requirements.

**Layer 2. Why.** Stakeholders describe business goals, not the constraints a design needs. Without a written record, the design inherits your assumptions. The mismatch appears late, when change costs the most.

**Layer 3. How.** Three steps: listen, translate, write down. Then four questions force each statement into requirements.

```mermaid
flowchart LR
  A[Listen to the business goal] --> B[Translate into requirements] --> C[Write down before moving on]
```

The four questions:

| Question | What it captures |
|---|---|
| What the system must do | Capabilities as business outcomes. Separates Claude's work from existing systems and humans. |
| What the system must not do | Boundaries, prohibited actions, and cases that must route to a human. Ask for these directly. |
| What the system must cost | Budget limits in terms the stakeholder controls. Latency target, cost ceiling, or volume forecast. |
| What the system must prove | Evidence the deployment must produce. Proof obligations in regulated work. |

The output is a translation table. One row per item.

| Stakeholder says | Hidden constraint | Architecture decision | Assumption to confirm |
|---|---|---|---|
| "We want this to feel smooth." | Latency budget. Failures must not expose internals. | Set a p95 latency target. Design a safe failure state. | "Smooth" means perceived speed and continuous flow. |
| "It just needs to read the form and route it." | Routing may be a fixed business rule. | Keep routing in the rule engine. Claude extracts. The system routes. | Routing logic is owned outside the model. Confirm the owner. |
| "Clinicians will review the output anyway." | A licensed human must authorize output before it enters a record. | Build a human authorization step as a mandatory checkpoint. | Review is an architectural gate. Confirm authority and timing. |
| "We are in healthcare, so be careful with data." | Likely a proof obligation under a health-privacy regime. | Treat audit trail and data handling evidence as a core requirement. | Covered workflow. Confirm scope with compliance. |

**Layer 4. Exam edge.** Cost, complexity, and risk are named in the source. Cost: a long discovery call is cheaper than a redesign. Risk: an unstated constraint becomes a production review blocker.
:::

::: trap
**Watch out.** Tempting: write "smooth" or "fast" as the requirement. Right idea: ask what would break it, then write a testable, bounded constraint.
:::

::: example
**Example.** "We want this to feel smooth" becomes four things. A latency target, an integration requirement, a handoff rule, and a safe failure path.
:::

::: key
**Remember.** A testable and bounded constraint is what the design is built against.
:::

### S03 · Watch Out: turned into a design session

::: doll
**Layer 1. The idea.** A discovery call turned into a design session too early, and the questions stopped.

**Layer 2. Why.** A sketch feels productive. The stakeholder likes seeing progress. Then the questions that find constraints stop.

**Layer 3. How.** A hospital network wanted clinical notes drafted from nurse dictation. The Architect proposed a sketch. The constraints came out two weeks later in a compliance review.

```mermaid
flowchart LR
  A[Stakeholder calls review a quick check] --> B[Architect sketches the design] --> C[Questions stop] --> D[Constraints found in compliance review]
```

| Constraint found late | What the source says |
|---|---|
| A clinician must authorize output | A required gate, not an optional addition |
| Dictation holds protected health information | It needed handling the workflow required |
| Two states with different retention rules | A single-region design missed this |

**Layer 4. Exam edge.** A plausible sketch is the danger. It makes the stakeholder assume the questions are answered. Finish the four-category questions before you propose anything.
:::

::: trap
**Watch out.** Tempting: treat "it is just a review" as a small detail. Right idea: every "it is just a review" is a constraint to chase.
:::

::: key
**Remember.** A confident sketch does not answer the discovery questions.
:::

### S04 · Checkpoint: find the undocumented assumption

::: doll
**Layer 1. The idea.** One requirement has no stakeholder source. Find it.

**Layer 2. Why.** Nobody remembers deciding an unsourced assumption. It can become a blocker late in review.

**Layer 3. How.** Items 1 to 3 trace to a statement. Item 4 does not.

| Item | Requirement | Traces to |
|---|---|---|
| 1 | Claude drafts the customer email, but a person actually sends it. | "Draft the reply, but we send it ourselves." |
| 2 | Responses must return within a two-second perceived budget. | "It has to feel instant to the user." |
| 3 | Refunds above the threshold route to a human approver. | "Anything big requires a person's sign off." |
| 4 | Conversation transcripts are retained for sixty days for analytics. | No statement supports it. |

**Layer 4. Exam edge.** Item 2 looks like the odd one out, because it is a number. It still traces to a statement.
:::

::: check
**Checkpoint. Part 1.** Which item is the undocumented assumption?

**Answer.** D. Item 4, sixty-day transcript retention.

**Why.** The stakeholder never stated a retention period. Retention in a customer-data workflow is a must-prove constraint. The top wrong option is B. Item 2 traces to "It has to feel instant to the user."
:::

::: check
**Checkpoint. Part 2.** Which statement should item 4 trace back to?

**Answer.** D. No stakeholder statement supports this item.

**Why.** Item 4 has no source, so it is an assumption. The top wrong option is A. That statement supports item 1, not item 4.
:::

::: key
**Remember.** Ask the retention question in the must-prove category. Or label the item as an assumption with an owner to confirm.
:::

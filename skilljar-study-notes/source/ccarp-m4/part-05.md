## Documentation

### S11 · Documentation for handoff and audit

::: doll
**Layer 1. The idea.** Handoff docs must let an outsider make a safe change.

**Layer 2. Why.** Without the reasoning, a successor cannot tell which choices carry weight. A diagram shows what the system is. It does not show why.

**Layer 3. How.** One document serves three readers. Each reader needs something different.

```mermaid
mindmap
  Handoff document
    Inheriting engineer
    Compliance reviewer
    Returning Architect
```

- Inheriting engineer: needs the rejected alternatives and why each was rejected.
- Compliance reviewer: needs each obligation, its control, its owner, and its evidence.
- Returning Architect: needs dated decisions, labeled assumptions, and open items with owners.

| Field | What it captures | Main reader |
|---|---|---|
| Decision | The choice made, with the date | All three readers |
| Rejected alternatives | Options considered but not chosen | Handoff recipient |
| Tradeoff named | Gains, costs, and reversal implications | Handoff recipient and returning Architect |
| Owner | Who owns the decision or control going forward | Compliance reviewer and handoff recipient |
| Evidence artifact | Proof that a control is operating | Compliance reviewer |
| Audit-ready status | Whether the evidence is current and sufficient | Compliance reviewer |

**Layer 4. Exam edge.** The test: can a competent Architect who was not present make a safe change? If not, the document is not complete.
:::

::: trap
**Watch out.** Tempting: a detailed diagram is complete documentation. Right idea: add the rejected alternatives, the tradeoff, and the evidence.
:::

::: key
**Remember.** A statement that a control exists is not enough. A reviewer needs evidence.
:::

### S12 · Watch Out: rationale lived in the Architect's head

::: doll
**Layer 1. The idea.** Rationale that stays in one person's head leaves with that person.

**Layer 2. Why.** Writing it down feels redundant to the author. Urgent work crowds it out. Then the reason is gone.

**Layer 3. How.** A financial-services engagement. The Architect left in week twelve after launch.

| Stage | What happened | What the document carried |
|---|---|---|
| Launch | Context strategy chosen to keep regulated data in-region | Diagram of the final design |
| Handoff | Original Architect leaves in week twelve. No design sessions recorded. | Diagram with no rejected alternatives and no rationale |
| Change | Performance issue. Replacement switches the context strategy. | Nothing explained the original choice |
| Failure | Switch reintroduces a data-handling pattern that breaks the residency rule | The reason existed only in the departed Architect's head |

```mermaid
flowchart LR
  A[Rationale not written] --> B[Architect leaves] --> C[Successor sees only the diagram] --> D[Strategy switched] --> E[Residency rule broken]
```

**Layer 4. Exam edge.** The replacement was competent. The missing row was the cause. Record the decision, the rejected options, and the tradeoff.
:::

::: trap
**Watch out.** Tempting: a diagram is enough for a successor. Right idea: a diagram shows what. Only the decision log shows why.
:::

::: key
**Remember.** If the reasoning is never written, it leaves with you.
:::

### S13 · Checkpoint: place the documentation artifacts

::: doll
**Layer 1. The idea.** Each artifact has one main reader. Place it on the plane.

**Layer 2. Why.** The handoff reader needs intention. The compliance reviewer needs evidence. A mix-up confuses both.

**Layer 3. How.** The plane has two axes. Left to right: handoff recipient to compliance reviewer. Top to bottom: documents intention to documents evidence.

```mermaid
quadrantChart
  title Documentation artifacts
  x-axis Handoff recipient --> Compliance reviewer
  y-axis Documents evidence --> Documents intention
  quadrant-1 Compliance Intention
  quadrant-2 Handoff Intention
  quadrant-3 Handoff Evidence
  quadrant-4 Compliance Evidence
  Architecture diagram: [0.2, 0.85]
  Decision log with rationale: [0.3, 0.7]
  Assumption register: [0.15, 0.6]
  Deployment runbook: [0.2, 0.2]
  Control register with evidence links: [0.8, 0.2]
  Test result summary: [0.75, 0.3]
```

| Artifact | Zone | Why |
|---|---|---|
| Architecture diagram | Handoff Intention | Shows what the system is. Documents intention. |
| Decision log with rationale | Handoff Intention | Records each choice and its rejected options for the successor. |
| Assumption register | Handoff Intention | Assumptions are labeled as assumptions for the returning Architect. |
| Deployment runbook | Handoff Evidence | Not in source for the full reason. The answer key places it here. |
| Control register with evidence links | Compliance Evidence | Maps each obligation to a control, an owner, and evidence. |
| Test-result summary | Compliance Evidence | Proof that a control operates. |

**Layer 4. Exam edge.** The diagram looks authoritative. It documents intention, not evidence. A reviewer cannot accept it as proof.
:::

::: check
**Checkpoint.** Place six artifact cards on the plane.

**Answer.** Architecture diagram, decision log, and assumption register go to Handoff Intention. Deployment runbook goes to Handoff Evidence. Control register and test-result summary go to Compliance Evidence.

**Why.** Intention is for the successor. Evidence is for the reviewer. The top wrong option is the diagram in an evidence zone. A diagram documents intention.
:::

::: key
**Remember.** Intention is for the successor. Evidence is for the reviewer.
:::

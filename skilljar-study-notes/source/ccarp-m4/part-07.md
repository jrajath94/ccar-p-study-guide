## Wrap-up and Module Complete

### S17 · Cumulative: architect a regulated multi-platform deployment

::: doll
**Layer 1. The idea.** Seven linked decisions for one regulated deployment.

**Layer 2. Why.** Each decision limits the next one. Treat the seven as one design. Separate answers can contradict each other.

**Layer 3. How.** The brief: a regional healthcare network. Nurses dictate patient interactions. The assistant drafts the note. A licensed clinician authorizes every note. The deployment has a health-privacy obligation, an audit-trail requirement, and a data-residency rule. The partner is standardized on AWS. The deployment is four weeks in. The CFO wants to know what it is worth.

```mermaid
flowchart LR
  A[Discovery] --> B[Tradeoff] --> C[Feedback loop] --> D[Documentation] --> E[Entry point] --> F[Outcome document] --> G[Phase gate]
```

| # | Decision | Model answer in short |
|---|---|---|
| 1 | Discovery | Must-prove constraint: health-privacy obligation with an audit-trail requirement. |
| 2 | Tradeoff | Trim logging for latency. Gain: faster response. Give up: audit detail. Reversal: redesign. |
| 3 | Feedback loop | Quarterly output audit. Trigger on calendar. Owner: compliance lead. |
| 4 | Documentation | In-region execution row. Rejected: global Bedrock endpoint. |
| 5 | Entry point | Primary: AWS Bedrock, in-region. Secondary: Direct API. Set the region explicitly. |
| 6 | Outcome document | Before and after clinical note time. Control: clinician-authorization log. |
| 7 | Phase transition | Gate not yet met at week four. The after metric needs more runtime. |

**Layer 4. Exam edge.** The seven are linked. The clinician gate in decision 1 limits the latency tradeoff in decision 2. The residency rule in decision 5 comes from the must-prove constraint in decision 1.
:::

::: check
**Checkpoint. Decision 1.** Name the must-prove constraint and the one requirement row it forces.

**Answer.** The health-privacy obligation with the audit-trail requirement. Row: every model-generated note reviewed by a licensed clinician has an auditable record, traceable to the interaction. Assumption: scope confirmed with compliance.

**Why.** The workflow carries a formal proof obligation. Tempting wrong idea: a latency target. The brief's governing constraint is the audit and privacy obligation.
:::

::: check
**Checkpoint. Decision 2.** Frame the tradeoff of trimming logging for latency, in three elements.

**Answer.** Gain: faster perceived response and a smoother clinician workflow. Give up: per-interaction audit detail. Reversal cost: restoring logging needs a redesign of the interaction layer. Any gap is a compliance exposure to disclose and remediate.

**Why.** Once the system is built around the latency gain, reversal is expensive. Tempting wrong idea: two elements only, gain and give up.
:::

::: check
**Checkpoint. Decision 3.** Define one governance row for the required output audit.

**Answer.** Signal: periodic output audit against the health-privacy documentation standard. Trigger: calendar, quarterly, regardless of eval scores or error rates. Owner: compliance lead. Action: stakeholder review, with the audit record sent to the compliance officer.

**Why.** A scheduled audit fires whatever the metrics show. Tempting wrong idea: an eval-score trigger.
:::

::: check
**Checkpoint. Decision 4.** Name the decision-log row a successor must not lose, and its rejected alternative.

**Answer.** Row: context strategy, explicit in-region execution via Bedrock, not a global endpoint. Rejected alternative: global Bedrock endpoint for simpler configuration. Tradeoff: simpler setup versus data-residency compliance.

**Why.** A successor may switch to a global endpoint to fix performance, then break residency. The S12 postmortem shows this.
:::

::: check
**Checkpoint. Decision 5.** Pick the primary and secondary entry points, and name the configuration step.

**Answer.** Primary: AWS Bedrock, configured for explicit in-region execution. Secondary: Direct API for non-regulated back-end tasks. Configuration step: set the region parameter explicitly in the Bedrock client. Verify the HIPAA BAA or data sovereignty requirement.

**Why.** The partner is AWS-standardized, and residency governs. Tempting wrong idea: Direct API as primary. Default endpoint resolution can break residency.
:::

::: check
**Checkpoint. Decision 6.** Name the before and after business metric and the auditable control.

**Answer.** Before: average time from dictation to a completed, clinician-authorized note, measured at baseline. After: the same metric after deployment, with the same definition. Control: the clinician-authorization log, with a timestamped record for each note.

**Why.** The control makes the comparison auditable, not asserted. Tempting wrong idea: request volume or latency. Those are technical metrics.
:::

::: check
**Checkpoint. Decision 7.** Name the gate artifact for the next phase, and judge whether the gate is met.

**Answer.** Gate artifact: the outcome document, with before and after metrics, an auditable control, and a named measurement owner. Judgment: not yet met at week four. The after metric needs more post-deployment runtime.

**Why.** Action: name the owner, confirm the control logs, and schedule completion at a post-launch milestone. Tempting wrong idea: the gate is met because a baseline exists.
:::

::: key
**Remember.** Treat the seven decisions as one design. Their answers must agree.
:::

### S18 · Recap: five things that hold across everything here

::: doll
**Layer 1. The idea.** Five rules hold across the whole module.

**Layer 2. Why.** Each rule protects a later decision. Skipping one rule breaks the decisions that depend on it.

**Layer 3. How.** The five takeaways.

```mermaid
mindmap
  Module recap
    Structured discovery
    Tradeoffs and GTM
    Feedback loops and SLA
    Documentation for handoff and audit
    Entry point and outcomes
```

| No. | Takeaway | Key action |
|---|---|---|
| 01 | Structured discovery | Use four categories. Translate every preference. Label assumptions. |
| 02 | Communicating tradeoffs and GTM | Give three elements, including reversal cost. Partner Track: demo and joint scoping. |
| 03 | Feedback loops and SLA management | Map signals to triggers, actions, and owners. Wire regulated checks to a schedule. |
| 04 | Documentation for handoff and audit | Write the decision, the rejected options, and the tradeoff. Carry the control register forward. |
| 05 | Entry point selection and outcomes | Route on latency, compliance, and cost. Capture the before metric, control, and reuse note. |

The source lists these sources for the module:
- Building with the Claude API (Skilljar).
- Claude 101 (Skilljar). Its model-family and context-window content is not in the course.
- AI Capabilities and Limitations (Skilljar).
- platform.claude.com/docs for model names and route availability.
- anthropic.com partner program documentation.
- Anthropic Applied AI team documentation.

The next module covers team enablement and operational productivity.

**Layer 4. Exam edge.** Takeaway 02 includes Partner Track content. The source marks it not tested by the Architect exam.
:::

::: trap
**Watch out.** Tempting: Partner Track items are part of the exam. Right idea: the source says Partner Track content is not tested by the Architect exam.
:::

### GLOSSARY · Glossary

::: doll
**Layer 1. The idea.** Key terms used across this module, in alphabetical order.

**Layer 2. Why.** The terms return in the screens and the checkpoints. Learn the exact meaning of each one.

**Layer 3. How.** Nineteen terms, shown in the table below.

| Term | Meaning in short |
|---|---|
| Control register | Maps each regulatory obligation to a control, an owner, and an evidence artifact. |
| Decision log (with rationale) | Records the decision, the rejected options, and the tradeoff each resolved. |
| Deployment lifecycle | Discovery, design, handoff, monitoring, and iteration. |
| Discovery | Structured elicitation with three steps: listen, translate, write down. |
| Documentation completeness | A competent Architect who was not in the room can make a safe change. |
| Entry-point-responsibility map | Which entry point owns which task, and why. Written before integration. |
| Evidence artifact | Concrete proof that a control operates. A claim with no artifact is not proof. |
| Feedback loop | The decision layer above observability. Maps each signal to a trigger, an owner, and an action. |
| Governance table | Maps each production signal to a trigger, an action, and any regulated checkpoint. |
| Joint scoping | A working session with the Anthropic Applied AI team. |
| Limit placement | Naming one or two limits early as intentional scope boundaries. |
| Outcome document | Makes a deployment's value clear. Six fields. |
| Requirement vs assumption | A requirement traces to a statement. An assumption does not. |
| Reversal cost | The cost of undoing a decision after the system is built around it. |
| Scenario-specific demo | A demo built on the buyer's workflow, data, and constraints. |
| SLA (Service Level Agreement) | Names what is measured, what counts as a breach, and what happens next. |
| Tradeoff framing | Gain, give up, reversal cost, and compliance posture, for a stakeholder to act on. |
| Translation (discovery) | Turns a preference into a testable, bounded constraint. |
| Translation table | One row per item: the statement, the constraint, the decision, and the assumption. |

**Layer 4. Exam edge.** Requirement vs assumption ties to S04. Reversal cost ties to S05, S06, and S07.
:::

### CERT · Module Complete

::: doll
**Layer 1. The idea.** Module 4 is complete. The next module is M5.

**Layer 2. Why.** The screen links this module to the full certification path, so you can see where it fits.

**Layer 3. How.** The path has five modules. M4 is the current one.

```mermaid
flowchart LR
  A[M3 Responsible AI Safety and Risk] --> B[M4 Stakeholder Engagement and GTM] --> C[M5 Team Enablement]
```

| Module | Title |
|---|---|
| M1 | Claude Platform and Solution Design |
| M2 | Enterprise Integration and Production |
| M3 | Responsible AI, Safety and Risk |
| M4 | Stakeholder Engagement, Lifecycle and Go-to-Market (you are here) |
| M5 | Team Enablement and Operational Productivity (up next) |

**Layer 4. Exam edge.** The static text reads "0 of 0 checkpoints passed." The page script then replaces it with a checkpoint count. Exam content: Not in source here.
:::

::: key
**Remember.** The deployment is only as durable as its documentation, governance, and outcome evidence.
:::

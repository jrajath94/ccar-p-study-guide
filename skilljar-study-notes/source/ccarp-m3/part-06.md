## Compliance

### S16 · Compliance obligation to control

::: doll
**Layer 1. The idea.** Each compliance rule needs a control, a named owner, and proof.

**Layer 2. Why.** Frameworks state outcomes, not controls. A compliant route alone does not prove the rule is followed.

**Layer 3. How.** For each obligation, write three things. A specific technical control. An accountable owner. An evidence artifact that shows the control is live.

**Layer 4. Exam edge.** The evidence artifact is the item most often missed. Training use and retention are two separate claims.
:::

A compliant entry point comes first. Frameworks such as HIPAA, GDPR, FedRAMP, attorney-client privilege, and data-residency policy rule routes in or out. That is a prerequisite. The next step is the control, the owner, and the evidence.

Frameworks such as GDPR, HIPAA, and FedRAMP state outcomes. You supply the technical control. You also supply the proof it operates.

```mermaid
flowchart LR
  A[Obligation] --> B[Technical control]
  B --> C[Named owner]
  C --> D[Evidence artifact]
  D --> E[Reviewer checks it]
```

#### Obligation, control, evidence, owner

| Obligation (framework) | Technical control | Evidence a reviewer accepts | Owner |
|---|---|---|---|
| Protected health data handled under an agreement (HIPAA) | Use only a HIPAA-ready Enterprise plan or first-party API under a signed Business Associate Agreement. HIPAA compliance enabled. Only eligible features in scope. | The signed BAA. The admin setting showing HIPAA compliance enabled. The eligible-feature list. | Security lead |
| US government workload at the required impact level (FedRAMP) | Deliver through an Anthropic-documented authorized route that meets the required impact level. | The authorization record for the chosen route. Confirmation the workload runs only on it. | Platform owner |
| Data handled and stored in an approved region (data residency) | Configure supported regional processing and storage. Check that logs, caches, monitoring, and retention stay in the boundary. | The residency configuration. A data-flow record showing where every copy lives. | Data owner |
| Decisions reconstructable on demand (transparency, cross-framework) | Decision logging, retained and queryable for the required period. | A sample reconstruction of one decision from the live log. | Architect |

#### Training use and retention are two claims

- Data may be excluded from model training by default.
- The same data can still be retained or monitored for logging, abuse prevention, legal compliance, or configured audit purposes.
- Do not merge these into one claim.

#### What a reviewer accepts

- Accepted: a signed agreement, a configuration screen, an authorization record, or a returned log query.
- Not accepted: a design document with a control, but no owner and no evidence.
- A control no one can demonstrate looks the same as a control that is not running.

Cost, complexity, and risk from the source:

- Cost: evidence work is ongoing. Configurations drift and artifacts go stale. Revalidate the register on a regular cadence.
- Complexity: each obligation needs a control, an owner, and a living artifact. Security, legal, and platform owners must agree who holds what.
- Risk: a control with no owner and no evidence is invisible at audit. The gap shows up in review, the costliest place to find it.

::: key
**Remember.** A control is a claim. An evidence artifact is the proof.
:::

::: trap
**Watch out.** Forgetting the evidence artifact. The right idea: every obligation needs a control, an owner, and an artifact.
:::

### S17 · Watch Out: entry point selection

::: doll
**Layer 1. The idea.** A compliant route is not proof of compliance.

**Layer 2. Why.** Passing the route check gives a quick, visible result. Proof is extra work. The proof is checked months later.

**Layer 3. How.** A team picked a compliant route. The residency control was right on paper. Later, a logging change wrote metadata to a second region. Nobody owned it, and no artifact tracked it.

**Layer 4. Exam edge.** A control can be real at design time and false in production. Only a living artifact catches the change.
:::

```mermaid
flowchart LR
  A[Compliant route chosen] --> B[Design document only]
  B --> C[No owner and no logging]
  C --> D[Logging config changes]
  D --> E[Metadata written to second region]
  E --> F[Found at audit not design]
```

::: example
**Example.** A reviewer asked for evidence that data stayed in-region. The team had a design document. It had no data-flow record.
:::

::: trap
**Watch out.** "We chose a compliant route, so compliance is done." The right idea: the route is a prerequisite. Each obligation still needs a control, an owner, and an artifact.
:::

### S18 · Justify the control choice

::: doll
**Layer 1. The idea.** Pick the control, and the reason a reviewer accepts as proof.

**Layer 2. Why.** A control with no inspectable artifact is a claim. It is not proof.

**Layer 3. How.** The obligation is HIPAA. Choose the control. Then name the single reason it counts as evidence.

**Layer 4. Exam edge.** Right control with a weak reason fails. A runtime filter is not evidence of a formal agreement.
:::

::: check
**Checkpoint.** Which control evidences HIPAA handling under a formal agreement, and why does it count?

Options:

- A. A HIPAA-ready plan or first-party API under a signed BAA. The signed agreement plus the enabled configuration is the artifact a reviewer can inspect.
- B. A HIPAA-ready plan under a signed BAA. The model is instructed to handle health data carefully.
- C. A model-based content filter on health terms. It catches sensitive data at runtime.

**Answer.** A.

**Why.** A names a control and an inspectable artifact. B has the right control but a weak reason, because an instruction is not evidence. C does not evidence the agreement at all, so it is the wrong control.
:::

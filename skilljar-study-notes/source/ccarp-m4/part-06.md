## Entry Point and Outcomes

### S14 · Entry point selection and the outcome document

::: doll
**Layer 1. The idea.** Pick the route, then prove value with a before and after metric.

**Layer 2. Why.** A deployment on more than one platform shows new problems. Model names differ. Features can lag. Regions need explicit setup. A default global endpoint can break a residency rule. The outcome document makes the value clear to people outside the build.

**Layer 3. How.** Compare four routes on latency, compliance, and when to pick each one.

| Platform | Latency profile | Compliance posture | When to pick it |
|---|---|---|---|
| Direct Anthropic API | Newest features first, with the fewest additional hops | Strong default. Confirm coverage by configuration. | Use by default unless a procurement or residency rule points elsewhere |
| AWS Bedrock | Region-configurable. Possible feature lag versus direct. | Fits AWS-centric procurement and region rules when configured explicitly | Partner is standardized on AWS and needs in-region execution |
| GCP Vertex AI | Region-configurable. Possible feature lag versus direct. | Fits GCP-centric procurement and region rules when configured explicitly | Partner is standardized on GCP with a Vertex procurement path |
| Microsoft Foundry (Azure) route | Varies by hosting form. Hosted-on-Azure models run inference in the partner's Azure environment (GA). Hosted-on-Anthropic models route to Anthropic infrastructure. | Verify residency and coverage per route. Do not assume from the platform name. | Partner procurement or residency posture requires that route |

Multi-entry-point apps need a map first. The map says which entry point owns which task, and why. Write it before the first integration code.

```mermaid
flowchart LR
  A[Entry point responsibility map] --> B[Integration code]
```

The outcome document has six fields.

| Field | What it records |
|---|---|
| Use case with scope boundary | What the deployment does, and what it does not do |
| Metric before | The business metric before deployment |
| Metric after | The same metric after deployment, with the same definition |
| Control in place | What makes the before and after comparison auditable |
| Measurement owner | Who owns ongoing measurement after the engagement closes |
| Reuse potential | How the pattern transfers to other customers or engagements |

**Partner Track.** The reuse framing and the Reuse potential field are Partner Track content. The rest of the outcome document is on-blueprint.

**Layer 4. Exam edge.** The source says entry point facts change. Each specific claim is re-verified against platform.claude.com/docs and anthropic.com at build time. This screen does not say the reuse content is not tested. Exam status of that content: Not in source here. See S05 and S18.
:::

::: trap
**Watch out.** Tempting: a default configuration is safe. Right idea: defaulting to a global endpoint is the common pattern that breaks a residency requirement.
:::

::: key
**Remember.** Choose the route on latency, compliance, and cost. Then write the entry point map before coding.
:::

### S15 · Watch Out: outcome document measured the wrong thing

::: doll
**Layer 1. The idea.** Technical metrics show the system runs. They do not show what it changed.

**Layer 2. Why.** A sponsor must justify more spend to a CFO. The CFO asks about business results. Volume and latency do not answer that question.

**Layer 3. How.** The sponsor opened with these numbers. Forty thousand requests a month. Sub-two-second average latency. An error rate under half a percent. The CFO asked what the deployment produced. The document could not say.

| Item | In the document? | What the CFO needed |
|---|---|---|
| Request volume | Yes | Not a business outcome |
| Average latency | Yes | Not a business outcome |
| Error rate | Yes | Not a business outcome |
| Business metric before | No | Claim processing time before deployment |
| Business metric after | No | Claim processing time after deployment |
| Control that makes the comparison auditable | No | The auditable control |

**Layer 4. Exam edge.** Without the before number there is no story. Without the control, the after number is only an assertion.
:::

::: trap
**Watch out.** Tempting: export the metrics that are easiest to get. Right idea: the easy metrics rarely justify cost. Use the before and after business metric, plus the control.
:::

::: key
**Remember.** A metrics-only document cannot justify expansion.
:::

### S16 · Checkpoint: pick the platform and the required outcome fields

::: doll
**Layer 1. The idea.** Three inputs decide the platform and the outcome fields.

**Layer 2. Why.** The governing criterion decides first. Under a strict obligation, residency decides before latency or cost. Strict obligations also need an auditable control and a named owner.

**Layer 3. How.** Set cloud, obligation, and constraint. Then choose the primary platform, the secondary platform, and the outcome fields. The calculator uses these rows.

| Cloud | Obligation | Constraint | Primary platform | Secondary platform | Outcome fields |
|---|---|---|---|---|---|
| AWS | Strict | Compliance-sensitive | AWS Bedrock, configured for explicit in-region execution. Verify the specific compliance requirement. | Direct Anthropic API for non-regulated back-end tasks where the newest features matter and no residency rule apply | Control in place (auditable) + Measurement owner |
| AWS | Strict | Latency-sensitive | AWS Bedrock, configured for explicit in-region execution | Direct Anthropic API where the residency rule does not apply | Control in place (auditable) + Measurement owner |
| AWS | Moderate | Latency-sensitive | AWS Bedrock, region-configured to match procurement | Direct Anthropic API for lowest-latency non-regulated tasks | Metric before + Metric after |
| GCP | Strict | Compliance-sensitive | GCP Vertex AI, configured for explicit in-region execution | Direct Anthropic API for non-regulated tasks | Control in place (auditable) + Measurement owner |
| Direct (no cloud) | None | Latency-sensitive | Direct Anthropic API, newest features, fewest hops | None required | Metric before + Metric after |
| Direct (no cloud) | None | Cost-sensitive | Direct Anthropic API with prompt caching and model tiering | None required | Metric before + Metric after + Reuse potential |

For a combination not in the table, the calculator follows these rules.

| Input | Rule |
|---|---|
| Cloud gives primary | AWS gives AWS Bedrock. GCP gives GCP Vertex AI. Microsoft Foundry gives Microsoft Foundry route (verify residency). Direct gives Direct Anthropic API. |
| Cloud gives secondary | Any cloud gives Direct Anthropic API for non-regulated tasks. Direct gives None required. |
| Strict obligation | Outcome fields are Control in place (auditable) and Measurement owner. |
| Other obligations | Outcome fields are Metric before and Metric after. |

The governing criterion is residency for a strict obligation. It is procurement fit for a moderate obligation. It is latency or cost preference when there is no obligation.

**Layer 4. Exam edge.** The source says to verify the specific compliance requirement against the Bedrock configuration in use. Examples: HIPAA BAA or data sovereignty.
:::

::: example
**Example.** AWS, Strict, Compliance-sensitive. Primary: AWS Bedrock, configured for explicit in-region execution. Secondary: Direct Anthropic API for non-regulated back-end tasks. Fields: Control in place (auditable) and Measurement owner. Residency decides the platform because the partner is AWS-standardized.
:::

::: check
**Checkpoint.** Set cloud, obligation, and constraint. Pick the primary, the secondary, and the fields.

**Answer.** Use the matching row in the table above. For AWS, Strict, Compliance-sensitive, the answer is AWS Bedrock in-region, Direct API secondary, and control plus owner fields.

**Why.** A strict obligation makes residency the governing criterion. The top wrong option is Direct Anthropic API as the primary. It breaks the AWS standardization and the residency rule.
:::

::: key
**Remember.** Under a strict obligation, residency decides the platform first. Then fields must show control and owner.
:::

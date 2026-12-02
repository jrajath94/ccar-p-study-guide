## Tradeoffs and GTM

### S05 · Present a tradeoff so stakeholders can act

::: doll
**Layer 1. The idea.** Show each option with gain, cost, and reversal cost so stakeholders can decide.

**Layer 2. Why.** A conclusion alone looks clear but is weak. The downside shows up later. The stakeholder then feels they approved something they did not understand.

**Layer 3. How.** Use four questions. Then present the decision as a package.

```mermaid
flowchart LR
  A[What do we gain] --> B[What do we give up] --> C[What if we reverse it later] --> D[What does it do to compliance]
```

| Architectural decision | What you gain | What you give up | Cost of a reversed, wrong choice |
|---|---|---|---|
| Larger context window instead of retrieval over chunks | Simpler start. Full document in view. Fewer moving parts. | Higher per-call cost and slower responses at volume. Prompt caching can recover much of the input cost for static content. | Rework after cost spikes, plus a credibility hit. |
| Trade logging detail for lower latency | Faster perceived response. Smoother user experience. | Less visibility into each interaction. | In a regulated workload, a compliance gap that needs remediation. |
| Single delivery route instead of multi-platform | Lower build complexity. One consistent auth and logging profile. | Less flexibility for regional, compliance, or procurement needs. | A delayed or blocked cutover if the route cannot meet a late residency need. |

Present the package, not a verdict. The package holds the options, the criteria, the recommendation, and the remaining risks.

**Layer 4. Exam edge.** The third question changes the meeting. It moves the talk from the technical answer to the business choice.

**Partner Track. Not tested by the Architect exam.** Demo design uses four decisions.

| Design decision | What the Architect decides | Why it matters |
|---|---|---|
| Scenario selection | A workflow the buyer knows well | Buyers trust what feels familiar |
| Limit placement | One or two limits, named early | Early honesty reads as discipline |
| Sales team collaboration | Shape the narrative with sales before building | Avoids answering questions the buyer never asked |
| Data preparation | Data that matches the buyer's structure and volume | Buyers judge the demo by its data |

Objections fall into three categories. Each needs a different response.

| Objection type | The buyer asks |
|---|---|
| Capability | Can the system do the thing at all? |
| Governance and compliance | Can the deployment be trusted, controlled, and evidenced? |
| Design choice | Why this choice instead of another? |

Joint scoping needs three prepared items. A documented view of requirements and constraints. A proposed pattern with tradeoffs named. A short list of open questions for the Applied AI team.
:::

::: trap
**Watch out.** Tempting: a capabilities demo that shows generic features. Right idea: a scenario-specific demo shows the buyer's own problem. A capabilities demo creates interest. Only the scenario demo creates confidence.
:::

::: example
**Example.** Decide in advance to name one or two limits. Ask: What is the limit? Why does it exist? What happens if the use case needs to go beyond it?
:::

::: key
**Remember.** Name the reversal cost, especially when the design feels obviously simpler.
:::

### S06 · Watch Out: approval was not an informed choice

::: doll
**Layer 1. The idea.** A yes is not informed when the reversal cost was never named.

**Layer 2. Why.** The presentation was accurate and the room felt aligned. The CTO heard a per-call number and a simplicity case. Both were accurate. The third element never came up.

**Layer 3. How.** The Architect recommended the larger context window. The CTO asked about cost per call. The answer was about four cents per interaction. The CTO approved. Six weeks later, the production invoice showed the higher cost.

| Tradeoff element | Said in the room? | Result |
|---|---|---|
| What it gains: simplicity | Yes | Accepted |
| Per-call cost | Yes, answered as asked | Approved as a per-call number |
| Reversal cost | No | The load-bearing element was missing |

The CTO wrote: "I approved a direction, not a number."

```mermaid
flowchart LR
  A[Accurate presentation] --> B[Cost per call answered] --> C[Yes approved] --> D[Invoice arrives six weeks later] --> E[Reversal cost surfaces]
```

**Layer 4. Exam edge.** An accurate answer can still answer the wrong question. Name all three elements every time.
:::

::: trap
**Watch out.** Tempting: a stakeholder said yes, so the decision is informed. Right idea: check that the reversal cost was stated, not only the per-call number.
:::

::: key
**Remember.** An accurate presentation can still answer the wrong question.
:::

### S07 · Checkpoint: recommend the option and name the missing element

::: doll
**Layer 1. The idea.** Pick the option that fits the constraints, then name the missing element.

**Layer 2. Why.** A tradeoff with a missing element can still look approved. The missing element often decides the outcome.

**Layer 3. How.** The briefing: an insurer drafts adjuster replies. State insurance regulation applies. The regulation has an audit-trail obligation. Volume is high and steady.

| Option | Presentation as shown | Verdict |
|---|---|---|
| A | Logging built in. Gains a full audit trail and a quality gate. Gives up a small latency cost. Reversal is minor. | Recommend this option. |
| B | Trades logging for lower latency. Gains faster responses. Gives up per-interaction audit detail. | Missing element is the reversal cost. |
| C | Single call, no logging, no human gate, lowest build cost. | Wrong for the stated constraints. |

**Layer 4. Exam edge.** Option B names what it gains and what it gives up. It does not name the reversal cost.
:::

::: check
**Checkpoint. Part 1.** Which option should you recommend?

**Answer.** A. Option A, logging built in, full audit trail.

**Why.** It fits the audit-trail obligation. The top wrong option is C. It has no logging and no human gate, which breaks the constraints.
:::

::: check
**Checkpoint. Part 2.** What single element is missing from Option B's presentation?

**Answer.** C. The reversal cost, what it costs to restore logging after the design depends on the latency gain.

**Why.** Option B shows its gain and its give up. The top wrong option is B. Its audit detail loss is already named in the presentation.
:::

::: key
**Remember.** Option B has a gain and a give up. The missing piece is the reversal cost.
:::

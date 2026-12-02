## Sizing

### S08 · Use-case sizing and feasibility

::: doll
**Layer 1. The idea.** Sizing checks whether a business problem can meet the bar, before any code is written.

**Layer 2. Why.** A design that looks good can fail the budget or a constraint. Find that out before the contract is signed.

**Layer 3. How.** Model the cost. Scope the capabilities. Test the four AI properties. Give one verdict with its boundary conditions.

**Layer 4. Exam edge.** Every verdict has three forms. A constrained verdict must list its boundary condition.
:::

**Production readiness has two bars.** Output quality is checked with evals. System reliability is checked with architecture controls. Both bars must be met.

**Feasibility has three states.**

| Verdict | What it means | What to document |
|---|---|---|
| Feasible as scoped | The four AI properties favor Claude. Cost is within the ceiling. Latency p95 is within the SLA. | State the assumptions clearly. |
| Feasible with constraints | The design works only under conditions that must be enforced. | Document each constraint. For each violation, name the failure mode. |
| Not feasible | A capability fails in a way no control can fix within scope and budget. | Name the disqualifying constraint. Offer the business owner a choice if scope reduction changes the verdict. |

**How to size a use case.** Four inputs drive the model. Call volume, token budget per request, model tier, and sensitivity parameters.

1. Estimate call volume. Get the number from the business owner.
2. Set the token budget. Input tokens plus output tokens. Model the distribution, not only the average.
3. Project the monthly cost. Compare the result to the cost ceiling.
4. Run sensitivity analysis. What if call volume doubles? What if the tail grows?

The source adds three cost facts. Cache writes cost more than standard input. The default cache TTL is 5 minutes. Batch API gives a 50% price reduction and supports up to 100,000 requests per batch.

```mermaid
flowchart LR
  A[Estimate call volume] --> B[Set token budget]
  B --> C[Project monthly cost]
  C --> D[Run sensitivity analysis]
```

**How to scope a use case.** Four steps turn a business requirement into a scoped architecture.

1. Business requirement to capability list.
2. Capability list to architecture sketch. Decide who owns each capability.
3. Architecture sketch to boundary conditions.
4. Boundary conditions to scope in the SOW.

```mermaid
flowchart TD
  A[Business requirement] --> B[Capability list]
  B --> C[Architecture sketch]
  C --> D[Boundary conditions]
  D --> E[Scope in the SOW]
```

**Technical feasibility uses four AI properties.** Each property asks one question. Each has a design control.

| AI property | Feasibility question | How the design compensates |
|---|---|---|
| Next-token prediction | Does the task need probabilistic generation, or precision on specific values? | Generator-verifier loops. Code-based evals on extracted values. Tool calls for quantitative data. |
| Knowledge | Does the task need rare, contested, recent, or domain-specific information? | RAG for stable knowledge. Tool calls for live state. Flag uncertainty on contested claims. |
| Working memory | Do the inputs fit in the context window? | Chunking. Progressive context loading. Summaries across turns. Pipelines for large inputs. |
| Steerability | Are the instructions specific, concrete, and verifiable? | Explicit output schemas. Structured outputs. Code for numeric precision. Evaluator-optimizer loops. |

::: key
**Remember.** Three verdicts. Feasible as scoped. Feasible with constraints. Not feasible. Constrained verdicts name the boundary condition.
:::

**Business value and ROI mapping.** Feasibility does not prove the project is worth doing. ROI mapping answers that. Five pillars describe the business case.

```mermaid
mindmap
  Five ROI pillars
    Efficiency
    Transformation
    Productivity
    Solution cost
    Performance SLAs
```

The mapping uses four steps.

1. Name the baseline in a business unit. Measure it from the owner's own data.
2. Predict the post-deployment state in the same unit. Include human review cost.
3. Subtract the run cost from the sizing model. Build cost is handled in the payback step.
4. State the payback period and its sensitivity.

The ROI errors to avoid are below.

| Risk | Why it happens |
|---|---|
| Baseline is estimated, not measured | Missing data gets filled in from intuition. Finance finds it later. |
| Projection assumes full automation | The design needs human review. Labor falls but does not vanish. |
| Run cost taken from an average | Average cost understates the heavy tail. Net value looks too high. |

::: example
**Example.** A customer service agent with 1,000 conversations per day makes 1,000 Claude calls per day. Add any multi-turn continuation calls.
:::

**Cost, complexity, risk.**

- Cost: An average token count can underestimate cost. Fix it before you sign.
- Complexity: Skipping a property can miss a constraint. Working memory is the one most often missed.
- Risk: An undocumented constraint becomes an infeasible system in production.

::: trap
**Watch out.** The tempting idea: the demo works, so the use case is feasible. The right idea: a verdict needs the four AI properties and the cost ceiling.
:::

::: trap
**Watch out.** The tempting idea: an average token count is good enough. The right idea: model the distribution. Long requests drive the cost.
:::

::: trap
**Watch out.** The tempting idea: "feasible with constraints" is a soft yes. The right idea: the constraints are part of the design. Document them.
:::

### S09 · Watch Out: scoping call

::: doll
**Layer 1. The idea.** Do not give a feasibility verdict before you know the volume, size, and latency.

**Layer 2. Why.** A capability answer feels good early. It binds the team before the constraints are known.

**Layer 3. How.** Collect volume, input size, and latency first. Then decide the model tier and the design.

**Layer 4. Exam edge.** A verdict is only as sound as the constraints behind it.
:::

**The case.** A partner wanted a legal contract review assistant. The architect said yes and gave a six week estimate. Two weeks into the build, the partner shared three new facts.

- About 800 contracts a day.
- Some framework agreements run to 300 pages.
- Results are needed in under 30 seconds.

**What went wrong.** The verdict came before the three constraints. Those constraints are volume, input size, and latency.

- Context window: A 1 million token window can hold a 300-page contract. A 200k window may need chunking. The model tier decides this.
- Latency: 800 requests a day averages one request every 108 seconds. Volume is not the limit here. Task complexity and output length drive latency.

::: example
**Example.** 800 contracts per day means one request every 108 seconds. Sequential processing is viable at that volume.
:::

::: trap
**Watch out.** The tempting idea: confirm capability, then gather constraints later. The right idea: gather volume, input size, and latency before the verdict.
:::

::: key
**Remember.** The capability question is the first step, not the last.
:::

### S10 · Checkpoint: Justify the feasibility call

::: doll
**Layer 1. The idea.** Pick the verdict and the one constraint that drives it.

**Layer 2. Why.** A verdict alone is not defensible. The load-bearing constraint makes it defensible.

**Layer 3. How.** Check input size, volume, latency, cost, and the four AI properties. Find the one that decides the verdict.

**Layer 4. Exam edge.** Human review is a safeguard, not a feasibility constraint.
:::

::: check
**Checkpoint.** Three scenarios. Pick the verdict and the load-bearing constraint.

**Answer.** Scenario 1: B. Scenario 2: C. Scenario 3: A.

**Why.** The table gives each scenario. The wrong options are named in each row.

| Scenario | Short question | Answer | Why |
|---|---|---|---|
| 1 | Research assistant for 10-40 page reports. 50 reports per week. Briefings within 24 hours. $500/month ceiling. | B. Feasible as scoped. | Input fits the window. Volume, latency, and cost are in range at the Sonnet tier. Wrong option A: 10-40 pages fit the window without chunking. Wrong option C: a human gate is a design choice, not a constraint. |
| 2 | Delay predictor for 5,000 carrier emails per day. Under 10 seconds. $1,000/month ceiling. | C. Feasible with constraints. | The load-bearing constraint is extraction accuracy on a transactional write. It needs a code-based eval and a human gate on low-confidence extractions. Wrong option A: it misses the accuracy constraint. Wrong option B: volume is not the binding constraint. |
| 3 | Real-time trading recommendations under 2 seconds, using current market data. | A. Not feasible as described. | The live-state gap is the constraint. A tool call to a live feed must fit in 2 seconds. Test that first. Wrong option B: Claude does not have live market data. Wrong option C: a human gate does not fix the data gap. |
:::

::: trap
**Watch out.** The tempting idea: a human review gate makes any risk feasible. The right idea: name the load-bearing constraint, not a safeguard.
:::

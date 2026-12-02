## POC to Prod

### S05 · From POC to production

::: doll
**Layer 1. The idea.** A proof of concept shows capability. Production adds cost, speed, reliability, and failure control.

**Layer 2. Why.** A demo runs at low volume, on clean inputs, with a patient user. Production does not have that luxury.

**Layer 3. How.** Model cost and latency first. Then add reliability controls. Then name the failure modes for the architecture.

**Layer 4. Exam edge.** A POC can prove value and still fail the budget. Measure the business outcome and the cost both.
:::

**The four gaps.** A POC hides four things. Cost, latency, reliability, and failure modes are all invisible in a demo.

| Dimension | Why it is invisible in a demo | What it looks like when it fails |
|---|---|---|
| Cost | A POC at 10-50 requests per day has a small bill. | The bill exceeds the budget signed off at approval. The architecture must change. |
| Latency | A demo runs one request at a time. | SLA breaches and user abandonment. |
| Reliability | A POC has no retries, no fallback, and no circuit breaker. | One transient API failure takes the whole workflow down. |
| Failure modes | A demo uses inputs the developer expects. | Silent degradation, made-up outputs, or failure on untested inputs. |

**Measure the business metric too.** A POC can show the metric the partner cares about. Capture it early. A cost that fits the budget is still a failure if the metric does not move.

**Cost and latency model.** Build this model before you finalize the architecture. Three inputs drive it.

1. Call volume. Requests per day or per month.
2. Token budget per request. Input tokens plus expected output tokens.
3. Model tier.

```mermaid
flowchart LR
  A[Call volume] --> D[Monthly cost]
  B[Token budget per request] --> D
  C[Model tier] --> D
  D --> E[Compare with budget ceiling]
```

**Token distribution.** Teams often use an average. Token counts have a long tail. A few long requests can drive most of the cost. An average model can miss this by a factor of two or three.

**Latency.** Use p95 as the design target, not the median. p95 is the value below which 95% of requests complete.

**Prompt caching.** Caching is the most effective cost and latency lever when the system prompt is long and stable. The source example says cache reads are charged at 10% of the standard input rate. The risk is consistency. If the cached content must reflect live state, caching can break the requirement. What is stored is the prompt prefix.

::: key
**Remember.** Use p95 for SLA design. Use the full token distribution for cost, not the average.
:::

**Reliability controls.** Build these into every model call.

| Control | What it does | Where it sits |
|---|---|---|
| Retries with exponential backoff | Retries transient errors like 429, timeouts, and 5xx with longer waits. | Close to the API call. |
| Fallback chains | Routes to another model tier or a cached response when the primary fails. It should not raise an error to the user. | Orchestration layer. |
| Circuit breakers | Trips when the error rate on a dependency exceeds a threshold. Requests then fail fast during cooldown. | Service boundary. |

Fallback behavior should be tested in the eval suite. Placing a control in the wrong layer protects the wrong part of the system.

**Failure modes by architecture.**

| Architecture | What breaks first | Mitigation |
|---|---|---|
| Agent | Unbounded tool use and growing context. | Set per-turn token budgets, max tool calls, and stopping criteria. Eval the stopping behavior. |
| RAG | Retrieval quality drift as documents change without reindexing. | Keep retrieval in the eval loop. Track precision and recall. Separate live-state from static queries. |
| Document processing pipeline (evaluator-optimizer) | No exception path for low-confidence extractions. | Add confidence scoring. Send low-confidence cases to a human review queue. |
| Orchestrator-workers | Failure boundaries blur. A dropped subagent can fail silently at synthesis. | Define recoverable and unrecoverable boundaries. Use one trace ID. Reconcile coverage at synthesis. |

**Model version pinning.** This applies to every architecture. Pin model versions in configuration. Watch the deprecation page. Keep a version-update runbook.

**Cost, complexity, risk.**

- Cost: Model the cost before you commit. Do not wait for the first bill.
- Complexity: Retries and fallbacks are hard to add later. Design them in.
- Risk: No fallback means one point of failure. The whole workflow fails at peak load.

::: trap
**Watch out.** The tempting idea: the POC cost will match production cost. The right idea: model cost at production volume before you commit.
:::

::: trap
**Watch out.** The tempting idea: the median latency is the design target. The right idea: use p95, because the slow tail breaks SLAs.
:::

::: trap
**Watch out.** The tempting idea: a retry loop is enough. The right idea: add a fallback and a circuit breaker too. They protect against different failures.
:::

### S06 · Watch Out: demo cost

::: doll
**Layer 1. The idea.** A demo cost profile can become a production bill that is far too high.

**Layer 2. Why.** A POC runs a few hundred requests on a small dataset. Its bill is a tiny sample.

**Layer 3. How.** Scale the numbers to production volume. Measure the real token distribution. Test failure cases.

**Layer 4. Exam edge.** Three failures stack. Wrong volume, wrong token mix, and untested reliability.
:::

**The case.** A team moved a document triage system to production. Sixty days later they reviewed it. Three quotes described three failures.

- Quote 1: Raw demo costs were presented without scaling to production volume.
- Quote 2: The token distribution was assumed uniform. The long documents in the tail used 80% of token spend.
- Quote 3: A 529 error at peak took the whole workflow down. There was no fallback because failure was never tested.

**What broke.** The cost model used the wrong volume. The token assumption used the wrong inputs. The reliability gap stayed hidden because failure was never tested.

::: example
**Example.** A POC bill at low volume looked negligible. At production volume, the long-document tail drove most of the spend.
:::

::: trap
**Watch out.** The tempting idea: a POC answers "what does it cost". The right idea: a POC answers "can it do this". Cost and failure need their own model.
:::

::: key
**Remember.** Scale demo costs to production volume. Test what happens when a dependency fails.
:::

### S07 · Checkpoint: Cost and reliability calculator

::: doll
**Layer 1. The idea.** Find a setting that meets both the cost ceiling and the latency target.

**Layer 2. Why.** A cheap setting can be too slow. A fast setting can be too costly. Both targets must hold at once.

**Layer 3. How.** Turn on caching for the stable system prompt. Then choose the lowest tier that meets latency.

**Layer 4. Exam edge.** Raising the max_tokens cap does not help either target.
:::

**Scenario from the source.** A customer service agent processes 50,000 requests per month. The system prompt is 5,000 tokens and stable. User input averages 300 tokens. Output averages 400 tokens. The cost ceiling is $800/month. The p95 latency target is 3 seconds.

**Calculator controls.** Model tier (Haiku, Sonnet, Opus). Prompt caching (On or Off). Max_tokens cap (512 is the default). Call-volume multiplier (1.0× is the default).

**Default readout.** The calculator starts on Sonnet with caching on. It shows $720 per month and p95 latency of 2.5s. The source says these figures are representative for modeling. Confirm current rates at publish time.

```mermaid
flowchart TD
  A[Set cost ceiling and latency target] --> B[Turn on caching]
  B --> C[Pick the lowest tier that meets latency]
  C --> D[Check both targets are green]
```

::: check
**Checkpoint.** Which lever did the most work to meet both targets?

**Answer.** B. Turning prompt caching on.

**Why.** The 5,000-token system prompt is read on all 50,000 calls. Caching it cuts the main input cost driver. Wrong option A: Opus is the most expensive tier and pushes cost over the ceiling. Wrong option C: a higher max_tokens cap raises cost and latency. It does not meet either target.
:::

::: trap
**Watch out.** The tempting idea: the most capable model is safest. The right idea: Opus breaks the cost ceiling at this volume.
:::

::: trap
**Watch out.** The tempting idea: more output headroom improves results. The right idea: a higher cap adds cost and latency.
:::

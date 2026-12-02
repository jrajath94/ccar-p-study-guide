## Feedback Loops

### S08 · Feedback loop and SLA

::: doll
**Layer 1. The idea.** The feedback loop decides which signals matter, and who acts on them.

**Layer 2. Why.** A live deployment drifts. Quality falls slowly. Nothing breaks in a dramatic way. Dashboards show numbers, but nobody decides what the numbers mean.

**Layer 3. How.** Five steps. Then an SLA names three things. Then a governance table ties signals to triggers.

```mermaid
flowchart LR
  A[Signals] --> B[Triage] --> C[Decide] --> D[Act] --> E[Review]
```

| Question | What it means |
|---|---|
| Signals | What is the system showing us? |
| Triage | What needs attention now, and what can wait? |
| Decide | Team fix, stakeholder review, or no action? |
| Act | Correction, guardrail update, or escalation? |
| Review | Did the response work, and must the rule change? |

An SLA is a commitment. It answers three questions: What are we measuring? What counts as a breach? What happens when a breach occurs?

Thresholds must trace to a real source:
- Latency traces to the user experience expectation.
- Availability traces to how critical the deployment is to the business.
- Quality traces to the eval results and acceptance criteria.

Cost breaks most often after launch. Production volume can run one to two orders of magnitude above the pilot. A cost that looked trivial can become a five-figure monthly line. Give a consumption forecast early. Name the spend controls: caching, model tiering, and budget alerts.

Regulated deployments need scheduled reviews. Build a governance table before launch.

| Signal type | Review trigger | Architect action | Regulated checkpoint |
|---|---|---|---|
| Output quality (eval score) | Score crosses the threshold from the eval suite | Diagnose prompt, data, or model drift. Then iterate or re-architect. | Periodic output audit on schedule, regardless of score |
| Latency p95 | Crosses the budget set from user experience needs | Investigate the bottleneck. Tune, or escalate if the budget is wrong. | Usually none |
| Cost per interaction | Crosses the budget envelope agreed in discovery | Identify the driver. Bring a tradeoff to the stakeholder if needed. | Usually none |
| Data-residency configuration | Scheduled confirmation | Confirm and record the posture. Flag any drift right away. | Residency confirmation on the established schedule |

**Layer 4. Exam edge.** The hardest part is deciding which signals are noise. Observability tools cannot make that judgment for you.
:::

::: trap
**Watch out.** Tempting: a regulated check is just a task for later. Right idea: wire every compliance checkpoint to a trigger before launch.
:::

::: key
**Remember.** Observability collects signals. The feedback loop decides which signals change behavior, and whose.
:::

### S09 · Watch Out: observability replaced the feedback loop

::: doll
**Layer 1. The idea.** Good monitoring is not enough. Each signal needs a trigger, an owner, and an action.

**Layer 2. Why.** A slow drift can cross no error threshold. Then no alert fires. A drift with no trigger stays invisible until a person notices it.

**Layer 3. How.** The alert log and the review calendar cover ninety days.

| Window | Observability stack recorded | Review calendar | What the loop should have done |
|---|---|---|---|
| Weeks 1-3 | Eval score at baseline. Latency and cost nominal. | Launch review held in week 1. | Nothing to escalate. |
| Weeks 4-7 | Eval score drifting down week over week. Error rate flat. No hard alert. | No review scheduled or held. | A quality-drift trigger escalates to Architect review by week 5. Then to stakeholder review once the drift is confirmed. |
| Weeks 8-12 | Score still declining. Stakeholder says the output is "less useful lately." | Quarterly review surfaces it in week 12. | The loop would have caught it seven weeks earlier. |

```mermaid
flowchart LR
  A[Eval score drifts down] --> B[No error threshold crossed] --> C[No alert fired] --> D[No review trigger] --> E[Quarterly review finds it in week 12]
```

**Layer 4. Exam edge.** The stack measured the right thing. It told no one the drift mattered. The governance row was the missing piece.
:::

::: trap
**Watch out.** Tempting: no alert fired, so the system is fine. Right idea: a slow drift needs a trend trigger in the governance table.
:::

::: key
**Remember.** A dashboard collects and displays. A feedback loop maps each signal to a trigger, an owner, and an action.
:::

### S10 · Checkpoint: triage the production signals

::: doll
**Layer 1. The idea.** Sort nine production signals into the right bucket.

**Layer 2. Why.** A tracked signal is not always an escalated one. Escalate only when the signal changes a decision someone owns, or a scheduled trigger fires.

**Layer 3. How.** Buckets: Internal monitoring, Architect review, Stakeholder review, and Noise.

| # | Signal | Bucket | Why |
|---|---|---|---|
| 1 | Latency p99 ticked up 40ms, still inside budget. | Internal monitoring | In budget. Stays out of stakeholder queues. |
| 2 | Eval score down three weeks running, trend is clear. | Architect review | Quality trend. Architect diagnoses the cause first. |
| 3 | Scheduled data-residency confirmation is due. | Stakeholder review | Fixed schedule. Fires whatever the metrics show. |
| 4 | One malformed request from a known bad client. | Noise | A single event. One spike may be noise. |
| 5 | Cost per interaction crossed the agreed budget threshold. | Stakeholder review | A breach changes a decision the stakeholder owns. |
| 6 | A 2 a.m. batch job logged a retry that then succeeded. | Noise | Self-resolving. Stays out of everyone's queue. |
| 7 | Quarterly output audit against the documentation standard is due. | Stakeholder review | Required audit fires on schedule, not on a metric. |
| 8 | Token usage rose with a known seasonal traffic bump. | Internal monitoring | Expected rise. Source gives no escalation for it. |
| 9 | A new prompt template shipped, and error rate is flat. | Noise | Error rate flat. No trigger fired. |

**Layer 4. Exam edge.** The checkpoint passes at 8 or more correct out of 9 signals. Stakeholder review is for decisions the stakeholder owns, or fixed schedules.
:::

::: check
**Checkpoint.** Place the nine signals in four buckets.

**Answer.** 1 Internal monitoring. 2 Architect review. 3 Stakeholder review. 4 Noise. 5 Stakeholder review. 6 Noise. 7 Stakeholder review. 8 Internal monitoring. 9 Noise.

**Why.** Each item has a reason in the table above. The top wrong option for item 2 is Stakeholder review. Eval trends go to the Architect first.
:::

::: key
**Remember.** Ask two questions. Does it cross a threshold someone agreed to? Whose decision does it change?
:::

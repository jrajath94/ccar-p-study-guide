## Ops Support

### S06 · Supporting debugging and operational issue resolution

::: doll
**Layer 1. The idea.** Ops support links a live symptom to its architecture cause, then builds team self-sufficiency.

**Layer 2. Why.** Teams usually see a symptom, not a cause. Fixing one incident alone repeats the work next time. Teaching the path lowers future load.

**Layer 3. How.** Three parts:

1. Translate the symptom into a likely architecture cause.
2. Take the first action for that cause.
3. Save the path in a runbook and name an escalation path.

**Layer 4. Exam edge.** The fast fix is to resolve it yourself. The durable fix is a runbook entry and a clear escalation path.
:::

#### The support role is translation, not firefighting

When an issue lands, the team names a symptom. Examples: latency spiked, outputs degraded, or a tool started failing. The Architect connects that symptom to its architecture cause. This uses the same diagnostic discipline as Module 2.

#### Connect symptoms to architecture causes

Many symptoms trace back to a small set of causes.

| Symptom | Likely architecture cause | First action |
|---|---|---|
| Output quality degraded gradually, with no code change | A model or prompt change, or retrieval drift as the corpus grew. | Compare against an eval set. Check what changed in the model, prompt, or corpus. |
| Latency spiked | Context size grew, a tool got slow, or a cache stopped hitting. | Use telemetry and request traces to find the slowest span. Check token counts per request, the slowest tool call, and cache behavior. |
| Intermittent tool failures | Authorization, rate limits, or an unhandled error path. | Inspect the auth and limits of the failing tool. Trace one failed call end to end. |
| Cost rose without a usage change | Model tier crept up, or caching regressed. | Check per-request model tier and cache hit rate against the budget model. |

```mermaid
flowchart LR
  A[Team sees a symptom] --> B[Find the architecture cause]
  B --> C[Take the first action]
  C --> D[Write a runbook entry]
  D --> E[Name the escalation path]
```

#### Build self-sufficiency: runbooks and escalation paths

- A **runbook** captures the known symptom-to-cause-to-action paths. The table above is the base of a good runbook.
- An **escalation path** says who handles what. It also says when an issue leaves the team.
- Always encourage a team to keep a runbook and define a clear escalation path.
- The goal: the team needs you only for new problems, not for problems you already taught them.

::: key
**Remember.** A runbook and an escalation path let the team resolve recurring issues without the Architect.
:::

::: trap
**Watch out.** Fix the incident yourself, so it is done. The right idea: teach the symptom-to-cause path and add a runbook entry, so the next one is faster.
:::

::: trap
**Watch out.** Cost rose, so usage must have grown. The right idea: cost can rise with no usage change. Check model tier creep and caching regressions.
:::

**Watch out.**

- **Cost.** Teaching takes more time from the Architect up front. It is the only support that reduces future load.
- **Complexity.** Resist the urge to firefight. Build the runbook entry instead.
- **Risk.** A slow degradation that nobody connects to a cause. It runs until a scheduled review catches it.

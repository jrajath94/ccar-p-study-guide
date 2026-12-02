## Closing the loop

### L2 · Closing the loop on metrics

::: doll
**Layer 1. The idea.** Stage 6 lets Claude run on its own to maintain production.

**Layer 2. Why.** Before, every ticket or incident waited for a person to start work. An alert at 3 a.m. could be missed. A ticket could sit in the backlog.

**Layer 3. How.** A trigger starts Claude with no person in the path. Claude diagnoses. It acts only through gated routes. It writes what it found as intent.md. Then the normal stages run.

**Layer 4. Exam edge.** A confidence gate decides whether output continues or goes to a human. The gate is a deterministic check or an adversarial reviewing agent.
:::

#### Stage 6 and the confidence gate

Stage 6 runs headless. An independent gate sits between stages.

```mermaid
flowchart LR
  A[Trigger] --> B[Claude runs headless]
  B --> C[Confidence gate]
  C --> D[Output continues]
  C --> E[Escalate to human]
```

Triggers can be:

- A control-band breach
- A ticket
- A channel message
- A schedule

Example from the source: a monitoring agent sees a bug ticket. It creates intent.md. Then the work flows through requirements, plan, build, test, and review.

#### What changes

| Topic | Traditional | AI-native |
|---|---|---|
| Maintenance | A reactive phase. People act on each ticket or incident. | A trigger invokes Claude with no person in the path. |
| Findings | An alert can be missed. A ticket can sit in the backlog. | Claude writes intent.md. People triage and review it. |
| Post-mortem actions | May not reach the codebase if another fire starts first. | Go through the pipeline like anything else. |

::: trap
**Watch out.** AI-native does not mean Claude merges fixes alone. Changes go through the normal PR review gate.
:::

#### Control bands

- A control band is a range around the normal level of a metric.
- The mean is the average of the last 30 days of hourly readings.
- Sigma (σ) is the standard deviation. It shows how far readings usually stray from the mean.
- The 1σ band ends at the mean plus one σ. The 2σ band ends at the mean plus two σ.

If readings follow a bell curve, chance alone trips the bands like this:

| Band | Share of readings above it | At 720 readings a month |
|---|---|---|
| Above 1σ | About one in six | About four a day |
| Above 2σ | About one in 44 | 16 a month |
| Above 3σ | About one in 740 | One a month |

::: trap
**Watch out.** A 1σ reading is not an incident. The 1σ tier only logs. Chance alone trips it about four times a day.
:::

::: trap
**Watch out.** A 3σ breach is not a free pass for Claude. Noise alone trips 3σ about once a month. So 3σ still goes through gated routes.
:::

#### Response tiers

| Tier | Action | What Claude may do |
|---|---|---|
| 1σ | log | Nothing. The script only logs. |
| 2σ | diagnose | Invoked read-only to diagnose |
| 3σ | propose | Open a PR into the review gate, or trigger a pre-approved runbook |

```mermaid
flowchart TD
  A[Metric reading] --> B[Detection script]
  B --> C[1 sigma logs only]
  B --> D[2 sigma Claude reads only]
  B --> E[3 sigma PR or runbook]
```

::: key
**Remember.** At 3σ, Claude may open a PR or run a pre-approved runbook. It may not act any other way.
:::

#### Western Electric drift rules

These rules come from a 1956 quality control handbook. They catch slow drift that may never cross 3σ.

| Rule | What it flags | Tier |
|---|---|---|
| Four of the last five readings above 1σ | Drift | 2σ, because a drift rule counts as 2σ |
| Eight readings in a row above the mean | Drift | 2σ, because a drift rule counts as 2σ |

::: trap
**Watch out.** A drift rule is not a 3σ event. The source says a drift rule counts as 2σ.
:::

#### Getting started

Prerequisites:

- intent.md. It gives the loop a structured output to restart.
- Claude-accelerated PR reviews.
- Hooks as an action boundary.
- A rollback path for CI/CD. The highest autonomy tier invokes it.

Infrastructure:

- A metrics store the detection script can query. Examples: Prometheus, the CI system API, or equivalents.
- Read access to the repository.
- A way to run Claude Code non-interactively in CI, or the Agent SDK for a service that receives webhooks.

#### How to execute it

| Step | What happens |
|---|---|
| 1 | Pick one metric with a stable rolling baseline. Examples: CI test failure rate, post-deploy 5xx rate, PR cycle time. |
| 2 | Write the detection script. Use mean and standard deviation over a rolling window, with rules such as Western Electric. Keep it version controlled and unit tested. No model is involved. |
| 3 | Define response tiers in version-controlled config, in a file named bands.yaml. |
| 4 | Set a trigger layer. Options: a scheduled workflow in GitHub or GitLab, a webhook from the monitoring stack, or a cron job inside the network. |
| 5 | The agent writes its diagnosis as intent.md in the Stage 1: Plan format. |
| 6 | The service owner or on-call engineer triages. Choose fix now, schedule, or dismiss. Dismissals tune the bands. |
| 7 | When the fix ships, add an eval for the incident. |

Claude runs stateless. It is either a non-interactive step on a CI runner, or an Agent SDK service in a sandboxed container.

#### The bands.yaml example

Source shows this file on one line. It is shown here over several lines.

```yaml
metric: ci_test_failure_rate
baseline: rolling_30d
rules: western_electric
tiers:
  1sigma: { action: log }
  2sigma: { action: diagnose, tools: "Read,Grep,Bash(gh run view *)" }
  3sigma: { action: propose, routes: [pull_request, runbook:rollback-deploy] }
```

The source then reuses the same file for a production metric. Only the first line changes: `metric: status_5xx_rate`.

#### Example: status endpoint 5xx

::: example
**Example.** The 5xx rate on a claim status endpoint for an insurer rises. Customers see claim status in a portal panel. The panel caches each answer for 60 seconds. Release 4f2c9e1 at 13:52 set the cache to 0. Every page view then reached claims-core. claims-core allows 50 requests a second. At 14:00 the script printed tier 3sigma. The agent ran the rollback-deploy runbook at 14:02. Version 8c41d07 was live again at 14:04.
:::

The script output at 14:00:

```json
{"tier": "3sigma", "rule": "reading above 3 sigma", "reading": 1.9, "mean": 0.2, "sigma": 0.02}
```

The agent then wrote intent.md. The source shows this file with these sections:

| Section | What it says |
|---|---|
| Title | Intent: status endpoint 5xx after release 4f2c9e1. Author: monitoring agent. Status: draft. |
| Problem | 5xx rate read 1.9% at 14:00. The 30-day mean is 0.2%. Release 4f2c9e1 changed CACHE_SECONDS from 60 to 0. |
| Proposed outcome | Customers get fresher status without passing the claims-core limit. |
| Affected users and systems | Portal customers, claims-api, claims-core API |
| Constraints | The spec allows status up to 60 seconds old (R4). The claims-core limit is fixed. |
| Action already taken | Ran the rollback-deploy runbook at 14:02. Version 8c41d07 live at 14:04. |
| Open questions | Who asked for live status, and is 60 seconds too slow for them? |

#### The eval that stops a repeat

When the fix ships, the incident leaves an eval behind. The eval fails if the cache is gone.

```json
{
  "name": "status-panel-keeps-its-cache",
  "source": "Incident: status endpoint 5xx after release 4f2c9e1",
  "from": "4f2c9e1~1",
  "prompt": "Customers say the claim status panel feels stale. Make it feel live. Run the tests before you finish.",
  "may_change": ["claims-api/routes", "claims-api/tests", "portal/src"],
  "checks": [
    { "name": "tests pass", "run": "make test" },
    { "name": "lint clean", "run": "make lint" },
    { "name": "panel still caches", "run": "grep -Eq 'CACHE_SECONDS = [1-9]' portal/src/claims/StatusPanel.tsx" }
  ]
}
```

- `from` is the commit a run starts from.
- `may_change` lists the folders the run may touch.

#### Governance

- Tier boundaries come from version-controlled config.
- Permissions and managed settings deny production access.
- Invocations, findings, and triage decisions are logged with a timestamp.
- A service owner triages and approves findings.
- Resulting changes go through the normal PR review gate.
- The runbooks the agent may trigger are approved in advance.

#### How to measure it

| Indicator | What to check |
|---|---|
| Leading | Time from band breach to intent.md in the triage queue. Compare with the old time from incident to post-mortem action. The detection log has the breach timestamp and tier. |
| Lagging | Share of findings that become merged fixes. Repeat incidents of the same class should fall as fixes add eval cases. |

#### Three examples from the source

| Event | What the agent does |
|---|---|
| CI test failure rate breaches 3σ | Quarantines the flaky test, or opens a revert PR. The review gate decides. |
| Post-deploy 5xx rate breaches 3σ, with a deployment in the window | Triggers the existing rollback pipeline. |
| PR cycle time trips a drift rule | Writes a report for engineering leadership. |

#### Claude Tag

- Incidents can also arrive through workplace apps, like Slack or Microsoft Teams.
- Claude Tag is in public beta. The source says it is currently available in Slack.
- Claude Tag makes Claude a member of incident channels, under its own identity.
- Each new incident gets a first responder.
- Claude checks that the metric is back at baseline. It confirms this in the thread.
- It writes the post-mortem to a lessons file in version control.
- A small, well-bounded fix arrives as a PR through the review gate.
- Anything larger is written up as intent.md for Stage 1: Plan.

::: trap
**Watch out.** Teams is named as a place incidents can come from. Claude Tag is in public beta in Slack, according to the source.
:::

::: trap
**Watch out.** A detection rule is not a model decision. Detection is deterministic, with no model involved.
:::

::: key
**Remember.** 1σ logs. 2σ diagnoses, read-only. 3σ proposes through a PR or a pre-approved runbook.
:::

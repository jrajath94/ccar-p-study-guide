# Observability and Production Monitoring cheatsheet

```markmap
# Observability
## Visibility
### Compliance API holds conversation content
### OpenTelemetry shows how surfaces run
### Retention sets how long content lasts
## Closing the loop
### Stage 6 runs without a person
### Control bands trigger Claude by tier
### Claude Tag joins incident channels
## Managing spend
### Bills are member fee plus tokens
### Settings move spend before caps
### Review every increase and repeat
```

## Visibility (L1)

| Concept | What to pick or do | Trap |
|---|---|---|
| Content record | Compliance API | Audit logs hold metadata only |
| Operational view | OpenTelemetry export | Not the content record |
| Custom retention | Set a window, 30 days at the shortest | No zero-retention option |
| Default retention | Kept until you or members delete it | Not deleted automatically |
| Chat in a project | Project window applies | Not the chat window |
| Local transcripts, HIPAA readiness on | 30 days from capture | Longer custom window does not apply |
| Access keys | Primary Owner key covers the parent. Owner key covers one organization. | Scope is per key, not by role |
| Cowork export content | Policy otlpContentCapture turns content on | Current versions send metadata only by default |
| Older Cowork versions | Policy set to metadata only | Some send content unless set |
| Regulated data | Compliance API expected. Risk owner sets the window. | Whole organization gets that window |
| Compliance API off | Write the condition that turns it on | Gaps for that period |

## Closing the loop (L2)

| Concept | What to pick or do | Trap |
|---|---|---|
| Stage 6: Maintain | Runs headless with a confidence gate | Gate continues or escalates |
| Confidence gate | Deterministic check or adversarial reviewing agent | Not a person in the path |
| Baseline | Mean of the last 30 days of hourly readings | Sigma is the standard deviation |
| 1σ tier | Log only | Not an incident |
| 2σ tier | Claude diagnoses, read-only | Not a fix |
| 3σ tier | Open a PR or trigger a pre-approved runbook | Not free action |
| Drift rule | Counts as 2σ | Not a 3σ event |
| Western Electric rules | Four of last five above 1σ. Eight in a row above mean. | From a 1956 handbook |
| Detection script | Deterministic, version controlled, unit tested | No model involved |
| Diagnosis | intent.md in Stage 1: Plan format | Not a direct fix |
| Small fix | PR through the review gate | Not a direct merge |
| Claude Tag | Public beta, currently in Slack | Teams is only an incident source |

## Managing spend (L3)

| Concept | What to pick or do | Trap |
|---|---|---|
| Bill | Per-member platform fee plus pooled tokens | Headcount does not drive it |
| Sales-assisted billing | Monthly in arrears | Not prepaid |
| Self-serve Enterprise | Prepaid credits. Usage pauses when they run out. | Not monthly billing |
| Default model | Mid-range model | Most capable at high effort is most expensive |
| Default effort | Moderate. Cap effort for routine roles. | Highest effort only where needed |
| Organization instructions | Soft guidance at the point of use | Not a hard limit |
| Skills | Load only when a task calls for them | Less token-intensive than re-sharing |
| Projects | Present in each project conversation | Not loaded on demand |
| Scheduled Cowork tasks | Review, delete the ones not needed | They keep consuming on cadence |
| Run Cowork in the cloud | Off by default on Enterprise plans | Unified Claude members still run on Anthropic infrastructure |
| Cap increase request | Question every increase | Check that the spend is justified |
| Repeated raise | Ask whether usage grows or the cap is too low | Adjust settings or re-base the cap |
| Reading spend | Dashboard, Analytics chat, or Analytics API | Analytics API reads usage. Spend Limits API sets caps. |

## Decision rules

1. If someone asks what was said, then use the Compliance API, not audit logs.
2. If you need only who did what and when, then audit logs can answer it.
3. If you need to see how surfaces are running, then route OpenTelemetry to your stack.
4. If you need a content record, then rely on the Compliance API, not telemetry.
5. If your data policy sets a window, then match retention to it after the policy owner approves.
6. If you want a window under 30 days, then you cannot. 30 days is the shortest custom window.
7. If content must never reach Claude, then propose inference hooks.
8. If a regulated function needs a shorter window, then the whole organization gets it.
9. If HIPAA readiness is on, then local session transcripts keep 30 days from capture.
10. If no review process exists and none is planned, then leave the Compliance API off and document the condition.
11. If part of the data must be fully separated, then treat it as a separate organization question.
12. If an older Cowork version sends content, then set the policy to metadata only.
13. If a metric reads 1σ, then only log it.
14. If a metric reads 2σ, then Claude diagnoses, read-only.
15. If a metric reads 3σ, then Claude opens a PR or runs a pre-approved runbook.
16. If a metric drifts without a 3σ reading, then check the drift rules. They count as 2σ.
17. If a fix is small and well-bounded, then open a PR through the review gate.
18. If a change is larger, then write intent.md for Stage 1: Plan.
19. If an increase request arrives, then question it before you approve.
20. If the cap of the same group is raised again, then check whether usage grows or the cap is too low.
21. If usage is the symptom, then adjust settings. If the cap is the symptom, then re-base the cap.
22. If the most capable model runs routine work, then lower the default for that role.
23. If you need per-member caps, then use the Spend Limits API. If you need usage data, then use the Analytics API.
24. If you need one-off answers, then use Analytics chat. If you need a regular review, then use the dashboard.
25. If a scheduled Cowork task is no longer needed, then delete it.

## Checkpoint answers

| Lesson | Question in 10 words | Answer |
|---|---|---|
| None | No checkpoint, quiz, or sort items in source | Not in source |

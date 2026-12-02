# Stakeholder Engagement, Lifecycle & Go-to-Market cheatsheet

```markmap
# Stakeholder Engagement, Lifecycle & GTM
## Module Introduction
### Five topics follow the lifecycle
## Discovery
### Four questions, three steps
### Translation table records each item
### Find the undocumented assumption
## Tradeoffs and GTM
### Gain, give up, reversal, compliance
### Scenario demo and early limits
### Recommend the option, name the gap
## Feedback Loops
### Signals, triage, decide, act, review
### SLA names measure, breach, action
### Governance table before launch
## Documentation
### Decision, rejects, tradeoff, owner, evidence
### Test with an outsider reader
### Intention versus evidence
## Entry Point and Outcomes
### Route on latency, compliance, cost
### Responsibility map before code
### Outcome document needs business metrics
## Wrap-up
### Glossary of key terms
### Five takeaways
```

## Module Introduction

| Concept | What to pick or do | Trap |
|---|---|---|
| Lifecycle | Discovery, design, handoff, monitoring, iteration. Name the phase a decision belongs to. | Treating the five topics as separate |

## Discovery

| Concept | What to pick or do | Trap |
|---|---|---|
| Preference word | Ask what would break it. Write a testable, bounded constraint. | Writing the word as the requirement |
| Four questions | Must do, must not do, must cost, must prove | Skipping must not do |
| Translation table | One row: statement, constraint, decision, assumption | An assumption with no source |
| Sketch timing | Finish the questions before you propose a design | A plausible sketch ends the questions |

## Tradeoffs and GTM

| Concept | What to pick or do | Trap |
|---|---|---|
| Tradeoff | Gain, give up, reversal cost, compliance posture | Approval on a per-call number alone |
| Demo | Scenario-specific, built on the buyer's workflow and data | A capabilities demo only |
| Limits | Name one or two limits early, as scope | A limit found by the buyer mid-demo |
| Objections | Capability, governance and compliance, or design choice | Answering with justification alone |
| Partner Track | Not tested by the Architect exam | Treating it as tested |

## Feedback Loops

| Concept | What to pick or do | Trap |
|---|---|---|
| Signal routing | Internal monitoring, Architect review, Stakeholder review, or Noise | Stakeholder review for every signal |
| Slow drift | Add a trend trigger to the governance table | Waiting for a hard alert |
| SLA thresholds | Trace each number to latency, availability, or quality | An arbitrary target |
| Cost | Forecast at production volume. Name caching, model tiering, budget alerts. | Learning about cost from the invoice |
| Regulated checkpoint | Scheduled trigger in place before launch | A checkpoint never wired to a trigger |

## Documentation

| Concept | What to pick or do | Trap |
|---|---|---|
| Decision record | Decision, date, rejected alternatives, tradeoff | A diagram alone |
| Owner and assumptions | Name an owner. Label each assumption. | An assumption written as a fact |
| Evidence | One evidence artifact per control | A control stated with no artifact |
| Plane placement | Intention for the successor. Evidence for the reviewer. | A diagram in an evidence zone |

## Entry Point and Outcomes

| Concept | What to pick or do | Trap |
|---|---|---|
| Route | Direct API by default. Bedrock or Vertex for procurement or residency. | A default configuration that breaks residency |
| Entry point map | Owner for each task, written before integration code | An entry point drifting into another task |
| Outcome document | Six fields. Before and after business metric, control, owner, reuse. | A metrics-only document |
| Strict obligation | Outcome fields: control in place and measurement owner | Choosing on latency first |

## Wrap-up

| Concept | What to pick or do | Trap |
|---|---|---|
| Module recap | Five takeaways. Each one protects a later decision. | Treating Partner Track items as tested |

## Decision rules

1. If a stakeholder gives an experience word, then ask what would break it.
2. If a constraint has no stakeholder source, then label it as an assumption with an owner.
3. If the must-prove questions are open, then do not propose a design yet.
4. If you present a tradeoff, then give gain, give up, reversal cost, and compliance posture.
5. If the buyer wants a demo, then build it on their workflow and data.
6. If a limit exists, then name one or two limits early in the demo.
7. If a metric drifts for weeks without an alert, then add a drift trigger.
8. If a regulated check runs on a schedule, then wire it to a trigger before launch.
9. If a signal changes a decision someone owns, then escalate to stakeholder review.
10. If a signal is inside budget or self-resolving, then keep it in internal monitoring or noise.
11. If an SLA number cannot trace to a source, then treat it as arbitrary and revisit it.
12. If cost may break after launch, then forecast at production volume and name the spend controls.
13. If a decision carries compliance weight, then record the rejected alternative with it.
14. If an artifact proves a control, then place it in the evidence zone.
15. If the obligation is strict, then residency decides the platform before latency or cost.
16. If the route needs a region, then set the region explicitly.
17. If an outcome document lacks a before metric, then it cannot justify expansion.
18. If the deployment uses several entry points, then write a responsibility map before integration code.
19. If Partner Track content comes up, then remember it is not tested by the Architect exam.
20. If a successor must make a change, then test whether a competent outsider can do it safely.
21. If the outcome needs post-launch data, then schedule completion at a post-launch milestone.
22. If a production cost crosses the agreed budget, then bring a tradeoff to the stakeholder.

## Checkpoint answers

| Screen | Question in 10 words | Answer |
|---|---|---|
| S04 | Part 1: which item is the undocumented assumption? | D. Item 4, sixty-day transcript retention |
| S04 | Part 2: which statement should item 4 trace to? | D. No stakeholder statement supports it |
| S07 | Part 1: which option should you recommend? | A. Logging built in, full audit trail |
| S07 | Part 2: which element is missing from Option B? | C. The reversal cost |
| S10 | Place nine production signals into four buckets. | 1 Internal monitoring. 2 Architect review. 3 Stakeholder review. 4 Noise. 5 Stakeholder review. 6 Noise. 7 Stakeholder review. 8 Internal monitoring. 9 Noise. |
| S13 | Place six documentation artifacts on the two-axis plane. | Diagram, decision log, assumption register: Handoff Intention. Runbook: Handoff Evidence. Control register, test summary: Compliance Evidence. |
| S16 | Pick platform, secondary, and fields for a deployment. | Use the calculator rows. AWS, strict, compliance: AWS Bedrock in-region, Direct API secondary, control and owner fields. |
| S17 | Decision 1: must-prove constraint and requirement row. | Health-privacy obligation with audit trail. Auditable record of each clinician-reviewed note. |
| S17 | Decision 2: three elements of trimming logging for latency. | Gain: faster response. Give up: audit detail. Reversal: redesign of the interaction layer. |
| S17 | Decision 3: governance row for the required output audit. | Quarterly calendar trigger. Owner: compliance lead. Stakeholder review. |
| S17 | Decision 4: decision-log row a successor must keep. | In-region Bedrock execution, not a global endpoint. Rejected: global endpoint. |
| S17 | Decision 5: primary, secondary, and configuration step. | AWS Bedrock in-region. Direct API secondary. Set the region explicitly in the client. |
| S17 | Decision 6: before and after metric and auditable control. | Clinical note time before and after. Clinician-authorization log. |
| S17 | Decision 7: gate artifact and whether it is met. | Outcome document. Not met at week four. |

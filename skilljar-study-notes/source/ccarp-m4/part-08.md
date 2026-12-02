## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| A preference is already a requirement | A preference means ask more questions. Find the constraint under it. | S02 |
| Sketching before the questions are done | Finish the four-category questions first. | S03 |
| Unsourced assumption | Trace each item to a statement, or label it as an assumption. | S04 |
| Tradeoff with only gain and cost | Add the reversal cost and the compliance posture. | S05 |
| Capabilities demo for a buyer | Use a scenario-specific demo built on the buyer's workflow. | S05 |
| Hiding a limit in a demo | Name one or two limits early, as intentional scope. | S05 |
| An accurate presentation means an informed yes | Accurate is not informed. Name the reversal cost. | S06 |
| Option B looks complete | Option B is missing its reversal cost. | S07 |
| Dashboards equal a feedback loop | Each signal needs a trigger, an owner, and an action. | S09 |
| No alert means no problem | A slow drift needs a trend trigger. | S09 |
| Every signal goes to stakeholder review | Escalate only when a decision the stakeholder owns changes, or a schedule fires. | S10 |
| A diagram is enough for a successor | A diagram shows what. The decision log shows why. | S12 |
| A diagram proves compliance | A diagram documents intention, not evidence. | S13 |
| Default endpoint for regulated data | Set the region explicitly. Do not rely on default endpoint resolution. | S14, S17 |
| Metrics-only outcome document | Add the before and after business metric, the control, and the owner. | S15 |
| Reuse field is core content | Reuse potential is Partner Track content. | S14 |
| Partner Track is tested | Partner Track content is not tested by the Architect exam. | S01, S05, S18 |
| Latency beats residency | Under a strict obligation, residency governs. | S16 |
| Logging trimmed without a note | Restoring logging may need redesign and may create a compliance gap. | S17 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Discovery steps | Three: listen, translate, write down | S02 |
| Discovery questions | Four categories: must do, must not do, must cost, must prove | S02 |
| Translation table | One row per item | S02 |
| Two-second budget | Two-second perceived budget | S04 |
| Retention example | Sixty days for analytics | S04 |
| Compliance review delay | Two weeks later | S03 |
| Tradeoff elements | Three: gain, give up, reversal cost | S05 |
| Decision frame questions | Four | S05 |
| Demo design decisions | Four (Partner Track) | S05 |
| Objection categories | Three (Partner Track) | S05 |
| Joint scoping items | Three (Partner Track) | S05 |
| Cost example | About four cents per interaction | S06 |
| Invoice delay | Six weeks later | S06 |
| Checkpoint correct signals | 8 or more of 9 | S10 |
| Production volume | One to two orders of magnitude above the pilot | S08 |
| Monthly cost at scale | Five-figure monthly line | S08 |
| SLA parts | Three: measure, breach, what happens | S08 |
| Feedback loop steps | Five: Signals, Triage, Decide, Act, Review | S08 |
| Drift window | Weeks 4-7 | S09 |
| Architect review trigger | By week 5 | S09 |
| Alert log window | Ninety days | S09 |
| Quarterly review | Week 12 | S09 |
| Earlier catch | Seven weeks earlier | S09 |
| Architect leaves | Week twelve after launch | S12 |
| Documentation readers | Three: inheriting engineer, compliance reviewer, returning Architect | S11 |
| Documentation fields | Six | S11 |
| Documentation artifacts | Six cards on two axes | S13 |
| Entry point platforms | Four: Direct Anthropic API, AWS Bedrock, GCP Vertex AI, Microsoft Foundry | S14 |
| Outcome document fields | Six | S14 |
| Sponsor volume example | Forty thousand requests a month | S15 |
| Sponsor latency example | Sub-two-second average | S15 |
| Sponsor error rate example | Under half a percent | S15 |
| Calculator combinations | Six curated rows | S16 |
| Cumulative decisions | Seven | S17 |
| Gate check | Week four, not yet met | S17 |
| Glossary terms | Nineteen | GLOSSARY |
| Certification path | Five modules, M1 to M5 | CERT |

## Self-test

1. What are the three steps of discovery?
2. What does a stakeholder preference usually hide?
3. Name the four discovery question categories.
4. What are the three parts of an SLA?
5. What are the five steps of the feedback loop?
6. Which tradeoff element is most often skipped?
7. What is a scenario-specific demo built on?
8. Which platform is the default unless a rule points elsewhere?
9. What must you set on a Bedrock client to avoid a residency failure?
10. Name the six outcome document fields.
11. Name the three readers of handoff documentation.
12. What is the completeness test for documentation?
13. Which zone holds the architecture diagram?
14. Why does a slow drift stay invisible without a trigger?
15. Under a strict obligation, which two outcome fields are required?

### Answers

1. Listen, translate, and write down.
2. A constraint.
3. Must do, must not do, must cost, and must prove.
4. What is measured, what counts as a breach, and what happens when a breach occurs.
5. Signals, Triage, Decide, Act, and Review.
6. The reversal cost.
7. The buyer's own workflow, data, and constraints.
8. The Direct Anthropic API.
9. The region, set explicitly. Do not rely on default endpoint resolution.
10. Use case with scope boundary, metric before, metric after, control in place, measurement owner, and reuse potential.
11. Inheriting engineer, compliance reviewer, and returning Architect.
12. Can a competent Architect who was not in the room make a safe change after reading it?
13. Handoff Intention, the top-left zone.
14. It crosses no alert threshold, so no alert fires and no review is triggered.
15. Control in place (auditable) and Measurement owner.

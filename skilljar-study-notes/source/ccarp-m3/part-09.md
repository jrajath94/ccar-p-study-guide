## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Claude enforces my partner's rule | Claude cannot enforce a rule it was never given. Your layer must enforce it. | S02, S03 |
| Trained refusals cover my domain policy | Trained refusals cover broad harm, not deployment rules. | S03, S04 |
| One output filter guards the whole path | A guarded path has three control points. | S08 |
| Let a guard pass traffic when it errors | Choose fail closed on purpose for safety controls. | S07 |
| Use a judge model to authorize a tool call | Authorization should be deterministic, with an allowlist, identity, and scope. | S07, S09 |
| Put authorization on output screening | Output screening judges text. Authorization must run before the tool. | S08, S09 |
| Only typed user input carries injection | Retrieved content and tool outputs can carry instructions too. | S05, S07 |
| Keep going on the same refused context | Reset the conversation context after a refusal. | S07 |
| The vendor owns fairness | You own the corpus, prompt framing, examples, and routing. | S10, S11 |
| The aggregate metric looks fine | Check per subgroup. An average can hide harm. | S12 |
| Route everything to review to be safe | Route by stakes. Show inputs and the flag reason. | S13, S14 |
| Confidence sets the stakes | Reversibility and cost set stakes. Confidence sets volume. | S13, S15 |
| Route by confidence alone | Irreversible, high-cost decisions can slip through unreviewed. | S15 |
| A compliant route means compliance is done | Each obligation needs a control, an owner, and an evidence artifact. | S16, S17 |
| A control in a design document is proof | Proof is an inspectable artifact, such as a signed agreement or a log query. | S16, S18 |
| Training use and retention are one claim | They are two separate claims. | S16 |
| A passed platform scan means a skill is safe | Audit the bundle and record a verdict. Do not assume the platform screens skills. | S07 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Learning objectives in the module | 5 | S01 |
| Layers in the safety stack | 4: Trained behavior, System-prompt instruction, Runtime screening, Authorization | S02 |
| Latest constitution version in source | January 2026 | S02 |
| Constitution priority order | 4: be broadly safe, be ethical, comply with guidelines, be genuinely helpful | S02 |
| Guarded path control points | 3: input screening, output screening, tool-call authorization | S07 |
| Risk categories | 5: direct prompt injection, indirect prompt injection, token-budget exhaustion, tool and action abuse, data exposure | S05 |
| Risk assessment fields | 4: category, affected component, likelihood and impact, mitigation with owner and evidence | S05 |
| Entry points to walk | 5: user input, retrieved content, tool outputs, model output, logs | S05 |
| Stop reason for a refusal | "refusal" | S07 |
| Field with refusal details | stop_details, available since Claude Opus 4.7 | S07 |
| Refusal categories listed in source | cyber, bio, frontier_llm, reasoning_extraction | S07 |
| Skill audit verdicts | approve, reject, remediate | S07 |
| Failure directions | Fail open, fail closed | S07 |
| Unequal outcome injection points | 4: retrieval corpus, prompt framing, examples in few-shot prompting, downstream routing | S10 |
| Explanation audiences | 3: affected user, regulator, build team | S10 |
| AI Fluency competencies named here | Discernment and Diligence. The other two: Not in source. | S10, S13 |
| Decision log retention in the S12 item | 90 days | S12 |
| Reviewer queue in the S14 example | 400 items | S14 |
| Review placements | 3: pre-action approval, post-action audit, sampled review | S13 |
| Variables that set review routing | 3: reversibility, cost of a wrong decision, confidence | S13 |
| Routing rule in the S15 answer | B: low confidence AND irreversible or high cost, to pre-action review | S15 |
| Sort items in the S04 checkpoint | 5 items, 2 buckets | S04 |
| Controls in the S09 checkpoint | 4 controls, 6 grid cells, 2 empty | S09 |
| Gaps in the S12 checkpoint | 4 gaps (items 1 to 4), 2 adequate (items 5 and 6) | S12 |
| Compliance rows in the S16 table | 4 obligations | S16 |
| Named frameworks | HIPAA, GDPR, FedRAMP | S16 |
| HIPAA evidence | Signed BAA and HIPAA compliance enabled setting | S16, S18 |
| FedRAMP levels in the GLOSSARY | low, moderate, or high | GLOSSARY |
| Cumulative decisions | 5 | S19 |
| Course screens | 22 | CERT |
| Checkpoints in the module | 7: S04, S06, S09, S12, S15, S18, S19 | Multiple |
| Module number | 3 of 5 in the path | CERT |

## Self-test

Answer each question in your own words. Check the answers below.

1. Does trained alignment know your partner's domain policy?
2. Name the three checks on the request path.
3. Which check type should tool-call authorization use?
4. What should a safety guard do when it errors?
5. Why is retrieved content a risk?
6. What do you do after a refusal before you continue?
7. Name the four injection points for unequal outcomes.
8. Name the three audiences for an explanation.
9. Which two variables set the stakes of a decision?
10. Which placement suits an irreversible, high-cost decision?
11. What is consent fatigue?
12. What three things does each compliance obligation need?
13. Is a compliant entry point enough on its own?
14. Which evidence proves a HIPAA control?
15. What are the three skill audit verdicts?
16. Why does one output filter fail to guard a refund?
17. What does decision logging let you do?
18. What is the fifth step of the cumulative task?

### Answers

1. No. Claude can enforce only what it was given. Your layer must enforce partner rules.
2. Input screening, output screening, and tool-call authorization.
3. Deterministic. It must be auditable and replayable.
4. Fail closed. Block until the control is healthy again.
5. A malicious instruction in a document can pass input screening and reach the model.
6. Reset the conversation context. Remove or rephrase the triggering turn, or clear the history.
7. Retrieval corpus, prompt framing, examples in few-shot prompting, and downstream routing.
8. Affected user, regulator, and build team.
9. Reversibility and cost of a wrong decision. Confidence estimates the chance of error.
10. Pre-action approval.
11. Approval requested so often that reviewers approve without real review.
12. A technical control, a named owner, and an evidence artifact.
13. No. A compliant route is a prerequisite. Each obligation still needs a control, an owner, and evidence.
14. The signed Business Associate Agreement plus the admin setting showing HIPAA compliance enabled.
15. Approve, reject, or remediate.
16. Output screening judges text. The refund tool already ran before the filter checked anything.
17. Replay and explain one specific decision later.
18. Build the control register.

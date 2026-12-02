## M2 Enterprise Integration and Production


```markmap
# M2 Enterprise Integration
## Evals
### Write evals before code
### Code first then judge then human
### Calibrate the judge
## POC to Prod
### Model cost at production volume
### Use p95 for latency
### Retries fallbacks circuit breakers
## Sizing
### Four AI properties
### Three feasibility verdicts
### ROI with baseline and run cost
## Integration
### Compliance filters entry points first
### Identity from the server
### Send only necessary data
### Log request response context outcome
## AB and Obs
### Pre-set primary metric and sample size
### Shadow test when risk is high
### Classify failure before attribution
## Exercise and Wrap-up
### Code for binary and numeric checks
### Verdict with boundary condition
### Five takeaways
```

### Evals

| Concept | What to pick or do | Trap |
|---|---|---|
| Eval timing | Write the eval suite before production code. | Building first and testing later. |
| Grading ladder | Code first. LLM judge for interpretation. Human last. | Using a judge for everything. |
| Judge | Use a different model. Calibrate on human labels. | Trusting an uncalibrated judge. |
| Dataset | Include edge cases and adversarial inputs. | Clean inputs only. |
| Multi-turn | Needs its own golden dataset of transcripts. | Single-turn set for a conversation. |

### POC to Prod

| Concept | What to pick or do | Trap |
|---|---|---|
| Cost model | Use call volume, token budget, and model tier. | Using a POC bill as the estimate. |
| Token budget | Model the full distribution, not the average. | Long tail drives the cost. |
| Latency | Use p95 as the SLA design target. | Using the median. |
| Caching | Cache a long, stable system prompt. Watch consistency. | Caching live state. |
| Reliability | Retries near the API call. Fallbacks in orchestration. Circuit breakers at the boundary. | One control for every failure. |
| Architecture failures | Agent: budget and stop rules. RAG: retrieval drift. | No failure plan. |

### Sizing

| Concept | What to pick or do | Trap |
|---|---|---|
| Sizing | Project monthly cost before any code. Compare to the ceiling. | Skipping the cost model. |
| Scoping | Requirement, capabilities, architecture, boundaries, SOW. | Verdict before constraints. |
| AI properties | Next-token, knowledge, working memory, steerability. | Missing working memory. |
| Verdict | Feasible as scoped, feasible with constraints, or not feasible. | Undocumented constraints. |
| ROI | Measured baseline, projected state, run cost, payback. | Assuming full automation. |

### Integration

| Concept | What to pick or do | Trap |
|---|---|---|
| Entry point | Filter by compliance first. Then pick API, SDK, Claude Code, Agent SDK, or MCP. | Claude Code as a customer backend. |
| Compliance | BAA, FedRAMP, data residency, and privilege each filter routes. | Assuming the provider covers everything. |
| Identity | Verify on the server. Inject role into the system prompt. | Trusting a role claim in the message. |
| Data handling | Send only fields the task needs. Redact the rest. | Passing PII into the prompt. |
| Least privilege | Remove tools outside the task. Scope each subagent. | Connecting tools for convenience. |
| Observability | Log request, response, context, and outcome. | Logging added after an incident. |

### A/B and Obs

| Concept | What to pick or do | Trap |
|---|---|---|
| Hypothesis | Name the treatment, metric direction, and threshold. | "The new prompt is better." |
| Primary metric | Set one metric before the test runs. | Picking the winning metric later. |
| Sample size | Size it from effect, baseline, and confidence. | 50 sessions per group. |
| Reading results | Check effect size and secondary metrics. | Treating significance as a win. |
| Shadow test | Run new version on live copies. Users see the current answer. | Live test when one bad output is too risky. |
| Attribution | Separate model drift, data drift, and model update. | Mixing up the causes. |
| Failure class | Prompt, hallucination, model mismatch, orchestrator-workers. | Fixing the wrong layer. |

### Exercise and Wrap-up

| Concept | What to pick or do | Trap |
|---|---|---|
| Binary check | Use code. Example: a denial happened or not. | Using a judge for a yes or no. |
| Known value | Use code. Example: extracted field matches the source. | Using a judge for extraction. |
| Faithfulness | Use an LLM judge. | Using code for interpretation. |
| Boundary condition | Name the one condition that makes the verdict true. | Naming no boundary. |
| Takeaways | Evals, POC, sizing, integration, A/B. | Skipping the primary metric. |

### Decision rules

1. If a behavior has one right answer, then use code-based eval.
2. If a behavior needs judgment, then use a model-based judge.
3. If a judge is used, then calibrate it on human-labeled outputs first.
4. If the system changes, then run the eval suite before production.
5. If the cost is planned, then model it at production volume, not the POC.
6. If a latency target is set, then design to p95, not the median.
7. If a system prompt is long and stable, then turn on prompt caching.
8. If a dependency is flaky, then add retries, a fallback, and a circuit breaker.
9. If a use case is scoped, then gather volume, input size, and latency first.
10. If a constraint is violated, then state the failure mode in the document.
11. If the verdict has a constraint, then name it as the boundary condition.
12. If a regulation applies, then filter entry points before any other decision.
13. If PHI is in the request, then confirm the BAA covers the exact configuration.
14. If EU pinning is required, then use a cloud route, not the direct API.
15. If a user role matters, then inject it from the server, not the message.
16. If a field is not needed for the task, then keep it out of the context window.
17. If a multi-tenant system shares a key, then split keys per tenant.
18. If an action is not logged, then it cannot be allowed for an agent.
19. If the team tests a change, then set the primary metric first.
20. If the sample is small, then do not trust a win.
21. If one bad output is too risky, then use shadow testing.
22. If metrics move, then classify the cause before the fix.

### Checkpoint answers

| Screen | Question in 10 words | Answer |
|---|---|---|
| S04 item 1 | Valid JSON matching the defined schema? | Code-based |
| S04 item 2 | Reasoning in a complex analysis sound? | Model-based |
| S04 item 3 | Response length under 500 tokens? | Code-based |
| S04 item 4 | Handling of an emotional complaint scored? | Model-based |
| S04 item 5 | Claim number matches the source value? | Code-based |
| S04 item 6 | Summary captures the most important points? | Model-based |
| S04 item 7 | All required sections present in output? | Code-based |
| S04 item 8 | Customer message professional for the brand? | Model-based |
| S07 | Which lever met both targets most? | B. Turn on prompt caching |
| S10 scenario 1 | Research assistant, 10-40 page reports, $500/month | B. Feasible as scoped |
| S10 scenario 2 | Delay predictor, 5,000 emails per day | C. Feasible with constraints |
| S10 scenario 3 | Real-time trading under 2 seconds | A. Not feasible as described |
| S13 | Select all integration problems in the diagram | Problems 1 to 5. Sound 6 and 7 |
| S16 A | Minor FAQ wording change | z1 Small effect · Low confidence |
| S16 B | Medical intake summarizer prompt change | z2 Small effect · High confidence |
| S16 C | Routing category capturing 30% of volume | z3 Large effect · High confidence |
| S16 D | Sonnet to Haiku on formatting | z4 Large effect · Moderate confidence |
| S16 E | Retrieval prompt change at 200 per day | z5 Small effect · Moderate confidence |
| S17 dim 1 | Field extraction accuracy method? | Code-based eval |
| S17 dim 2 | Latency response time method? | Code-based eval |
| S17 dim 3 | Summary faithfulness and no auto-deny? | Code for deny. Judge for faithfulness |
| S17 dim 4 | Cross-claimant data leakage method? | Code-based eval |
| S17 dim 5 | Per-claim spend method? | Code-based eval |
| S18 D1 | Eval strategy for the knowledge assistant? | Code for citations. Judge for relevance |
| S18 D2 | Cost inside the ceiling? Key failure? | Within range. Retrieval drift is key |
| S18 D3 | Feasibility verdict and boundary? | Feasible with constraints. Retrieval coverage and freshness |
| S18 D4 | Where is the identity boundary? | Okta token verified on the server |
| S18 D5 | Hypothesis and sample size? | 70% to 75%. About 1,500 per group |

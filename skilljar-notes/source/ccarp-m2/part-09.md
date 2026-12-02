## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Build the system first, then test it | Write the eval suite before production code | S02 |
| A high average score proves quality | Check edge cases and adversarial inputs too | S02 |
| A judge grades everything | Code first. Use a judge only for interpretation | S02, S04 |
| Trust a judge without checks | Calibrate the judge against human-labeled outputs | S02 |
| A passing suite means the system is safe | The suite must match production inputs and stay current | S03 |
| Spot-checks prove the system works | A spot-check covers one input only | S03 |
| The POC bill predicts the production bill | Scale the cost to production volume with error bounds | S05, S06 |
| Median latency is the design target | Use p95. The slow tail breaks SLAs | S05 |
| A retry loop is enough | Add a fallback chain and a circuit breaker too | S05 |
| Raise max_tokens to improve results | A higher cap raises cost and latency | S07 |
| Opus is the safest choice | Opus pushes cost over the ceiling at this volume | S07 |
| Confirm capability first, gather constraints later | Gather volume, input size, and latency before the verdict | S09 |
| A human gate makes it feasible | Name the load-bearing constraint. A gate is a safeguard | S10 |
| Claude Code is the backend for a customer chat | Use the Claude API, client SDK, or Agent SDK | S11, S13 |
| Identity claimed in the user message is enough | The server injects role from the authentication layer | S11, S13 |
| One shared API key for all tenants | Separate keys per tenant give attribution and isolation | S11, S13 |
| Pass all the data you have into the prompt | Pass only the fields the task needs | S12 |
| A significant result means ship it | Check the effect size and secondary metrics first | S14 |
| A 50-session comparison proves a win | Needs sample size, input control, and a pre-set metric | S15 |
| A small effect means low confidence | High stakes raise the confidence needed | S16 |
| A judge checks field extraction | Extraction is deterministic. Use code | S17 |
| The auto-deny check needs a judge | A denial is binary. Use code | S17 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Eval threshold example, structured fields | 100% accuracy | S02 |
| Eval threshold example, hallucination | Less than 2% | S02 |
| Eval threshold example, in schema | 99.5% of the time | S02 |
| POC request volume example | 10-50 requests per day | S05 |
| Cache read rate example | 10% of standard input token rate | S05 |
| Latency target definition | p95 is the value below which 95% complete | S05 |
| Retry triggers | Rate limit 429, timeout, 5xx | S05 |
| Overload error in quote | 529 | S06 |
| Long-tail share in quote | 80% of token spend | S06 |
| Calculator volume | 50,000 requests per month | S07 |
| Calculator system prompt | 5,000 tokens, stable | S07 |
| Calculator input and output | 300 tokens input, 400 tokens output | S07 |
| Cost ceiling | $800/month | S07 |
| Latency target | p95 of 3 seconds | S07 |
| Calculator default readout | $720 and 2.5s, Sonnet, caching on | S07 |
| Calculator max_tokens default | 512 | S07 |
| Calculator volume multiplier default | 1.0× | S07 |
| Build estimate in scoping story | Six weeks | S09 |
| Scoping story volume | 800 contracts a day | S09 |
| Scoping story input size | Up to 300 pages | S09 |
| Scoping story latency | Under 30 seconds | S09 |
| Large context window example | 1 million tokens | S09 |
| Smaller context window example | 200k tokens | S09 |
| Time between requests | One every 108 seconds at 800 per day | S09 |
| AI properties | Four | S08 |
| Feasibility verdicts | Three | S08 |
| Default cache TTL | 5 minutes | S08 |
| Batch API discount | 50% price reduction | S08 |
| Batch size limit | Up to 100,000 requests per batch | S08 |
| Scoping example for S10 scenario 1 | 10-40 pages, 50 per week, within 24 hours, $500/month | S10 |
| Scoping example for S10 scenario 2 | 5,000 emails per day, under 10 seconds, $1,000/month | S10 |
| Scoping example for S10 scenario 3 | Under 2 seconds | S10 |
| Entry points | Five: Direct API, SDK, Claude Code, Agent SDK, MCP | S11 |
| Agent SDK languages | Python and TypeScript | S11 |
| inference_geo values | "us" and "global" | S11 |
| Microsoft Foundry EU residency | Coming 2026, no confirmed timeline at publish | S11 |
| Observability log items | Four: request, response, context, outcome | S11 |
| Workspace cap | 100 workspaces per organization | S13 |
| Cost spike alert threshold | Cost above 150% of the 7-day average | S14 |
| Shadow and live test choice | Live test if small exposure is acceptable | S14 |
| 50-session test scores | 68% new, 62% old | S15 |
| 50-session test later score | 61% after two weeks | S15 |
| Plane zones | 5 used zones, z1 to z5 | S16 |
| Exercise dimensions | Five | S17 |
| Firm size in S18 | 600 people | S18 |
| S18 corpus | 12,000 documents, 5 to 80 pages | S18 |
| S18 peak usage | 800 requests per day | S18 |
| S18 cost ceiling | $3,000/month | S18 |
| S18 latency target | Under 8 seconds at p95 | S18 |
| S18 monthly requests | 24,000 | S18 |
| S18 input and output | About 5,200 input tokens, about 600 output tokens | S18 |
| S18 system prompt and retrieval | About 2,000 and about 3,000 tokens | S18 |
| S18 80-page document | About 29,000 tokens | S18 |
| S18 average document | About 14,600 tokens | S18 |
| S18 corpus size | About 175 million tokens | S18 |
| S18 baseline success rate | 70% | S18 |
| S18 target success rate | At least 75% | S18 |
| S18 sample per group | About 1,500 sessions | S18 |
| S18 test length | About 4 days at 800 per day | S18 |
| S18 power and significance | 80% power, 5% significance | S18 |
| S18 cost increase limit | 10% per request | S18 |
| Module count in path | Five modules, M1 to M5 | CERT |
| Exam format and pass mark | Not in source | Not in source |

## Self-test

1. What is the first stage of the eval workflow?
2. Name the three eval types.
3. What is the grading ladder order?
4. Why is p95 a better SLA target than the median?
5. Name the three reliability controls.
6. Name the three feasibility verdicts.
7. Name the four AI properties.
8. Which lever did the calculator checkpoint reward?
9. Why is a POC bill not a production cost estimate?
10. Which step comes first in the integration order of work?
11. Where should user identity come from?
12. Name the four things a production system should log.
13. What is shadow testing?
14. Name the three causes of metric change in attribution.
15. Why was the 50-session test not a valid win?
16. In the S17 exercise, which method checks the auto-deny action?
17. In S18, what is the load-bearing boundary condition?
18. What must a constrained verdict name?

### Answers

1. Define the task.
2. Code-based eval, model-based eval, and human-review eval.
3. Code-based grading first, LLM as judge second, human grading last.
4. SLA breaches and user abandonment come from the slow tail. p95 covers that tail.
5. Retries with exponential backoff, fallback chains, and circuit breakers.
6. Feasible as scoped, feasible with constraints, and not feasible.
7. Next-token prediction, knowledge, working memory, and steerability.
8. Prompt caching on the stable system prompt. Answer B.
9. A POC runs low volume on clean inputs. It does not model the tail or failures.
10. Identify the governing regulation or policy.
11. From the server, injected from the authentication layer. Not from the user message.
12. The request, the response, the context, and the outcome.
13. The new version runs on live request copies. Users get the current answer. Outputs are scored offline.
14. Model drift, data drift, and model update effects.
15. The sample was too small. Input mix was not controlled. The metric was not set in advance.
16. Code. The deny action is binary.
17. Retrieval index coverage and freshness.
18. The boundary condition, or the constraints that make the verdict true.

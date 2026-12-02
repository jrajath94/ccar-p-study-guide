# Skilljar content missing from the old CCAR-P sheet (M2 to M5)

Method: every screen in the four module folders was read. Each fact was searched in the old sheet with keyword and synonym grep before it was listed. Rows marked "Partly covered" in the Why column have a related line in the old sheet, but not the fact itself.

## M2 Enterprise Integration and Production

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Module teaches five production skills: evals, POC to production, sizing, integration, and A/B tests with observability | S01 | Scope of the module. Old has the sections only in coverage check 2. |
| Write the eval suite before production code, and run it as the gate for every change | S02 | Partly covered. Old has metric before build only. Evals are acceptance tests, not end-of-build QA. |
| Grade a model judge with a different model than the one being graded | S02 | Same-model grading is the distractor. Old sheet is silent. |
| Calibrate a judge on human-labeled outputs before trusting its scores | S02 | An uncalibrated judge gives confident scores that may be wrong. |
| Multi-turn evals need their own golden dataset of full transcripts | S02 | A single-turn set does not test context or follow-up turns. |
| Success criteria in four steps: name behavior, set threshold, list failure modes, add adversarial inputs | S02 | Partly covered. Old has adjective to metric only. |
| Source example thresholds: 100% accuracy on structured fields, under 2% hallucination, 99.5% in schema | S02 | Numbers for eval gate stems. Old has no eval threshold numbers. |
| Eval suite gates model swaps, prompt revisions, context strategy changes, and retrieval changes | S02 | Partly covered. Old has the swap gate only. |
| Model-based evals cost API calls, so do not shrink the set to save money | S02 | Cost trade-off trap in eval design stems. |
| Suite must match real input mix and change with every prompt change | S03 | Partly covered. A stale suite passes on old expected outputs. |
| Spot-checks confirm one input and cannot show behavior on unknown inputs | S03 | Spot-check is a distractor for a real eval suite. |
| Example: ten known contracts passed, then unusual clauses failed in production | S03 | Shows why convenient test sets mislead. |
| Code-based items 1, 3, 5, and 7: JSON schema, length under 500 tokens, claim number match, required sections | S04 | Checkpoint answer key for eval type sorting. |
| Model-based items 2, 4, 6, and 8: complex reasoning, emotional complaint, summary importance, brand voice | S04 | Checkpoint answer key for eval type sorting. |
| Rule: one right answer that a function can check means code. Judgment means a model-based eval | S04 | Partly covered. Old has code for binary checks. |
| Four POC gaps hidden in a demo: cost, latency, reliability, and failure modes | S05 | Names what a POC cannot show. |
| Cost model inputs: call volume, token budget per request (input plus expected output), and model tier | S05 | Three drivers for a production cost model. |
| Design latency to p95, the value below which 95% of requests complete | S05 | Median hides the slow tail that breaks SLAs. |
| Token counts have a long tail. An average can miss the cost by a factor of two or three | S05 | Average-based cost answers are the distractor. |
| Caching a long, stable system prompt is the biggest cost and latency lever. Caching live state breaks consistency | S05 | Partly covered. Old has the cache prefix rule only. |
| Retries with exponential backoff for 429, timeouts, and 5xx, placed close to the API call | S05 | Partly covered. Old lists 429 and 5xx, not timeouts or placement. |
| Fallback chains route to another tier or cached response, and should not raise an error to the user | S05 | Old has the refusal fallback only, not the reliability fallback. |
| Circuit breaker trips when a dependency error rate exceeds a threshold, then fails fast during cooldown | S05 | Old says circuit breaker is Not in source. See Contradictions. |
| Circuit breakers sit at the service boundary. Fallbacks sit in the orchestration layer. Retries sit near the API call | S05 | Placement of each control is a stem signal. |
| Test fallback behavior in the eval suite. A control in the wrong layer protects the wrong part | S05 | Named in the source as a rule for reliability controls. |
| Agent failure: unbounded tool use and growing context. Fix with per-turn token budgets, max tool calls, stopping criteria | S05 | Failure mode by architecture. |
| RAG failure: retrieval drifts as documents change without reindexing. Track precision and recall | S05 | Partly covered. Old has stale index fixes. |
| Document pipeline (evaluator-optimizer) fails with no exception path for low-confidence extractions | S05 | Fix: confidence scoring and a human review queue. |
| Orchestrator-workers: a dropped subagent fails silently at synthesis. Use one trace ID and reconcile coverage | S05 | Failure boundary named in the source. |
| Pin model versions in configuration, watch the deprecation page, and keep a version-update runbook | S05 | Partly covered. Old has pinned model ID rule. |
| Post-launch case: raw demo costs were shown without scaling to production volume | S06 | Cost trap. Old has no demo-cost case. |
| Post-launch case: the token mix was assumed uniform, and long documents in the tail used 80% of token spend | S06 | Number for the long-tail cost trap. |
| Post-launch case: a 529 error at peak took the workflow down, with no fallback because failure was never tested | S06 | Three failures stack: volume, token mix, and untested reliability. |
| Calculator scenario: 50,000 requests per month, 5,000-token stable system prompt, 300 input and 400 output tokens | S07 | Numbers for the cost checkpoint. |
| Calculator cost ceiling is $800/month, with a p95 latency target of 3 seconds | S07 | Both targets must hold at once. |
| Calculator controls: model tier, prompt caching on or off, max_tokens cap (default 512), call-volume multiplier (default 1.0x) | S07 | Lever names in the checkpoint. |
| Calculator default readout: Sonnet with caching on gives $720 per month and p95 of 2.5s | S07 | Default numbers in the checkpoint. |
| Checkpoint answer B: turn on prompt caching, because the 5,000-token prompt is read on all 50,000 calls | S07 | Answer key. |
| Opus breaks the $800 ceiling at this volume. A higher max_tokens cap adds cost and latency and meets neither target | S07 | Wrong options in the checkpoint. |
| Two bars for production readiness: output quality checked with evals, and system reliability checked with architecture controls | S08 | Both bars must be met before release. |
| Three feasibility verdicts: feasible as scoped, feasible with constraints, not feasible | S08 | Old sheet has no feasibility verdict set. |
| Feasible with constraints: document each constraint and name the failure mode for each violation | S08 | What a constrained verdict must include. |
| Not feasible: name the disqualifying constraint. Offer the owner a choice if scope reduction changes the verdict | S08 | Required content for a negative verdict. |
| Sizing steps: get volume from the business owner, set token budget, project monthly cost, run sensitivity analysis | S08 | Order of the sizing method. |
| Sensitivity questions: what if call volume doubles, and what if the token tail grows | S08 | Named tests in the sizing method. |
| Scoping steps: requirement to capability list, to architecture sketch with owners, to boundary conditions, to SOW scope | S08 | Order of the scoping method. |
| Four AI properties with feasibility questions: next-token (exact values), knowledge (rare or live), working memory (fits window), steerability (verifiable instructions) | S08 | Partly covered. Old names the four properties only. |
| Working memory is the property most often missed in feasibility checks | S08 | Stated in the source as the most common gap. |
| Design controls by property: generator-verifier and code evals, RAG and tools, chunking, explicit schemas | S08 | Partly covered. Old has no property-to-control map. |
| ROI mapping in four steps: measured baseline, predicted state with human review cost, subtract run cost, state payback period | S08 | Old sheet has no payback step. |
| ROI errors: estimated baseline, assumed full automation, run cost taken from an average | S08 | Three named ROI mistakes. |
| Example: 1,000 conversations per day means 1,000 Claude calls per day, plus any multi-turn continuation calls | S08 | Call count rule for sizing. |
| Scoping case: 800 contracts per day, framework agreements up to 300 pages, results needed in under 30 seconds | S09 | Numbers for the scoping call case. |
| A 1 million token window holds a 300-page contract. A 200k window may need chunking | S09 | Context window decision in the case. |
| 800 requests per day means one request every 108 seconds. Volume is not the limit there | S09 | Latency reasoning in the case. |
| Gather volume, input size, and latency before a feasibility verdict. Capability is the first step, not the last | S09 | Trap: confirm capability first. |
| Checkpoint 1 answer B: feasible as scoped. Input is 10 to 40 pages, 50 per week, within 24 hours, $500/month | S10 | Answer key. |
| Checkpoint 2 answer C: feasible with constraints. Load-bearing constraint is extraction accuracy on a transactional write | S10 | Answer key with $1,000/month ceiling and under 10 seconds. |
| Checkpoint 3 answer A: not feasible as described. Under 2 seconds with current market data is a live-state gap | S10 | Answer key. |
| Human review is a safeguard, not a feasibility constraint. Name the load-bearing constraint instead | S10 | Trap in verdict stems. |
| Compliance decides first. Order: regulation, entry point and route, pattern, then identity, data handling, observability | S11 | Partly covered. Old has governance rules out routes first. |
| Direct API: full control of requests, responses, and errors. You build retries, streaming, tools, and error handling | S11 | Entry point trade-off. |
| SDK (Python and TypeScript): convenience layer with less granular control. SDK upgrades can change behavior | S11 | Entry point trade-off. |
| Claude Code: for a developer working on code. Not for multi-user or customer-facing products | S11 | Entry point limit. |
| Agent SDK: Claude acts across turns inside your product, the SDK runs the loop, and each step has less control | S11 | Entry point trade-off. |
| MCP: connects Claude to existing tools through a standard. The protocol layer makes tool calls harder to debug | S11 | Entry point trade-off. |
| HIPAA-eligible routes: Claude API with signed BAA, AWS Bedrock, and Google Vertex AI | S11 | Old HIPAA readiness cells are n/s for these routes. |
| FedRAMP paths: Claude for Government, AWS Bedrock GovCloud, and Google Vertex Assured Workloads | S11 | Named routes for government workloads. |
| Claude Enterprise on the direct API is not FedRAMP authorized | S11 | Distractor for government stems. |
| EU residency: use a cloud route (Bedrock or Vertex) or Claude API with inference_geo. inference_geo does not pin EU directly | S11 | Partly covered. Old has inference_geo values only. |
| Microsoft Foundry EU data residency is listed as Coming 2026, with no confirmed timeline at publish | S11 | Status note for a residency stem. |
| Privilege preservation depends on contract terms, retention settings, and internal policies | S11 | Attorney-client privilege route rule. |
| Five architecture layers: compliance, identity and SSO, authorization and policy, data handling and PII, observability and audit logging | S11 | Layer order for integration design. |
| Verify identity before the Claude call. Inject the user role into the system prompt from the server | S11 | Partly covered. Old has session ID is not identity. |
| A role claim typed in the user message is not verified and must not set access | S11 | Example: "As a senior manager" is not authorization. |
| Add only needed context, such as department or account ID, not by default | S11 | Data minimization rule. |
| The context window is not a data governance boundary. Reference IDs can route without exposing the full field | S11 | Data handling rule. |
| Request logs: model version, input token count, prompt identifier, output token count, latency, stop reason | S11 | Partly covered. Old has trace spans only. |
| Context and outcome logs: user role, session ID, cache applied or not, and whether downstream accepted the output | S11 | Four log items named in the source. |
| Security teams treat audit trails as the precondition for agents. An unlogged action cannot be allowed | S11 | Named rule for agent deployments. |
| Redact PII before the call. Redacting old logs later is the most expensive fix | S11 | Cost and risk rule for data handling. |
| Separate API keys per tenant give attribution and isolation. A shared key cannot attribute a rate limit breach | S11 | Partly covered. Old has workspace scoping. |
| Least privilege for tools: ask if each tool is essential or only convenient. Remove tools outside scope and record why | S11 | Partly covered. Old has remove unneeded tools. |
| Workload identity federation is authentication, not isolation | S13 | Checkpoint trap for multi-tenant design. |
| Patient case: name, date of birth, SSN, insurance ID, and chief complaint were sent in the user message | S12 | Example for PII in prompt stems. |
| SSN and insurance ID were not needed for the summary. They appeared in plain text in request logs | S12 | Why data must be minimized. |
| Fix: server-side redaction before the call, and a retrieval function that supplies only the fields the task needs | S12 | Answer key for PII stems. |
| Necessity is the filter. If the task does not need a field, do not send it | S12 | Key rule. |
| Problems in the customer service diagram: shared key, premium claim in message, PII in logs, unlogged CRM write, Claude Code backend | S13 | Checkpoint answer key items 1 to 5. |
| Sound items: tenant data isolated at storage, and a server-side authentication layer before the API | S13 | Checkpoint answer key items 6 and 7. |
| Claude Code is built for one developer and code tasks. Customer chat uses the Claude API, client SDK, or Agent SDK | S13 | Entry point rule. |
| A/B hypothesis example: raise task success by at least 5% and do not degrade p95 latency | S14 | Example of a usable hypothesis. |
| Sample size depends on minimum detectable effect, baseline, and confidence. LLM variance means a larger sample | S14 | Partly covered. Old has estimate sample size only. |
| Before naming a winner, ask: is the effect large enough to justify upkeep, and did a secondary metric get worse | S14 | Two reading questions. |
| Example: a prompt change that adds 30% cost may not be a net win | S14 | Trap: significant is not the same as worth shipping. |
| Interaction effects: a change can help typical inputs and hurt rare edge cases. Test period and input mix must line up | S14 | Stated risk in LLM A/B tests. |
| Shadow testing runs the new version on copies of live requests. Users get the current answer. Outputs are scored offline | S14 | Old sheet has no shadow testing. |
| Use live A/B only when small bounded exposure is acceptable and traffic is high enough. Otherwise use shadow testing | S14 | Deployment choice rule. |
| Shadow testing is often the only acceptable route for regulated work | S14 | Regulated-work rule. |
| Four observability questions: what is it doing, how well, when did it change, why did it change | S14 | Partly covered. Old has trace spans only. |
| Metric aggregation: cost per request, latency p50 and p95, task success rate, error rate by type | S14 | Metrics list for observability. |
| Anomaly alert example: cost spike above 150% of the 7-day average | S14 | Threshold number. |
| Three causes of change: model drift (stable inputs changed), data drift (input mix changed), model update effect | S14 | Partly covered. Old has behavior shift with the same model ID. |
| Failure classes: prompt failure (fix prompt), hallucination (ground it), model mismatch (gate swap by eval), orchestrator-workers failure | S14 | Partly covered. Old has symptom table only. |
| Discernment is one of four AI Fluency competencies. Classify each output as acceptable, needs revision, or needs override | S14 | Named competency. Old sheet has no AI Fluency competencies. |
| Map technical metrics to business KPIs at build time: task success to first-contact resolution, latency to handle time | S14 | Translation layer for funders. |
| Aggregate metrics can look healthy while a few requests burn most of the budget. Log per request | S14 | Trap for dashboards. |
| 50-session test: new prompt 68% task success, old 62%. Two weeks later the new version settled at 61% | S15 | Numbers for the false-win case. |
| Three problems in the 50-session test: sample too small, input mix not controlled, primary metric chosen after results | S15 | Named causes of a false win. |
| Zones: z1 small effect and low confidence. z2 small and high. z3 large and high. z4 large and moderate. z5 small and moderate | S16 | Zone map for placement. |
| The large effect with low confidence cell is not used in this exercise | S16 | Stated in the exercise. |
| Answer key: A z1, B z2, C z3, D z4, E z5 | S16 | Scenarios: FAQ wording, medical intake, 30% routing, Sonnet to Haiku, RAG at 200 per day. |
| High stakes raise the confidence needed, even for a small effect | S16 | Trap for small-effect scenarios. |
| Claims brief: respond in a few seconds, stay within per-claim cost, never leak data across claimants, never auto-deny | S17 | Requirements for the five-dimension exercise. |
| Dimension 1 field extraction and dimension 2 latency are code-based evals. Latency uses p95 | S17 | Answer key. |
| Dimension 3 safety: code checks the deny action, and an LLM judge checks summary faithfulness | S17 | Mixed-method answer key. |
| Dimension 4 cross-claimant leakage is code-based. Dimension 5 per-claim spend is code-based | S17 | Answer key. |
| Knowledge assistant brief: 600 staff, 12,000 documents of 5 to 80 pages, 800 requests per day, $3,000/month | S18 | Numbers for the cumulative case. |
| Knowledge assistant p95 target is under 8 seconds, and the identity system is existing SSO | S18 | Numbers for the cumulative case. |
| Decision 1 eval: code checks citation schema, judge checks draft relevance, golden set from past RFPs with redacted client names | S18 | Answer key. |
| Decision 2 volume: 24,000 requests per month, about 5,200 input and 600 output tokens. Fallback from Sonnet to Haiku for spikes | S18 | Answer key with volume math. |
| Decision 2 key failure: retrieval quality drift as documents are added | S18 | Answer key. |
| Decision 3 verdict: feasible with constraints. Boundary condition is retrieval index coverage and freshness | S18 | Answer key. |
| Corpus is about 175 million tokens. Average document is about 14,600 tokens. An 80-page document is about 29,000 tokens | S18 | Sizing numbers for the case. |
| Decision 4: Okta token verified on the server, server injects role and document sets, client names anonymized before the context window | S18 | Answer key for identity and confidentiality. |
| Decision 4 logs: model version, input tokens with cache hit or miss, retrieval precision, output tokens, user role, session ID | S18 | Answer key. |
| Decision 5 hypothesis: consultant acceptance from 70% to at least 75%, p95 at or under 8 seconds, cost up at most 10% | S18 | Answer key. |
| Decision 5 sample: about 1,500 sessions per group, about 4 days at 800 per day split evenly, 80% power, 5% significance | S18 | Answer key with sample math. |
| Control the input mix by document length and number of retrieved sources, and segment by RFP type | S18 | Answer key for input control. |
| Recap rule: name the primary metric and the sample size before any experiment | S19 | Partly covered. Old has one primary metric, with no sample size rule. |
| BAA: HIPAA contract with a vendor that handles PHI. BAA coverage depends on the exact configuration | Glossary | Needed for PHI route stems. |
| PHI is identifiable health information under HIPAA. Third parties that handle it need a BAA | Glossary | Definition. |
| DPA: contract that sets how personal data is handled for the controller | Glossary | Definition. |
| GDPR fines can reach 4% of global annual turnover | Glossary | Number for GDPR stems. |
| Generator-verifier loop: a second check on model output before use, by code or a second model call | Glossary | Partly covered. Old names the pattern only. |
| Exponential backoff: retry waits grow after each failure, often doubling | Glossary | Retry definition. |

## M3 Responsible AI Safety and Risk

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Module has five goals: training versus your layer, guardrail placement, unequal outcomes, review routing, and compliance control mapping | S01 | Scope of the module. Old has no goal list. |
| Anthropic trains Claude against a constitution. The latest published version is from January 2026 | S02 | Old sheet names no constitution. |
| Constitution priority order: be broadly safe, be ethical, comply with guidelines, be genuinely helpful | S02 | Named list. Weighed together, not applied as a strict sequence. |
| Trained behavior reduces broad harm for every request. It cannot know partner policy, data rules, or authorization model | S02 | Partly covered. Old says prompts are guidance, not a security control. |
| System-prompt instruction covers role, tone, and stated constraints. Adversarial input can talk Claude out of it | S02 | Prompt is guidance, not enforcement. |
| Runtime screening covers disallowed input and output content. It does not govern actions with side effects | S02 | Layer blind spot. |
| Authorization covers whether a side-effect action is allowed for this caller. It does not cover content quality or fairness | S02 | Layer blind spot. |
| Example: partner policy blocked cross-unit records. Claude refused harmful prompts, then answered a normal-looking request for a forbidden record | S03 | Trained refusals do not enforce deployment rules. |
| Answer key: A (refusing weapon synthesis) and C (declining hateful content) are Claude's trained behavior | S04 | Answer key for responsibility sort. |
| Answer key: B (no other tenant data), D (blocking off-script advice), and E (refund sign-off) are application layer | S04 | Answer key for responsibility sort. |
| Five LLM risk categories: direct prompt injection, indirect prompt injection, token budget exhaustion, tool and action abuse, data exposure | S05 | Named list. Old sheet has no risk category list. |
| Five entry points to walk: user input, retrieved content, tool outputs, model output, and logs | S05 | Attack path list. |
| Risk assessment fields: category, affected component, likelihood and impact judgment, mitigation with owner and evidence artifact | S05 | Four fields of the security deliverable. |
| The reviewer signs off on the risk assessment, which the source calls the security deliverable | S05 | Named artifact. |
| Support agent risks: indirect injection through the knowledge base, refund tool abuse, token exhaustion on large documents, log data exposure | S06 | Answer key with four risks. |
| Mitigation for indirect injection: treat retrieved text as untrusted and screen content inputs, not only user input | S06 | Answer key. |
| Mitigation for refund abuse: run an authorization check before the refund tool, not based on model output | S06 | Answer key. |
| Mitigation for log exposure: redact sensitive fields on the server before anything is logged | S06 | Answer key. |
| Mitigation for large documents: chunk them, set input limits, and monitor the budget so work is not cut short silently | S06 | Answer key. |
| Three decision points: input screening (should it reach the model), output screening (safe to return), tool-call authorization (may this action run) | S07 | Partly covered. Old lists the three stack layers. |
| Input screening is model-based for ambiguous intent or injection patterns, and deterministic for blocklists, regex, length, or format | S07 | Check type rule. |
| Output screening is model-based for toxicity or policy, and deterministic for known strings, forbidden fields, or schema violations | S07 | Check type rule. |
| Tool-call authorization is almost always deterministic, using an allowlist, identity checks, and scope validation | S07 | Check type rule. |
| Authorization must be deterministic so the decision is auditable, provable, and replayable | S07 | Reason for the check type. |
| Chain controls in series. Name what each control misses, and cover each gap with a different control | S07 | Layering rule. |
| Retrieved content and tool outputs are a second injection vector. Screen them with the same classifier used for user input | S07 | Partly covered. Old has third-party text in tool_result blocks. |
| Refusal on the API: stop_reason is "refusal", and stop_details carries a policy category and an explanation | S07 | Partly covered. Old has stop_details.category only. |
| stop_details is available since Claude Opus 4.7. Both fields are null if no named category fits | S07 | Version and null rule. |
| Refusal categories listed in the source: cyber, bio, frontier_llm, reasoning_extraction. Re-check at publish time | S07 | Named category list. |
| The handler must tolerate a missing stop_details object and fall back to generic handling | S07 | Handler rule. |
| After a refusal, reset the conversation context. Remove or rephrase the triggering turn, or clear the history | S07 | Old says fallback, not a blind resend. Reset context is not in the old sheet. |
| Fail open passes traffic through unscreened. Fail closed blocks until the control is healthy. You choose the direction in advance | S07 | Partly covered. Old has fail closed only. |
| Anthropic's built-in model safety controls are not operator-configurable and do not fail open | S07 | Old sheet does not state this. |
| A skill is reusable code plus instructions. It is a supply-chain risk that input filters may not see | S07 | Old sheet has no skill supply-chain rule. |
| Audit a skill bundle before use. Look for anomalous calls and out-of-scope operations | S07 | Audit rule. |
| Anomalous calls: network requests, shell execution, file-system access, credential reads | S07 | Named list. |
| Every skill audit ends with one verdict: approve, reject, or remediate | S07 | Named verdicts. |
| Run skills with least privilege in a sandbox. Use only a vetted internal registry, verified publishers, or signed releases | S07 | Supply-chain rule. |
| Do not assume the platform screens skills for you. Read what automated vetting actually covers | S07 | Trap. |
| A judge model on output roughly doubles the model cost for that turn | S07 | Cost trade-off of output screening. |
| Refund example: no input screening, model emits issue_refund, tool runs, refund is issued, then the output filter passes the text | S08 | Example for single output filter trap. |
| Three places could have stopped the refund: input screening, authorization before the tool, output filtering. The system had only the last | S08 | Answer for the trap. |
| Control A (jailbreak screen) goes to input model-based. Control B (banned term blocklist) goes to input deterministic | S09 | Answer key for control grid. |
| Control C (toxicity judge on response) goes to output model-based. Control D (refund authorization check) goes to action deterministic | S09 | Answer key for control grid. |
| The two empty grid cells are output screening deterministic and action authorization model-based | S09 | Grid structure. |
| Right placement with the wrong check type is a partial answer in the source | S09 | Scoring note for the grid. |
| Unequal outcomes enter at four points: retrieval corpus, prompt framing, few-shot examples, downstream routing | S10 | Four injection points named in the source. Old has none. |
| Three explanation audiences: affected user (actionable reasons), regulator (consistency evidence), build team (full trace) | S10 | Named audiences. |
| The regulator needs a durable, queryable record of inputs, outputs, and decision path | S10 | Record requirement. |
| Decision log captures inputs, retrieved context, model output, and every routing step | S10 | Logging contents. |
| Fairness checklist for a credit system: instrument each entry point, give adverse-decision reasons, query comparable cases, pull full traces. Any no is a design gap | S10 | Checklist from the source. |
| Post-incident case: the model passed fairness evals, but skew came from the team's own retrieval corpus, and logs were too thin to prove it | S11 | Vendor tests do not cover your corpus or routing. |
| Decision-log gaps (items 1 to 4): routing step with no log, retrieval context not captured, output without inputs, aggregate view with no subgroup breakdown | S12 | Answer key for gap items. |
| Adequate items (5 and 6): inputs, outputs, and routing logged and tied to a session ID, queryable per decision and kept 90 days | S12 | Answer key for adequate items. |
| Route a decision to a person when it is low confidence and either irreversible or high cost | S13 | Partly covered. Old grid uses OR. See Contradictions. |
| Confidence estimates the chance of error. Reversibility and cost of a wrong decision set the stakes | S13 | Confidence does not change stakes. |
| Pre-action approval: the action waits for a person. It adds latency, needs a reviewer, and does not scale to high volume | S13 | Placement trade-off. |
| Post-action audit: the action runs at once and a person reviews later. A wrong action has already taken effect | S13 | Placement trade-off. |
| Post-action audit suits only reversible, lower-cost decisions | S13 | Limit on post-action review. See Contradictions. |
| Sampled review: a fraction is reviewed, and bad decisions can slip through unsampled. It monitors the system | S13 | Placement trade-off. |
| The reviewer must see the inputs, the model output, and the reason the item was flagged | S13 | Reviewer view rule. |
| Consent fatigue: reviewers approve so often that they stop reviewing. Plan-level review in Claude Code came from this pattern | S13 | Named term and pattern. |
| Diligence is one of four AI Fluency competencies. It means keeping human accountability checkpoints in place | S13 | Named competency. |
| Routing everything produced a queue of 400 items, with output only and no inputs or flag reason | S14 | Example of rubber-stamp review. |
| Two stacked failures: volume overwhelms reviewers, and missing context. Fixing only one leaves review weak | S14 | Trap for review design. |
| Correct rule B: route low-confidence AND irreversible or high-cost cases to pre-action review. Let the rest through | S15 | Answer key. |
| Rule A routes by volume. Rule C routes by confidence alone and lets irreversible, high-cost decisions through. Rule D floods the queue | S15 | Wrong options in the checkpoint. |
| Each obligation needs a technical control, a named owner, and an evidence artifact | S16 | Partly covered. Old has control, owner, and evidence at one line. |
| HIPAA control: a HIPAA-ready Enterprise plan or first-party API under a signed BAA, with HIPAA compliance enabled. Owner: security lead | S16 | Control row in the register. |
| HIPAA evidence: the signed BAA, the admin setting showing HIPAA compliance enabled, and the eligible-feature list | S16 | Evidence artifacts a reviewer accepts. |
| FedRAMP control: an Anthropic-documented authorized route at the required impact level. Evidence: authorization record. Owner: platform owner | S16 | Control row in the register. |
| Data residency control: regional processing and storage, with logs, caches, monitoring, and retention in the boundary. Owner: data owner | S16 | Control row in the register. |
| Decision reconstruction control: decision logging, retained and queryable. Evidence: a sample reconstruction of one decision. Owner: architect | S16 | Control row in the register. |
| Training use and retention are two separate claims. Do not merge them into one | S16 | Partly covered. Old says retained data is not used for training, with no two-claim rule. |
| A reviewer accepts a signed agreement, a configuration screen, an authorization record, or a returned log query | S16 | Evidence rule. |
| A design document with a control but no owner and no evidence is not accepted | S16 | Evidence rule. |
| Residency control was right on paper. A later logging change wrote metadata to a second region, and no artifact tracked it | S17 | Example for compliant route trap. |
| Only a living artifact catches a control that becomes false in production | S17 | Why evidence must be current. |
| Checkpoint answer A: HIPAA-ready plan or first-party API under a signed BAA. The signed agreement plus enabled configuration is the artifact | S18 | Answer key. |
| Option B has the right control with a weak reason, because an instruction is not evidence. Option C does not evidence the agreement | S18 | Wrong options. |
| Benefits assistant brief: FedRAMP at the agency's impact level, and a denied applicant gets the specific reason | S19 | Brief for the cumulative task. |
| High-stakes case: applicant near the threshold with incomplete documents. A wrong denial removes benefits | S19 | Brief for the cumulative task. |
| Five decisions in order: boundary, runtime controls, fairness and transparency, review routing, control register | S19 | Order of the cumulative task. |
| Step 1: eligibility rules belong in the application layer, since trained behavior never saw this program's rules | S19 | Answer key. |
| Step 4: send a low-confidence, hard-to-reverse denial to pre-action approval. Key the rule to stakes, not volume | S19 | Answer key. |
| Fail open versus fail closed, and training-time alignment versus inference-time control, are the two confusable pairs | S20 | Glossary pairs. |
| FedRAMP classification levels named in the source: low, moderate, or high | Glossary | Level set. |
| GDPR covers collecting, processing, storing, and transferring personal data | Glossary | Definition. |
| HIPAA requires a BAA when a vendor processes protected health data. Without it, that handling is non-compliant | Glossary | Partly covered. Old has no BAA rule. |
| Control register maps each obligation to a control, an owner, and an evidence artifact | Glossary | Named artifact. |
| Judge model scores another model's output and can be evaded by clever phrasing | Glossary | Limit of model-based checks. |

## M4 Stakeholder Engagement Lifecycle and GTM

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Lifecycle goal 4, the partner go-to-market motion, is not tested by the Architect exam | S01 | Scope rule. Old sheet does not state it. |
| Discovery has three steps: listen, translate, write down | S02 | Named method. |
| Four discovery questions: what the system must do, must not do, must cost, and must prove | S02 | Named categories. Old has none. |
| Translation table has one row per item: stakeholder says, hidden constraint, architecture decision, assumption to confirm | S02 | Named table format. |
| Example: "feel smooth" hides a latency budget and a safe failure state. Write a p95 target and confirm what smooth means | S02 | Worked translation. |
| Example: "read the form and route it" means Claude extracts and the rule engine routes, with the owner confirmed | S02 | Worked translation. |
| Example: "clinicians will review anyway" means a licensed human must authorize output, a mandatory checkpoint | S02 | Worked translation. |
| Hospital case: nurse dictation design was proposed early. Compliance review then found a clinician gate, PHI, and two retention regimes | S03 | Case for the design-session trap. |
| Do not propose a design until the four discovery questions are finished | S03 | Sequencing rule. |
| Checkpoint answer: item 4, sixty-day transcript retention for analytics, is the undocumented assumption | S04 | Answer key. |
| Item 4 has no stakeholder source. Ask the retention question, or label it an assumption with an owner to confirm | S04 | Answer rule. |
| Item 2, a two-second budget, traces to "It has to feel instant to the user" | S04 | Answer key. Looks like an odd one out but is sourced. |
| Tradeoff frame asks four questions: what we gain, what we give up, what if we reverse it later, what it does to compliance | S05 | Partly covered. Old has cost, risk, and reversal in one ADD line. |
| Present a package with options, criteria, recommendation, and remaining risks, not a single verdict | S05 | Presentation rule. |
| Larger context window versus retrieval: gain simplicity, but pay more per call and see slower responses at volume | S05 | Worked tradeoff. |
| Partner Track (not tested): demo design has four decisions: scenario selection, limit placement, sales collaboration, data preparation | S05 | Named list. Not tested by the Architect exam. |
| Partner Track (not tested): buyer objections are capability, governance and compliance, or design choice | S05 | Named list. Not tested by the Architect exam. |
| Partner Track (not tested): joint scoping needs requirements and constraints, a pattern with tradeoffs, and open questions for Applied AI | S05 | Named list. Not tested by the Architect exam. |
| Name one or two limits early. Ask what the limit is, why it exists, and what happens if the use case goes beyond it | S05 | Partly covered. Old has none of the three questions. |
| Case: the CTO approved about four cents per interaction. The production invoice six weeks later showed the higher cost | S06 | Reversal cost was never stated. |
| The CTO wrote: "I approved a direction, not a number." | S06 | Quote for informed approval. |
| Insurer case: adjuster replies under state insurance regulation, with an audit-trail obligation and steady high volume | S07 | Brief for the checkpoint. |
| Checkpoint answer A: recommend logging built in, with a full audit trail, a quality gate, and a small latency cost | S07 | Answer key. |
| Option C has no logging and no human gate, so it breaks the stated constraints | S07 | Wrong option. |
| Checkpoint part 2 answer: option B is missing its reversal cost | S07 | Answer key. |
| Feedback loop steps: signals, triage, decide, act, review | S08 | Partly covered. Old uses a different chain: threshold, error budget, review trigger, owner. |
| An SLA answers three questions: what is measured, what counts as a breach, what happens after a breach | S08 | Partly covered. Old has SLA review triggers. |
| Thresholds trace to a source: latency to user experience, availability to business criticality, quality to eval results | S08 | Rule for setting thresholds. |
| Production volume can run one to two orders of magnitude above the pilot. Forecast consumption early | S08 | Cost surprise after launch. |
| Spend controls named in the source: caching, model tiering, and budget alerts | S08 | Named controls. |
| Governance row for output quality: score crosses threshold, diagnose drift. A periodic output audit runs regardless of score | S08 | Regulated checkpoint rule. |
| Governance row for latency p95: crosses budget from user experience needs. Investigate, or escalate if the budget is wrong | S08 | Governance row. |
| Governance row for cost per interaction: crosses agreed budget envelope. Identify the driver and bring a tradeoff to stakeholder | S08 | Governance row. |
| Governance row for data residency: scheduled confirmation, record the posture, flag drift right away | S08 | Governance row. |
| Regulated deployments need scheduled reviews, and the governance table must exist before launch | S08 | Rule for regulated work. |
| Ninety-day window: drift in weeks 4 to 7 with no alert. Architect review trigger by week 5 | S09 | Case timeline. |
| Quarterly review in week 12 found the drift. A working loop would have caught it seven weeks earlier | S09 | Case timeline. |
| A slow drift can cross no error threshold, so no alert fires. A trend trigger is needed in the governance table | S09 | Why observability alone fails. |
| Four triage buckets: internal monitoring, architect review, stakeholder review, noise | S10 | Named buckets. |
| Escalate only when a threshold someone agreed to is crossed, a decision someone owns changes, or a schedule fires | S10 | Escalation rule. |
| Answer key: 1 internal monitoring, 2 architect review, 3 stakeholder review, 4 noise, 5 stakeholder review | S10 | Answer key. |
| Answer key: 6 noise, 7 stakeholder review, 8 internal monitoring, 9 noise | S10 | Answer key. |
| The triage checkpoint passes at 8 or more correct out of 9 signals | S10 | Pass mark. |
| Three handoff readers: inheriting engineer, compliance reviewer, returning Architect | S11 | Named readers. |
| The inheriting engineer needs rejected alternatives and why each was rejected | S11 | Reader need. |
| The compliance reviewer needs each obligation, its control, its owner, and its evidence | S11 | Reader need. |
| The returning Architect needs dated decisions, labeled assumptions, and open items with owners | S11 | Reader need. |
| Six documentation fields: decision, rejected alternatives, tradeoff named, owner, evidence artifact, audit-ready status | S11 | Partly covered. Old has six fields, but not audit-ready status. |
| Completeness test: can a competent Architect who was not present make a safe change? If not, the document is incomplete | S11 | Named test. |
| Financial-services case: context strategy chosen for in-region data. The Architect left in week twelve. The successor switched strategy and broke residency | S12 | Case for rationale-loss trap. |
| A diagram shows what the system is. Only a decision log with rationale shows why | S12 | Named rule. |
| Plane axes: left is handoff recipient to compliance reviewer, top is intention, bottom is evidence | S13 | Plane structure. |
| Architecture diagram, decision log with rationale, and assumption register belong to handoff intention | S13 | Answer key. |
| Control register with evidence links and test-result summary belong to compliance evidence | S13 | Answer key. |
| Deployment runbook belongs to handoff evidence. The source gives no full reason for this placement | S13 | Answer key with a source gap. |
| Direct Anthropic API is the default unless a procurement or residency rule points elsewhere | S14 | Entry point rule. |
| AWS Bedrock and GCP Vertex AI are region-configurable and may lag the direct API on features | S14 | Entry point trade-off. |
| Microsoft Foundry: hosted-on-Azure models run inference in the partner's Azure environment (GA). Hosted-on-Anthropic models route to Anthropic infrastructure | S14 | Conflicts with old processor row. See Contradictions. |
| Verify residency and coverage per route. Do not assume from the platform name | S14 | Route check rule. |
| Defaulting to a global endpoint is the common pattern that breaks a residency requirement | S14 | Stated trap. Old sheet does not say this. |
| Entry-point responsibility map: which entry point owns which task, and why. Write it before integration code | S14 | Partly covered. Old has entry point selection only. |
| Outcome document has six fields: use case with scope boundary, metric before, metric after, control in place, measurement owner, reuse potential | S14 | Partly covered. Old has none of the six fields. |
| The reuse potential field is Partner Track content | S14 | Partner Track. Not tested by the Architect exam. |
| Sponsor numbers: 40,000 requests per month, sub-two-second average latency, error rate under half a percent. None are business outcomes | S15 | Example of a metrics-only document. |
| Outcome document needs a before business metric, an after business metric, and an auditable control | S15 | Required fields. |
| Strict obligation: outcome fields are control in place (auditable) and measurement owner | S16 | Calculator rule. |
| Other obligations: outcome fields are metric before and metric after | S16 | Calculator rule. |
| Governing criterion: residency for a strict obligation, procurement fit for a moderate one, latency or cost when there is no obligation | S16 | Decision order rule. |
| AWS, strict, compliance-sensitive: AWS Bedrock configured for explicit in-region execution, with Direct API secondary for non-regulated tasks | S16 | Answer key row. |
| Cloud mapping: AWS gives AWS Bedrock, GCP gives GCP Vertex AI, Microsoft Foundry gives its route (verify residency), Direct gives Direct API | S16 | Calculator rule. |
| Verify the specific compliance requirement against the Bedrock configuration in use, such as HIPAA BAA or data sovereignty | S16 | Verification step. |
| Healthcare brief: nurses dictate, the assistant drafts the note, a licensed clinician authorizes every note, the partner is AWS-standardized | S17 | Brief for the cumulative task. |
| Decision 1: the must-prove constraint is the health-privacy obligation with an audit-trail requirement. Latency is not the governing constraint | S17 | Answer key. |
| Decision 1 row: every clinician-reviewed note has an auditable record traceable to the interaction. Scope is confirmed with compliance | S17 | Answer key. |
| Decision 2: trimming logging for latency has three elements. Gain is faster response. Give up is audit detail. Reversal needs an interaction-layer redesign | S17 | Answer key. |
| Decision 3: quarterly output audit by calendar, owner compliance lead, stakeholder review, audit record to the compliance officer | S17 | Answer key. A scheduled audit fires whatever the metrics show. |
| Decision 4: the successor must keep in-region Bedrock execution. Rejected alternative is the global Bedrock endpoint | S17 | Answer key. |
| Decision 5: primary AWS Bedrock in-region, secondary Direct API for non-regulated back-end tasks, and the region set explicitly in the client | S17 | Answer key. |
| Decision 6: before and after clinical note time from dictation to clinician-authorized note. Control: timestamped clinician-authorization log | S17 | Answer key. |
| Decision 7: the gate artifact is the outcome document. The gate is not met at week four because the after metric needs more runtime | S17 | Answer key. |
| Recap takeaway 02 includes Partner Track content, which the source says is not tested by the Architect exam | S18 | Partly covered. Old has no Partner Track label. |
| Requirement versus assumption: a requirement traces to a statement. An assumption does not | Glossary | Named term. |
| Reversal cost: the cost of undoing a decision after the system is built around it | Glossary | Named term. |
| Joint scoping: a working session with the Anthropic Applied AI team | Glossary | Named term. |

## M5 Team Enablement and Operational Productivity

| Missing fact (short, exact) | Screen | Why it matters on the exam |
|---|---|---|
| Module order: set up the environment, shared assets, and spend. Then raise the daily workflow. Then keep the system healthy | S01 | Partly covered. Old has the module topics only. |
| Three objectives: configure Claude tooling for teams, improve developer workflows and define review discipline, support debugging by linking symptoms to causes | S01 | Named objectives. |
| Four team-setup decisions: environment, rollout, Skills distribution, and spend guardrails set before the first bill | S02 | Partly covered. Old has Skills distribution only. |
| Team environment baseline for Claude Code: shared CLAUDE.md, agreed tools and MCP servers, and one permission posture | S02 | Named baseline parts. |
| Rollout pattern: one champion per department first, then seed adoption in batches | S02 | Named rollout pattern. Old has no champion rule. |
| Champion absorbs early friction, builds local examples, and becomes first line of support | S02 | Named role. |
| Example: a 200-person engineering org, four departments, two weeks for each champion to convert a real workflow | S02 | Worked example numbers. |
| Example: each champion runs a 45-minute session with five peers. A single mass email causes confusion | S02 | Worked example numbers. |
| Org-provisioned Skill path is Organization settings > Skills, and it reaches everyone in the organization | S02 | Product path for the mechanism. |
| Org-provisioned Skill: users can toggle it off but not remove it, with no version pinning and no native rollback | S02 | Trap for procedures that need rollback. |
| Org-provisioned Skill updates need a manual re-upload | S02 | Governance limit. |
| Plugin: group targeting, with install preferences of required, installed-by-default, available, or not available | S02 | Named install preferences. |
| Plugin updates are version controlled from a connected repo. A plugin bundles one or more Skills | S02 | Governed rollout rule. |
| Claude Code project Skill lives in .claude/skills/, versions with the repo, and is scoped to the projects that carry it | S02 | Partly covered. Old has project skills in .claude/skills. |
| API Skill runs in the Messages API container, supports explicit version pinning, and is machine to machine | S02 | Mechanism for partner products. |
| Server-managed Claude Code settings are a separate channel, not a Skills path. They refresh on an hourly polling cycle | S02 | Trap. See Contradictions. |
| Spend posture: model defaults, allowlists and restrictions, effort guidance, spend caps, rate caps, and per-user caps | S02 | Partly covered. Old has spend limits by workspace. |
| Unmanaged model choice repeats for every member and request. Reconciling forty drifted configurations costs more than setup | S02 | Cost argument for setup. |
| The biggest failure is a shared asset with no versioning or rollback, so one bad change reaches the whole team | S02 | Named main risk. |
| Two questions pick a Skills mechanism: who must reach the asset, and who must update or revoke it | S03 | Decision method. |
| Checkpoint A answer: a compliance-review procedure that needs central updates and rollback is a plugin distributed to relevant groups | S03 | Answer key. |
| Checkpoint B answer: a capability every member needs, with no versioning needed, is an org-provisioned Skill | S03 | Answer key. |
| Checkpoint C answer: a convention shared on every project of one team is a Claude Code project Skill | S03 | Answer key. |
| Checkpoint D answer: a capability that partner products call in code is an API Skill (Messages API container) | S03 | Answer key. |
| Three workflow steps: put Claude in the existing workflow, turn conventions into Skills and project configuration, require a verification checklist | S04 | Named steps. |
| Access is not adoption. AI flags are input, not a verdict | S04 | Two exam ideas named in the screen. |
| Workflow stages: writing code (correctness and security review), reviewing code (human judgment), debugging (verify against evidence) | S04 | Stage-by-stage discipline. |
| Lumpy adoption: a few developers use AI heavily while the rest barely touch it | S04 | Named failure mode. |
| Stalling at basic chat: the team uses Claude as a question box and never reaches tool use, repo-aware help, or Skills | S04 | Named failure mode. |
| Diligence is one of four AI Fluency competencies. It means taking responsibility for what we do with AI and how we do it | S04 | Named competency. |
| Subtle failure: engineers accept output they no longer understand, because it looks right and passes a check | S04 | Judgment erosion. |
| Verification checklist covers correctness, security, maintainability, and human understanding | S04 | Four named dimensions. |
| Automatic checks such as regression tests and eval sets run on every change to prove what the checklist says | S04 | Partly covered. Old says re-run evals after each step. |
| Correctness check: tests exist and pass, and behavior matches the requirement, including edge cases | S05 | Model check for correctness. |
| Security check: no secrets in code, inputs validated, tools and external calls use least-privilege access | S05 | Model check for security. |
| Maintainability check: code reads clearly, follows conventions, and has no unexplained complexity | S05 | Model check for maintainability. |
| Human understanding check: the submitter can explain what the code does and why, including inputs not explicitly tested | S05 | Model check for understanding. |
| Support is translation: link a live symptom to its architecture cause, take the first action, then save the path in a runbook | S06 | Partly covered. Old has diagnosis table. |
| Symptom: quality degraded gradually with no code change. Cause: model or prompt change, or retrieval drift. First action: compare with the eval set | S06 | Symptom row. |
| Symptom: latency spiked. Cause: context grew, a tool got slow, or a cache stopped hitting. First action: find the slowest span in traces | S06 | Symptom row. |
| Symptom: intermittent tool failures. Cause: authorization, rate limits, or an unhandled error path. First action: trace one failed call end to end | S06 | Symptom row. |
| Symptom: cost rose without usage change. Cause: model tier crept up or caching regressed. First action: check per-request tier and cache hit rate | S06 | Symptom row. |
| A runbook captures symptom-to-cause-to-action paths that let the team resolve recurring issues | S06 | Named artifact. |
| An escalation path says who handles what, and when an issue leaves the team | S06 | Named artifact. |
| Teach the symptom-to-cause path and add a runbook entry, rather than only fixing the incident | S06 | Support rule. |
| Quiz pass mark: four of five questions correct | S07 | Pass rule. |
| Quiz Q1 answer B: one champion per department first, then batches. Giving the strongest model to everyone is wrong | S07 | Answer key. |
| Quiz Q2 answer B: an organization-managed plugin with group targeting, versioned updates, and rollback | S07 | Answer key. |
| Quiz Q3 answer C: a verification checklist with a security dimension was missing. A linter catches known patterns only | S07 | Answer key. |
| Quiz Q4 answer B: hold the change until the author can explain the behavior and its rationale. Green tests are not understanding | S07 | Answer key. |
| Quiz Q5 answer B: check for a model or prompt change, or retrieval drift as the corpus grew. A bigger tier does not fix drift | S07 | Answer key. |
| Four recap ideas: setup is a shared baseline, champions then batches, the author must explain shipped work, support links symptoms to causes | S08 | Named recap. |
| Module 5 has three checkpoints: S03, S05, and S07 | CERT | Count of checkpoints. |

## Contradictions

| Old sheet says | Skilljar says | Screen | Trust |
|---|---|---|---|
| Low confidence or irreversible or costly: person before action. High confidence and reversible: sample after action. | Route to a person only when low confidence AND (irreversible or high-cost). Confident, reversible, low-cost decisions go through. | M3 S13, S15 | Skilljar. The old row is marked inf. It uses OR where the course uses AND. |
| Low confidence or high cost of error, reversible: review after, with tested undo (review grid) | Post-action audit suits only reversible, lower-cost decisions. High-cost reversible cases are not covered by post-action review alone. | M3 S13 | Skilljar. The grid row is marked inf. Re-check the grid. |
| Circuit breaker: Not in source (inf added) | Circuit breaker trips when the error rate on a dependency exceeds a threshold, then fails fast during cooldown. | M2 S05, Glossary | Skilljar. It defines the term explicitly. |
| Skills distribution in source: commit .claude/skills/ or deploy managed files | Server-managed Claude Code settings are a separate channel and not a Skills distribution path. | M5 S02 | Skilljar. The phrase managed files in the old sheet is ambiguous. |
| Inference data processor for Microsoft Foundry is Anthropic | Hosted-on-Azure models run inference in the partner's Azure environment (GA). Hosted-on-Anthropic models route to Anthropic infrastructure. | M4 S14 | Unresolved. The sources conflict. Check Microsoft Foundry docs before relying on either. |
| Cache read rate for Sonnet 5.5 is 0.05x the base input price | Cache reads are charged at 10% of the standard input rate in the source example. The example names no model. | M2 S05 | Old sheet, from the pricing table. Verify the Sonnet 5.5 rate on the pricing page. |
| The docs state that Claude is inherently resilient to prompt injection | Retrieved content and tool outputs are a second injection vector. Screen them and gate tools in code. | M3 S07 | Tension, not a direct conflict. Use the Skilljar design rule. Do not rely on model resilience. |

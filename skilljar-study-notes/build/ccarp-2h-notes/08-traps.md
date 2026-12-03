## All exam traps in one place

### M1 Claude Platform and Solution Design


| Trap | Right idea | Screen |
|---|---|---|
| Picking a model first. | Decompose first. Then pick the pattern, then the model. | S01, S07 |
| Calling all work Claude work. | Split work into Claude, existing systems, and humans. | S07 |
| A clean demo proves determinism. | The four properties are present anyway. Test the variable output. | S02 |
| Saying all layers are the same model, so any layer works. | Entry point, build-time interface, and delivery route are different layers. | S03 |
| Claude Code for a branch or bank staff. | The entry point follows the user. Staff need a banking UI, not a terminal. | S03, S29 |
| Moving a deterministic rule into the prompt. | Keep the rule in code or a rules table. Test and own it. | S08 |
| Agent as the safe default when unsure. | Use an agent only when steps cannot be listed in advance. | S11, S12 |
| Agent for flexibility you never use. | Mine the traces. If paths are few, build a router with chains. | S12 |
| Multi-agent by default. | Use it only when work exceeds one context. Use the fewest agents. | S13 |
| Summary looks complete, so it is. | Check that results returned equal units dispatched. | S14 |
| Human approval added after launch. | Place the gate in the orchestration design before irreversible actions. | S13 |
| Retrieval for order status. | Use a tool call to the system that owns live state. | S16, S17 |
| Higher similarity means a truer answer. | Similarity means close to the query. It does not mean current or correct. | S17 |
| Hybrid index always. | Choose the index by the query mix. Hybrid when the mix is varied. | S19, S20 |
| Chunk size by default. | Choose chunking by the source's structure. | S19 |
| Opus on every call. | Start with Sonnet. Move up or down only by eval. | S21, S22 |
| Picking Haiku with no test. | Only move down when an eval confirms the quality is acceptable. | S21 |
| Setting the pass line after the test. | Set the delta threshold before the eval runs. | S21 |
| Extended thinking on by default. | Run evals without it first. Turn it on only for a measured gap. | S21 |
| Monolithic context for long chats. | Progressive is the default. Use compaction for long runs. | S21 |
| Dynamic content first in a prompt. | Put fixed content first. Put dynamic content last, after the breakpoint. | S26 |
| Chain-of-thought for every task. | Use the lightest technique that meets the need. | S25 |
| A rule in the role text. | Put the rule in the output contract, so the format enforces it. | S24, S27 |
| MCP as the default integration. | Use MCP when two or more clients reuse the same tools. | S28, S29 |
| Consumer Claude.ai for privileged work. | Route through an API or SDK behind the firm's own gateway. | S28, S30 |
| Any route with a BAA is fine. | The BAA must cover the exact configuration in use. | S28, S30 |
| "SDK" means one thing. | The Agent SDK runs the agent loop. The Anthropic SDK does not. | S28 |
| Fine-tuning as a first fix. | Optimize the prompt first. Then add tools or retrieval. Then a stronger pattern. Fine-tuning last. | S11 |
| Choosing a delivery route by model quality. | The model behaves the same on each route. Choose by the cloud commitment. | S28 |

---



### M2 Enterprise Integration and Production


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



### M3 Responsible AI, Safety and Risk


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



### M4 Stakeholder Engagement, Lifecycle and GTM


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



### M5 Team Enablement and Operational Productivity


| Trap | Right idea | Screen |
|---|---|---|
| Org-provisioned Skill for a procedure that needs rollback | It has no version pinning or native rollback. Use a plugin or an API Skill with pinning. | S02 |
| Skills mechanism chosen for simplicity alone | Name the factor first: who must reach the asset, and who must update or revoke it. | S03 |
| Plugin or project Skill for programmatic partner calls | Partner products call an API Skill in code. | S03 |
| Org-provisioned Skill for a convention of one team | A project Skill lives in the repo and is scoped to the team projects. | S03 |
| Server-managed settings counted as a Skills path | They are a separate settings channel. They are not a Skills distribution path. | S02 |
| Mass rollout to all departments at once | One champion per department first. Then seed adoption in batches. | S02 |
| Strongest model for everyone, to encourage use | Set model defaults, allowlists, and caps on purpose. | S02, S07 |
| Keeping default spend settings | Set the spend posture before the first bill. | S02 |
| Access given, so the team has adopted | Access is not adoption. Configure for real enablement in current workflows. | S04 |
| AI flags treated as the final verdict | AI flags are input. A human makes the call. | S04 |
| AI code ships because it looks right | Hold it to correctness, security, maintainability, and understanding. | S04 |
| Passing tests proves correctness | The behavior must also match the requirement, including edge cases. | S05 |
| Green tests, so merge it | Green tests are not understanding. The author must explain the behavior. | S07 |
| A linter covers the security gap | A linter catches known patterns. The checklist must include security and understanding. | S07 |
| Escalate every merge to the Architect | Hold the change until the author explains it. Escalation is not the gate. | S07 |
| Fix the incident yourself | Teach the symptom-to-cause path and add a runbook entry. | S06 |
| Bigger model fixes quality drift | Check for a model or prompt change, or retrieval drift. Compare against an eval set. | S06, S07 |
| Cost rose, so usage must have grown | Cost can rise with no usage change. Check model tier and cache hit rate. | S06 |
| Slow degradation waits for a scheduled review | Connect the degradation to a cause as soon as it starts. | S06 |




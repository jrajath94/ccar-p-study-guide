# Responsible AI, Safety, and Risk for Architects cheatsheet

```markmap
# Responsible AI, Safety, and Risk
## Module Introduction
### Safety is a stack of layers
### Five topics build on each other
## Alignment
### Training reduces broad harm
### Your domain rules need your layer
### Trained refusals are not policy
## Guardrails
### Name the risks first
### Three check points on the path
### Fail closed on errors
### One output filter is not enough
## Fairness
### Unequal outcomes enter at four points
### Log every decision
## Review routing
### Route by stakes not volume
### Show reviewers inputs and reasons
## Compliance
### Each obligation needs control owner evidence
### A compliant route is not proof
## Wrap-up
### Assemble a full deployment
### Glossary of key terms
```

## Module Introduction

| Concept | What to pick or do | Trap |
|---|---|---|
| Module scope | Assume the working system from earlier modules. Add safety, fairness, review, and compliance. | Treating this as a model-only topic. |

## Alignment

| Concept | What to pick or do | Trap |
|---|---|---|
| Trained behavior | Relies on it for broad harm only. | Thinking it enforces your partner's rules. |
| System-prompt instruction | Use for role, tone, and stated constraints. | Treating it as enforcement. |
| Runtime screening | Use for disallowed content in input and output. | Expecting it to govern actions. |
| Authorization | Use for side-effect actions, per caller and context. | Skipping it because screening passed. |
| Domain rule placement | Put partner rules in the application layer. | Leaving them in trained behavior. |

## Guardrails

| Concept | What to pick or do | Trap |
|---|---|---|
| Input screening | Model-based for ambiguous intent. Deterministic for clear rules. | Using a fixed list for open-ended attacks. |
| Output screening | Judge model for toxicity or policy. Validator for known strings or schema. | Judging actions with a text filter. |
| Tool-call authorization | Deterministic allowlist, identity, and scope. Before any side effect. | Using a model judge, which loses the audit trail. |
| Failure direction | Fail closed for safety controls. Log every block and failure. | Accepting the default let-through. |
| Retrieved content | Screen it before it joins the context. | Screening only user input. |
| Refusal on the API | Read stop_reason "refusal" and stop_details. Reset context. | Sending the next turn on the same refused context. |
| Skills | Audit the bundle. Record approve, reject, or remediate. Use least privilege. | Trusting the platform to vet skills for you. |

## Fairness

| Concept | What to pick or do | Trap |
|---|---|---|
| Injection points | Check corpus, prompt framing, examples, and routing. | Treating fairness as a model property. |
| Decision logging | Capture inputs, retrieved context, output, and routing. | Logging only the final output. |
| Subgroup view | Break metrics down per subgroup. | Trusting one aggregate accuracy number. |
| Explanations | Give users actionable reasons. Give regulators a queryable record. | Having no record to explain a decision. |

## Review routing

| Concept | What to pick or do | Trap |
|---|---|---|
| Stakes | Reversibility and cost of a wrong decision set stakes. | Using confidence as the stakes. |
| Confidence | Use it to size volume. It must be calibrated. | Routing by confidence alone. |
| Placement | Pre-action for irreversible or high cost. Post-action for reversible, lower cost. Sampled for monitoring. | Post-action review for an irreversible action. |
| Reviewer view | Show inputs, model output, and the flag reason. | Showing the output and an approve button only. |
| Volume | Keep the queue small enough to read. | Sending every decision to review. |

## Compliance

| Concept | What to pick or do | Trap |
|---|---|---|
| Control | A specific technical control per obligation. | Naming a framework as the control. |
| Owner | One named, accountable owner per control. | Leaving the control with no owner. |
| Evidence | A signed agreement, a config screen, an authorization record, or a log query. | A design document as proof. |
| Training use vs retention | Treat as two claims. | Merging them into one. |
| Data residency | Check logs, caches, and monitoring stay in the region. | Checking only the main processing path. |

## Wrap-up

| Concept | What to pick or do | Trap |
|---|---|---|
| Cumulative order | Boundary, runtime controls, fairness, review routing, control register. | Skipping step 1. |
| Recap | Five ideas: layers, three points, instrumented fairness, stakes routing, evidenced controls. | Thinking one filter is a finished design. |

## Decision rules

1. If a rule is specific to your partner, then enforce it in your application layer.
2. If a broad harm class is in question, then trained behavior covers the general case. Domain rules still need your layer.
3. If a check's input is open-ended intent, then use a model-based classifier.
4. If a check matches an exact rule or format, then use a deterministic check.
5. If the check decides whether an action may run, then use a deterministic allowlist with identity and scope.
6. If a guard can error, then choose fail closed for safety controls.
7. If retrieved content enters the context, then screen it before it is appended.
8. If a tool output enters the context, then screen it before it is appended.
9. If a refusal arrives, then read the category and reset the conversation context.
10. If a skill arrives from outside a vetted source, then do not use it until it is audited.
11. If an audit finds a fixable problem, then remediate, re audit, and record the verdict.
12. If a decision affects a user, then log its inputs, context, output, and routing.
13. If a metric looks fine overall, then break it down per subgroup.
14. If a decision is low confidence and irreversible or high cost, then route it to a person.
15. If a decision is confident, reversible, and low cost, then let it through.
16. If an action is irreversible and high cost, then use pre-action approval.
17. If an action is reversible and lower cost, then post-action audit can suit it.
18. If review would be sampled, then sample to monitor, not to guard each outcome.
19. If a reviewer sees only the output, then add the inputs and the flag reason.
20. If a compliant route is chosen, then still map each obligation to a control.
21. If an obligation has a control, then name an owner and an evidence artifact.
22. If the evidence is a design document only, then find a living artifact instead.
23. If training use and retention are both in play, then state them as two claims.
24. If a HIPAA control is needed, then use a signed BAA and an enabled configuration as evidence.
25. If a cumulative task is in front of you, then make the five decisions in order.

## Checkpoint answers

| Screen | Question in 10 words | Answer |
|---|---|---|
| S04 | Sort five obligations into Claude or application layer. | A Claude. B App. C Claude. D App. E App. |
| S06 | Find three risks in the support agent and mitigate. | Indirect injection, refund tool abuse, token budget, log data exposure. Each has a mitigation. |
| S09 | Place four controls by placement and check type. | A input model. B input deterministic. C output model. D action deterministic. |
| S12 | Select every gap in the decision-logging sketch. | Gaps: 1, 2, 3, 4. Adequate: 5, 6. |
| S15 | Pick the rule that routes by stakes and keeps the queue small. | B. Route low confidence and irreversible or high cost to pre-action review. |
| S18 | Which control evidences HIPAA under a formal agreement? | A. HIPAA-ready plan or first-party API under a signed BAA. |
| S19 | Make five decisions for the benefits assistant brief. | Boundary, fail-closed runtime controls, fairness logging, stakes routing, FedRAMP control register. |

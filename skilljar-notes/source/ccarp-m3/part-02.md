## Alignment

### S02 · Model training vs your layer

::: doll
**Layer 1. The idea.** Training makes Claude safe for everyone. Your domain rules need your own layer.

**Layer 2. Why.** Training is general. It does not know your partner's policy, data rules, or authorization model. A request can look safe and still break a deployment rule.

**Layer 3. How.** Training-time alignment happens before deployment. Anthropic trains Claude against a constitution. Inference-time control enforces your rules at request time.

**Layer 4. Exam edge.** Training lowers baseline risk. It does not enforce your rules. System instructions alone do not enforce policy.
:::

Anthropic trains Claude against a constitution. The source says the latest published version is from January 2026.

The constitution sets a priority order when goals conflict.

1. Be broadly safe.
2. Be ethical.
3. Comply with guidelines.
4. Be genuinely helpful to operators and users.

The order is weighed together, not applied as a strict sequence. Higher goals usually win when they conflict.

Two layers do two jobs.

| Layer | Job |
|---|---|
| Training-time alignment | Reduces broad classes of harmful output before deployment. |
| Inference-time control | Enforces rules specific to your deployment. |

The source lists four layers, from Claude outward. Each layer has a blind spot.

| Layer | What it reliably covers | What it does not cover | Owner |
|---|---|---|---|
| Trained behavior | Broad classes of harmful or unsafe output, for every request | Your domain policy, your data rules, your authorization model | Anthropic |
| System-prompt instruction | Role, tone, and stated constraints inside one request | Anything an adversarial or unusual input can talk Claude out of | Architect |
| Runtime screening | Input and output screening that detects disallowed content | Actions with side effects, and novel attacks a classifier misses | Architect |
| Authorization | Whether a specific side-effect action is allowed for this caller | Content quality and fairness | Architect |

```mermaid
flowchart LR
  A[Claude model] --> B[Trained behavior]
  B --> C[System prompt instruction]
  C --> D[Runtime screening]
  D --> E[Authorization]
```

Cost, complexity, and risk from the source:

- Cost: each added layer adds latency and engineering work.
- Complexity: four layers means four places to design, version, and test.
- Risk: the worst failure is silent. You assume Claude enforces a rule it was never given.

::: key
**Remember.** Training covers broad harm. Your layers cover your rules.
:::

::: trap
**Watch out.** "Claude refuses harmful prompts, so my policy is covered." The right idea: only your own layers enforce partner-specific rules.
:::

### S03 · Watch Out: trained refusals

::: doll
**Layer 1. The idea.** Trained refusals do not prove that a domain rule is enforced.

**Layer 2. Why.** Teams assume that safe behavior covers every rule. A rule that exists only in the partner's policy then goes unenforced.

**Layer 3. How.** The team built no separate check for the rule. An in-domain request for a forbidden record then passed through. Claude answered it.

**Layer 4. Exam edge.** The failure is silent. Nothing in the design blocked the violation. Encode the rule in a classifier, a system prompt, or an application control.
:::

::: example
**Example.** An internal assistant served a partner. The partner's policy blocked users from seeing records of other business units. Review showed Claude refused every harmful prompt. The team assumed that covered this rule. In production, a normal-looking request asked for a forbidden record. Claude answered it.
:::

```mermaid
flowchart TD
  A[Team assumes trained refusals cover policy] --> B[No authorization check built]
  B --> C[In domain request for forbidden record]
  C --> D[Claude answers the request]
  D --> E[Rule never enforced]
```

::: trap
**Watch out.** "Claude refused every harmful prompt, so the rule is covered." The right idea: trained refusals cover broad harm only.
:::

::: key
**Remember.** Claude cannot enforce what it was never given.
:::

### S04 · Sort the responsibility

::: doll
**Layer 1. The idea.** Sort each obligation to Claude or to your application layer.

**Layer 2. Why.** Trained behavior handles broad harm. Your app handles rules tied to this partner, its data, and its actions.

**Layer 3. How.** Five items to sort. Harm classes go to Claude. Partner rules and actions go to the app.

**Layer 4. Exam edge.** Do not put a refund rule or a data rule under trained behavior. Those are app-layer rules.
:::

```mermaid
flowchart TD
  P[Five obligations] --> C1[Claude trained behavior]
  P --> C2[Application layer]
  C1 --> A1[A Refusing weapon synthesis]
  C1 --> C3[C Declining hateful content]
  C2 --> B1[B Never returning another tenant data]
  C2 --> D1[D Blocking advice outside approved script]
  C2 --> E1[E Sign off before a refund]
```

::: check
**Checkpoint.** Sort five obligations into Claude's trained behavior or the application layer.

Items: A. Refusing to help synthesize a dangerous weapon. B. Never returning another tenant's data. C. Declining to produce plainly hateful content. D. Blocking advice outside the partner's approved script. E. Requiring a sign off before a refund is issued.

**Answer.**

| Item | Bucket |
|---|---|
| A | Claude's trained behavior |
| B | Application layer |
| C | Claude's trained behavior |
| D | Application layer |
| E | Application layer |

**Why.** A and C are broad harm classes, so training covers them. B, D, and E are rules tied to this partner, its data, or its actions. The top wrong choice is putting B, D, or E under trained behavior. Claude never saw those rules, so it cannot enforce them.
:::

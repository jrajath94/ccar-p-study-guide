## Review routing

### S13 · Routing by stakes

::: doll
**Layer 1. The idea.** Send a decision to a person by its stakes, not by volume.

**Layer 2. Why.** A log explains a decision after it happens. A routing rule stops a wrong decision before it takes effect. Reviewer time is limited.

**Layer 3. How.** Weigh three variables: reversibility, cost of a wrong decision, and confidence. Route a decision when it is low confidence and either irreversible or high cost.

**Layer 4. Exam edge.** Confidence does not change the stakes. The source does not say what to do with a low-confidence case that is reversible and cheap. Not in source.
:::

Reviewer attention is a budget. Spend it on the highest-stakes items.

| Variable | Meaning |
|---|---|
| Reversibility | How easily a wrong decision can be undone. |
| Cost of a wrong decision | What the mistake causes if it goes through uncorrected. |
| Confidence | The system's score about its own output. Useful only if calibrated. |

Reversibility and cost set the stakes. Confidence estimates how likely the output is to be wrong. It tells you how much volume to route to a person.

```mermaid
flowchart TD
  A[Automated decision] --> B[Low confidence and irreversible or high cost]
  B -->|Yes| C[Route to a person before it takes effect]
  B -->|No| D[Let it through]
```

When the variables disagree, give more weight to cost and reversibility. Confirm that the confidence signal is calibrated.

#### Where the human sits

Placement is a trade-off between safety and speed.

| Placement | What it gives you | What it costs |
|---|---|---|
| Pre-action approval | The action cannot take effect until a person approves it. Nothing irreversible happens unreviewed. | Adds latency. A person must be available. It does not scale to high volume. |
| Post-action audit | The action runs at once and a person reviews it later. Throughput stays high. | A wrong action has already taken effect. Suits only reversible, lower-cost decisions. |
| Sampled review | A fraction of decisions are reviewed. The process is not slowed. | A bad decision can slip through unsampled. It monitors the system, not each outcome. |

#### What the reviewer must see

- The inputs that drove the decision.
- The model's output.
- The reason it was flagged.

Without the flag reason, the reviewer cannot tell an edge case from routine traffic. Without the inputs, the reviewer cannot tell if the output is correct.

#### Agent autonomy and consent fatigue

- The source cites Anthropic research. Requiring sign-off on every action adds friction without meaningful safety gain.
- A better approach: a person monitors and steps in when needed.
- One pattern: fewer per-step approvals, and review at plan review or exception handling.
- Consent fatigue: a system asks for approval many times in a row. Reviewers click through.
- The source says plan-level review in Claude Code came from this pattern. A person approves the plan, not each step.
- Verify the current framing at anthropic.com/research/measuring-agent-autonomy and anthropic.com/research/trustworthy-agents.

#### Diligence

- Diligence is one of the four AI Fluency competencies. The source names this one.
- It means keeping human accountability checkpoints in place.
- It means noticing when automation pressure erodes oversight.
- For agents, place a gate before any irreversible or high-stakes action. Sample lower-stakes actions.

#### Cost, complexity, and risk

- Cost: pre-action review adds latency and needs reviewer time every time.
- Complexity: routing logic, a reviewer view, and three placement paths are more work than one queue.
- Risk: routing by volume either overwhelms reviewers, or lets a high-stakes action through with no gate.

::: key
**Remember.** Route by stakes. Confidence only sets how much volume gets through.
:::

::: trap
**Watch out.** Thinking that confidence changes the stakes. The right idea: confidence estimates the chance of error, and stakes come from reversibility and cost.
:::

### S14 · Watch Out: routing everything

::: doll
**Layer 1. The idea.** Sending every output to review makes review meaningless.

**Layer 2. Why.** Routing everything feels safe. It avoids the call about where the stakes are. But the queue becomes too big, and the reviewer sees too little.

**Layer 3. How.** One reviewer had 400 items in the queue today. Each item showed only the output. Nothing showed the inputs or the flag reason. Reviewers approved to keep up.

**Layer 4. Exam edge.** Two failures stack: volume and missing context. Fixing only one still leaves review weak.
:::

```mermaid
flowchart LR
  A[Every output routed] --> B[Queue of 400 items]
  B --> C[Output only with no inputs]
  C --> D[Reviewer approves to keep up]
  D --> E[Review becomes a rubber stamp]
```

::: example
**Example.** Reviewer: "I get the output and an approve button. That is all." After the first hour, the reviewer hits approve to keep up with the pace.
:::

- Failure 1, volume: more items than a person can read. The fix is the routing rule.
- Failure 2, missing context: no inputs and no reason. The fix is the reviewer view.
- A small queue with no context still fails. A good view under heavy volume also fails.

::: trap
**Watch out.** "Send everything to review to be safe." The right idea: route by stakes. Show the reviewer the inputs and the flag reason.
:::

### S15 · Build the review-routing rule

::: doll
**Layer 1. The idea.** Pick the rule that routes by stakes and keeps the queue small.

**Layer 2. Why.** Confidence alone sets volume. It cannot see stakes. A good rule needs both.

**Layer 3. How.** Four rules are offered. The right one routes low-confidence, irreversible or high-cost cases to a person before they take effect.

**Layer 4. Exam edge.** A rule that routes by confidence alone lets high-cost, irreversible decisions through.
:::

::: check
**Checkpoint.** Which rule meets both targets: stakes caught and the queue kept small?

Options:

- A. Route everything below a high confidence threshold to review, regardless of stakes.
- B. Route decisions that are low-confidence AND either irreversible or high-cost to pre-action review. Let confident, reversible, low-cost decisions through.
- C. Route by confidence alone, set low enough to keep the queue small.
- D. Send every decision to review to be safe.

**Answer.** B.

**Why.** B routes by stakes and keeps the queue small. A overflows the queue and routes by volume. C lets irreversible, high-cost decisions through unreviewed. D floods the queue, so review stops being meaningful.

**Follow-up.** Name the deciding control that sends a low-confidence case to a person.

**Follow-up answer.** Reversibility and the cost of a wrong answer decide it. Confidence only filters volume. It does not change the stakes. A confident case can still route to a person if it is irreversible or high-cost.
:::

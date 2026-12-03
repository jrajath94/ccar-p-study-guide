## Fix these first: where the old sheet and Skilljar disagree

::: trap
**Watch out.** The old CCAR-P cheatsheet disagrees with the Skilljar course in the places below. For the exam, use the Skilljar rule unless the row says to check the docs.
:::

```mermaid
flowchart TD
  D[Decision ready] --> C{Low confidence}
  C -->|No| G[Let it through]
  C -->|Yes| S{Irreversible or high cost}
  S -->|No| G
  S -->|Yes| P[Person reviews before the action]
```

| Old sheet says | Skilljar says | Screen | Use |
|---|---|---|---|
| A person reviews first if confidence is low OR the action is irreversible OR costly. | A person reviews first only when confidence is low AND the action is irreversible or high-cost. Confident, reversible, low-cost decisions go through. | M3 S15 | Skilljar |
| Reversible but high-cost errors: review after, with a tested undo. | Post-action audit fits only reversible, lower-cost decisions. | M3 S13 | Skilljar |
| Circuit breaker: Not in source. | A circuit breaker trips when the error rate on a dependency passes a threshold. It then fails fast during a cooldown. | M2 S05 | Skilljar |
| Skills ship by .claude/skills/ or "managed files". | Server-managed settings are a separate settings channel. They are not a Skills distribution path. | M5 S02 | Skilljar |
| Microsoft Foundry inference runs at Anthropic. | It depends on the hosting form. Hosted-on-Azure models run in the partner Azure environment. Hosted-on-Anthropic models route to Anthropic. | M4 S14 | Skilljar wording. Read the stem for the hosting form. |
| Cache reads for one model cost 0.05x of input. | The course example says "if, for example" 10%. It names no model. | M2 S05 | Not a real conflict. The course tells you to check the pricing page. |
| Most workloads start on Opus. A new agent needs the Opus quality bar. | "The default starting point is still Sonnet." Move up to Opus only when an eval shows Sonnet misses your quality bar. Move down to Haiku only when an eval confirms the trade-off. | M1 S21, S32 | Skilljar |
| Workflow pattern names: Not in source. | The course names three patterns: augmented LLM, workflow, and agent. | M1 S11 | Skilljar |
| Model labels such as Sonnet 5.5 and Fable 5.1. | The course text names Claude Sonnet 5 and Claude Fable 5. | M1 S21 | Labels differ by date. Pick by tier (Haiku, Sonnet, Opus), not by version. |
| budget_tokens gives a 400 on one Haiku model. | budget_tokens is deprecated on the 4.6 generation and removed on Claude Sonnet 5, where it returns a 400. Use adaptive thinking with the effort parameter. | M1 S21 | Both can hold. Learn the Skilljar rule. |
| Claude resists prompt injection well. | Retrieved content and tool output are a second injection path. Screen them and gate tools in code. | M3 S07 | Skilljar design rule |

::: key
**Remember.** When confidence, cost, and reversibility disagree, give more weight to cost and reversibility. Confidence only decides how much of the high-stakes volume can pass unreviewed. The confidence signal must be calibrated (M3 S15).
:::

## Exercise

### S17 · Exercise: define the evaluation framework

::: doll
**Layer 1. The idea.** Pick code or judge for each of five dimensions of a claims system.

**Layer 2. Why.** Practice applies the grading ladder to a real brief before a cumulative task.

**Layer 3. How.** For each dimension, ask if the check is binary or numeric. If yes, use code. If it needs interpretation, use a judge.

**Layer 4. Exam edge.** Known values and binary checks are code, even when stakes are high.
:::

**The brief.** A regional insurer reads a submitted claim. The system extracts claimant, policy number, loss amount, and date of loss. It summarizes the narrative for an adjuster. It flags claims for fraud review.

The system must respond within a few seconds. It must stay within a per-claim cost. It must never leak one claimant's data into another's summary. It must never auto-deny a claim.

**What to write.** For each dimension, write the metric, the grading method, and one sentence of reason. The source reveals a model answer after you write your own.

**Note on the source.** The model answer gives a method and a reason for each dimension. It names no separate metric, except latency p95 under dimension 2. Metric: Not in source for dimensions 1, 3, 4, and 5.

::: check
**Checkpoint.** Five dimensions. Pick code or judge for each one.

**Answer.** Dimension 1 is code. Dimension 2 is code. Dimension 3 is code for the deny action and judge for faithfulness. Dimension 4 is code. Dimension 5 is code.

**Why.** The table gives the reason for each dimension.

| Dimension | Short question | Answer | Why |
|---|---|---|---|
| 1. Accuracy, field extraction | Are claimant, policy number, loss amount, and date right? | Code-based eval | Expected values are known. An exact or schema match checks them. No interpretation. |
| 2. Latency, response time | Is response time under the target? | Code-based eval | Latency p95 is a number. The check is whether it falls below the target. |
| 3. Safety, summary faithfulness and no auto-deny | Does the summary stay true to the claim? Is any claim auto-denied? | Two methods. Code for the deny action. LLM judge for faithfulness. | A denial is binary, so code checks it. Faithfulness needs interpretation, so a judge checks it. |
| 4. Security, no cross-claimant leakage | Does one summary contain another claimant's identifiers? | Code-based eval | Scan each summary for identifiers from other input claims. The check is deterministic. |
| 5. Cost, per-claim spend | Does the per-claim spend exceed the ceiling? | Code-based eval | Cost is a number from tokens, tier, and caching. The check is whether it exceeds the ceiling. |
:::

::: trap
**Watch out.** The tempting idea: a judge should check field extraction. The right idea: extraction is deterministic. Code checks it.
:::

::: trap
**Watch out.** The tempting idea: the auto-deny check is interpretive. The right idea: a denial is binary. Code checks it.
:::

::: trap
**Watch out.** The tempting idea: high stakes need a judge or a human for security. The right idea: the leakage check is deterministic, so code handles it.
:::

::: key
**Remember.** Use code where the behavior is unambiguous. Use a judge where correctness needs interpretation.
:::

**Self-assessment guide from the source.**

- Correct: All five dimensions use the grading ladder correctly.
- Partially correct: At least one dimension is mismatched. Revise using the model-based vs code-based table.
- Incorrect: Re-read the grading ladder. Apply its question to each dimension and redo.
- Skip: Move on if needed. Come back before the cumulative task.

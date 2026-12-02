## Evals

### S02 · Evals as acceptance criteria

::: doll
**Layer 1. The idea.** An eval is a structured test that checks whether a system gives the right output.

**Layer 2. Why.** Teams often build first and test later. Unknown problems then reach users before anyone sees them.

**Layer 3. How.** Write the eval suite before production code. Run it on every change. Use it as the gate.

**Layer 4. Exam edge.** Evals are acceptance criteria. They are not a QA step at the end of the build.
:::

**Why evals come first.** Writing evals first forces three things. Each one is cheap now and costly later.

- State what success means in measurable terms.
- Expose design assumptions early.
- Give a gate for model swaps, prompt changes, and retrieval changes.

If you cannot write an eval for a behavior, you cannot measure that behavior. Every change then goes unverified.

```mermaid
flowchart LR
  A[Define the task] --> B[Build golden dataset]
  B --> C[Run automated checks]
  C --> D[Score with judge]
  D --> E[Interpret and act]
```

| Stage | What happens | Output |
|---|---|---|
| 1. Define the task | State the behavior in measurable terms. Write the test prompt. | Task spec with prompt and pass criteria |
| 2. Build the golden dataset | Collect real inputs. Add edge cases and counterexamples. | Labeled dataset with expected outputs |
| 3. Run automated checks | Compare output to expected result. Good for format, schema, and lookups. | Pass or fail record per item |
| 4. Score with a judge | A model scores behaviors that need interpretation. | Score per item with reasoning |
| 5. Interpret and act | Read aggregate scores. Check edge cases, not only the mean. | Overall score and per category breakdown |

**Three eval types.**

| Eval type | How it works | Cost | Limitation |
|---|---|---|---|
| Code-based eval | A function checks output. Schema, regex, JSON parse, length, lookup. | Very low. Milliseconds. | Cannot judge tone or reasoning. |
| Model-based eval | A judge model gets the prompt, output, and rubric. It returns score and reasoning. | Medium to high. One API call per item. | Judges can be inconsistent on borderline cases. |
| Human-review eval | A person scores output against a rubric. | High. Slow and not scalable. | Humans are inconsistent too. Sampling only. |

**The grading ladder.** Use the cheapest reliable method first. Climb only when the behavior needs it.

1. Code-based grading, wherever the behavior allows it.
2. LLM-as-judge, when the behavior needs interpretation.
3. Human grading, as the last resort.

For a judge, the source names these controls. Use detailed rubrics. Use constrained verdicts. Calibrate against human labels. Grade with a different model than the one being graded.

::: key
**Remember.** Code first. Judge second. Human last. Climb only when the behavior needs it.
:::

**Judge calibration.** A judge can be wrong. Run it on human-labeled outputs before you trust it. An uncalibrated judge gives confident scores that may be wrong.

**Volume over perfection.** Many automatic cases beat a few manual ones. Broad, cheap coverage catches more regressions.

**Success criteria in four steps.**

1. Identify the behavior specifically. Turn "summarize claims accurately" into specific fields.
2. Set the threshold. Take the numbers from the business requirement.
3. Identify the failure modes. Each failure mode becomes a category in the dataset.
4. Include adversarial inputs. Missing fields, handwritten sections, odd layouts.

The source example thresholds are 100% accuracy on structured fields. Also less than 2% hallucination rate. Also in schema 99.5% of the time.

**Evals as the gate.** Every change runs through the eval suite before production. This includes model swaps, prompt revisions, context strategy changes, and retrieval changes.

**Multi-turn evals.** A single-turn set does not test a conversation. Multi-turn evals need their own golden dataset of full transcripts. They check context, follow-ups, and quality over longer conversations.

::: example
**Example.** A team revised its summarization prompt. It did not update the eval suite. The suite still passed. Two days later, long legal sentences were being truncated in production.
:::

**Cost, complexity, risk.**

- Cost: Model-based evals are API calls. Do not shrink the set just to save money.
- Complexity: The dataset, judge prompts, and thresholds need upkeep.
- Risk: An out-of-date suite gives false confidence. Regressions hide when the suite is stale.

::: trap
**Watch out.** The tempting idea: a big model judge can grade everything. The right idea: use code for anything with one right answer. Use a judge only for interpretation.
:::

::: trap
**Watch out.** The tempting idea: a single-turn eval set covers the conversation. The right idea: multi-turn behavior needs its own golden dataset.
:::

::: trap
**Watch out.** The tempting idea: a judge score is trustworthy. The right idea: calibrate the judge against human-labeled outputs first.
:::

### S03 · Watch Out: wrong eval suite

::: doll
**Layer 1. The idea.** A passing eval suite can still measure the wrong thing.

**Layer 2. Why.** Teams test only the inputs they already know. Production raises inputs nobody planned for.

**Layer 3. How.** The suite must match production inputs. It must also change when the prompt changes.

**Layer 4. Exam edge.** A stable score can hide a broken system. Check what the suite covers.
:::

**The case.** A team built a contract review assistant for a professional services firm. They tested it on ten contracts they knew well. They declared it ready and shipped it.

Two weeks later, a regression appeared. The system failed on contracts with non-standard obligation structures. It extracted obligations from the wrong section.

**What the postmortem found.**

- The eval suite came from ten convenient contracts. It was not a representative sample.
- The prompt changed. The eval suite did not change. It kept passing on the old expected outputs.
- Manual spot-checks were used in place of an eval. They cannot show how the system handles unknown inputs.

::: example
**Example.** Ten known contracts passed every check. Real contracts with unusual clauses failed in production.
:::

::: trap
**Watch out.** The tempting idea: a passing suite means the system is safe. The right idea: the suite must match production inputs and stay current with every prompt change.
:::

::: trap
**Watch out.** The tempting idea: spot-checks are enough. The right idea: spot-checks confirm one input. They do not show behavior on unknown inputs.
:::

::: key
**Remember.** The suite must match the real input mix. Update it with every change.
:::

### S04 · Checkpoint: Sort the eval types

::: doll
**Layer 1. The idea.** Sort each task into code-based or model-based.

**Layer 2. Why.** Code is cheaper and never drifts. Judges are needed only when judgment is needed.

**Layer 3. How.** Ask one question. Is there one correct answer a function can check? If yes, use code. If no, use a model judge.

**Layer 4. Exam edge.** Length, JSON validity, and section presence are code. Tone, reasoning, and summary quality are judgment.
:::

::: check
**Checkpoint.** Sort 8 eval tasks into code-based or model-based.

**Answer.** Items 1, 3, 5, and 7 are code-based. Items 2, 4, 6, and 8 are model-based.

**Why.** Each row gives the reason. The split is one rule. A single right answer means code. Judgment means a model.

| Item | Short question | Answer | Why |
|---|---|---|---|
| 1 | Is every response valid JSON matching the schema? | Code-based | Schema validation is deterministic. A function parses it or fails it. |
| 2 | Is the reasoning in a complex analysis sound and complete? | Model-based | Reasoning quality needs judgment. A function cannot score it. |
| 3 | Is response length under 500 tokens? | Code-based | Length is a number. A one-line assertion checks it. |
| 4 | How well does the system handle an emotional complaint? | Model-based | Appropriateness is a judgment. The valid range is too wide for a check. |
| 5 | Does the extracted claim number match the source value? | Code-based | It is a string match against a known value. |
| 6 | Does the summary capture the most important points? | Model-based | Importance and completeness are interpretive. A judge is needed. |
| 7 | Are all required sections present in the output? | Code-based | Each heading either exists or does not. No interpretation. |
| 8 | Is the customer message professional for the brand? | Model-based | Brand voice is a judgment call. A function cannot encode it reliably. |
:::

```mermaid
flowchart TD
  A[Eval task] --> B[Is there one right answer]
  B --> C[Yes Code based]
  B --> D[No Model based]
```

::: trap
**Watch out.** The tempting idea: tone or quality can be checked with a regex. The right idea: anything that needs judgment goes to a model-based eval.
:::

::: key
**Remember.** Format, length, and presence are code. Reasoning, tone, and summary quality are model-based.
:::

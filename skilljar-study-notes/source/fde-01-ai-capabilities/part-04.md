## Putting it together

### L12 · When Properties Collide

::: doll
**Layer 1. The idea.** Most AI failures involve two properties meeting at the same time.

**Layer 2. Why.** Naming the two properties points you to the right fix. A wrong fix wastes time.

**Layer 3. How.** Find the failure in the table. Read the two properties. Apply the fix. The widget lets you drag two properties together to see the failure card.

**Layer 4. Exam edge.** Diagnosing is Discernment applied. You judge better when you know what kind of wrong you see.
:::

```mermaid
flowchart LR
  A[AI failure] --> B[Name two properties]
  B --> C[Find the pair in the table]
  C --> D[Apply the matching fix]
```

| Pair | Failure | Fix |
|---|---|---|
| Next Token Prediction and Knowledge | Hallucinated citations | Verify specifics independently, or use source grounding so the model retrieves real documents. |
| Working Memory and Steerability | Long-conversation drift | Re-supply critical context, or start fresh with essentials up front. |
| Next Token Prediction and Steerability | Confidently wrong reasoning | Use visible reasoning to catch drift early, or offload precise steps to code execution. |
| Next Token Prediction and Working Memory | Context-poisoned generation | Curate what is in context carefully. Bad input produces confident bad output. |
| Knowledge and Steerability | Agreeable bad premises | Explicitly invite pushback: "Tell me if my assumption is wrong." |
| Knowledge and Working Memory | Stale context vs. trained knowledge | Say which source wins: "Use only the attached document" or "Use your training." |

::: check
**Checkpoint.** Drag Next Token Prediction next to Knowledge. Which failure appears?

**Answer.** Hallucinated citations.

**Why.** The model writes citation-shaped text, but it cannot tell known facts from made-up ones. Fix: verify specifics, or use source grounding.
:::

::: check
**Checkpoint.** Drag Working Memory next to Steerability. Which failure appears?

**Answer.** Long-conversation drift.

**Why.** Early constraints fade as the chat grows. Steerability follows the newest instructions. Fix: re-supply context or start fresh.
:::

::: check
**Checkpoint.** Drag Next Token Prediction next to Steerability. Which failure appears?

**Answer.** Confidently wrong reasoning.

**Why.** Small errors compound, and the confident tone stays. Fix: use visible reasoning or code execution.
:::

::: check
**Checkpoint.** Drag Next Token Prediction next to Working Memory. Which failure appears?

**Answer.** Context-poisoned generation.

**Why.** Working Memory surfaces nearby context, even if it is wrong. Next Token Prediction then builds on it. Fix: curate the context.
:::

::: check
**Checkpoint.** Drag Knowledge next to Steerability. Which failure appears?

**Answer.** Agreeable bad premises.

**Why.** The model may know better, but it follows your confident framing. Fix: invite pushback.
:::

::: check
**Checkpoint.** Drag Knowledge next to Working Memory. Which failure appears?

**Answer.** Stale context vs. trained knowledge.

**Why.** A document in context can contradict training, and the model may blend both. Fix: name which source takes priority.
:::

::: key
**Remember.** Key takeaways from this lesson:
- Real-world failures are usually two properties interacting, not one.
- Diagnostic pairs to recognize: Next Token Prediction and Knowledge (hallucinated specifics), and Working Memory and Steerability (long-conversation drift).
- Naming the properties points you to the fix: verify specifics, re-supply context, offload to code execution, or invite pushback.
:::

::: trap
**Watch out.** One property causes most failures. Right idea: most failures are two properties meeting. Name both.
:::

### L13 · Next Steps

::: doll
**Layer 1. The idea.** Hold a small model of the machine to spot the kind of failure.

**Layer 2. Why.** You cannot memorize every failure mode. A simple model lets you respond well when something goes wrong.

**Layer 3. How.** Each property is a continuum. Failures are two properties intersecting. Calibrated trust means you place each task on each continuum. Then match your checks and context to that place.

**Layer 4. Exam edge.** The two frameworks form one system. The properties explain what the 4D competencies respond to.
:::

| Half of the system | What it covers |
|---|---|
| Capabilities and Limitations framework | Machine properties: four continuums |
| 4D Framework (AI Fluency) | Human competencies |

```mermaid
flowchart LR
  A[Capabilities and Limitations] --> C[One system]
  B[4D Framework] --> C
```

Exercise: for one task, note where it lands on each continuum. Pick one change to make this week.

::: key
**Remember.** Key takeaways from this lesson:
- You now have a working model: four properties as continuums, and failures as property intersections.
- The Capabilities and Limitations framework and the 4D Framework are two halves of one system.
- Calibrated trust means locating each task on each continuum.
- Models will keep changing. The shape of these properties stays useful.
:::

The source suggests the AI Fluency Framework and Foundations course as the next step.

## Course quiz

### L14 · Course Quiz

Quiz questions: Not in source (they load live).

The lesson has no other text in the source.

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Spam filters write new text | Spam filters sort existing content. Generative AI makes new content. | L2 |
| Pretraining makes the AI helpful | Pretraining makes a document completer. Fine-tuning adds the assistant layer. | L3 |
| Fluent text means true facts | The same process causes fluency and fabrication. Check specifics. | L4 |
| A Markov chain is an LLM | Both sample from probabilities. An LLM uses a neural network, not a table. | L5 |
| The model knows recent news | Knowledge stops at the cutoff. Use search or supply the document. | L6 |
| Embedding axes have names | The axes are emergent and unlabeled. | L7 |
| Corrections teach the model | Corrections change the context only. | L8 |
| More context is always better | Extra context pushes key facts into the middle. | L9 |
| Repeat the instruction louder | State the goal. Repetition does not close the gap. | L10 |
| "Make it shorter" means shorter | The real need may be structure or audience. State the goal. | L11 |
| One property causes most failures | Most failures are two properties meeting. | L12 |
| Trust a task all or nothing | Calibrated trust places each task on each continuum. | L13 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Lessons in the course | 14 | Course |
| Core properties | 4: Next Token Prediction, Knowledge, Working Memory, Steerability | L2 |
| Scale stops | 5: Trust it, Spot-check, Check details, Verify carefully, High risk | L4 |
| Fingerprints of fine-tuning | 4: sycophancy, verbosity, over-caution, loose confidence calibration | L3 |
| Labels for an assistant | Helpful, Honest, Harmless | L3 |
| Knowledge failures | 5: cutoff, staleness, uneven coverage, inherited bias, source amnesia | L6 |
| Working Memory limits | 4: length limits, lost in the middle, no default memory, no learning from you | L8 |
| Words in memory test | 15, about 1.5 seconds each | L9 |
| Accuracy drop, fact in middle | More than 30% | L9 |
| Steerability failures | 3 named: reasoning drift, letter over spirit, prompt injection | L10 |
| Collision pairs | 6 | L12 |
| Estimated time, L1 | 15 minutes | L1 |
| Estimated time, L2 | 20 minutes | L2 |
| Estimated time, L3 | 25 minutes | L3 |
| Estimated time, L4 | 30 minutes | L4 |
| Estimated time, L6 | 30 minutes | L6 |
| Estimated time, L8 | 30 minutes | L8 |
| Estimated time, L10 | 30 minutes | L10 |
| Estimated time, L12 | 25 minutes | L12 |
| Estimated time, L13 | 20 minutes | L13 |
| Example embedding size | 1,024 values | L7 |
| Real embedding models | Around a thousand dimensions | L7 |
| Example cosine similarity | 0.2894 | L7 |
| Cosine similarity range | -1 opposite, 0 unrelated, 1 identical | L7 |
| Markov published | 1906 | L5 |
| Transformers | 2017 | L5 |
| Example next-word odds after "think" | we 32%, the 16%, i 11% | L5 |
| Top-k example | Top words 3 | L5 |
| Top-p example | Probability mass 0.9, which is 90% | L5 |
| Scale example at 5 messages | 17 unique words, 13 contexts, 24 transitions, 2 max options | L5 |
| Messages in full corpus | All 222 | L5 |

## Self-test

1. What does generative AI do that sorting AI does not?
2. Name the four core properties.
3. What are the two training stages?
4. Name the four fingerprints of fine-tuning.
5. What is the Next Token Prediction failure where smooth prose wraps a guess?
6. What does the Markov chain read that an LLM also reads, and what does it not read?
7. What is the knowledge cutoff?
8. Which four product features patch Knowledge gaps?
9. What is the context window?
10. Where do the memory test words stick best?
11. What happens when a key fact is in the middle of a long context?
12. Why is restating an instruction with more force not enough?
13. What are the three example "You meant" goals in the Letter vs. Spirit widget?
14. What pair of properties causes long-conversation drift?
15. What is the fix for agreeable bad premises?
16. Where do the L14 course quiz questions come from?

### Answers

1. It makes new content. Sorting AI sorts or ranks existing content.
2. Next Token Prediction, Knowledge, Working Memory, Steerability.
3. Pretraining, then fine-tuning.
4. Sycophancy, verbosity, over-caution, loose confidence calibration.
5. Misplaced confidence.
6. It reads the last word only. An LLM reads the entire conversation so far.
7. The date after which training data stops. Without tools, nothing later is known.
8. Web search, retrieval (RAG and MCPs), tool use, and explicit cutoff disclosure.
9. The fixed-size workspace the model can attend to.
10. At the start and end of the list.
11. Accuracy drops by more than 30%.
12. The gap is between words and intent. State the goal instead.
13. Surface the ask for a skimmer. Reframe for a different audience and channel. Expand only what drives a decision.
14. Working Memory and Steerability.
15. Invite pushback, for example "Tell me if my assumption is wrong."
16. They load live. The questions are not in source.

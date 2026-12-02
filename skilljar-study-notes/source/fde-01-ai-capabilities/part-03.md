## Working Memory

### L8 · Working Memory

::: doll
**Layer 1. The idea.** The context window is the fixed space the AI can pay attention to.

**Layer 2. Why.** The model attends only to what sits inside the window. Things work until they stop working. This is a cliff, not a slope.

**Layer 3. How.** Limits: very long documents or conversations, cross-session continuity, and key facts buried in the middle. Help: put key material first, split long work into chunks, and repeat critical context.

**Layer 4. Exam edge.** The model does not learn from your corrections. Corrections change the context only, not the model.
:::

Everything the AI pays attention to lives inside the context window. The source calls this the AI's working memory.

| Limit | What it means |
|---|---|
| Hard length limits | Silent truncation when the limit is exceeded. |
| Lost in the middle | Attention is not uniform across the window. |
| No persistent memory by default | Each session starts from zero. |
| No learning from you | Corrections change the context, not the model. |

```mermaid
flowchart LR
  A[Context window] --> B[Material fits]
  B --> C[Model attends well]
  A --> D[Too long or buried]
  D --> E[Silent truncation or drift]
```

| Product feature | What it does |
|---|---|
| Memory | Persists facts across sessions. |
| Compaction and summarization | Condenses old turns to free room. |
| Projects and workspaces | Keeps standing docs reliably in context. |
| Skills | Minimize context use until needed. |
| Larger context windows | Push the cliff further out. |

Exercise: take one task from your list. Run it cold. Then run it again with a style guide or example. Compare.

::: check
**Checkpoint.** Review a 50-page contract. Where on the scale does it sit?

**Answer.** Not in source.

**Why.** The typical stop is not in the source text. The source puts very long documents in the limitation zone, so check the output carefully.
:::

::: key
**Remember.** Key takeaways from this lesson:
- Working Memory is the fixed context window the model can attend to.
- Capability zone: your material fits, the session is current, and you supply relevant context.
- Limitation zone: very long documents or conversations, continuity across sessions, and critical info buried in the middle.
- This property has a cliff, not a gradient. Silent truncation is the failure, and you may not get a warning.
- The model does not learn from corrections. It only responds to what is in context.
- 4D connection: Working Memory is what Description acts on.
:::

::: trap
**Watch out.** Correcting the AI teaches it for future chats. Right idea: a new chat starts from zero unless memory or a project holds the context.
:::

### L9 · Try it out

Widget: "Context Degradation: When More Is Less." A memory test, then the position effect.

::: doll
**Layer 1. The idea.** More context can make answers worse, not better.

**Layer 2. Why.** Attention is finite. Items in the middle are lost first. People show the same pattern in memory tests.

**Layer 3. How.** The serial position effect: the start and end of a list are remembered, the middle is lost. In the source, key facts in the center of long contexts drop accuracy by more than 30%. Put key instructions at the start and repeat them near the end.

**Layer 4. Exam edge.** Curate what goes in, place it well, and repeat what matters. The fix is not more context.
:::

The memory test in the widget shows 15 words, about 1.5 seconds each.

| Position in a list or context | What happens |
|---|---|
| Start | Remembered and followed (primacy) |
| Middle | Lost first, buried |
| End | Remembered and followed (recency) |

```mermaid
flowchart TD
  A[System prompt] --> B[Key instruction up front]
  B --> C[Chat messages]
  C --> D[Latest user message]
  D --> E[Key instruction repeated]
```

The source shows a dangerous pattern. The key instruction sits in the middle of a long chat. The safer pattern states it first and repeats it near the end.

::: check
**Checkpoint.** In the memory test, which words are remembered best?

**Answer.** The start and the end of the list.

**Why.** This is the primacy and recency effect. The source says LLMs show the same bias. The middle gets lost.
:::

::: check
**Checkpoint.** How much does accuracy drop when a key fact sits in the middle?

**Answer.** More than 30%.

**Why.** The source cites "Lost in the Middle" (Liu et al., 2023). Accuracy was highest at the very beginning or end, and dropped by more than 30% in the middle.
:::

::: key
**Remember.** Key takeaway from this lesson:
- More context does not mean better results. The model's attention is finite.
- Curate ruthlessly, place strategically, and repeat what matters.
:::

::: trap
**Watch out.** Just give the AI more context. Right idea: each extra piece pushes others into the middle. Curate what you include.
:::

## Steerability

### L10 · Steerability

::: doll
**Layer 1. The idea.** Steerability is how well the model follows your instructions.

**Layer 2. Why.** Fine-tuning taught instruction-following. The model follows instructions by pattern matching, not by understanding. A gap always exists between your words and your intent.

**Layer 3. How.** Tight control: short, concrete, verifiable instructions such as format, length, or a role. Loose control: long reasoning chains, abstract asks, and tasks that need native precision.

**Layer 4. Exam edge.** Restating an instruction with more force does not close the gap. Restate the goal.
:::

The model follows your instructions the same way it does everything else. It continues a pattern.

| Failure | What it means |
|---|---|
| Reasoning drift | Small errors compound over long chains. |
| Letter over spirit | The instruction is met literally, and the intent is missed. |
| Prompt injection | Unwanted or unsafe instructions in documents can also be followed. |
| Brittle arithmetic | Named in the lesson goals. Details are not in source. |

```mermaid
flowchart LR
  A[Step 1] --> B[Checkpoint at step 2]
  B --> C[Check the result]
  C --> D[Continue]
```

| Product feature | What it does |
|---|---|
| System prompts and custom instructions | Standing directions that do not dilute. |
| Code execution | Offloads math to an actual interpreter. |
| Visible reasoning | Catches drift at step two, not the final answer. |
| Structured output modes | Cuts down on letter-over-spirit wandering. |

Exercise: take a multi-step task. Let it run. Then ask it to show step 2 before continuing. Compare.

::: check
**Checkpoint.** Write exactly 100 words, no more. Where on the scale does it sit?

**Answer.** Not in source.

**Why.** The typical stop is not in the source text. The source puts short, concrete, verifiable limits in the capability zone, such as "under 100 words."
:::

::: key
**Remember.** Key takeaways from this lesson:
- Steerability means the model follows instructions through Next Token Prediction.
- Capability zone: short, concrete, verifiable instructions, such as format specs, length limits, and explicit roles.
- Limitation zone: long reasoning chains, abstract or ambiguous instructions, and tasks that need numerical or logical precision.
- Characteristic failures: reasoning drift and letter-over-spirit.
- When an instruction is followed literally but uselessly, restate the goal.
- 4D connection: Steerability makes Description powerful and also bounds it.
:::

::: trap
**Watch out.** Repeat the instruction with more force to fix it. Right idea: state the goal. Repetition does not close the gap.
:::

### L11 · Try it out

Widget: "Letter vs. Spirit." Instructions are honored by pattern matching. State the goal to close the gap.

::: doll
**Layer 1. The idea.** Close the gap between your words and your intent by stating the goal.

**Layer 2. Why.** The model matches patterns in your words. A literal instruction can miss what you need.

**Layer 3. How.** Three examples from the lesson. Each has a short instruction and the real meaning behind it. Write the meaning down before you prompt.

**Layer 4. Exam edge.** Format alone is not a goal. Add the goal to the instruction.
:::

| Instruction | What you meant |
|---|---|
| "Make it shorter" | Surface the ask for a skimmer. |
| "Make it more professional" | Reframe for a different audience and channel. |
| "Add more detail" | Expand only what drives a decision. |

Example from the lesson: "Make this shorter. My goal is to keep the executive's attention through the key finding on page two." The goal makes the instruction useful.

::: check
**Checkpoint.** You say "Make it shorter." What did you mean?

**Answer.** Surface the ask for a skimmer.

**Why.** The source says a draft may need a different structure, not less text. A shorter draft can still bury the ask.
:::

::: check
**Checkpoint.** You say "Make it more professional." What did you mean?

**Answer.** Reframe for a different audience and channel.

**Why.** The literal instruction only changes the tone. The real need is a different audience and channel.
:::

::: check
**Checkpoint.** You say "Add more detail." What did you mean?

**Answer.** Expand only what drives a decision.

**Why.** The literal instruction adds detail everywhere. The real need is detail where a decision depends on it.
:::

::: key
**Remember.** Key point from this lesson:
- The model follows the words. State the goal, not just the format.
:::

::: trap
**Watch out.** A literal instruction that is followed well is a good result. Right idea: check whether the intent was met, not only the words.
:::

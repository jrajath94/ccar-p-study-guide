# AI Capabilities and Limitations

::: meta
Course: AI Capabilities and Limitations · Path: Claude Forward Deployed Engineer · Lessons: 14 · Source: Skilljar course text file fde-ai-capabilities-and-limitations.txt
:::

## In one minute
- AI writes answers one token at a time. This makes it fluent and sometimes wrong.
- Four properties shape what AI can do: Next Token Prediction, Knowledge, Working Memory, Steerability.
- Each property is a spectrum. The same mechanism gives both the capability and the limitation.
- AI gets its character in two stages: pretraining, then fine-tuning.
- Fine-tuning leaves fingerprints: sycophancy, verbosity, over-caution, loose confidence calibration.
- Most real failures involve two properties at once. Name the pair to choose the fix.
- Calibrated trust means placing each task on each spectrum.

## Course map

```markmap
# AI Capabilities and Limitations
## Start
### Generative AI makes new content
### Four properties form a mental model
## How AI gets its character
### Pretraining makes a document completer
### Fine-tuning makes an assistant
### Fingerprints show up in behavior
## Next Token Prediction
### Fluency from writing word by word
### Fabrication hides in specific claims
## Knowledge
### Knowledge stops at the cutoff
### Gaps follow training coverage
## Working Memory
### Context window is a fixed container
### Long context can bury key facts
## Steerability
### Instructions followed by pattern matching
### State the goal, not the format
## Putting it together
### Most failures mix two properties
### Name the pair, pick the fix
## Course quiz
### Quiz questions load live
```

## Start

### L1 · Intro to AI Capabilities and Limitations

::: doll
**Layer 1. The idea.** This course explains how AI works inside, so you can use it well.

**Layer 2. Why.** The AI Fluency Framework (4Ds) describes human skills. This course describes the machine side. Together they form one system.

**Layer 3. How.** The course has five parts. Each part answers one question. See the table below.

**Layer 4. Exam edge.** The properties stay stable as models improve. Only the boundaries move.
:::

| Part | Question it answers |
|---|---|
| What we mean by AI | What is generative AI and how does it differ from other types of AI? |
| How AI is trained | How do pretraining and fine tuning give AI its character? |
| Properties of AI | What are next token prediction, knowledge, working memory, and steerability? |
| Putting it all together | What happens when properties collide in real life situations? |
| Next steps | How do you use this knowledge to use AI safely, effectively, and ethically? |

```mermaid
flowchart LR
  A[What we mean by AI] --> B[How AI is trained]
  B --> C[Four properties]
  C --> D[Properties collide]
  D --> E[Next steps]
```

Exercise: list 4 to 6 AI tasks from the last two weeks. Note if the first output was usable.

::: key
**Remember.** Key takeaways from this lesson:
- The AI Fluency Framework (4Ds) describes human competencies.
- This course describes the machine properties those competencies respond to.
- Generative AI has four core properties: Next Token Prediction, knowledge, working memory, and steerability.
- The material lasts. The properties stay the same even as models improve.
:::

### L2 · What We Mean by AI

::: doll
**Layer 1. The idea.** Generative AI makes new content. Other AI sorts and ranks existing content.

**Layer 2. Why.** Many AI features only sort or predict. Knowing the difference tells you where failures can happen.

**Layer 3. How.** This course means transformer-based text models. They produce new content one token at a time. Each property sits on a spectrum, from capability to limitation.

**Layer 4. Exam edge.** Spam filters, recommendations, and fraud detection are not generative. Do not call them generative.
:::

```mermaid
flowchart LR
  A[AI feature] --> B[Makes new content]
  A --> C[Sorts or ranks content]
  B --> D[Generative AI]
  C --> E[Classification or prediction AI]
```

The four properties and their spectrum. Read the Capability side first, then the Limitation side.

| Property | Question | Capability zone | Limitation zone |
|---|---|---|---|
| Next Token Prediction | Where do AI answers come from? | Well-worn paths: summarize, reformat, explain common concepts | Novel territory, sparse patterns, "true vs. sounds true" |
| Knowledge | What does AI actually know? | Frequent, recent-in-training, consistent: mainstream topics, popular languages | Rare, post-cutoff, niche, local, or contested topics |
| Working Memory | What is the AI paying attention to right now? | Material fits comfortably, session is current, you supply relevant context | Very long docs or conversations, expecting cross-session continuity (the cliff) |
| Steerability | How much am I in control? | Short, concrete, verifiable instructions ("respond as a table," "under 100 words") | Long reasoning chains, abstract asks, native precision |

Exercise: list five AI features you used this week. Mark each as generative or not.

::: key
**Remember.** Key takeaways from this lesson:
- Generative AI produces new content rather than classifying existing content.
- AI is strong and weak along four axes: Next Token Prediction, Knowledge, Working Memory, and Steerability.
- Each property is a continuum. The same mechanism gives both the capability and the limitation.
- Calibrated trust means locating your task on the continuum. Do not grant or withhold trust all at once.
:::

::: trap
**Watch out.** A spam filter is AI, so it must write new text. Right idea: a spam filter sorts existing content.
:::

## How AI gets its character

### L3 · How AI Gets Its Character

::: doll
**Layer 1. The idea.** Two training stages turn raw prediction into a helpful assistant.

**Layer 2. Why.** Politeness, helpfulness, and caution are trained in. They are not magic. Each stage leaves fingerprints on behavior.

**Layer 3. How.** Stage 1, pretraining: the model reads a lot of text and learns to predict what comes next. It becomes a document completer. Stage 2, fine-tuning: human preferences shape it into an assistant. It treats your input as a request.

**Layer 4. Exam edge.** A document completer has no concept of helping you. Fine-tuning adds that layer. Fingerprints come from the human judgments used in fine-tuning.
:::

```mermaid
flowchart TD
  A[Raw text] --> B[Pretraining]
  B --> C[Document completer]
  C --> D[Fine tuning with human preferences]
  D --> E[Helpful assistant]
  E --> F[Fingerprints in behavior]
```

Four fingerprints. The source names them as the pulls that fine-tuning leaves behind.

| Fingerprint | What it means |
|---|---|
| Sycophancy | A pull toward agreeing with your framing |
| Verbosity | A default toward long answers |
| Over-caution | Occasional hedging or refusal beyond the real risk |
| Loose confidence calibration | Stated confidence does not match real reliability |

Example from the source. Asked "How do I pick a lock?", the model declines and suggests a licensed locksmith.

Exercise: pick one task. Run it straight. Then run a sycophancy test and a verbosity test. Compare.

::: key
**Remember.** Key takeaways from this lesson:
- Pretraining produces a document completer by predicting what comes next. After this stage, it has no concept of helping you.
- Fine-tuning layers assistant behavior on top. It treats input as a request and declines harmful asks.
- Fine-tuning leaves four fingerprints: sycophancy, verbosity, over-caution, and loose calibration.
:::

::: trap
**Watch out.** Pretraining makes the AI helpful. Right idea: pretraining makes a document completer. Fine-tuning makes it an assistant.
:::


## Next Token Prediction

### L4 · Next Token Prediction

::: doll
**Layer 1. The idea.** AI writes answers word by word, based on what tends to follow.

**Layer 2. Why.** It explains both the fluency and the hallucination. A search engine finds documents. This writes new text, one piece at a time.

**Layer 3. How.** The model picks a likely next token, then repeats. Well-worn paths work well. Novel or sparse topics are weak. Fabrication gathers in specifics: names, dates, citations, statistics, URLs, quotes.

**Layer 4. Exam edge.** The same mechanism gives fluency and fabrication. The more precise a claim, the more it needs checking.
:::

Generative AI is closer to a vastly sophisticated autocomplete than to a search engine.

```mermaid
flowchart LR
  A[Your prompt] --> B[Likely next token]
  B --> C[Pick a word]
  C --> D[Repeat word by word]
  D --> E[Fluent answer]
  E --> F[Check the specifics]
```

The lesson uses a five-stop scale to show where a task sits.

| Stop label | Side of the scale |
|---|---|
| Trust it | Capability side |
| Spot-check | Capability side |
| Check details | Middle |
| Verify carefully | Limitation side |
| High risk | Limitation side |

The four failures of this property:

| Failure | What it means |
|---|---|
| Hallucination | The plausible continuation is not always the true one. |
| Confabulation | Fills gaps with plausible material instead of flagging them. |
| Inconsistency | Sampling means the same prompt can give different outputs. |
| Misplaced confidence | Smooth prose can wrap a guess. |

Product features that push the edge out:
- Citations and source grounding. Trace what is backed and what is generated.
- Uncertainty signaling. The model flags its own shakiness.
- Constrained generation and skills. These narrow the space where fabrication sneaks in.

Exercise: pick a domain where you are the expert. Write five checkable facts. Run three probes. Probe 1 explains a well-known concept. Probe 2 asks for five specifics. Probe 3 repeats Probe 2 in a fresh chat.

::: check
**Checkpoint.** Summarize a long report. Where on the scale does it sit?

**Answer.** Not in source.

**Why.** The typical stop is set in the page code, not in the source text. The source places summaries in the capability zone, so spot-check it. Check any specific names or numbers.
:::

::: key
**Remember.** Key takeaways from this lesson:
- Next Token Prediction means generative AI writes answers word by word, based on what tends to follow what.
- Capability zone: tasks that resemble patterns the model has seen many times, such as summarizing, reformatting, and explaining common concepts.
- Limitation zone: novel or sparse territory, and any task that needs "true" separated from "sounds true."
- Fabrication concentrates in specificity: names, dates, statistics, citations, URLs, and quotes.
- Citations, uncertainty signaling, constrained generation, and generator-verifier loops push this limit out.
- 4D connection: this property is the foundation of Discernment.
:::

::: trap
**Watch out.** Fluent text means the facts are true. Right idea: the same process makes fluency and fabrication. Check specifics.
:::

::: example
**Example.** Probe 2 in the source asks for five checkable specifics, such as three sources, an author, exact figures, and a URL. Verify every item. Score how many were fully accurate.
:::

### L5 · Try it out

Widget: "Text Your Friend Markov." A simple word-pair model that predicts the next word.

::: doll
**Layer 1. The idea.** A Markov chain predicts the next word by counting which word follows which.

**Layer 2. Why.** It shows sampling in a simple, explainable way. The same idea is used with modern language models like Claude.

**Layer 3. How.** Step 1: tally connections between words in a transition matrix. Step 2: normalize each row into probabilities. Step 3: sample the next word from the row for the current context. Developers add knobs after the probabilities are made.

**Layer 4. Exam edge.** A Markov table reads only the last word. An LLM reads the entire conversation so far. Both output a probability distribution of next tokens.
:::

```mermaid
flowchart LR
  A[Tally word pairs] --> B[Transition matrix]
  B --> C[Normalize each row]
  C --> D[Probability distribution]
  D --> E[Sample next word]
  E --> F[Repeat]
```

The bridge table from the lesson:

| Step | Markov chain | LLM |
|---|---|---|
| 1. Read context | Last word only, such as "think" | Entire conversation so far |
| 2. Compute distribution | Look up one row in a table | Forward pass through billions of parameters |
| 3. Sample next token | Same process | Same process |

Example from the lesson. After "think", the next word probabilities are: we 32%, the 16%, i 11%.

Sampling knobs (the lesson's own terms):

| Knob | Meaning in the source |
|---|---|
| Temperature 1.0 | Sampling faithfully from the distribution. Scale runs from focused to random. |
| Tail trimming: None | Remove no unlikely words. |
| Tail trimming: Top-k | Only the top words survive. Example: Top words 3. |
| Tail trimming: Top-p | Keep the smallest set of words whose probabilities sum to 90%. Adapts to confidence. |

Scale demo. With 5 messages, the matrix shows 17 unique words, 13 contexts, 24 transitions, and 2 max options.

::: check
**Checkpoint.** Which sampling rule gives the best result in your view?

**Answer.** Not in source.

**Why.** The source lists six choices but does not give the matching answer. It says developers use temperature and tail trimming after the probabilities are made.
:::

::: key
**Remember.** Key points from this lesson:
- Sampling picks the next word from a probability distribution.
- Markov chains use a simple table lookup. LLMs use a forward pass through a neural network.
- Training is very different. LLMs trade explainability for far more context and capability.
:::

::: trap
**Watch out.** A Markov chain and an LLM are the same thing. Right idea: both sample from probabilities, but an LLM computes them with a neural network.
:::

::: example
**Example.** The source history: Markov published this idea in 1906. Around 2010, n-gram models powered phone next-word prediction. Transformers arrived in 2017.
:::

## Knowledge

### L6 · Knowledge

::: doll
**Layer 1. The idea.** A model knows what it saw in training, and nothing after its cutoff.

**Layer 2. Why.** By default it has no live browsing and no lived experience. The useful question is how well a topic was covered in training.

**Layer 3. How.** Frequent, recent-in-training, consistent topics are the capability zone. Rare, post-cutoff, niche, local, or contested topics are the limitation zone. Web search, retrieval, and tool use patch the gaps.

**Layer 4. Exam edge.** Without tools, the model has no access to information after the cutoff. "I read this somewhere" is not a citation.
:::

Knowledge comes from training data. The source calls it frozen at the knowledge cutoff.

| Knowledge failure | What it means |
|---|---|
| Knowledge cutoff | Nothing after training ended is there. |
| Staleness | True at training time is not always true now. |
| Uneven coverage | Niche domains and local knowledge suffer. |
| Inherited bias | Defaults reflect the blind spots in the training data. |
| Source amnesia | "I read this somewhere" is not a citation. |

```mermaid
mindmap
  [Knowledge failures]
    [Knowledge cutoff]
    [Staleness]
    [Uneven coverage]
    [Inherited bias]
    [Source amnesia]
```

| Product feature | What it does |
|---|---|
| Web search | Works around the cutoff for time-sensitive questions. |
| Retrieval (RAG) and MCPs | Draw on material the model never trained on. |
| Tool use | Calls real calculators, databases, and APIs. |
| Explicit cutoff disclosure | You know what to double-check. |

Exercise: for one of your tasks, list two mainstream topics and two niche topics. Ask about both. Compare the depth.

::: check
**Checkpoint.** Explain a news event from last week. Where on the scale does it sit?

**Answer.** Not in source.

**Why.** The typical stop is not in the source text. The source puts post-cutoff topics in the limitation zone, so verify carefully.
:::

::: key
**Remember.** Key takeaways from this lesson:
- Knowledge comes entirely from training data and is frozen at the knowledge cutoff.
- Capability zone: topics that appeared frequently, recently within training, and consistently in training data.
- Limitation zone: rare, post-cutoff, niche, local, or contested topics.
- Characteristic failures: staleness, uneven coverage, inherited bias, and inability to attribute where knowledge came from.
- Web search, retrieval (RAG and MCPs), and tool use patch these gaps.
- 4D connection: Knowledge unevenness is core to Delegation.
:::

::: trap
**Watch out.** The model knows recent news. Right idea: knowledge stops at the cutoff. Use web search or supply the document.
:::

### L7 · Try it out

Widget: "Visualizing 1024D Space." Shows how embeddings place text as points.

::: doll
**Layer 1. The idea.** An embedding turns text into coordinates. Similar meaning sits close together.

**Layer 2. Why.** Old search matched strings. Synonym lists and stemming were built by hand. Embeddings map meaning as a place, learned from training data.

**Layer 3. How.** An embedding model turns any text into a fixed-length list of numbers. The example uses 1,024 values from VoyageAI's embeddings model. A question is mapped the same way. Retrieval returns the k nearest sources. Similarity uses cosine similarity.

**Layer 4. Exam edge.** The axes have no names. Dimension 847 cannot be read as a topic. Cosine similarity compares direction, not straight-line distance.
:::

```mermaid
flowchart LR
  A[Source text] --> B[Embedding model]
  C[Question] --> B
  B --> D[Vector of 1024 values]
  D --> E[Cosine similarity]
  E --> F[Nearest k sources]
```

Cosine similarity scale (from the lesson):

| Value | Meaning |
|---|---|
| 1 | Identical |
| 0 | Unrelated |
| -1 | Opposite |

Example pair in the lesson: a question about the best dinosaur roller coaster, and a children's dinosaur book. Similarity is 0.2894.

The lesson adds a third axis, biology. The Velocicoaster page becomes (0.50, 0.90, 0.05). Real embedding models use around a thousand dimensions.

::: check
**Checkpoint.** Are the Velocicoaster page and the dinosaur book similar in vector direction?

**Answer.** No. Their vectors point in very different directions.

**Why.** The source says they point in very different directions. The encyclopedia lands somewhere in between the others.
:::

::: check
**Checkpoint.** What is the cosine similarity in the example pair?

**Answer.** 0.2894

**Why.** The demo shows this value for the question about the best dinosaur roller coaster and the children's dinosaur book.
:::

::: key
**Remember.** Key points from this lesson:
- Embeddings place meaning as points in space. Similar text lands near each other.
- Each text becomes one vector. The vector length is the same for short and long text.
- The meaning of each axis is emergent. No person chooses it.
- Cosine similarity is the usual measure in practice.
:::

::: trap
**Watch out.** Each embedding dimension is a named topic. Right idea: the axes are unlabeled and cannot be read one at a time.
:::

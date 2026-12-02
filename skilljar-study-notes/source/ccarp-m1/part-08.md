## RAG Pipeline Design

### S19 · Chunking and Indexing

::: doll
**Layer 1. The idea.** Chunking cuts the corpus into retrievable pieces. Indexing decides how a query finds them.

**Layer 2. Why.** Bad chunks cut ideas in half. Bad indexes miss exact codes or miss paraphrases.

**Layer 3. How.** Pick the chunking by the source's structure. Pick the indexing by the query pattern. Merge dense and sparse lists with reciprocal rank fusion.

**Layer 4. Exam edge.** Chunk size is not a default. Choose it from the source. State the trade-off you chose.
:::

**Chunk**: the unit that gets retrieved. Choose the approach by the structure of the source, not by a default size.

| Chunking approach | How it works | When it earns its place |
|---|---|---|
| Fixed-size | Uniform spans with overlap, regardless of structure. | Plain text with weak natural boundaries. Simplest to run. |
| Semantic | Splits on meaning boundaries, such as topic shifts or groups of sentences that hang together. | Prose where each chunk must answer on its own. Fewer mid-idea cuts. |
| Hierarchical | Keeps sections and subsections. Retrieves at the level that fits. | Structured documents such as contracts, manuals, and policies, where section context matters. |

**Indexing**: decides what "similar" means for a query. Choose it by how the query is phrased.

| Indexing strategy | What it matches | When it earns its place |
|---|---|---|
| Dense (embeddings) | Meaning, not words. | Queries phrased differently from the source. Paraphrase and intent. |
| Sparse (keyword, for example BM25) | Exact terms, identifiers, codes, names. | Part numbers, statute citations, error codes. |
| Hybrid | Both, with results combined. | Mixed query patterns. The common production case. Recovers exact matches that dense misses. |

```mermaid
flowchart LR
  A[Corpus] --> B[Chunk by structure]
  B --> C[Index dense sparse or hybrid]
  C --> D[Query arrives]
  D --> E[Retrieve chunks]
  E --> F[Rank fusion merges two lists]
  F --> G[Model answers]
```

**Reciprocal rank fusion (RRF).** A hybrid index returns two ranked lists. RRF merges them into one. Each result scores by its rank in each list. Items that rank well in both win. It is the standard low-tuning method. Combining dense and sparse is a design decision with a known default.

**Trade-offs.** Every retrieval design trades three things:
- Retrieval quality: does the right chunk come back?
- Latency: how long does retrieval add to each request?
- Maintenance: what does it cost to keep the pipeline correct as the corpus changes?

| Choice | Effect |
|---|---|
| Smaller chunks and hybrid indexing | Tend to raise quality and latency together. |
| Larger chunks and dense only | Lower latency and maintenance. Miss exact-match queries. |

No choice is right for every corpus. The right choice fits the corpus and the queries. State it as a trade-off you can defend.

::: trap
**Watch out.** Choosing chunks by a default size. Right idea: choose by the source's structure and the query pattern.
:::

::: key
**Remember.** Contracts and manuals: hierarchical. Prose: semantic. Mixed queries: hybrid.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Hybrid indexing and smaller chunks raise compute and latency. Size the pipeline to the real queries.
- Complexity: Every chunking and indexing choice must be kept current as documents change.
- Risk: A confident answer built on the wrong chunk. Measure retrieval against a labeled set. This ties to evaluation.

---

### S20 · Design the RAG Pipeline

Exercise. A professional-services partner has about 4,000 documents. The team asks three kinds of question. Write your design first, then reveal the model answer. The source does not score it. Use the self-check bands: Correct, Partial, or Incorrect.

::: doll
**Layer 1. The idea.** Pick the chunking for each document type. Pick one indexing strategy for the whole corpus.

**Layer 2. Why.** The three question types need different matching. Exact clause lookups need keywords. Concept questions need meaning.

**Layer 3. How.** Match each document type to its structure. Then match the index to the query mix.

**Layer 4. Exam edge.** The dominant constraint is query variety. That decides the index.
:::

**The brief, in short form.**
- Documents: client engagement contracts (structured, section-numbered), past project write-ups (long prose), and a methodology handbook (structured, with procedures).
- Question 1: what does our methodology say about X? (concept lookup)
- Question 2: find the clause about termination in the Acme contract. (exact target lookup)
- Question 3: summarize how we have handled engagements like this one. (broad synthesis)

::: check
**Checkpoint.** Exercise. Name the chunking for each document type and the index for the corpus.

**Answer (model answer from the source).**

| Document type | Chunking | Why |
|---|---|---|
| Contracts | Hierarchical | Section-numbered. Retrieving at section level keeps the clause whole. Fixed-size cuts across sections. |
| Methodology handbook | Hierarchical | Structured with defined procedures. Section level keeps each procedure whole. |
| Project write-ups | Semantic | Long prose with no section numbers. Meaning boundaries keep each chunk self-contained. |

**Indexing for the full corpus.** Hybrid, dense plus sparse. Sparse handles exact clause lookups. Dense handles concept and synthesis questions. Neither alone covers both.

**Trade-off stated.** Query variety is the main constraint. Hybrid adds retrieval compute and a rank-fusion step. Those costs are worth it because the query set needs both modes.
:::

**Self-check bands (from the screen).**
- Correct: your design matched the model answer.
- Partial: close, but off on one piece. The most common miss is the index. Both exact and open questions need a hybrid index.
- Incorrect: you missed the structure. Re-read the chunking and indexing tables.

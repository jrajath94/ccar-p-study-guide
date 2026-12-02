## Reference Architectures

### S16 · Reference Architectures

::: doll
**Layer 1. The idea.** Five known shapes for wiring an LLM app. Adapt them. Do not copy them as drawn.

**Layer 2. Why.** Other teams already learned where each shape breaks. Reuse that knowledge.

**Layer 3. How.** Match the problem to a shape. Know what good looks like and the common failure for each.

**Layer 4. Exam edge.** The most common mistake is retrieval used for live state. Use a tool call for live state.
:::

Reference architectures are references, not blueprints. Most partner problems fit one of the five shapes below.

```mermaid
mindmap
  Reference architectures
    Agent
    RAG
    Document processing pipeline
    Customer service triage
    Coding agent
```

| Architecture | What good looks like | Where projects go wrong |
|---|---|---|
| Agent (see S11) | The model picks tools and their order toward a goal. Limits on tools and a turn budget keep autonomy in check. Use it when the path cannot be written in advance. | Unbounded autonomy. Tools that change state, with no human review, no turn limit, and no way to measure the goal. |
| Retrieval-augmented generation, RAG (see S11) | A stable corpus, such as manuals, internal docs, or regulatory text, is chunked and indexed. The best chunks are passed to the model at question time. | Using RAG for live state: order status, inventory, ticket queues. The index is a snapshot and goes stale. |
| Document processing pipeline, then Evaluator-optimizer (see S11) | Structured extraction from claims, invoices, and contracts. Handles OCR, extracts fields to a schema, validates, and routes exceptions. | No exception path. Low-confidence extractions go through the same route as clean documents. |
| Customer-service or ticket triage, then Routing (see S11) | Classify the intent. Route docs questions to retrieval, live-state questions to a transactional API, and high-consequence actions to a human approval layer. | Retrieval used for live order status. No path to a human. Deploying an agent before the routed workflow is measured. |
| Coding agent (agentic exploration with deterministic edit, test, and review steps) (see S11) | Two phases. First, an agent explores the codebase. Second, edits follow fixed steps: parse, plan, propose, test, review. | An agent that edits and commits with no human review gate. No regression rates per language or framework. Treating it as a chat, not a pipeline. |

"(see S11)" means the row points back to the pattern in the Pattern Selection section.

**Retrieval deep dive.** The next screen (RAG Pipeline Design) covers chunking, indexing, and rank fusion in full.

**One pattern or several?** Real problems sit on the boundary of two shapes. Use a second pattern only when the two parts break in different ways. If you are unsure what problem you solve, adapt one pattern instead.

```mermaid
flowchart TB
  A[Partner problem] --> B[Do the parts break in different ways]
  B -->|yes| C[Combine two shapes and manage each]
  B -->|no or unsure| D[Adapt one shape]
```

::: trap
**Watch out.** Treating patterns as pieces to snap together. Right idea: know why each one works, then shape it to your problem.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Two shapes roughly double the surface you maintain. When in doubt, pick one.
- Complexity: Each shape needs its own eval set. One set for the whole composed system can hide failures.
- Risk: Retrieval for live state gives stale but confident answers. There is no error signal.

---

### S17 · Retrieval Versus Tool Call

Watch out. A customer service bot used retrieval to answer "where is my order." The live status tool was never called.

::: doll
**Layer 1. The idea.** Retrieval is for stable knowledge. Tool calls are for live state.

**Layer 2. Why.** Retrieval searches snapshots. It cannot show the current value of a changing record.

**Layer 3. How.** The bot retrieved two chunks. Both were real, but from different points in time. The model merged them into one answer.

**Layer 4. Exam edge.** A higher similarity score does not mean a truer answer. It only means the text is close to the query.
:::

**The trace, in short form.**
- Customer asks where order #88412 is.
- Chunk 1 (similarity 0.78): placed on the 11th of June, shipped on the 12th by standard courier, with a tracking number.
- Chunk 2 (similarity 0.74): being processed, dispatch expected within 24 hours.
- Model answer: shipped on the 12th of June by standard courier, with tracking.

**The truth at the time of the trace.** The order shipped. It was returned to the depot because of a damaged label. It was waiting for re-dispatch. Neither chunk showed this. The partner's API had a live order-status tool. The bot did not call it.

```mermaid
flowchart TB
  A[Stable reference text] --> B[Use retrieval over the index]
  C[Live state owned by a system] --> D[Use a tool call to that system]
```

**What broke.**
- Category error. Retrieval is right for FAQs, policies, and manuals. It is wrong for order state.
- Live state was indexed as text. The bot searched past snapshots, not the system of record.
- Similarity is not truth. Two stale snapshots were merged with confidence.

::: trap
**Watch out.** Thinking a higher similarity score means the answer is correct. Right idea: similarity only means the text is close to the question.
:::

**The fix.** A tool call to the order-status service. Not a better chunker. Not a shorter refresh. Not a higher threshold.

| Data type | Source of truth | Access pattern |
|---|---|---|
| FAQ content | Knowledge base | Retrieval |
| Orders | Transactional database | Tool call |

::: key
**Remember.** Retrieval is for things true yesterday and tomorrow. Tool use is for things a system owns and changes on its own.
:::

---

### S18 · Critique the Diagram

Checkpoint. A customer-service assistant sketch has six components. Select exactly 3 that are misapplied for this routing design. The pass rule is exactly the 3 correct items with no wrong picks.

::: check
**Checkpoint.** Select the 3 misapplied components in the routing design.

**Answer.** Components 2, 4, and 5.

| Component | Misapplied? | Why |
|---|---|---|
| 1. Intent classifier (Claude call) | No | Classifying intent is the right job for Claude in a router. |
| 2. Retrieval over "Order Status Index" | Yes | Live order state should come from a tool call, not a snapshot index. |
| 3. Retrieval over "Product Manual Corpus" | No | Stable reference content fits retrieval. |
| 4. Agent loop with tool entry point: refund, cancel, update-address | Yes | High-consequence actions run in an unguarded tool loop with no gate. |
| 5. (missing) Escalation path to human agent | Yes | The human route is absent. Escalation is part of the design. |
| 6. Response composer (Claude call) | No | Composing the reply is normal language work. |

**Why (summary).** The three defects are: live state through retrieval, an unguarded high-consequence loop, and no human path.
:::

Feedback on a miss: the missing escalation path is the one most learners overlook, because it is not drawn.

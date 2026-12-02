## How Claude Behaves

### S02 · How Claude Behaves

::: doll
**Layer 1. The idea.** Claude has four properties. Each one is a force you design around.

**Layer 2. Why.** Each property that makes Claude good at one task makes it fail at another. Architects must plan for both sides.

**Layer 3. How.** For each property, read three parts: capability, limitation, and mitigation. Then map each property to a design consequence.

**Layer 4. Exam edge.** A property is not a bug to fix. A demo that runs well is not proof of determinism.
:::

The screen compares the four properties like a structural engineer and building materials. The properties are not flaws.

```mermaid
mindmap
  Four properties
    Next token prediction
    Knowledge
    Working memory
    Steerability
```

| Property | Capability | Limitation | Mitigation |
|---|---|---|---|
| Next-token prediction | Common patterns: summarizing, reformatting, explaining well-known concepts. | Precise specifics such as names, dates, citations, and statistics. Text can look accurate and not be. | Citations, uncertainty signals, generator-verifier loops. Send specific lookups to tools or authoritative sources. |
| Knowledge | Common, recent, well-covered training topics. | Rare, niche, contested, or fast-changing topics. Stale facts sound just as confident. | Web search, retrieval (RAG), tool use, or MCP servers. Make an external system the source of truth. |
| Working memory | Anything that fits in the active context window. | Hard edge. Content outside the window is not visible to the model at all. | Progressive context loading, chunking, front-loading critical information, summarizing across turns. |
| Steerability | Short, concrete, verifiable instructions with defined formats, length limits, and clear roles. | Abstract instructions, long reasoning chains, precise math or logic. The model may follow the letter and drift from the intent. | System prompts, structured outputs, code execution. Restate the goal next to the instruction. |

**Working memory edge. Three errors look alike.**

| Situation | Result | What it means |
|---|---|---|
| Prompt is over the token limit | 400 invalid_request_error | Rejected before generation. Message says the prompt is too long. |
| Raw request body is over the API byte limit | 413 request_too_large | Rejected. Message says the request exceeds the maximum allowed bytes. |
| Prompt fits, but output hits the window ceiling | model_context_window_exceeded stop reason | Generation stops early. Output is truncated. |

To avoid the edge, check the usage field on every response. Use the token-counting API before you send.

**Property to design consequence.** Map each property now. You will use these links later.

| Property | Design consequence | Where it is taught later |
|---|---|---|
| Non-determinism | Same input can give different outputs. You cannot certify behavior seen only once. | Evaluation frameworks, Module 2 |
| Context as a finite resource | What goes in the window, in what order, and what is left out affects accuracy and cost. | Model and context strategy |
| Confidence is not validity | A wrong answer can sound as sure as a right one. Human review placement is an architecture choice. | Responsible deployment, Module 3 |
| Knowledge and capability boundaries | Use search, retrieval, tools, or MCP for unreliable topics. | Reference architectures and RAG |

**Scenario. A misread property.** An architect ran a demo five times and saw the same result. The architect decided the behavior was deterministic. The team shipped a financial reconciliation pipeline with no checks. In week two, the same statement gave a different categorization. An analyst found it by chance.

**Lesson.** A demo is not evidence of determinism. The four properties are present whether or not the design admits them.

::: trap
**Watch out.** Treating a clean demo as proof. The right idea is to design checks for the variable output.
:::

::: key
**Remember.** Working memory has the hardest edge. Content outside the window does not exist to the model.
:::

Checkpoint: none on this screen. The screen is groundwork only.

**Cost, complexity, risk (from the screen).**
- Cost: Ignoring these properties is the costliest mistake. The cost lands after launch.
- Complexity: Naming the properties keeps design talks precise. "This is a knowledge-boundary problem" beats "is the model good enough."
- Risk: The properties do not raise an error. The system drifts quietly until an audit or user finds it.

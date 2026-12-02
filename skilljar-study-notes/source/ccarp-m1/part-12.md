## Assembly and Recap

### S31 · Cumulative Assembly: A Contract-Review System

Checkpoint. A 180-lawyer mid-market law firm wants faster contract review. Four complete designs are given. Only one holds up. Pick it. The pass rule is the one correct option (D).

::: doll
**Layer 1. The idea.** Five decisions must all hold together: entry point, pattern, work split, model and context, and human gate.

**Layer 2. Why.** Three of the four options look fine. Each fails on one decision.

**Layer 3. How.** Check each option against the five decisions. Find the single broken one.

**Layer 4. Exam edge.** A right answer on four decisions still fails if one is wrong. Every decision limits the next.
:::

**The brief, in short form.**
- 180 lawyers. Senior associates spend 12 to 18 hours a week reading vendor and partnership contracts.
- Average contract: 35 pages. Output today: a redlined PDF with margin comments.
- Document store: iManage. A private LLM gateway, approved by the CIO.
- Attorney-client privilege excludes consumer-grade tools.
- Target: cut associate time per contract by 60%. The senior associate stays the final reviewer.

**Step 1. Draft your own design (model answer from the source).** Build on the direct API or SDK. Embed it in a thin internal web app. Authenticate with the firm's SSO. Route through the approved LLM gateway. A parallelized workflow reviews the contract section by section. An evaluator pass enforces a strict schema on the flagged-clause output. Claude handles extraction, classification against the playbook, and draft redlines. The playbook stays in the firm's systems as a versioned source of truth. It is retrieved per clause at call time. iManage handles document fetch. Sonnet is the default, with progressive context. Extended thinking is used per clause only where an eval set justifies it. The senior associate signs off on every output. Low-confidence clauses are flagged.

```mermaid
flowchart LR
  A[Thin internal app with SSO] --> B[Approved LLM gateway]
  B --> C[Parallel review by section]
  C --> D[Evaluator pass on strict schema]
  D --> E[Senior associate signs off]
  F[iManage fetches the document] --> C
  G[Playbook retrieved per clause] --> C
```

**Step 2. The four options.**

| Option | Entry point | Pattern and model | Why it fails |
|---|---|---|---|
| A | Claude.ai, with a Project holding the playbook | Parallelized workflow. Sonnet with progressive context. | Entry point. The brief excludes consumer-grade tools because of privilege. |
| B | Direct API or SDK, SSO, gateway | Parallel workflow by section. Sonnet. The full playbook is put in the system prompt on every call. | Knowledge limitation. A playbook copy in the prompt goes stale, and every request pays to reprocess it. Keep it in firm systems and retrieve per clause. |
| C | Direct API or SDK, SSO, gateway | Open-ended agent with iManage tools. Playbook retrieved per clause. Opus on every call. | Pattern and model. The work splits cleanly, so a parallel workflow fits. Opus runs on every call. Sonnet is the default. Move up only when an eval says so. |
| D | Direct API or SDK, SSO, gateway | Parallel review by section, evaluator pass on a strict schema. Claude extracts, classifies, and drafts. Playbook versioned and retrieved per clause. iManage fetch. Sonnet with progressive context. Extended thinking per clause only if an eval justifies it. Senior associate signs off. | None found. All five decisions hold together. This is the answer. |

::: check
**Checkpoint.** Pick the one design that holds up against the brief.

**Answer.** Option D.

**Why.** D is the only option where all five decisions hold together. A fails on the entry point. B loads the full playbook on every call. C uses an open-ended agent and runs Opus on every call. The top wrong option is B, because it looks reasonable but goes stale.
:::

**The five decisions in option D.**

| Decision | Choice in D |
|---|---|
| Platform entry point | Direct API or SDK in a thin internal app, with SSO and the approved gateway. |
| Pattern | Parallelized workflow with an evaluator pass. |
| Work split | Claude extracts and classifies, and drafts redlines. The playbook and iManage stay in systems. The senior associate decides. |
| Model and context | Sonnet, progressive context, extended thinking only per clause and only with eval evidence. |
| Human-in-the-loop | Senior associate signs off on every output. Low-confidence clauses get attention. |

::: key
**Remember.** The correct design is the only one where all five decisions hold together.
:::

---

### GLOSSARY · Glossary

Reference. Terms used across the module, in alphabetical order. The screen expands each term on click. Short forms below.

| Term | Simple meaning |
|---|---|
| Adaptive thinking | Extended thinking where the model decides whether and how much to think. You steer it with an effort level, not a token budget. On current models it is the recommended control. On the newest models it is the only control. |
| API | The direct way to send requests to Claude from your own code. You own the app, UI, history, errors, and logs. |
| Authoritative | The source you agreed to treat as correct, such as the system of record or live price list. |
| Claude Agent SDK | A managed agent runtime (TypeScript and Python packages). It runs the same loop as Claude Code. Not the same as the Anthropic SDK. |
| Claude Code | An agentic coding tool. Used by engineers. Customized with CLAUDE.md, skills, subagents, hooks, MCP servers, and permissions. |
| Claude.ai | The end-user chat product from Anthropic. For users, not builders. |
| Corpus | The set of documents a retrieval system searches. Loaded and indexed ahead of time. |
| CSP delivery route | The path API traffic takes to reach Claude. Chooses billing, sign-in, region, and contract. Does not change model behavior. |
| Deterministic rule | Same input always gives the same output. |
| Eval | A structured test set that scores model quality. Used to decide if a change is better or worse before release. |
| Extended thinking | The model reasons in thinking tokens before the final answer. Billed as output tokens. Adds latency. |
| IDE | Integrated Development Environment. Editor, debugger, and tools in one app (for example VS Code, PyCharm, Xcode). |
| Live state | Data that changes during a process, such as order status or a price. Needs a direct lookup, not a stored snapshot. |
| MCP | Model Context Protocol. An open standard that connects Claude to tools and data through a server. Write once, reuse across apps. |
| Monolithic | All context loaded up front in one block. Simple, but grows and pushes the window. |
| Observability | Seeing what the system does, why it behaved that way, and when it went wrong. |
| Parametric knowledge | What the model learned in training and holds in its weights. An answer from memory, with no lookup. |
| Progressive | Context, instructions, or capabilities loaded in stages as needed. |
| Prompt caching | Stores a reused prompt part so it is not reprocessed on each request. |
| Retrieval | Fetching outside information at request time and giving it to the model with the question. |
| SDK | Software Development Kit. A language library that wraps the API. Handles formatting, auth, retries, and parsing. |
| Shippable | Ready for production use. Meets the accuracy, latency, cost, and reliability bar. Has passed the evals and gates. |
| Terminal | A text interface for the operating system, where you type commands. Also called a command line or shell. |
| Tool use | Claude calls an external function or service during a response. The model decides when and with what arguments. |
| Wrapper | Code that surrounds another library or API to make it easier to use or to translate its interface. |

Note: the glossary has 25 terms. The screen lists them alphabetically.

---

### S32 · Key Takeaways

::: doll
**Layer 1. The idea.** Five takeaways. Decompose first. Pick patterns by autonomy. Reuse reference shapes. Gate model choices. Name the entry point trade-off.

**Layer 2. Why.** These five points cover the decisions that come before code.

**Layer 3. How.** Each takeaway has one rule and one trap.

**Layer 4. Exam edge.** Each takeaway ties to one earlier screen. Know which screen.
:::

| No. | Takeaway | Rule | Screen |
|---|---|---|---|
| 01 | Decomposition comes before architecture. | Split the work into Claude, existing systems, and humans. | S07 to S10 |
| 02 | Choosing a pattern is choosing autonomy. | Five factors decide. Error cost is the key one when it binds. The tightest constraint decides. | S11 to S15 |
| 03 | Use tested reference architectures first. | Five shapes: Agent, RAG, Document processing pipeline (Evaluator-optimizer), Routing, and Coding agent. Retrieval is not a substitute for live state. | S16 to S18 |
| 04 | Start with Sonnet. Treat every swap as a release. | Eval set and rollback criterion set before the swap. Progressive context beats monolithic over time. | S21 to S23 |
| 05 | Pick the entry point by the work, not the shelf. | Name the trade-off out loud. You will know later when to switch. | S28 to S30 |

Sources named on the screen (titles only):
- Anthropic Skilljar, Claude 101: model family, Claude.ai, and API entry points.
- Anthropic Skilljar, Claude Code 101 In Action: Claude Code customization stack.
- Anthropic Skilljar, AI Fluency Foundations: the four-properties framework.
- Anthropic Skilljar, Building with the Claude API: RAG, chunking, hybrid retrieval, tool use, extended thinking, evaluation.

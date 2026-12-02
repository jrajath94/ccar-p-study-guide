## Platform Map and Primitives

### S03 · The Platform Map

::: doll
**Layer 1. The idea.** Three layers: entry points, build-time interfaces, and delivery routes. They are not alternatives.

**Layer 2. Why.** Each layer answers a different question for a different person. Mixing them causes muddled designs and wrong purchases.

**Layer 3. How.** Entry point is chosen for the user. Build-time interface is chosen for the engineers. Delivery route is chosen for cloud commitments and compliance.

**Layer 4. Exam edge.** Saying "all of it is Claude" is a trap. The same model sits under every entry point, but the wrapper still matters.
:::

| Layer | What it is | Chosen for | Examples in source |
|---|---|---|---|
| Entry point | What a person or system touches. It decides who can talk to Claude and how. | The user and the work | Claude.ai (web, mobile, desktop), Claude Code, a custom application built on the API |
| Build-time interface | How an engineer programs against Claude. The partner's code is written to this layer. | The engineering team and the integration | The direct API, the SDKs, MCP, the Agent SDK |
| Delivery route | Where API traffic ends up. It decides whose infrastructure runs the request. | The cloud commitments and compliance posture | Anthropic directly, AWS Bedrock, GCP Vertex AI, Microsoft Foundry |

```mermaid
flowchart TB
  U[User or system] --> E[Entry point]
  E --> B[Build time interface]
  B --> R[Delivery route]
  R --> M[Claude model]
```

::: trap
**Watch out.** Picking a layer because the vocabulary is unclear. The right idea is to name the user first, then choose the layer.
:::

**Case from the screen.** A retail banking workflow proposal put Claude Code in front of non-engineers. Claude Code was built for developers in a terminal. The layer mix-up should have ruled it out at once.

::: key
**Remember.** Entry point = user. Build-time interface = engineer. Delivery route = cloud contract.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Each entry point has its own integration cost. Picking the wrong layer means paying twice.
- Complexity: Clear names let a review find the one decision in dispute.
- Risk: Choosing an entry point before naming the user is a common, avoidable error.

---

### S04 · Place Each Piece in Its Layer

Checkpoint. Place 8 platform pieces into three buckets. All 8 must be placed. The pass rule is all 8 correct.

::: check
**Checkpoint.** Place each platform piece in its layer.

**Answer.**

| Item | Correct layer | Why |
|---|---|---|
| claude.ai | Entry point | End-user chat product that people open. |
| Direct API | Build-time interface | The direct HTTP interface engineers call. |
| Claude Desktop | Entry point | A desktop app people open. It reaches the same Claude.ai product. |
| SDKs | Build-time interface | Language wrappers over the API for engineers. |
| Bedrock / Vertex / Foundry | Delivery route | Cloud routes where API traffic runs. |
| Claude Code | Entry point | An agentic tool people use in a terminal, IDE, desktop, or web. |
| MCP | Build-time interface | A protocol engineers use to expose tools. |
| Agent SDK | Build-time interface | Lets an engineer run the agent loop in the partner's own app. |

**Why (summary).** Entry points are what people open. Build-time interfaces are what code is written to. Delivery routes are where the request runs.
:::

Feedback text on a near miss: "The misses usually sit on the interface layer." Build-time interfaces are not something a person opens.

---

### S05 · The AI Primitives

::: doll
**Layer 1. The idea.** Seven primitives. Every pattern in the course is a mix of these parts.

**Layer 2. Why.** A shared set of names stops teams from talking past each other.

**Layer 3. How.** Each primitive has one job. Learn the job word and the one-line meaning.

**Layer 4. Exam edge.** Use the fewest primitives that meet the need. Extra parts cost latency, tokens, and operations.
:::

```mermaid
mindmap
  Seven primitives
    Tools
    MCP
    Subagents
    Hooks
    Skills
    Agent Teams
    Dynamic Workflows
```

| Primitive | Job word | One-line meaning |
|---|---|---|
| Tools | Act | A function the model can call to take an action or fetch a result from your code. |
| MCP | Connect | A protocol for exposing a set of tools so many Claude clients can reach the same entry points. |
| Subagents | Isolate / parallelize | A scoped sub-task handed to a separate context, to run in isolation or in parallel. |
| Hooks | Guarantee | Deterministic code that fires on defined events to enforce a rule the model cannot skip. |
| Skills | Package a procedure | A versioned, reusable unit (instructions plus optional scripts) for a repeatable procedure. |
| Agent Teams | Coordinate peers | Several agents working as coordinated peers, each owning part of a larger goal. |
| Dynamic Workflows | Compose at runtime | Workflow steps assembled at runtime, not fixed in advance. |

Note: Agent Teams and Dynamic Workflows extend older words. Many older systems predate them.

**How the patterns map to primitives.**
- A workflow is steps wired in your code, often using tools.
- An agent is the model choosing its own tool calls.
- A multi-agent system is an orchestrator delegating to subagents.

::: example
**Example.** In one review, someone said the team would use an agent. Five people heard five different designs. The team lost 20 minutes before they agreed on terms.
:::

::: trap
**Watch out.** Reaching for a heavier primitive than the job needs. Example: a team of agents where one tool call would do.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Heavy primitives cost latency, tokens, and operational work on every request.
- Complexity: Each primitive is a part to build, watch, and govern.
- Risk: Without shared words, teams cannot agree on what the parts are.

---

### S06 · Match the Primitive to the Job

Checkpoint. Three sets, 11 pairs in total. Answer all sets, then submit. The pass rule is every pair correct.

::: check
**Checkpoint.** Match each item to its match, across three sets.

**Answer.**

Set 1. Behavior properties to design consequence:

| Property | Correct consequence | Why |
|---|---|---|
| Non-determinism | Why evaluation frameworks exist | You cannot certify behavior you saw only once. |
| Knowledge boundary | Why retrieval and tools exist | An outside source becomes the source of truth. |
| Context as a finite resource | Why context strategy is a design decision | What sits in the window affects cost and accuracy. |
| Confidence is not correctness | Why human-in-the-loop placement matters | A wrong answer can sound sure, so people must check. |

Set 2. Platform piece to layer:

| Piece | Correct layer | Why |
|---|---|---|
| Claude Code | Entry point | A tool people open to do engineering work. |
| MCP | Build-time interface | Engineers code against it to expose tools. |
| Bedrock | Delivery route | The cloud route where traffic runs. |

Set 3. Primitive to job:

| Primitive | Correct job | Why |
|---|---|---|
| Tools | Act | Lets the model call a function. |
| Subagents | Isolate / parallelize | Gives a sub-task its own context. |
| Hooks | Guarantee | Code fires on events, so the model cannot skip it. |
| Skills | Package a procedure | Bundles a repeatable procedure as one versioned unit. |
:::

Feedback on a miss: "Each property has exactly one mitigation class. Each primitive has exactly one primary job."

Note: the .js file also holds an older group quiz (S06g1 to S06g3, answers C, B, and D). The screen does not show it. The answers above come from the on-screen dropdowns.

**Pairs to remember.** Working memory maps to progressive context. MCP maps to build-time interface. Multi-client tool reuse maps to MCP.

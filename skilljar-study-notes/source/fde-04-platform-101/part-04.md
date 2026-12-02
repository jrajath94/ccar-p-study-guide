## Part 4. Context management

### L10 · Context management

::: doll
**Layer 1. The idea.** Context is everything Claude sees on a turn. Manage it to stay in the window.

**Layer 2. Why.** A window can fill up. Once it is full, the request fails. You also pay for context on the way in and on the way out.

**Layer 3. How.** The source lists four patterns. Three are API features. One is a design pattern. Use the patterns that match what breaks for you.

**Layer 4. Exam edge.** Just-in-time context is the design pattern. It needs nothing special in the API.
:::

Context includes:
- The system prompt
- The message history
- Tool definitions and tool results
- Attached files and skills
- Thinking blocks

The four patterns in the source:

| Pattern | Kind | What it does |
|---|---|---|
| 1. Just-in-time context | Design pattern | Load what the agent needs now. Let tools pull in more when asked. |
| 2. Server-side compaction | API feature | Summarizes old turns into a single block when input crosses the trigger threshold. |
| 3. Prompt caching | API feature | Marks stable parts of a request for reuse across calls at a fraction of the cost. |
| 4. The memory tool | API feature | Claude reads and writes a memory directory. You build the storage backend. |

```mermaid
mindmap
  root[Context patterns]
    Just in time context
    Server side compaction
    Prompt caching
    Memory tool
```

Compaction code from the source:

```python
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5",
    max_tokens=1024,
    context_management={
        "edits": [
            {"type": "compact_20260112"}
        ]
    },
    messages=messages,
)
```

Notes on the memory tool from the source:
- Anthropic adds a system instruction. It tells Claude to check the memory directory before starting work.
- You implement the storage backend. It can be a file system, a database, or an encrypted store.

::: example
**Example.** Caching math from the source. A system prompt of 4,000 tokens, called 100 times an hour. Caching is the difference between a usable bill and a call from finance.
:::

::: trap
**Watch out.** Wrong idea: just-in-time context is an API feature. Right idea: it is a design pattern. The other three are API features.

**Watch out.** Wrong idea: you must track conversation length for compaction. Right idea: the API summarizes when input crosses the trigger threshold.
:::

::: key
**Remember.** Just-in-time context is the only design pattern of the four.

Key takeaways from the source:
- Context is not free or infinite.
- Caching reuses stable parts at a fraction of the cost.
- Compaction summarizes old turns. The memory tool keeps context across sessions.
- The source names cost, window size, and statelessness as failure modes. It does not map each pattern to one of them.
- Managed agents ship with caching and compaction on by default.
:::

::: check
**Checkpoint.** Which context pattern is only a design choice?

**Answer.** Just-in-time context.

**Why.** The source says nothing special is in the API for it. You decide what to load and when. The wrong choice is server-side compaction, which needs a context_management key.
:::

## Part 5. Managed agents

### L11 · What are managed agents?

::: doll
**Layer 1. The idea.** Managed agents run the agent loop for you, on Anthropic's infrastructure.

**Layer 2. Why.** Long tasks need state, files, and many tools. Running that loop on your own server adds work for your team.

**Layer 3. How.** You define agents with tools and personas. You set up sandbox environments. You start sessions from your app. Claude works in an isolated container.

**Layer 4. Exam edge.** Managed agents still need your setup. You define the agent, the environment, and the session.
:::

Each session runs in an isolated container with:
- File system access
- Bash execution
- Web search

```mermaid
flowchart LR
  A[Ticket moves to in progress] --> B[Backend creates a session]
  B --> C[Environment has tools and the repo]
  C --> D[Claude works and streams events]
  D --> E[Grader checks the rubric]
  E --> D
```

The three examples in the source:

| Example | Trigger | What the agent does | Key feature |
|---|---|---|---|
| Kanban board | A ticket dragged to in progress | Optimize website performance | Rubric and a separate grader |
| Research agent | A recurring run | Checks SaaS pricing and writes a summary | Memory store |
| Incident response | An alert from monitoring | A coordinator uses three specialists | Permission policy and multi-agent coordination |

Kanban rubric from the source:
- Lighthouse score above 90
- No render-blocking resources
- All images lazy loaded

In the demo, the grader loop raised the Lighthouse score to 96.

Building blocks in the source:

```mermaid
mindmap
  root[Managed agents]
    Agents
    Sessions
    Environments
    Tools
    MCP
    Memory
    Outcomes
    Multi agent coordination
```

::: example
**Example.** Incident response. The coordinator checks past incidents in memory. It flags a pattern from two weeks ago. Sensitive actions, such as a Slack post, wait for a human approval.
:::

::: trap
**Watch out.** Wrong idea: managed agents need no setup. Right idea: you still define the agent, the environment, and the session.
:::

::: key
**Remember.** Managed agents host the agent loop. Anthropic runs it for you.

Key takeaways from the source:
- Sessions run in environments you configure. Sessions can run in parallel.
- Rubrics and separate graders define and check success.
- Memory, MCP servers, custom tools, permission policies, and multi-agent coordination add state and control.
:::

::: check
**Checkpoint.** Who runs the agent loop with managed agents?

**Answer.** Anthropic, on its infrastructure.

**Why.** Managed agents host the loop for you. The wrong choice is your own server, which is the manual loop you write yourself.
:::

### L12 · Building your first managed agent

::: doll
**Layer 1. The idea.** Anthropic hosts the loop. You send events in and read events out.

**Layer 2. Why.** Some loops run for minutes or hours. They touch files and need state. They must resume after a network hiccup. Delegating the loop helps with all of that.

**Layer 3. How.** Create an agent. Create an environment. Create a session. Open the event stream. Send the kickoff message. Read the events until the session is idle.

**Layer 4. Exam edge.** Open the stream first. The stream only delivers events that occur after it opens.
:::

Four primitives, in this order:

| Primitive | Meaning in source |
|---|---|
| Agent | The persona: model, system prompt, and toolset. Reusable. |
| Environment | Where the agent runs. Cloud or self-hosted, networking config, and more. |
| Session | One run of an agent in an environment. The unit of work. |
| Events | Messages flowing in and out. Actions, tool calls, results, and replies. |

```mermaid
flowchart TB
  A[Create agent] --> B[Create environment]
  B --> C[Create session]
  C --> D[Open event stream]
  D --> E[Send kickoff message]
  E --> F[Read events until idle]
```

Agent and environment code from the source:

```python
agent = client.beta.agents.create(
    name="Line Counter",
    model="claude-opus-5",
    system="You are a helpful agent that completes small file tasks.",
    tools=[{"type": "agent_toolset_20260401", "default_config": {"enabled": True}}],
)

environment = client.beta.environments.create(
    name="line-counter-env",
    config={
        "type": "cloud",
        "networking": {"type": "limited"},
    },
)
```

Networking rules from the source:
- With limited networking, the sandbox and web tools reach only the hosts in allowed_hosts.
- Use unrestricted only when the agent must reach sites you cannot list in advance.

Events to watch:

| Event type | Meaning |
|---|---|
| agent.message | Claude's text |
| agent.tool_use | The tool Claude picked |
| session.status_idle | The agent stopped and waits for input |

Stop reasons on an idle event:

| stop_reason.type | Meaning |
|---|---|
| end_turn | The agent finished its turn, or you interrupted it |
| requires_action | A tool call needs an answer from you |

::: example
**Example.** A file share cleanup agent. It reads a folder spec, sorts files, archives duplicates, and flags files it cannot place. The session can run for minutes against thousands of files.
:::

::: trap
**Watch out.** Wrong idea: send the kickoff, then open the stream. Right idea: open the stream first. Events that happen before the stream opens are not delivered.
:::

::: key
**Remember.** Open the stream before you send the kickoff message.

Key takeaways from the source:
- The event history is stored on the server.
- If the connection drops, open a new stream and list past events.
- Skip any live event that the list already returned.
- Use plain loops when you want full control.
:::

::: check
**Checkpoint.** What must you do before sending the kickoff message?

**Answer.** Open the event stream.

**Why.** The stream only delivers events that happen after it opens. The wrong choice is to send first, which can lose early events.
:::


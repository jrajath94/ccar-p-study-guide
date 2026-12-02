# Advanced Agent Architecture and Orchestration (part 03)

::: meta
Course: Advanced Agent Architecture and Orchestration · Path: Claude Certified Developer Professional Prep Courses · Lessons: 12 · Source: Skilljar text file devpro-advanced-agent-architecture-and-orchestration.txt
:::

## Context management

### L7 · Context management

::: doll
**Layer 1. The idea.** Context management keeps the right things inside the context window.

**Layer 2. Why.** The window is finite. Once it is full, the request fails. You pay for context on the way in and on the way out.

**Layer 3. How.** The source lists four patterns. Pattern 1 is a design pattern. Patterns 2, 3, and 4 are API features. Use the patterns that match what breaks for you.

**Layer 4. Exam edge.** Each pattern handles a different failure mode: cost, window size, and statelessness. Pick the ones that match what breaks.
:::

```mermaid
flowchart LR
  A[Context grows] --> B[Compaction summarizes old turns]
  B --> C[Window stays inside the limit]
  D[Stable parts marked for reuse] --> E[Prompt caching lowers cost]
```

**What counts as context.** Everything Claude sees on a turn:

- The system prompt
- The message history
- Tool definitions and tool results
- Attached files and skills
- Thinking blocks

| Pattern | Type | What it does |
|---|---|---|
| 1. Just-in-time context | Design pattern, not an API feature | Load what is needed now. Tools pull in more when asked. |
| 2. Server-side compaction | API feature, context_management key | Summarizes old turns when input crosses the trigger threshold |
| 3. Prompt caching | API feature | Marks stable parts of a request. Reuses them at a fraction of the cost. |
| 4. The memory tool | API feature | Claude reads and writes a memory directory with tool calls. You build the storage. |

**Just-in-time.** The compliance review agent does not get the whole building code book. It calls lookup_building_code when it needs a section.

**Compaction.** Add a context_management key to the request. The source example uses this beta and edit:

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

The API summarizes when input crosses the trigger threshold. You do not track conversation length yourself.

**Prompt caching.** The source example: a system prompt of 4,000 tokens, called 100 times an hour. Caching is the difference between a usable bill and a large one.

**Memory tool.** Claude reads and writes a memory directory with tool calls. You implement the storage backend on the client side. Anthropic auto-injects an instruction. Claude checks the memory directory before starting work.

::: trap
**Watch out.** Prompt caching makes the context smaller. The right idea: caching lowers the cost of reusing stable parts. It does not shrink the window.
:::

::: trap
**Watch out.** The memory tool stores data on Anthropic. The right idea: you own the storage backend. Anthropic injects the instruction.
:::

::: key
**Remember.** Four patterns: just-in-time context, server-side compaction, prompt caching, and the memory tool.
:::

### L8 · How context affects Claude's performance and cost

::: doll
**Layer 1. The idea.** Answers come from training, the conversation, and lookups.

**Layer 2. Why.** Wrong answers often come from missing, incorrect, or low quality context. Knowing the source of an answer helps you predict mistakes. It also helps you see where tokens go.

**Layer 3. How.** Claude uses parametric memory from training and the context window. Compaction continues one long conversation. Written memory carries details across conversations.

**Layer 4. Exam edge.** Compaction continues one conversation. Written memory keeps details across conversations. Parametric memory lives in the weights.
:::

```mermaid
flowchart LR
  A[Parametric memory in the weights] --> D[Answer]
  B[Context window in this chat] --> D
  C[Agentic lookups with tools] --> D
```

| Term | Meaning |
|---|---|
| Parametric memory | Built-in knowledge, baked into the model weights |
| Context window | The maximum context size. Current flagship models hold up to a million tokens. |
| Context stuffing | Giving the model everything it could need |
| Compaction | Claude summarizes the conversation. The summary replaces the old history. |
| Written memory | Claude writes notes. They are added back at the start of later conversations. |
| Prepended context | Text added before your first token. It is re-sent on every turn. |
| Agentic context | Claude decides to get more context before it answers. |

**Token example from the source.** A model with a 1,000 token window. The question was 28 tokens. The system prompt was 345 tokens. The search result was 184 tokens. Most of a long conversation is context you did not write.

**Compaction steps.**

```mermaid
flowchart LR
  A[App sees window nears limit] --> B[App withholds next turn]
  B --> C[Claude summarizes the conversation]
  C --> D[Summary replaces the history]
  D --> E[Withheld query goes to Claude]
```

**Written memory.** Claude writes a note in one conversation. The note is added back at the start of the next one. Claude Code reads CLAUDE.md files throughout a codebase. claude.ai keeps memory in its settings.

**Effort setting.** At higher effort, Claude is more likely to search, read, and check before it answers. At lower effort, it is more likely to answer directly.

**Cost.** Every turn re-sends the whole conversation. A short question late in a long chat may cost more than the same question in a fresh chat.

::: trap
**Watch out.** Compaction keeps every detail. The right idea: compaction is a summary. It can still lose details. Guidance given before the summary can be lost.
:::

::: trap
**Watch out.** Written memory stores every fact, including live numbers. The right idea: store durable things, such as projects and preferences. Look up changing details next time, such as an RSVP count.
:::

::: example
**Example.** A week of memory. Claude keeps the project, the preferences, and the working relationships. It does not keep the RSVP count or the catering quote.
:::

```mermaid
flowchart LR
  A[Source of an answer] --> B[Training weights]
  A --> C[Conversation text]
  A --> D[Lookup by a tool]
```

::: key
**Remember.** Compaction continues one conversation. Written memory keeps details across conversations. Parametric memory lives in the weights.
:::

::: check
**Checkpoint.** When an AI chat model answers, where does the answer come from?

**Answer.** Some mix, depending on the question.

**Why.** The source says all three happen: training, the conversation, and lookups. The most tempting wrong option is "It memorized it during training." It names only one of the three sources.
:::

::: check
**Checkpoint.** Widget: click to reveal words in each sentence. Judge if the model is correct.

**Answer.** Not in source.

**Why.** The source does not give answers for this widget.
:::

::: check
**Checkpoint.** Widget: add context to a question the model cannot answer from training alone.

**Answer.** Not in source.

**Why.** The source says the task gets easier with added context. It gives no answer for the widget.
:::

::: check
**Checkpoint.** Try it: how well does compaction work?

**Answer.** Not in source.

**Why.** The text above the widget says compaction is still a summary. It can occasionally lose details.
:::

::: check
**Checkpoint.** A week of memory: what should Claude write down?

**Answer.** Not in source.

**Why.** The text says project, preferences, and working relationships made the cut. The RSVP count and catering quote did not.
:::

::: check
**Checkpoint.** Widget: for each prompt, answer from memory or search for more context.

**Answer.** Not in source.

**Why.** The source does not list the prompts or their answers.
:::

::: check
**Checkpoint.** Tracing context: click a highlighted reply section. Find where it came from.

**Answer.** Not in source.

**Why.** The source does not name the sections or their origins.
:::

## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Caching shrinks the window | Caching lowers the cost of reuse. It does not shrink the window. | L7 |
| Memory tool stores data on Anthropic | You own the storage backend. Anthropic injects the instruction. | L7 |
| Compaction keeps every detail | Compaction is a summary and can lose details. | L8 |
| Written memory keeps live numbers | Keep durable facts. Look up changing details. | L8 |
| Answers come from one source only | Answers come from training, the conversation, and lookups. | L8 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Patterns for context | 4 | L7 |
| Compaction beta | compact-2026-01-12 | L7 |
| Compaction edit type | compact_20260112 | L7 |
| Context key in request | context_management | L7 |
| Caching example | system prompt 4,000 tokens, 100 calls an hour | L7 |
| Example max_tokens | 1024 | L7 |
| Context window size | up to a million tokens in current flagship models | L8 |
| Token example | window 1,000. Question 28. System prompt 345. Search result 184. | L8 |

## Self-test

1. Name the four context patterns.
2. Which pattern is a design pattern and not an API feature?
3. What does prompt caching reduce?
4. Who implements the memory tool storage backend?
5. What does compaction produce?
6. What is parametric memory?
7. Where is written memory added back?
8. What does a higher effort setting change?
9. Which key do you add to a request for server-side compaction?
10. What happens to the context window if the input crosses the trigger threshold?

### Answers

1. Just-in-time context, server-side compaction, prompt caching, and the memory tool.
2. Just-in-time context.
3. The cost of reusing stable parts of a request.
4. You do. Claude calls the memory tool, and you build the backend.
5. A summary that replaces the old conversation history.
6. Knowledge baked into the model weights from training.
7. At the start of the next conversation.
8. Claude is more likely to search, read, and check before answering.
9. context_management.
10. The API summarizes old turns automatically.

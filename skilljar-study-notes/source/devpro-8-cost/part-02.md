## Tool-heavy cost (L4)

### L4 · Cut the cost of tool-heavy workflows

::: doll
**Layer 1. The idea.** Programmatic tool calling and prompt caching each cut a different part of tool cost.

**Layer 2. Why.** An agent sends everything again on every request. Old tool results are billed again and again. Cost grows with each tool call.

**Layer 3. How.** Print usage.input_tokens after each response. Caching adds one cache_control line to the last tool. Programmatic calling runs the tools in a script. Only the script printout reaches Claude.

**Layer 4. Exam edge.** Each feature fits a different problem. Start with caching. It takes one line.
:::

Meridian is a fictional engineering consultancy with 40 engineers. The agent got one question: which engineers were under 70% utilization in June 2026? It had two tools, list_employees and get_employee_hours. The classic loop took 42 requests and 1,124,799 input tokens.

**Measure each request.** The input tokens grow as tool results pile up.

| Request | What it carries | Input tokens |
|---|---|---|
| Request 1 | Tool definitions, system prompt, and question | 606 |
| Request 37 | The same, plus 36 earlier tool results | 47,905 |

```mermaid
flowchart LR
  A[Print input tokens per request] --> B[Cache the tool list]
  B --> C[Test programmatic tool calling]
  C --> D[Compare billed input tokens]
```

#### Programmatic tool calling

Claude writes a script that calls your tools. The code execution tool runs the script in a container. Only what the script prints reaches Claude. The 40 timesheets stay in the script.

**Four changes to turn it on:**

| Step | Change |
|---|---|
| 1 | Add the code execution tool to your tools list. |
| 2 | Mark each tool the script may call with allowed_callers. Name the code execution tool at version code_execution_20260120 or later. |
| 3 | Send the container ID back. Read it from each response that stops for a tool call. |
| 4 | Describe each tool result shape in its description. The script has to parse it. |

**Not supported, as of October 2026:**
- Tools marked strict: true.
- disable_parallel_tool_use.
- tool_choice cannot force Claude to call a tool from the script.
- Claude Haiku 4.5.

It runs on the Claude API, Claude Platform on AWS, and Microsoft Foundry deployments hosted on Anthropic.

When the script calls a tool, stop_reason is "tool_use". Your code runs the tool, and the result goes to the script.

| Run | Requests | Tool calls | Input tokens | Token cost |
|---|---|---|---|---|
| Classic loop | 42 | 41 | 1,124,799 | $2.29 |
| Programmatic tool calling | 3 | 41 | 28,486 | $0.0667 |

Code execution time is billed separately from tokens. Programmatic calling helps little when Claude must reason over each result before the next call.

#### Prompt caching

The API stores the prefix of your request, up to a cache point you mark. Reading that prefix again costs far less.

A second Meridian agent has 14 tools. Their definitions come to 3,305 tokens. Every request sends them again. Put the cache point on the last tool:

```python
TOOLS[-1]["cache_control"] = {"type": "ephemeral"}
```

| Action on Claude Sonnet 5 | Cost |
|---|---|
| Read the cached prefix | A tenth of the normal input price |
| Write the cached prefix | 1.25 times the normal input price |
| Write a one hour cache with "ttl": "1h" | Twice the normal input price |

The default cache lasts five minutes. Each use renews it. For requests further apart, add "ttl": "1h" to cache_control.

Meridian ran the same eight questions with and without the cache. Input cost fell from $0.0554 to $0.0154.

**Automatic caching:** add one cache_control field at the top level of the request. The API places the cache point for you.

**Watch for three things:**
- Change any tool definition and you lose the whole cache.
- On Sonnet 5, a cached prefix must be at least 1,024 tokens. If it is shorter, nothing is cached. No error says so.
- With caching on, input_tokens leaves out the cached prefix. The true total is input_tokens, cache_read_input_tokens, and cache_creation_input_tokens added together.

**Combine the features in this order:**
1. Start with caching.
2. Test programmatic tool calling. Run some usual traffic with and without allowed_callers.
3. Compare the billed input tokens of each run.

**Not in source:** the two Meridian requests that this final step compares. The source text stops before it names them.

::: trap
**Watch out.** Programmatic calling fits any tool use. The right idea: it fits lookups that do not depend on each other. Also, on Sonnet 5, a prefix under 1,024 tokens is not cached at all.
:::

::: key
**Remember.**
- Every request sends everything again, so old tool results cost money each time.
- Print usage.input_tokens each time a response comes back.
- Start with caching. Add cache_control to the last tool in your list.
- For independent tool calls, set up programmatic tool calling with the code execution tool and allowed_callers.
- Send the container ID with every later request.
:::

## Latency with tools (L5 and L6)

### L5 · Parallel tool calling: Cut the latency

::: doll
**Layer 1. The idea.** Run tool calls that do not depend on each other at the same time.

**Layer 2. Why.** One call at a time makes the user wait for each call in turn. In the demo, one call at a time takes 19.9 seconds. Parallel calls take 10.8 seconds.

**Layer 3. How.** Collect every tool_use block. Run them in threads. Send one tool_result for each call, all in one user message. Send a failure back with is_error set to true.

**Layer 4. Exam edge.** Parallel is safe for read-only lookups. Run tools one after another when they change data or must run in order.
:::

Meridian has a Python script that checks if a job site is ready for fieldwork. It needs three lookups that do not depend on each other. Claude returns all three in one response.

| Tool call id | Tool name | Input |
|---|---|---|
| toolu_01 | get_project_status | job_number MEG-2026-0142 |
| toolu_02 | get_site_weather | site Riverside |
| toolu_03 | get_permit_state | permit_id P-88213 |

Each tool call has its own id. The response stop_reason is tool_use.

**Run every tool call.** A loop that reads only the first block sends one result. The other two never get theirs, and the API rejects the request.

```python
calls = [b for b in resp.content if b.type == "tool_use"]
```

**Run them at the same time.** Each lookup waits on another system. Each call gets its own thread, so the waits overlap.

```python
with ThreadPoolExecutor() as pool:
    results = list(pool.map(run_tool, calls))
```

```mermaid
flowchart LR
  A[Response has three tool use blocks] --> B[Collect every block]
  B --> C[Run calls in threads at once]
  C --> D[One user message with all results]
  C --> E[Failed call sends error result]
```

**Send every result in one message.** Each tool_result holds the tool_use_id of the call it answers. Put them all in one user message. Separate messages make Claude call tools one at a time.

```python
result = {"type": "tool_result", "tool_use_id": call.id}
```

**Return an error result.** If one call raises an error, the good results must still reach Claude. Catch the error and send it back as a result.

```python
try:
    result["content"] = HANDLERS[call.name](**call.input)
except Exception as exc:
    result["content"] = f"{call.name} failed: {exc}"
    result["is_error"] = True
```

::: trap
**Watch out.** A loop can read only the first tool_use block. The right idea: collect every block and return one result for each. Also, do not run tools in parallel when they change data.
:::

::: key
**Remember.**
- Run every tool call in a response, at the same time when they do not depend on each other.
- Send back one tool_result for each tool call, all in one user message.
- Do not send each result in its own message. That reduces parallel tool use.
- Send a failure back with is_error set to true, so one bad call does not stop the loop.
:::

**Not in source:** The full Meridian loop code and the run_tool function. At this point the source has only a truncated script block.

### L6 · Streaming tool calls: No more frozen spinners

::: doll
**Layer 1. The idea.** Streaming shows the chosen tool name before the full answer arrives.

**Layer 2. Why.** Without streaming, the code sees a response only after it is finished. The user watches a spinner for eight seconds. The Meridian screen says "thinking..." until the answer comes.

**Layer 3. How.** Replace client.messages.create with client.messages.stream. A tool call arrives as one start event, some delta events, and one stop event.

**Layer 4. Exam edge.** After the stream ends, stream.get_final_message() returns the same kind of object as create. The rest of the tool loop does not change.
:::

The Meridian support agent answers employee questions about projects. Streaming lets its screen say "Looking up project..." as soon as Claude picks the tool.

**The events of one tool call:**

| Event | What it carries |
|---|---|
| content_block_start | The block type tool_use, its id, and its name. Input is an empty object at this point. |
| content_block_delta | An input_json_delta with a partial_json piece |
| content_block_stop | Closes the block |

The start event looks like this:

```json
{"type": "content_block_start", "index": 0, "content_block": {"type": "tool_use", "id": "toolu_01", "name": "lookup_project_status", "input": {}}}
```

The delta pieces join into `{"project_id": "MEG-2026-0142"}`. The input arrives in pieces. The name arrives first.

```mermaid
sequenceDiagram
  participant API
  participant App
  API->>App: Start event with tool name
  App->>App: Show status line
  API->>App: Delta events fill the input
  API->>App: Stop event closes the block
  App->>App: Get final message
```

**Show the status line.** Meridian keeps a small dict named STATUS. It maps each tool name to words for the user. The tool lookup_project_status becomes "Looking up project...".

**Finish the stream.** Call stream.get_final_message() when the stream ends. The rest of the tool loop stays as it was.

**Not in source:** the rest of the STATUS dict and the Meridian streaming request code. The source shows only one STATUS entry and a truncated script block.

::: trap
**Watch out.** The tool input is ready when the block starts. The right idea: the start event has empty input. Use the tool name for the status line, and wait for the input to finish.
:::

::: key
**Remember.**
- A streamed tool call arrives with the tool name first, then the input in pieces.
- When content_block_start arrives, show the chosen tool in words your user understands.
- stream.get_final_message() returns the finished response, so the rest of the loop does not change.
:::

## End of notes

## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Pick the smartest model by default | Start with Haiku. Step up only when quality fails. | L1 |
| Fable is the default for hard work | Fable costs more than Opus. Reserve it for work worth that cost. | L1 |
| One model for every task | Route each task to its own model inside one endpoint. | L1 |
| Use max effort to be safe | Max uses many resources. Start at the default. | L2 |
| Effort makes the model know more | Effort sets how hard the model works. The model sets what it knows. | L2 |
| Ultracode is an effort level | Ultracode is a session-only setting that runs at xhigh. | L2 |
| Thinking text is always visible | On Opus 5 it stays hidden unless display is summarized. | L3 |
| Set a thinking budget on Opus 5 | Adaptive thinking has no token budget. Use effort. | L3 |
| Thinking helps simple tasks | Skip it for simple classification or extraction. | L3 |
| Caching always saves money | On Sonnet 5 the prefix needs 1,024 tokens. Otherwise nothing is cached, with no error. | L4 |
| input_tokens is the full total when caching | Add the cache read and cache creation tokens to input_tokens. | L4 |
| Programmatic calling for dependent calls | It helps lookups that do not depend on each other. | L4 |
| strict: true tools with programmatic calling | Not supported as of October 2026. | L4 |
| Read only the first tool_use block | Run every block. Return one result for each. | L5 |
| One message per tool result | Put all tool_result blocks in one user message. | L5 |
| Stop the loop on a tool error | Send the error back with is_error set to true. | L5 |
| Read the tool input at block start | The input is empty then. It arrives in delta events. | L6 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Model tiers | Four: Fable, Opus, Sonnet, Haiku | L1 |
| Starter eval size | 20 or 30 real examples | L1 |
| Fable 5.1 availability | Since September 1, 2026 | L1 |
| Fable model ID | claude-fable-5-1 | L1 |
| Opus model ID | claude-opus-5-5 | L1 |
| Sonnet model ID | claude-sonnet-5 | L1 |
| Haiku model ID | claude-haiku-4-5 | L1 |
| Effort levels | low, medium, high, xhigh, max | L2 and L3 |
| Settings effort values | low, medium, high, xhigh | L2 |
| Default thinking effort | high | L3 |
| Thinking on Opus 5 | Adaptive and on by default, no token budget | L3 |
| Thinking display setting | "display": "summarized" | L3 |
| Meridian engineers | 40 | L4 |
| Utilization question | Under 70% in June 2026 | L4 |
| Classic loop | 42 requests, 41 tool calls, 1,124,799 input tokens, $2.29 | L4 |
| Programmatic run | 3 requests, 41 tool calls, 28,486 input tokens, $0.0667 | L4 |
| Request 1 input tokens | 606 | L4 |
| Request 37 input tokens | 47,905 | L4 |
| Second agent tools | 14 tools, 3,305 tokens | L4 |
| Cache read price on Sonnet 5 | A tenth of the normal input price | L4 |
| Cache write price on Sonnet 5 | 1.25 times the normal input price | L4 |
| One hour cache write | Twice the normal input price | L4 |
| Default cache lifetime | Five minutes, renewed on each use | L4 |
| Minimum cached prefix on Sonnet 5 | 1,024 tokens | L4 |
| Eight question cache test | $0.0554 to $0.0154 | L4 |
| Code execution version | code_execution_20260120 | L4 |
| Parallel demo timing | 19.9 seconds one at a time, 10.8 seconds parallel | L5 |
| Failed tool flag | is_error set to true | L5 |
| Streaming tool events | content_block_start, content_block_delta, content_block_stop | L6 |
| Final message method | stream.get_final_message() | L6 |
| Status line example | "Looking up project..." | L6 |

## Self-test

1. Which model do you test first in the eval ladder?
2. How many examples does the source suggest for a starter eval?
3. Which API field reports input and output tokens?
4. Does effort change what the model knows?
5. Which effort flag works for one run only?
6. On Opus 5, is thinking on by default?
7. Which setting shows the thinking summary on Opus 5?
8. Where does effort go in a thinking request?
9. Which field marks the cache point in a request?
10. What is the minimum cached prefix on Sonnet 5?
11. What does a cache read cost on Sonnet 5?
12. Which setting lets a tool run from the script?
13. Which model does not support programmatic tool calling?
14. How many user messages hold the results of one parallel response?
15. Which tool result field flags a failed call?
16. Which stream event shows the tool name first?
17. Which method returns the finished message after streaming?
18. What are the classic loop input tokens for the Meridian utilization question?

### Answers

1. Haiku.
2. 20 or 30 examples.
3. response.usage.
4. No. Effort sets how hard the model works, not what it knows.
5. The --effort flag.
6. Yes. Adaptive thinking is on by default on Opus 5.
7. "display": "summarized".
8. Inside output_config.
9. cache_control.
10. 1,024 tokens.
11. A tenth of the normal input price.
12. allowed_callers, set on each tool the script may call.
13. Claude Haiku 4.5.
14. One user message.
15. is_error, set to true.
16. content_block_start.
17. stream.get_final_message().
18. 1,124,799 input tokens.

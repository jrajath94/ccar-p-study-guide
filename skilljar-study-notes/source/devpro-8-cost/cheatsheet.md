# Cost and Latency Optimization at Scale cheatsheet

```markmap
# Cost and Latency at Scale
## Model and effort
### Pick the cheapest model that works
### Test with 20 or 30 examples
### Effort: how hard the model works
### Thinking for hard trade-offs
## Tool-heavy cost
### Programmatic tool calling
### Prompt caching
## Latency with tools
### Parallel tool calls
### Streaming tool calls
```

## Model and effort (L1 to L3)

| Concept | What to pick or do | Trap |
|---|---|---|
| Model tiers | Fable, Opus, Sonnet, Haiku. Set with the model parameter. | Smartest model is not always right. |
| Starter eval | 20 or 30 real examples. Start with Haiku. | Skipping the eval. |
| Fable | Highest capability. Costs more than Opus. | Default for every hard task. |
| Effort | low, medium, high, xhigh, max. Start at the default. | Max on every task. |
| Effort and knowledge | Effort sets how hard the model works. | Effort adds knowledge. |
| Thinking on Opus 5 | Adaptive and on by default. No token budget. | Setting a budget. |
| Thinking display | "display": "summarized" shows the summary. | Expecting thinking text by default. |

## Tool-heavy cost (L4)

| Concept | What to pick or do | Trap |
|---|---|---|
| Measure cost | Print usage.input_tokens per response. | Guessing where cost comes from. |
| Prompt caching | cache_control on the last tool. | Caching a prefix under 1,024 tokens on Sonnet 5. |
| Cache price on Sonnet 5 | Read: a tenth. Write: 1.25 times. 1h write: twice. | Forgetting the write cost. |
| Cache changes | Any tool change loses the cache. | Assuming the cache survives edits. |
| Input token total | Add cache read and cache creation tokens. | Reading input_tokens alone. |
| Programmatic tool calling | Use allowed_callers and the code execution tool. | Using it for dependent calls. |
| Not supported | strict: true, disable_parallel_tool_use, Haiku 4.5. | Assuming full support. |

## Latency with tools (L5 and L6)

| Concept | What to pick or do | Trap |
|---|---|---|
| Parallel tool use | Run independent calls in threads. | Running tools that change data in parallel. |
| Results | One user message with all tool_result blocks. | One message per result. |
| Errors | Return the error with is_error set to true. | Raising an exception that stops the loop. |
| Streaming | Use client.messages.stream. | Waiting for the full response to show status. |
| Status line | Show the tool name from content_block_start. | Reading input at block start. It is empty. |
| Finish | stream.get_final_message() returns the same kind of object. | Changing the rest of the loop. |

## Decision rules

1. If a task is simple and high volume, then start with Haiku.
2. If Haiku output is not good enough, then step up to Sonnet.
3. If only the hardest work needs more, then use Opus.
4. If work needs more than Opus, then consider Fable only where its extra cost is worth it.
5. If you choose a model, then run an eval with 20 or 30 real examples first.
6. If one endpoint has many task types, then route each task to its own model.
7. If the model stops early, then raise effort one level.
8. If the model overthinks, then lower effort one level.
9. If effort does not fix it, then go up a model.
10. If you change models, then start effort again at the default.
11. If you need effort for one run only, then use the --effort flag.
12. If you need max effort, then remember it is session only unless set by the environment variable.
13. If a task is simple classification or extraction, then skip extended thinking.
14. If a task has steps or trade-offs, then turn on extended thinking.
15. If you want to see thinking on Opus 5, then set display to summarized.
16. If effort is set with thinking, then put it inside output_config.
17. If tool calls do not depend on each other, then use programmatic tool calling.
18. If each tool call depends on the last one, then keep the classic loop.
19. If the same tools repeat in every request, then add cache_control to the last tool.
20. If requests are more than five minutes apart, then add "ttl": "1h" to cache_control.
21. If you change a tool definition, then expect the cache to be lost.
22. If tools only read data and do not depend on each other, then run them in parallel.
23. If a tool fails, then send an error result with is_error set to true.
24. If the user waits on Claude, then stream and show the tool name from content_block_start.
25. If you need the finished response after streaming, then call stream.get_final_message().

## Checkpoint answers

| Screen | Question in 10 words | Answer |
|---|---|---|
| None | No checkpoints in this course source | Not in source |

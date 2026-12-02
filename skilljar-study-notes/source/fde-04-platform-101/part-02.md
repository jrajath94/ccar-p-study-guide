## Part 2. The agent loop and tools

### L4 · The agent loop explained

::: doll
**Layer 1. The idea.** An agent is Claude in a loop that runs tools until the task is done.

**Layer 2. Why.** One call returns one response. To automate a workflow, Claude must act, read the result, and decide the next step.

**Layer 3. How.** Send messages with tools. Claude returns a final answer or a tool request. Your code runs the tool and sends the result back. Repeat until the stop reason is end_turn.

**Layer 4. Exam edge.** Only end_turn ends the loop. A tool_use stop reason means a tool must run first.
:::

```mermaid
flowchart TB
  A[Send messages with tools] --> B[Claude responds]
  B --> C[Stop reason is end turn]
  B --> D[Stop reason is tool use]
  C --> E[Print final text and stop]
  D --> F[Run each tool in your code]
  F --> G[Send tool results back]
  G --> A
```

The loop in the source:

```python
while True:
    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )
    if response.stop_reason == "end_turn":
        for block in response.content:
            if block.type == "text":
                print(block.text)
        break
    if response.stop_reason == "tool_use":
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = run_tool(block.name, block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                })
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})
```

::: example
**Example.** A fake get_weather tool for Austin. The run has two turns.

| Turn | Stop reason | What happens |
|---|---|---|
| 1 | tool_use | Claude requests get_weather for Austin. Your code returns "Weather in Austin: 95F, sunny". |
| 2 | end_turn | Claude says to wear something light and breathable. |
:::

Production differences from the source:
- Real tools replace the mock weather lookup.
- Results stream back to the UI as server-sent events.
- Findings get saved to a risk-finding table.

::: trap
**Watch out.** Wrong idea: a tool_use stop reason is the final answer. Right idea: tool_use means run the tool, send the result, and loop again.
:::

::: key
**Remember.** The loop ends when the stop reason is end_turn.

Key takeaways from the source:
- An agent is Claude in a loop: observe, decide, act, repeat.
- You own the loop and the tools. Claude owns the reasoning.
- The same loop shape works for a mock demo and a production compliance agent.
- Managed agents run this loop for you on Anthropic's infrastructure.
:::

::: check
**Checkpoint.** When does the agent loop stop?

**Answer.** When the stop reason is end_turn.

**Why.** end_turn means Claude is done. The wrong choice is tool_use, which means a tool must run first.
:::

### L5 · What is tool use?

::: doll
**Layer 1. The idea.** A tool is a function you define. Claude asks for it. Your code runs it.

**Layer 2. Why.** Claude cannot check your project tracker, database, or files by itself. Tools give Claude access to outside data and actions.

**Layer 3. How.** A tool has three parts: a name, a description, and an input schema. You pass tools in an array. Claude reads the description to decide when to call the tool.

**Layer 4. Exam edge.** A vague description is the top cause of tool misfires. Be specific in every description.
:::

```mermaid
flowchart LR
  A[Claude requests a tool call] --> B[Your code runs the function]
  B --> C[Result goes back as a tool result]
  C --> D[Claude keeps going]
```

Tool definition from the source:

```json
{
  "name": "lookup_building_code",
  "description": "Look up a specific building code section by its identifier. Returns the full text of that code section.",
  "input_schema": {
    "type": "object",
    "properties": {
      "section": {
        "type": "string",
        "description": "The building code section to look up"
      }
    },
    "required": ["section"]
  }
}
```

Steps the source describes:
1. Claude returns stop_reason "tool_use". That is the signal to run a tool.
2. Your loop calls the tool with the input Claude asked for.
3. You send the result back as a tool_result block. The block links to the tool call id.

Multiple tools in the source (Denver trip):

| Tool | Job | Description |
|---|---|---|
| get_weather | Today's weather | Get today's current weather for a city. |
| get_forecast | Next few days | Get the weather forecast for the next few days for a city. |

Claude picks each tool by reading the descriptions. Adding a tool means adding it to the array and adding a case to the dispatch.

The tool runner in the source:
- Ships in beta in the Claude SDKs.
- Languages listed: TypeScript, Python, Ruby, C#, Go, Java, and PHP.
- The runner handles the tool use and tool result loop.
- The TypeScript helper betaZodTool() needs Zod 3.25.0 or later.

::: example
**Example.** A compliance review agent. Its tools wrap lookup_building_code and search_building_code. The agent cites specific code sections in each finding.
:::

::: trap
**Watch out.** Wrong idea: Claude runs the tool. Right idea: Claude only asks. Your code runs the tool. The tool runner still runs your run functions.
:::

::: key
**Remember.** Claude picks tools from their descriptions. Your code runs them.

Key takeaways from the source:
- Tools give Claude access to your systems.
- Write specific descriptions. Vague descriptions cause most agent misfires.
- Dispatch on the tool name when you have many tools.
- You can run the loop yourself, or let the tool runner delegate it.
:::

::: check
**Checkpoint.** What is the number one reason agents misfire?

**Answer.** Vague tool descriptions.

**Why.** Claude reads each description to decide whether to call a tool. Be specific. The wrong idea is that short or generic text is enough.
:::

### L6 · What is thinking?

::: doll
**Layer 1. The idea.** Extended thinking lets Claude reason step by step before it answers.

**Layer 2. Why.** A model that answers at once can be confidently wrong on multi-step questions. Thinking gives Claude room to work through the problem first.

**Layer 3. How.** On Opus 5, thinking is adaptive and on by default. You pick no token budget. Use effort to set the depth. Use display summarized to see the reasoning.

**Layer 4. Exam edge.** Put effort inside output_config. Skip thinking for simple classification, extraction, or boilerplate.
:::

Effort levels in the source:

| Effort level | Note from source |
|---|---|
| low | Listed in the source. No other meaning given. |
| medium | Listed in the source. No other meaning given. |
| high | The default. |
| xhigh | Extra high. |
| max | Listed in the source. No other meaning given. |

```mermaid
flowchart LR
  A[Thinking is on by default] --> B[Claude decides how much to think]
  B --> C[Effort sets the depth]
  C --> D[Display summarized shows the reasoning]
```

Use thinking for:
- Math and multi-step logic
- Code debugging
- Regulatory analysis
- Anything with trade-offs or options to compare

Skip thinking for simple classification, extraction, or boilerplate. It adds latency and cost without better results.

::: example
**Example.** A road trip out of San Francisco with two stops. The request weighs weather and drive time.

```python
response = client.messages.create(
    model="claude-opus-5",
    max_tokens=16000,
    thinking={"type": "adaptive", "display": "summarized"},  # summarized = return the reasoning text
    output_config={"effort": "high"},  # low | medium | high | xhigh | max
    tools=[weather_tool],
    messages=[
        {
            "role": "user",
            "content": "Plan a road trip out of San Francisco with two stops, "
            "weighing weather and drive time.",
        }
    ],
)
```

The output has thinking blocks, tool calls for each city, and a text block with the recommendation.
:::

::: trap
**Watch out.** Wrong idea: thinking text always shows. Right idea: on Opus 5 the thinking stays hidden unless the request sets "display": "summarized".

**Watch out.** Wrong idea: effort goes next to the thinking block. Right idea: effort goes inside output_config.
:::

::: key
**Remember.** On Opus 5, thinking is adaptive and on by default. Effort goes inside output_config.

Key takeaways from the source:
- Extended thinking gives Claude room to reason before it answers.
- No token budget is needed on Opus 5.
- Use thinking for hard, trade-off-heavy problems.
:::

::: check
**Checkpoint.** Where does the effort parameter go?

**Answer.** Inside output_config.

**Why.** The source says it goes inside output_config, not next to the thinking block. The wrong choice is next to the thinking block.
:::


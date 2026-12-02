# Advanced Agent Architecture and Orchestration (part 02)

::: meta
Course: Advanced Agent Architecture and Orchestration · Path: Claude Certified Developer Professional Prep Courses · Lessons: 12 · Source: Skilljar text file devpro-advanced-agent-architecture-and-orchestration.txt
:::

## Tool use

### L4 · What is tool use?

::: doll
**Layer 1. The idea.** A tool is a function you define. Claude decides when to call it.

**Layer 2. Why.** Your workflows use other systems, such as project software, databases, and files. Claude cannot check these things itself. Tools give Claude access to external data and actions.

**Layer 3. How.** You describe the tool with a name, a description, and an input schema. Claude requests a call. Your code runs the function. The result goes back to Claude, and Claude keeps going.

**Layer 4. Exam edge.** Claude does not execute the tool. Your code does. The description is what Claude reads to decide. Vague descriptions cause misfires.
:::

```mermaid
flowchart LR
  A[Claude requests a tool call] --> B[Your code runs the function]
  B --> C[Result goes back to Claude as tool result]
  C --> D[Claude keeps going]
```

**The signal.** On a turn with a tool call, the response has stop_reason set to "tool_use". Your loop runs the tool. It then sends a user message with a tool_result block. That block uses the id of the tool call.

**Tool definition.** Tools are JSON schemas. You pass them in a tools array in the request body. This example comes from the source:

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

**Multiple tools.** Give Claude several tools and it picks which to use, and in what order. The source example has two tools, get_weather and get_forecast. The second one is defined like this:

```json
{
  "name": "get_forecast",
  "description": "Get the weather forecast for the next few days for a city.",
  "input_schema": {
    "type": "object",
    "properties": {
      "city": {
        "type": "string",
        "description": "The city to check"
      }
    },
    "required": ["city"]
  }
}
```

A runTool function dispatches on the tool name with a switch statement. To add a tool, add it to the array and add a case to the switch.

::: trap
**Watch out.** Writing vague tool descriptions. The right idea: write specific descriptions. The source calls vague descriptions the number one reason agents misfire.
:::

**The tool runner.** This removes the boilerplate. It is in beta in the Claude SDKs. The SDKs listed in the source are below.

| SDK language |
|---|
| TypeScript |
| Python |
| Ruby |
| C# |
| Go |
| Java |
| PHP |

In TypeScript, the helper is betaZodTool(). Each tool gets a short Zod schema. Zod is a TypeScript library for declaring and validating the shape of data. The helper needs Zod 3.25.0 or later. Install it with npm install zod.

With the tool runner you do not write a while loop. You do not handle stop reasons. You do not push results back into messages. The runner handles that. Awaiting the runner returns the final assistant message.

**Real tools.** Real tools wrap existing code in your application. The source example is a compliance review agent. Its tools wrap lookup_building_code and search_building_code. The agent cites specific code sections in every finding.

::: example
**Example.** Packing for a three-day trip to Denver. Claude calls get_weather for today and get_forecast for the next few days. It answers: pack layers, expect snow flurries today, warming through the week.
:::

::: key
**Remember.** Claude requests a tool. Your code executes it. stop_reason tool_use is the signal to run the tool and return the result.
:::

## Managed agents

### L5 · What are managed agents?

::: doll
**Layer 1. The idea.** Managed agents run the agent loop on Anthropic infrastructure.

**Layer 2. Why.** Agents need a loop. Running the loop yourself takes work. Managed agents host the loop for you, at scale.

**Layer 3. How.** You define an agent with tools, personas, and capabilities. You set up sandbox environments. You start sessions from your app. Claude works inside an isolated container. The container has file system access, bash execution, and web search.

**Layer 4. Exam edge.** The loop is the same as a hand-built loop: reason, call a tool, read the result, repeat. Only the place where it runs changes.
:::

```mermaid
flowchart LR
  A[Your app] --> B[Session]
  B --> C[Environment with tools]
  C --> D[Events stream back to your app]
```

Building blocks from the source:

| Building block | What it is |
|---|---|
| Agents | Definitions with tools, personas, and capabilities |
| Sessions | Individual runs you start from your app |
| Environments | Sandboxes with packages and network controls |
| Tools | Including custom tools on your back end |
| MCP | Connections to services such as Slack and Asana |
| Memory | A store read before a start and written when done |
| Outcomes | Rubrics and graders that define done |
| Multi-agent coordination | Coordinators that delegate to specialists |

The source gives three examples.

| Example | What happens |
|---|---|
| Kanban board | A ticket dragged to "in progress" starts a session. Claude runs an audit, then improves the site. A grader checks a rubric. The Lighthouse score rose to 96 in the demo. |
| Recurring research agent | It checks pricing pages each run. It reads memory from last week and writes what changed. It posts a Slack link and creates an Asana task through MCP. |
| Incident response | A coordinator delegates to three specialists. A permission policy holds the Slack draft until a human approves it. Memory flags a similar past incident. |

::: example
**Example.** Kanban ticket "optimize website performance". Rubric: Lighthouse score above 90, no render-blocking resources, all images lazy loaded. A grader in its own context window checks the output. Claude fixes what it missed and resubmits.
:::

::: trap
**Watch out.** A grader is just the same agent checking itself. The right idea: the rubric grader runs in its own context window, separate from the working agent.
:::

::: key
**Remember.** Managed agents is the agent loop, run for you. The loop runs on Anthropic infrastructure, not your server.
:::

### L6 · Building your first managed agent

::: doll
**Layer 1. The idea.** Create an agent, an environment, and a session. Then stream events.

**Layer 2. Why.** Some loops run for minutes or hours. They touch many tools and files, and must resume after a network hiccup. Delegate that loop instead of running it on your server.

**Layer 3. How.** Four primitives come in order: agent, environment, session, events. The agent is reusable. The session is one run. Events carry messages, tool calls, and results.

**Layer 4. Exam edge.** You send events and read events. You do not run a while loop. Open the stream before you send the kickoff message.
:::

```mermaid
flowchart LR
  A[Create agent] --> B[Create environment]
  B --> C[Create session]
  C --> D[Open event stream]
  D --> E[Send user message event]
  E --> F[Read events until idle]
```

| Primitive | What it is |
|---|---|
| Agent | The persona: model, system prompt, and toolset. Reusable across runs. |
| Environment | Where the agent runs. Cloud or self-hosted, with networking config. |
| Session | One run of an agent in an environment. The unit of work. |
| Events | Messages in and out: actions, tool calls, results, replies. |

Managed agents are enabled by default for every API account. No special access is needed.

**Step 1. Create the agent.** The source uses the bundled agent toolset. Create the agent once and reuse it.

```python
import anthropic

client = anthropic.Anthropic()

agent = client.beta.agents.create(
    name="Line Counter",
    model="claude-opus-5",
    system="You are a helpful agent that completes small file tasks.",
    tools=[
        {"type": "agent_toolset_20260401", "default_config": {"enabled": True}}
    ],
)
```

**Step 2. Create the environment.** The config type is cloud. Networking is limited. With limited networking, the sandbox and web tools reach only the hosts you list in allowed_hosts. The demo lists none. Use unrestricted only when the agent must reach sites you cannot list in advance.

```python
environment = client.beta.environments.create(
    name="line-counter-env",
    config={
        "type": "cloud",
        "networking": {"type": "limited"},
    },
)
```

**Step 3. Create the session.** Pass the agent id, the environment id, and an optional title.

```python
session = client.beta.sessions.create(
    agent=agent.id,
    environment_id=environment.id,
    title="Count lines demo",
)
```

**Step 4. Open the stream, then send the kickoff.** The stream delivers only events that happen after it opens. Open it first. Then send a user.message event with the text.

**Step 5. Consume the stream.** Three event types matter in the demo:

- agent.message: text from Claude.
- agent.tool_use: the tool Claude picked.
- session.status_idle: the agent stopped and waits for input.

The demo stops at the first idle event. A real app checks event.stop_reason.type first. end_turn means the turn finished or was interrupted. requires_action means a tool call needs an answer from you.

**Reconnect.** The session event history is stored on the server. After a dropped connection, open a new stream. List past events. Skip any live event the list already returned. The source points to a "Reconnect without missing events" section for the code. That code is Not in source.

::: trap
**Watch out.** Treating session.status_idle as done. The right idea: check event.stop_reason.type. requires_action means you must answer a tool call.
:::

::: trap
**Watch out.** Sending the kickoff before opening the stream. The right idea: open the stream first. Events that happen before it opens are not delivered.
:::

::: example
**Example.** Smallest managed agent: create a file in the temp directory, count its lines, and report back. The agent uses the bundled file, bash, and web tools. No custom tools are needed.
:::

::: key
**Remember.** Create an agent. Create an environment. Create a session. Open the stream. Send events in. Read events out.
:::

## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Vague tool descriptions | Specific descriptions. Vague ones cause misfires. | L4 |
| Thinking Claude runs the tool | Your code runs the tool. Claude only requests it. | L4 |
| Thinking every SDK needs Zod | The source shows the Zod helper for TypeScript. | L4 |
| Hand-writing JSON for many tools | The tool runner handles the loop and schemas. It is in beta. | L4 |
| Seeing a grader as the same agent | The grader runs in its own context window. | L5 |
| Using managed agents for every loop | Managed agents fit long loops. Use a manual loop for full control. | L6 |
| Opening the stream after the kickoff | Open the stream first. It delivers only later events. | L6 |
| Treating session.status_idle as finished | Check stop_reason type. requires_action needs your answer. | L6 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| stop_reason for tool calls | tool_use | L4 |
| Zod version for the helper | 3.25.0 or later | L4 |
| Install command | npm install zod | L4 |
| SDK languages for tool runner | 7: TypeScript, Python, Ruby, C#, Go, Java, PHP | L4 |
| TypeScript helper | betaZodTool() | L4 |
| Example model in tool loop | claude-sonnet-5, max_tokens 1024 | L4 |
| Building blocks | 8 | L5 |
| Event types to watch | agent.message, agent.tool_use, session.status_idle | L6 |
| Stop reason types | end_turn, requires_action | L6 |
| Primitives | 4: agent, environment, session, events | L6 |
| Agent model in demo | claude-opus-5 | L6 |
| Agent toolset type | agent_toolset_20260401 | L6 |
| Environment type and networking | cloud, limited | L6 |
| Lighthouse score in demo | above 90, reached 96 | L5 |

## Self-test

1. What does Claude do when it wants a tool?
2. Who runs the tool function?
3. Which field marks a tool call in the response?
4. What must the tool result reference?
5. Which part of a tool definition does Claude read to decide?
6. Which SDK helper does TypeScript use with Zod?
7. What is the minimum Zod version named in the source?
8. What is a managed agent?
9. Name the four primitives in order.
10. What does a session represent?
11. Why open the stream before sending the kickoff?
12. Which three event types matter in the demo?
13. What does end_turn mean?
14. What does requires_action mean?
15. How do you recover after a dropped connection?

### Answers

1. It requests a tool call.
2. Your code.
3. stop_reason set to tool_use.
4. The id of the tool call.
5. The description.
6. betaZodTool().
7. 3.25.0.
8. The agent loop, run on Anthropic infrastructure.
9. Agent, environment, session, events.
10. One run of an agent in an environment. It is the unit of work.
11. The stream delivers only events that occur after it opens.
12. agent.message, agent.tool_use, session.status_idle.
13. The turn finished, or you interrupted it.
14. A tool call needs an answer from you.
15. Open a new stream, list past events, and skip live events already returned.

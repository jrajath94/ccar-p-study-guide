# Claude Platform 101

::: meta
Course: Claude Platform 101 · Path: Claude Forward Deployed Engineer · Lessons: 14 · Source: Skilljar text file fde-claude-platform-101.txt
:::

## In one minute
- The Claude Platform is API access to Claude. Your code sends requests.
- Build with primitives. Scale on infrastructure. Run with control.
- Every call starts with messages.create. It needs a model, a max tokens limit, and messages.
- Pick the cheapest model whose output you would ship. Test with Haiku first.
- Tools are functions you define. Claude asks for them. Your code runs them.
- The agent loop keeps going until the stop reason is end_turn.
- Skills teach a procedure. MCP connects outside services. Managed agents host the loop.

## Course map

```markmap
# Claude Platform 101
## Start with the API
### What the platform is
### First API call
### Choose a model by testing
## Loop, tools and thinking
### Agent loop runs until end turn
### Tools are defined and run by you
### Thinking is adaptive on Opus 5
## Built-in features
### Server tools run on Anthropic
### Skills teach a procedure
### MCP connects outside services
## Context management
### Four patterns manage context
## Managed agents
### Anthropic hosts the agent loop
### Four primitives and five steps
## Claude Code and the quiz
### Claude Code writes the API code
### Quiz questions load live
```

## Part 1. Start with the API

### L1 · What is the Claude Platform?

::: doll
**Layer 1. The idea.** The Claude Platform is Anthropic's infrastructure for building with Claude from code.

**Layer 2. Why.** A chat window does not fit a product. Code needs structured requests and structured replies. You want control over each detail.

**Layer 3. How.** The platform has four parts: a REST API, SDKs, command line interfaces, and a console. The console manages API keys, usage, managed agents, and prompt testing. The platform has three layers.

**Layer 4. Exam edge.** Learn the three layer names. Learn the shorthand: build with primitives, scale on infrastructure, run with control.
:::

| Layer | Meaning in source | Examples in source |
|---|---|---|
| Primitives | API building blocks tuned to Claude | Messages API, tool use, files, web search, code execution, MCP servers, skills |
| Infrastructure | Plumbing that keeps systems running at scale | Managed agents, retries, queues, observability |
| Controls | Dials your team uses once the system is live | Dashboards and evals |

```mermaid
flowchart LR
  A[Build with primitives] --> B[Scale on infrastructure]
  B --> C[Run with control]
```

::: example
**Example.** A help desk app drafts a reply to a ticket. A button calls messages.create. The source code is:

```python
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-haiku-4-5",  # Haiku: a good fit for a simple drafting task
    max_tokens=1024,
    system=TONE_AND_GUIDELINES,
    messages=[
        {"role": "user", "content": ticket_content}
    ],
)

draft = response.content
```
:::

::: trap
**Watch out.** Wrong idea: the platform is a chat box. Right idea: it is API access. Your code sends structured requests and gets structured replies.
:::

::: key
**Remember.** The Claude Platform is your API-level access to Claude's models, tools, and infrastructure.

Key takeaways from the source:
- The platform has a REST API, SDKs, CLIs, and a console.
- The three layers are primitives, infrastructure, and controls.
- A single messages.create call controls the model, length, system prompt, and input.
- With managed agents, the platform can run your agents for you.
:::

::: check
**Checkpoint.** What are the three layers of the platform?

**Answer.** Primitives, infrastructure, and controls.

**Why.** The source stacks these three layers on top of each other. A chat window is not one of them. The wrong idea is a chat box.
:::

### L2 · Your first API call

::: doll
**Layer 1. The idea.** An API call sends a request from code and gets a structured reply back.

**Layer 2. Why.** A simple hello is not useful for a product. You want real data and a clear answer that your code can use.

**Layer 3. How.** Every call goes through messages.create. You set three things: a model, a max tokens limit, and a list of messages. Keep the API key in a .env.local file.

**Layer 4. Exam edge.** The response content is an array of blocks, not a string. Loop over the blocks and check each type.
:::

Setup steps from the source:
1. Get an API key from platform.claude.com.
2. Check for credit on the Billing page in the Claude Console.
3. Store the key in a .env.local file.
4. Install the SDK with npm install @anthropic-ai/sdk.

```mermaid
flowchart LR
  A[Create client] --> B[Call messages.create]
  B --> C[Read response content blocks]
  C --> D[Print text blocks]
```

| Setting | Job in the request |
|---|---|
| model | Which Claude model handles the request |
| max tokens limit | A cap on how long the response can be |
| messages | Objects with a user or assistant role |
| system | The system prompt, where you set the role and tone |

```javascript
import Anthropic from "@anthropic-ai/sdk"

const client = new Anthropic()

const msg = await client.messages.create({
  model: "claude-sonnet-5",
  max_tokens: 2048,
  messages: [{
    role: "user",
    content: "Hello, Claude",
  }],
})
```

::: example
**Example.** A terse code reviewer. The system prompt says: "You are a terse senior code reviewer. Give feedback in one paragraph." The user message asks Claude to review a buggy add function that subtracts. Claude spots the bug in one paragraph.
:::

::: trap
**Watch out.** Wrong idea: hardcode the API key in the source file. Right idea: store it in a .env.local file. The source says hardcoded keys can leak on GitHub.
:::

::: key
**Remember.** Every first call needs a model, a max tokens limit, and messages.

Key takeaways from the source:
- Store the API key in a .env.local file.
- Add a system prompt to shape Claude's behavior.
- Loop over response content blocks and check each block type.
:::

::: check
**Checkpoint.** Where should the API key go?

**Answer.** In a .env.local file.

**Why.** The file keeps the key out of version control. Hardcoding the key in source files is the wrong idea. Keys in source files can leak.
:::

### L3 · Choosing the right model

::: doll
**Layer 1. The idea.** Pick the cheapest model whose output you would ship.

**Layer 2. Why.** The smartest model can make your bill surprise you. The cheapest model may not hold up. Each tier trades quality against cost and speed.

**Layer 3. How.** You choose the tier with the model parameter. Run a small eval first. Then move up the tiers only when needed.

**Layer 4. Exam edge.** Start with Haiku. Step up to Sonnet next. Reach for Opus only when the task needs it.
:::

Four tiers in the source:

| Tier | What the source says | Current model in source |
|---|---|---|
| Fable | Most capable model yet. Sits above Opus. Costs more than Opus. | Claude Fable 5.1 (claude-fable-5-1) |
| Opus | Most capable of the three core families. Slowest and highest cost of the three. | Claude Opus 5.5 (claude-opus-5-5) |
| Sonnet | Balanced intelligence, speed, and cost. Good for most production work. | Claude Sonnet 5 (claude-sonnet-5) |
| Haiku | Fastest and lowest cost. Good for classification, extraction, and routing. | Claude Haiku 4.5 (claude-haiku-4-5) |

```mermaid
flowchart TB
  A[Build 20 or 30 examples] --> B[Run examples on Haiku]
  B --> C[If quality holds stop on Haiku]
  B --> D[If not step up to Sonnet]
  D --> E[Only reach for Opus when needed]
```

Eval rules from the source:
- Use 20 or 30 representative examples from your real workload.
- Score each output against what good output means for your use case.
- Route different tasks to different models in the same endpoint.

::: example
**Example.** The same prompt goes to three models in a loop. Only the model field changes. The code prints response.usage for each.

```python
models = ["claude-haiku-4-5", "claude-sonnet-5", "claude-opus-5-5"]

for model in models:
    response = client.messages.create(
        model=model,
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}],
    )
    print(model, response.usage)
```

Opus reads the most polished. Haiku often answers in under a second. For a two-sentence definition, Haiku is enough.
:::

::: trap
**Watch out.** Wrong idea: use the smartest model for everything. Right idea: the right model is the cheapest one whose output you would ship. Test Haiku first.
:::

::: key
**Remember.** response.usage gives the input and output tokens. Your bill is based on those tokens.

Key takeaways from the source:
- Set up a simple evaluation before writing production code.
- Stop at the cheapest model whose output you would ship.
- Route work to models by task inside one endpoint.
- Opus 5.5 appears as claude-opus-5-5 in the text, and as claude-opus-5 in code samples.
:::

::: check
**Checkpoint.** Which model does the eval method test first?

**Answer.** Haiku.

**Why.** Run the examples through Haiku first. If quality holds, you are done. Opus is the slowest and highest cost tier, so it is not the first choice.
:::

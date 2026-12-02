# Cost and Latency Optimization at Scale

::: meta
Course: Cost and Latency Optimization at Scale · Path: Claude Certified Developer - Professional Prep Courses · Lessons: 6 · Source: Skilljar text file devpro-cost-and-latency-optimization-at-scale.txt
:::

## In one minute
- Pick the cheapest model whose output you would ship.
- Test with 20 or 30 real examples before you write production code.
- Effort sets how hard the model works. It does not change what the model knows.
- On Opus 5, thinking is adaptive and on by default. Use it for hard trade-offs.
- Each tool request resends everything. Caching and programmatic tool calling cut that cost.
- Run tool calls that do not depend on each other at the same time.
- Stream tool calls so the screen can show the tool name early.

## Course map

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

### L1 · Choosing the right model

::: doll
**Layer 1. The idea.** Pick the cheapest model whose output you would ship.

**Layer 2. Why.** A big model costs more. A small model can give poor output. You need a test to find the balance.

**Layer 3. How.** Set the model parameter in your API call. Build a small eval first. Start with Haiku. Step up only when quality fails.

**Layer 4. Exam edge.** The smartest model is not always the right answer. Judge cost and quality together.
:::

The video and screenshot in this lesson use older models. Claude Fable 5.1 has been generally available since September 1, 2026. The code uses the current model IDs.

| Tier | Use it for | Trade-off | Model ID |
|---|---|---|---|
| Claude Fable | Your toughest challenges | Higher cost than Opus. Reserve it for work where that extra capability is worth paying for. | claude-fable-5-1 |
| Claude Opus | Deep reasoning, complex analysis, multi-step coding, detailed writing | Most capable of the three core families. Slowest and highest cost of the three. | claude-opus-5-5 |
| Claude Sonnet | Most production work | Balanced intelligence, speed, and cost. | claude-sonnet-5 |
| Claude Haiku | High-volume, low-complexity work like classification, extraction, and routing | Fastest and lowest cost. Optimized for speed and cost. | claude-haiku-4-5 |

Fable sits above Opus. The source calls Fable a new tier for the hardest work.

**Eval steps from the source:**
- Make 20 or 30 representative examples from your real workload.
- Run them through Haiku first. If quality holds, you are done.
- If it does not hold, step up to Sonnet.
- Only reach for Opus when the task needs it.

```mermaid
flowchart LR
  A[Start with Haiku] --> B[Check eval results]
  B --> C[Stay on Haiku if quality holds]
  B --> D[Step up to Sonnet if quality fails]
  D --> E[Use Opus only when needed]
```

::: example
**Example.** One prompt, three models. Haiku gives a very competent two sentence answer, often in under a second. Opus reads the most polished, but that polish is wasted on a definition.
:::

**Routing in one app.** One queue, three models, picked per task:
- Every incoming file gets classified with Haiku.
- Client updates get drafted with Sonnet.
- Only RFP responses reach for Opus.

::: trap
**Watch out.** Picking the smartest model by default feels safe. The right idea: start with Haiku, test it, and step up only when quality fails.
:::

::: key
**Remember.**
- Anthropic offers four model tiers: Fable, Opus, Sonnet, and Haiku.
- Set up a simple evaluation before writing production code.
- Stop at the cheapest model whose output you would actually ship.
- `response.usage` reports input and output tokens. Your bill is based on them.
- In production, route different tasks to different models inside the same endpoint.
:::

### L2 · Choosing the right effort level in Claude Code

::: doll
**Layer 1. The idea.** Effort sets how hard the model works. It does not set what the model knows.

**Layer 2. Why.** Too little effort makes the model stop early with unfinished work. Too much effort wastes tokens and time.

**Layer 3. How.** Start at the default. Watch what comes back. Move one level at a time. The levels are low, medium, high, xhigh, and max.

**Layer 4. Exam edge.** Effort is a different dial from the model. Change the model only when more effort does not fix the problem.
:::

**Ways to set effort:**

| Method | Scope | Note |
|---|---|---|
| --effort flag | This session only | Pass a level name when you launch Claude Code. |
| /effort | This and future sessions | No argument opens a slider. A level name sets it. /effort auto resets to the model default. |
| /model | This and future sessions | Use the left and right arrow keys on the effort slider. |
| Settings | This and future sessions | Set effortLevel to low, medium, high, or xhigh. |
| CLAUDE_CODE_EFFORT_LEVEL | This and future sessions | Set a level name or auto. |
| Skill or subagent frontmatter | One skill or subagent | Overrides effort while that skill or subagent runs. |

```mermaid
flowchart LR
  A[Start at the default] --> B[Watch what comes back]
  B --> C[Stopped early so go up one level]
  B --> D[Overthinking so go down one level]
  B --> E[Still wrong after max so go up a model]
```

**Rules from the source:**
- When you change models, start effort again at the default.
- Max is session only, unless you set it with the environment variable.
- A level set with /effort stays for your next session. Use the --effort flag for one run.
- Your organization may cap the effort level. Levels above the cap run at the cap.

::: example
**Example.** The same CSV to JSON prompt runs at low, at the default, and at max. Each run is a fresh session in its own empty folder. You then compare the token totals from /usage.
:::

::: trap
**Watch out.** Setting max on every task seems safe. The right idea: max uses many resources. Start at the default and adjust one level at a time.
:::

::: key
**Remember.** The habit is simple. Start at the default, watch the result, and adjust one level at a time.
:::

**Learn more (titles only, links not in source):**
- Concepts behind model choice and effort
- Model configuration reference
- Recorded webinar on Claude Code tokens
- Measured results for effort, caching, and model choice
- Cost Optimization on the Claude API, from the Claude Cookbook

**Not in source:** the actual token counts for each effort run. The source only says the counts should climb from low to max.

### L3 · What is thinking?

::: doll
**Layer 1. The idea.** Extended thinking lets Claude reason step by step before it answers.

**Layer 2. Why.** A model that answers at once can be confidently wrong on multi-step questions.

**Layer 3. How.** On Opus 5, thinking is adaptive and on by default. There is no token budget to set. The effort parameter controls depth. It goes inside output_config.

**Layer 4. Exam edge.** Thinking helps hard trade-off work. For simple classification or extraction, it only adds latency and cost.
:::

On Opus 5, the thinking text stays hidden unless the thinking setting includes `"display": "summarized"`.

```python
thinking={"type": "adaptive", "display": "summarized"},
output_config={"effort": "high"},
```

**Effort levels for thinking:**

| Level | Note |
|---|---|
| low | Least depth |
| medium | Middle depth |
| high | The default |
| xhigh | Extra high |
| max | Most depth |

**When to use thinking:**

| Use it for | Skip it for |
|---|---|
| Math and multi-step logic | Simple classification |
| Code debugging | Extraction |
| Regulatory analysis | Boilerplate |
| Trade-offs or comparing options | Tasks where it adds only latency and cost |

```mermaid
flowchart LR
  A[Task has steps or trade offs] --> B[Turn on thinking]
  C[Task is simple classification or extraction] --> D[Skip thinking]
```

::: example
**Example.** A road trip out of San Francisco with two stops. The agent weighs weather and drive time. The output shows thinking blocks, then tool calls for each city, then a final text block.
:::

In production, a compliance review app turns on adaptive thinking for the auto-review call. The agent then finds a wind load spec in section three that conflicts with the material spec.

::: trap
**Watch out.** Thinking text is always visible. The right idea: on Opus 5 it stays hidden unless display is set to summarized. Also, effort goes inside output_config, not next to the thinking block.
:::

::: key
**Remember.**
- Extended thinking gives Claude room to reason before it answers.
- On Opus 5, adaptive thinking is on by default. No token budget is needed.
- Add `"display": "summarized"` to see the reasoning in the response.
- Dial depth with effort inside output_config: low, medium, high (default), xhigh, or max.
- Use it for hard, trade-off-heavy problems. Skip it for simple ones.
:::

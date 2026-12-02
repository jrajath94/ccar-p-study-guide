# Advanced Agent Architecture and Orchestration

::: meta
Course: Advanced Agent Architecture and Orchestration · Path: Claude Certified Developer Professional Prep Courses · Lessons: 12 · Source: Skilljar text file devpro-advanced-agent-architecture-and-orchestration.txt
:::

## In one minute
- A subagent is a focused helper with its own context window.
- Only a short summary comes back to the main thread.
- Keep work in the main thread when each step depends on the last.
- Tool use: Claude asks for a tool. Your code runs it. The result goes back to Claude.
- Managed agents run the agent loop on Anthropic infrastructure. You send events and read events.
- Context is limited. Four patterns help manage it.
- Skills hold team knowledge. Hooks enforce rules. Plugins package a setup for a team.

## Course map

```markmap
# Agent Architecture
## Subagents
### Own window keeps main thread clean
### Descriptions shape input prompts
### Delegate when steps do not matter
## Tool use
### Claude requests and your code runs
### Specific descriptions prevent misfires
### Tool runner handles the loop
## Managed agents
### Agent environment session and events
### Open the stream before the kickoff
## Context management
### Four patterns manage the window
### Compaction can lose details
### Written memory survives sessions
## Skills at team scale
### Share skills through Git or plugins
### Evals test a skill before sharing
### Hooks back up advisory skills
## Plugins
### Read before you install
### Package your .claude directory
```

## Subagents

### L1 · What are subagents?

::: doll
**Layer 1. The idea.** A subagent is a focused helper with its own context window.

**Layer 2. Why.** The main context window is finite. Every file read and tool call fills it. When it fills, Claude loses track of earlier parts. A subagent gets a separate window, so the main thread stays clean.

**Layer 3. How.** The subagent starts with a custom system prompt and a task description. It does the work alone. Only its summary returns to the main conversation. Its full transcript is saved in a separate file.

**Layer 4. Exam edge.** The main thread does not see how the subagent reached its answer. Tell the built-in types apart from custom ones.
:::

```mermaid
flowchart LR
  A[Main thread asks a question] --> B[Subagent works in its own window]
  B --> C[Reads files and runs searches]
  C --> D[Summary returns to main thread]
```

Claude Code ships with several built-in subagents. The source lists three.

| Built-in subagent | Use it for |
|---|---|
| General purpose | Multi-step tasks that need exploration and action |
| Explore | Fast searching and navigation of codebases |
| Plan | Research and analysis during plan mode, before a plan |

Custom subagents have their own system prompt and tool access. Examples from the source: a code reviewer, a test writer, a documentation generator.

::: example
**Example.** Question: which service handles refunds? Without a subagent, Claude reads 15 files. With the Explore subagent, the main context only records the question and the summary.
:::

::: trap
**Watch out.** The steps stay visible in the main thread. The right idea: only the summary returns. The full steps stay in a separate transcript file.
:::

::: key
**Remember.** Subagents give three benefits. They break work into focused pieces. They keep the main context clean. They return a concise summary.
:::

### L2 · Designing effective subagents

::: doll
**Layer 1. The idea.** Good configuration makes a subagent focused, short, and useful to the main agent.

**Layer 2. Why.** A poorly configured subagent wanders, runs too long, or gives output the main agent cannot use.

**Layer 3. How.** Four fixes: write good descriptions, define an output format, report obstacles, and limit tool access.

**Layer 4. Exam edge.** The description does two jobs. It controls when the subagent runs. It also shapes the input prompt the main agent writes.
:::

```mermaid
flowchart LR
  A[Write a specific description] --> B[Main agent writes input prompt]
  B --> C[Subagent works on a precise task]
  C --> D[Output format shows the subagent is done]
```

```mermaid
mindmap
  Four fixes
    Good descriptions
    Defined output format
    Report obstacles
    Limit tool access
```

**Descriptions.** The name and description tell the main agent when to launch the subagent. The description also guides the input prompt. Example from the source. For a code review subagent, add: "You must tell the agent precisely which files you want it to review." For a web search subagent, add "return sources that can be cited".

**Output format.** This is the most important improvement. It gives natural stopping points. It stops the subagent from running too long. The source example for a code review subagent has these sections:

- Summary
- Critical Issues
- Major Issues
- Minor Issues
- Recommendations
- Approval Status

**Obstacles.** Add an "Obstacles Encountered" section. It surfaces setup issues, workarounds, special flags, and dependency problems. Without it, the main thread must find the same fixes again.

**Tool access.** Give each subagent only the tools its job needs.

| Subagent type | Tools | Why |
|---|---|---|
| Research or read-only | Glob, Grep, Read | Cannot accidentally modify files |
| Code reviewer | Bash | Runs git diff, but no Edit or Write |
| Styling or code change | Edit and Write | Its job is to change code |

::: trap
**Watch out.** Giving every subagent every tool. The right idea: limit tools to the job. This prevents side effects and makes each role clear.
:::

::: key
**Remember.** Effective subagents have four traits. Specific descriptions. Structured output. Obstacle reporting. Limited tool access.
:::

### L3 · Using subagents effectively

::: doll
**Layer 1. The idea.** Use a subagent when you need only the result, not the journey.

**Layer 2. Why.** The question is whether the intermediate work matters to your main thread. If it does not, a subagent keeps the main thread clear. If it does, the main thread must see each step.

**Layer 3. How.** Use a subagent for research, code reviews, and tasks that need a custom system prompt. Avoid it for expert personas, multi-step pipelines, and test runs.

**Layer 4. Exam edge.** A reviewer subagent sees the code in a separate context. Claude reviews code worse when it wrote the code in the same thread.
:::

```mermaid
flowchart TD
  A[Does the intermediate work matter] --> B[No delegate to a subagent]
  A --> C[Yes keep it in the main thread]
```

Good uses from the source:

- Research and exploration
- Code reviews
- Tasks that need a custom system prompt

Custom system prompt examples from the source:

- A copywriting subagent for tone, audience, and style.
- A styling subagent that reads your design system files first.

The source names three anti-patterns:

| Anti-pattern | Why it hurts |
|---|---|
| Expert claims, such as "you are a Python expert" | Claude already has that knowledge. The subagent adds nothing. |
| Sequential pipelines, such as reproduce, debug, fix | Each step depends on the last. Information is lost in the handoff. |
| Test runners | They hide the full output you need. Testing showed this pattern performed worst. |

::: trap
**Watch out.** A three-step bug pipeline with three subagents. The right idea: keep dependent steps in the main thread. Pipelines work only when tasks are truly independent.
:::

::: example
**Example.** Research: where is the JWT validated? The subagent reads many files. The main thread gets one line: JWT validation happens in middleware/auth.js line 42, called from the Express router in route/api.js.
:::

::: key
**Remember.** The decision rule is one question. Does the intermediate work matter? No means delegate. Yes means keep it in the main thread.
:::

## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Thinking the subagent steps show in the main thread | Only the summary returns. Steps stay in a transcript file. | L1 |
| Treating the built-in types as custom | Built-in types are General purpose, Explore, and Plan. Custom types have your own prompt and tools. | L1 |
| Writing a vague subagent description | The description steers when it runs and what the input prompt says. | L2 |
| Skipping the output format | The output format gives stopping points. Without it, subagents run longer. | L2 |
| Giving a read-only subagent Edit or Write | Research subagents get Glob, Grep, and Read only. | L2 |
| Using an "expert" subagent | Expert personas add no real capability. | L3 |
| Splitting a bug fix into a pipeline | Dependent steps lose information in handoffs. Keep them in the main thread. | L3 |
| Using a subagent to run tests | The test runner pattern hides full output needed for debugging. | L3 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Built-in subagents | 3: General purpose, Explore, Plan | L1 |
| Benefits of subagents | 3 | L1 |
| Fixes for a subagent | 4: descriptions, output format, obstacles, tool access | L2 |
| Traits of effective subagents | 4 | L2 |
| Code review output sections | Summary, Critical Issues, Major Issues, Minor Issues, Recommendations, Approval Status | L2 |
| Obstacles section name | Obstacles Encountered | L2 |
| Read-only tools | Glob, Grep, Read | L2 |
| Reviewer tool | Bash, for git diff | L2 |
| Refunds example | 15 files read in the subagent | L1 |
| Decision question | Does the intermediate work matter | L3 |

## Self-test

1. What does a subagent return to the main thread?
2. Name the three built-in subagents.
3. Why does a subagent help the main context window?
4. Which part of a subagent definition steers when it runs?
5. Why define an output format?
6. What should an "Obstacles Encountered" section capture?
7. Which tools does a read-only research subagent need?
8. Why is a code reviewer given Bash but not Edit?
9. Why is an "expert" subagent a poor choice?
10. Why do sequential bug-fix pipelines fail?
11. What is the main reason to keep test output visible?
12. What is the one question for deciding on a subagent?

### Answers

1. A short summary. The full work stays in a separate transcript.
2. General purpose, Explore, and Plan.
3. The subagent works in its own window. Only the summary enters the main context.
4. The name and description.
5. It gives natural stopping points and stops long runs.
6. Setup issues, workarounds, special flags, and dependency problems.
7. Glob, Grep, and Read.
8. It runs git diff. It does not change files.
9. Claude already has that knowledge. The subagent adds nothing new.
10. Each step depends on the last. Information is lost in each handoff.
11. Failures need full output to diagnose.
12. Does the intermediate work matter?

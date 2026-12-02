## 2 Advanced Agent Architecture and Orchestration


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

### Subagents

| Concept | What to pick or do | Trap |
|---|---|---|
| Built-in subagents | General purpose, Explore, Plan | Thinking they are custom |
| Subagent output | Only a summary returns | Expecting to see every step |
| Description | Be specific. It sets when it runs and the input prompt | Writing a generic description |
| Output format | Define sections with clear stopping points | Skipping it. The subagent runs long |
| Obstacles | Add an Obstacles Encountered section | Rediscovering fixes in the main thread |
| Tool access | Only the tools the job needs | Giving every tool to every subagent |
| Keep in main thread | Dependent steps, such as bug fix pipelines | Splitting them into a pipeline |

### Tool use

| Concept | What to pick or do | Trap |
|---|---|---|
| Tool | A function you define. Claude requests it. Your code runs it | Thinking Claude runs the function |
| Signal | stop_reason tool_use means run the tool | Ignoring the signal |
| Tool result | Send a tool_result block with the tool call id | Sending it without the id |
| Description | Specific. Claude reads it to choose | Vague text causes misfires |
| Tool runner | Beta helper. Handles the whole loop | Hand-writing loops you do not need |

### Managed agents

| Concept | What to pick or do | Trap |
|---|---|---|
| Agent | Reusable persona: model, system prompt, toolset | Creating a new agent for each run |
| Environment | Cloud, with limited networking for a locked sandbox | Assuming full network access |
| Session | One run. The unit of work | Treating it as an agent |
| Events | Send user.message in. Read agent events out | Sending before the stream opens |
| Done check | Read event.stop_reason.type | Treating session.status_idle as finished |
| Long loops | Use managed agents when a loop is long | Using them for every short loop |

### Context management

| Concept | What to pick or do | Trap |
|---|---|---|
| Just-in-time | Load what is needed now. Tools pull more | Stuffing the whole book into the prompt |
| Compaction | Add context_management. Old turns are summarized | Expecting zero lost details |
| Prompt caching | Mark stable parts. Reuse them | Thinking it shrinks the window |
| Memory tool | Claude reads and writes a memory directory | Expecting Anthropic to store it |
| Written memory | Durable facts carry across conversations | Storing live numbers |
| Parametric memory | Built-in knowledge from training | Confusing it with the window |
| Effort | Higher effort searches more before answering | Expecting the same behavior at all levels |

### Skills at team scale

| Concept | What to pick or do | Trap |
|---|---|---|
| Repository | Commit to .claude/skills. Teammates get it on pull | Using it for mandatory org rules |
| Plugin | Publish to a marketplace for wide reach | Using it for must-hold rules |
| Enterprise | Managed settings. Highest priority | Choosing it for optional ideas |
| Subagent skills | List skills in the skills field | Expecting skills to be inherited |
| Eval | Realistic prompt. Pair with and without skill | Waiting for perfect results |
| Institutional skill | Rule that must apply the same way | Writing a skill for CLAUDE.md content |
| Enforcement | Skill plus hook plus PR check | Relying on the skill alone |

### Plugins

| Concept | What to pick or do | Trap |
|---|---|---|
| Plugin | One installable unit of skills, agents, hooks, MCP configs | Installing without reading it |
| Marketplace | Shared source for team plugins | Trusting listed means trusted |
| Manifest | .claude-plugin/plugin.json. Name is required | Thinking the manifest is required |
| Settings | Only the agent and subagent status line keys | Expecting any setting to change |
| Agent key | Promotes a subagent to the main thread | Missing the default change |

### Decision rules

1. If the middle work does not matter, then delegate to a subagent.
2. If the steps depend on each other, then keep them in the main thread.
3. If you run tests and need full output, then keep it in the main thread.
4. If you want a subagent to research only, then give it Glob, Grep, and Read.
5. If a subagent must change code, then give it Edit and Write.
6. If a tool description is vague, then rewrite it to be specific.
7. If stop_reason is tool_use, then run the tool and return the result.
8. If you use the tool runner, then write each tool with a short Zod schema in TypeScript.
9. If you need a long loop, then use managed agents.
10. If you need full control over the loop, then write the loop yourself.
11. If you create a session, then open the event stream before the kickoff.
12. If the stop reason is requires_action, then answer the tool call.
13. If the window nears its limit, then use compaction and expect possible detail loss.
14. If the input is a stable prompt reused often, then use prompt caching for the cost.
15. If facts must survive across sessions, then use the memory tool or written memory.
16. If a team needs a skill, then commit it to .claude/skills.
17. If a rule is mandatory for the whole company, then use enterprise managed settings.
18. If you test a skill, then change one thing at a time and re-run the prompts.
19. If a policy must always hold, then add a hook and a PR check behind the skill.
20. If a hook runs after an edit, then exit code 2 shows the message to Claude.
21. If you install a plugin, then read its hooks, agents, and MCP servers first.
22. If your .claude setup works, then package it as a plugin with a manifest.

### Checkpoint answers

| Lesson | Question in about 10 words | Answer |
|---|---|---|
| L8 | Where does an AI chat model answer come from? | Some mix, depending on the question |
| L8 | Parametric memory widget: is the model correct? | Not in source |
| L8 | Context widget: does added context help? | Not in source |
| L8 | Try it compaction: how well does it work? | Not in source |
| L8 | A week of memory: what to write down? | Not in source |
| L8 | Prepended context widget: where does it come from? | Not in source |
| L8 | Agentic context widget: answer or search? | Not in source |
| L8 | Tracing context: which source shaped a section? | Not in source |
| L10 | Mock eval: which version would you send? | Not in source |

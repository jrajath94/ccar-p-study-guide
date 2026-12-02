## 4 Claude Platform 101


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

### Part 1. Start with the API

| Concept | What to pick or do | Trap |
|---|---|---|
| Platform layers (L1) | Primitives, then infrastructure, then controls | A chat box is not a layer |
| API key (L2) | Store it in a .env.local file | Hardcoding keys leaks them on GitHub |
| messages.create (L2) | Set model, max tokens limit, messages | Forgetting max tokens limit |
| Model choice (L3) | Start with Haiku. Step up only if needed | Defaulting to the smartest model |
| Usage (L3) | Read response.usage for tokens | Guessing the bill |

### Part 2. The agent loop and tools

| Concept | What to pick or do | Trap |
|---|---|---|
| Agent loop (L4) | Loop until stop reason is end_turn | Treating tool_use as the final answer |
| Tool definition (L5) | Name, description, input schema | Vague descriptions |
| Tool execution (L5) | Your code runs the tool | Thinking Claude runs it |
| Tool runner (L5) | Beta. Helps with the loop | Thinking it runs your tools for you |
| Thinking (L6) | Adaptive and on by default on Opus 5 | Expecting visible thinking text |
| Effort (L6) | Set inside output_config | Placing it next to thinking |

### Part 3. Built-in features

| Concept | What to pick or do | Trap |
|---|---|---|
| Server tools (L7) | Declare web search, code execution, or web fetch | Writing a loop for them |
| Client tools (L7) | Memory and bash. Your code runs them | Thinking the schema is yours to write |
| Skills (L8) | Procedure, attached with container.skills | Confusing Skills with tools |
| Skills setup (L8) | Upload once. Add code execution | Sending the old beta header as required |
| MCP (L9) | Third party services the provider maintains | Using MCP for your own data |
| MCP scope (L9) | default_config enabled False, then enable tools | Assuming the default is a short list |

### Part 4. Context management

| Concept | What to pick or do | Trap |
|---|---|---|
| Just-in-time context (L10) | Load now. Pull more by tool | Calling it an API feature |
| Server-side compaction (L10) | context_management with compact edit | Tracking length yourself |
| Prompt caching (L10) | Cache system prompt and tool definitions | Paying full price on each call |
| Memory tool (L10) | Read and write a memory directory | Forgetting you build the storage |

### Part 5. Managed agents

| Concept | What to pick or do | Trap |
|---|---|---|
| Managed agents (L11) | Anthropic hosts the loop | Expecting no setup |
| Four primitives (L12) | Agent, environment, session, events | Mixing up session and agent |
| Event stream (L12) | Open it before the kickoff | Sending the kickoff first |
| Idle event (L12) | Check stop_reason.type | Treating idle as done every time |
| Networking (L12) | Limited, with allowed_hosts | Using unrestricted by default |

### Part 6. Claude Code and the quiz

| Concept | What to pick or do | Trap |
|---|---|---|
| Claude Code (L13) | Stub the file, give one prompt, review the diff | Accepting code without review |
| Good prompt (L13) | Name the file, the pattern, and the end state | A goal with no file |
| Quiz (L14) | Questions load live | Nothing in source to study |

### Decision rules

1. If the task is simple and high volume, then start with Haiku.
2. If Haiku quality fails, then step up to Sonnet.
3. If Sonnet quality fails on hard work, then use Opus.
4. If the work needs Fable, then accept its higher cost on purpose.
5. If you call Claude from code, then keep the API key in .env.local.
6. If Claude must act and then read results, then run the agent loop.
7. If stop reason is tool_use, then run the tool and send the result back.
8. If stop reason is end_turn, then the loop is done.
9. If you add a tool, then write a specific description.
10. If Anthropic should run the tool, then declare a server tool.
11. If the tool is your own code, then define a custom tool.
12. If you need one repeatable procedure, then use a Skill.
13. If you attach a Skill, then add container.skills and code execution.
14. If a third party service has an MCP server, then connect it with mcp_toolset.
15. If you want read only access, then disable by default and enable reads.
16. If the task is simple classification, then skip extended thinking.
17. If the task needs trade-off reasoning on Opus 5, then keep thinking on.
18. If a long run may fill the window, then use server-side compaction.
19. If a stable prompt repeats across many calls, then use prompt caching.
20. If the agent must remember across sessions, then use the memory tool.
21. If a document is needed only sometimes, then load it just in time.
22. If a run is long and must survive a dropped connection, then use managed agents.
23. If you start a managed session, then open the event stream first.
24. If an idle event arrives, then check stop_reason.type before you stop.
25. If you use Claude Code for API code, then name the file, pattern, and end state.

### Checkpoint answers

| Lesson | Question | Answer |
|---|---|---|
| L1 | Three layers of the platform? | Primitives, infrastructure, controls |
| L2 | Where should the API key go? | A .env.local file |
| L3 | Which model does the eval test first? | Haiku |
| L4 | When does the agent loop stop? | When stop reason is end_turn |
| L5 | Top reason agents misfire? | Vague tool descriptions |
| L6 | Where does effort go? | Inside output_config |
| L7 | Do server tools need a stop reason switch? | No |
| L8 | Is the skills beta header still required? | No |
| L9 | What does mcp_toolset use by default? | All tools on the server |
| L10 | Which pattern is only a design choice? | Just-in-time context |
| L11 | Who runs the managed agent loop? | Anthropic |
| L12 | What must you open before the kickoff? | The event stream |
| L13 | What three things should the prompt name? | The file, the pattern, the end state |
| L14 | Quiz questions? | Not in source (they load live) |

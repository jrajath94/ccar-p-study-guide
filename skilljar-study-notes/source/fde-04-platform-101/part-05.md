## Part 6. Claude Code and the quiz

### L13 · Building with Claude Code

::: doll
**Layer 1. The idea.** Claude Code is an agent that edits files and runs commands in your terminal.

**Layer 2. Why.** Writing API code by hand takes time. Claude Code can fill in an API integration from a stub file.

**Layer 3. How.** Stub the file with the function shapes. Open the project and launch Claude Code. Give one prompt. Claude Code writes the code, runs it, and fixes errors.

**Layer 4. Exam edge.** A good prompt names the file, the pattern, and the end state. Review the diff before you accept it.
:::

The starter project from the source has two stubs:
- getWeather. Takes a city. Returns the temperature and conditions.
- run. Uses the tool runner and the Claude TypeScript SDK.

```mermaid
flowchart LR
  A[Stub the file] --> B[Give one prompt to Claude Code]
  B --> C[Claude Code writes the code]
  C --> D[Script runs and errors get fixed]
  D --> E[Review the diff]
```

A good prompt does three things:
1. It names the file you want changed.
2. It names the pattern you want used.
3. It names the end state you expect.

The built-in Claude API skill:
- You can invoke it with /claude-api.
- Claude Code loads it on its own when it detects the TypeScript SDK.

::: example
**Example.** The run in the source. Claude Code created a Zod tool that parsed the input. It also created the tool runner and the run function. Then it printed the final results of the agent loop.
:::

::: trap
**Watch out.** Wrong idea: accept the generated code without a look. Right idea: review the diff. Claude Code does not replace your check.
:::

::: key
**Remember.** Claude API code follows one shape: define a tool, hand it to a runner, return the result.

Key takeaways from the source:
- Stub the file, hand it to Claude Code, and review the diff.
- You do not need to type the pattern from memory each time.
:::

::: check
**Checkpoint.** What three things should the prompt name?

**Answer.** The file, the pattern, and the end state.

**Why.** The source says a good prompt does these three things. A prompt that names only a goal leaves Claude Code to guess the file and the pattern.
:::

### L14 · Claude Platform 101 Quiz

Text in the source for this lesson: the heading "Claude Platform 101 Quiz" and the word "Loading...".

Quiz questions: Not in source (they load live).

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Use the smartest model for everything | Start with Haiku. Step up only if quality fails. | L3 |
| Hardcode the API key in source | Store it in a .env.local file. | L2 |
| Claude runs the tool | Your code runs the tool. Claude only asks. | L5 |
| A tool_use stop reason ends the loop | Only end_turn ends the loop. | L4 |
| Short or generic tool descriptions are fine | Be specific. Vague descriptions cause most misfires. | L5 |
| Thinking text always shows on Opus 5 | It stays hidden unless display is summarized. | L6 |
| Effort goes next to the thinking block | Effort goes inside output_config. | L6 |
| Server tools need your agent loop | No loop. Read the blocks in the same response. | L7 |
| Skills are the same as tools | Tools are what. Skills are how. | L8 |
| Skills need the skills-2025-10-02 header | Skills are generally available. The header is not required. | L8 |
| MCP is for your own internal data | Tools are for your data. MCP is for outside services. | L9 |
| The mcp_toolset default is a short list | The default is all tools on the server. | L9 |
| Just-in-time context is an API feature | It is a design pattern only. | L10 |
| Compaction runs only when you ask | The API summarizes when input crosses the trigger threshold. | L10 |
| Managed agents need no setup | Define the agent, environment, and session. | L11 |
| Send the kickoff, then open the stream | Open the stream first. | L12 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Model tiers in source | Four: Fable, Opus, Sonnet, Haiku | L3 |
| Current Fable model | Claude Fable 5.1 (claude-fable-5-1) | L3 |
| Current Opus model | Claude Opus 5.5 (claude-opus-5-5) | L3 |
| Current Sonnet model | Claude Sonnet 5 (claude-sonnet-5) | L3 |
| Current Haiku model | Claude Haiku 4.5 (claude-haiku-4-5) | L3 |
| Fable 5.1 availability | Generally available since September 1, 2026 | L3 |
| Eval size to start | 20 or 30 examples | L3 |
| Effort levels | low, medium, high (default), xhigh, max | L6 |
| Zod version for betaZodTool | 3.25.0 or later | L5 |
| Tool runner languages | Seven: TypeScript, Python, Ruby, C#, Go, Java, PHP | L5 |
| Web search type string | web_search_20260209 | L7 |
| Code execution type strings | code_execution_20260120 (L7), code_execution_20250825 (L8) | L7, L8 |
| Agent toolset type string | agent_toolset_20260401 | L12 |
| Compaction beta header | compact-2026-01-12 | L10 |
| MCP beta header | mcp-client-2025-11-20 | L9 |
| Old Skills beta header | skills-2025-10-02, no longer required | L8 |
| Caching example | 4,000 token system prompt, 100 calls an hour | L10 |
| Lighthouse rule | Score above 90 | L11 |
| Lighthouse demo result | 96 | L11 |
| Managed agent event types | agent.message, agent.tool_use, session.status_idle | L12 |
| Stop reasons on idle | end_turn, requires_action | L12 |
| Context patterns | Four | L10 |
| Platform layers | Three: primitives, infrastructure, controls | L1 |

## Self-test

1. What three things does every messages.create call set?
2. Which model does the eval method test first?
3. Which stop reason ends the agent loop?
4. Who runs a custom tool?
5. What is the top cause of agent tool misfires?
6. Where does the effort parameter go?
7. Is thinking on by default on Opus 5?
8. Do server tools need a stop reason switch?
9. What do Skills attach to in a request?
10. Does a Skill request need the skills beta header now?
11. Which feature connects Claude to a service the provider maintains?
12. What does an mcp_toolset use by default?
13. Which context pattern is only a design pattern?
14. Which key turns on server-side compaction?
15. What must you open before sending the kickoff message?
16. Which event type means the agent waits for input?
17. Who runs the agent loop in managed agents?
18. What three things must the Claude Code prompt name?
19. Where should the API key go?
20. What does response.usage report?

### Answers

1. A model, a max tokens limit, and messages.
2. Haiku.
3. end_turn.
4. Your code.
5. Vague tool descriptions.
6. Inside output_config.
7. Yes. Thinking is adaptive and on by default.
8. No. The result comes back in the same response.
9. container.skills.
10. No. Skills are generally available.
11. MCP.
12. All the tools on the server.
13. Just-in-time context.
14. context_management.
15. The event stream.
16. session.status_idle.
17. Anthropic, on its infrastructure.
18. The file, the pattern, and the end state.
19. In a .env.local file.
20. The input and output tokens. Your bill is based on them.

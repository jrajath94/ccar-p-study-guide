# Claude Code 101

::: meta
Course: Claude Code 101 · Path: Claude Forward Deployed Engineer · Lessons: 13 · Source: Skilljar text file fde-claude-code-101.txt
:::

## In one minute

- Claude Code is an agentic coding tool. It reads code, edits files, and runs commands.
- It works in a loop. It gathers context, acts, checks the result, and repeats if needed.
- Four permission modes: Manual, Auto-accept, Plan mode, and Auto mode.
- For most work, follow Explore, Plan, Code, and Commit.
- The context window is working memory. Use /compact, /clear, and /context to manage it.
- Check changes with /diff and /code-review. Store project rules in CLAUDE.md.
- Extend it with subagents, skills, MCP servers, and hooks. Hooks always run.

## Course map

```markmap
# Claude Code 101
## Basics
### Agentic coding tool
### Agent loop with tools
### Install on many surfaces
### Plan Mode and prompts
## Workflow
### Explore Plan Code Commit
### Context window management
### Review changes with diff
### CLAUDE.md project memory
## Extend
### Subagents keep context clean
### Skills load when needed
### MCP connects outside tools
### Hooks always run
## Course quiz
### Quiz loads live
```

## Basics

### L1 · What is Claude Code?

::: doll
**Layer 1. The idea.** Claude Code is an agentic coding tool that works in your project.

**Layer 2. Why.** Claude Code has direct access to your files, terminal, and codebase. It does the work itself. You do not need to copy and paste code.

**Layer 3. How.** Claude Code is an AI Agent. A large language model runs in a loop in real time. The agent can use tools, external services, or other AI Agents.

**Layer 4. Exam edge.** The key word is agent. The source says working as an AI Agent is the key differentiator.
:::

**What an agent is.** An AI Agent is software. It can interact with its environment. It performs actions to complete a defined goal.

**What Claude Code can do.**

```mermaid
mindmap
  root[Claude Code can]
    Read and understand your codebase
    Edit files across your project
    Run terminal commands
    Search the web
```

- Explain a feature or trace a bug through your code.
- Refactor a function and update every file that references it.
- Run your tests, install packages, and use the output to decide the next step.
- Look up documentation or the latest API references.

**Three concepts to keep in mind.**

| Concept | What it means |
|---|---|
| Context window | Working memory for Claude. It finds answers without loading the whole codebase. |
| Permissions | You choose how hands-on to be. Auto mode uses a background safety check. |
| Mistakes | Claude can misunderstand, add a bug, or over-engineer. Stay in the loop. |

::: example
**Example.** You ask Claude Code to refactor a function. It updates every file that calls that function.
:::

::: trap
**Watch out.** Thinking Claude Code only writes text. The right idea: it also reads files, runs commands, and searches the web.
:::

::: key
**Remember.** Claude Code is an agentic coding tool. It works in a loop and can use tools.
:::

### L2 · How Claude Code works

::: doll
**Layer 1. The idea.** Claude Code works in a loop: gather context, act, check, repeat.

**Layer 2. Why.** Most AI assistants take text in and return text out. Claude Code needs tools so it can act. The loop lets it check its own work.

**Layer 3. How.** The steps are below. You can add context, interrupt, or steer at any point.

**Layer 4. Exam edge.** Know the four permission modes by name. Auto-accept and Auto mode sound alike. They are different modes.
:::

**The loop.**

```mermaid
flowchart LR
  A[You enter a prompt] --> B[Claude gathers context]
  B --> C[Take action]
  C --> D[Verify results]
  D --> E[Goal met then wait for next prompt]
  D --> B
```

1. You enter a prompt.
2. Claude gathers context. The model returns text or a tool call, and Claude Code runs the tool call.
3. Claude takes action, such as editing a file or running a command.
4. Claude verifies the results against your prompt.
5. If the goal is met, Claude waits for the next prompt. If not, it loops back and tries again.

**Context.**

- The context window sets how much Claude can store and reference.
- When it is full, Claude Code compacts the conversation automatically.
- Compaction summarizes details and removes extra tool results. It can lose details.

**Tools.** Tools let Claude Code decide when to run code. Examples are a file-reading tool and a web search tool.

**Permission modes.** Press Shift + Tab to cycle between modes.

| Mode | What Claude does | When it asks you |
|---|---|---|
| Manual | Asks permission before editing a file or running a shell command | Each time |
| Auto-accept | Edits files without asking. Runs mkdir, mv, and rm without asking. | Other commands still need approval |
| Plan mode | Reads files and runs shell commands to explore. Does not edit source files. Compiles a plan. | Plan is ready for review |
| Auto mode | Works without routine prompts. A classifier checks most actions in the background. | When something is blocked, it asks for the go-ahead |

```mermaid
flowchart LR
  A[Pick a permission mode] --> B[Manual asks each time]
  A --> C[Auto accept edits files]
  A --> D[Plan mode explores and plans]
  A --> E[Auto mode uses a safety check]
```

The mode a new session starts in depends on the Claude Code version and settings. All of this is set in your settings file. Be cautious when you skip permissions.

::: trap
**Watch out.** Auto-accept and Auto mode are the same. The right idea: Auto-accept still asks for other commands. Auto mode uses a background safety check.
:::

::: example
**Example.** You run tests. Claude reads the output and decides the next step.
:::

::: key
**Remember.** Four permission modes: Manual, Auto-accept, Plan mode, and Auto mode.
:::

### L3 · Installing Claude Code

::: doll
**Layer 1. The idea.** You can install Claude Code in a terminal, an IDE, Claude Desktop, or on the web.

**Layer 2. Why.** Teams work in different places. Each surface gives you the same agent in a different setting.

**Layer 3. How.** In the terminal, install with the command for your system. Then run `claude` in your project folder and sign in.

**Layer 4. Exam edge.** Know which surface needs GitHub. Web is restricted to GitHub repositories.
:::

**Terminal setup.**

```mermaid
flowchart LR
  A[Install with OS command] --> B[Restart terminal if needed]
  B --> C[Run claude in project folder]
  C --> D[Choose theme and sign in]
```

- On macOS, Linux, or WSL, use the curl command.
- Homebrew uses brew install. It does not auto-update by default.
- On Windows, use the Invoke-RestMethod command in PowerShell, or the curl command in CMD.
- winget also works. Like Homebrew, it does not auto-update by default.
- Sign in with a Claude account (Pro, Max, Ultra, Team, or Enterprise) or use an API key.
- If your organization has a Claude Enterprise account, select that option.

Claude can access the folder you run it in, and all of its subfolders.

**The five surfaces.**

| Surface | How to start | Source note |
|---|---|---|
| Terminal | Install, then run claude in the project folder | Features ship here first |
| VS Code | Search Claude Code in Extensions. Pick the extension by Anthropic with the blue verification check. | Command palette: Claude Code Open in New Tab |
| JetBrains | Install the Claude Code plugin from the JetBrains Marketplace. Restart the IDE. | Click the Claude logo to open the pane |
| Desktop | Install and sign in to Claude Desktop. Open the Code tab. | Work in a folder, change permissions, or use a cloud environment |
| Web | Go to claude.ai/code, or click Code in the sidebar | Restricted to GitHub repositories |

**Which one to use.**

- Terminal: the best choice to get new features first.
- IDE: nearly the same experience, if you want Claude Code inside your editor.
- Desktop: lets Claude run in the background while you do other tasks.
- Web: lets you work on a GitHub repository remotely.

::: trap
**Watch out.** Thinking the web version works with any folder. The right idea: web is restricted to GitHub repositories.
:::

::: key
**Remember.** The terminal gets new features first. Web needs a GitHub repository.
:::

### L4 · Your first prompt

::: doll
**Layer 1. The idea.** Write a clear prompt. Use Plan Mode before Claude edits code.

**Layer 2. Why.** You want to check the plan before any file changes. This protects you and saves rework.

**Layer 3. How.** Press Shift + Tab until the status bar shows plan mode on. Then write your prompt.

**Layer 4. Exam edge.** Plan Mode does not edit source files. Do not confuse it with Auto-accept, which does edit files.
:::

**Choose how much oversight.** Press Shift + Tab to cycle between modes. Manual, Auto-accept, and Auto mode are described in L2. The source says there is no right or wrong answer. It depends on what you are comfortable with.

**Plan Mode.** Plan Mode reads files and runs shell commands. It asks clarifying questions. Then it returns a detailed plan it can execute.

```mermaid
flowchart LR
  A[Turn on Plan Mode] --> B[Claude reads files and runs commands]
  B --> C[Claude asks clarifying questions]
  C --> D[Detailed plan returned]
  D --> E[You review and accept]
  E --> F[Claude works through the plan]
```

**Good use cases.** Plan Mode is great for complex changes and safe code reviews.

::: example
**Example.** Add a dark mode toggle. Open the project root and run claude. Turn on Plan Mode. Ask for a toggle switch on the header. Accept the plan if it looks good. At the end, you can see what Claude did and how it reached its conclusions.
:::

::: trap
**Watch out.** Choosing the most hands-off mode as the default. The right idea: the source says to be cautious when skipping permissions.
:::

::: key
**Remember.** Be as descriptive as possible. Use Plan Mode before any code is executed.
:::

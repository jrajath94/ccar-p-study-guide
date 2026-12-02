## Extend Claude Code

### L9 · Subagents

::: doll
**Layer 1. The idea.** A subagent is a helper with its own context window.

**Layer 2. Why.** Exploring a codebase fills your main context with details you may not need. A subagent keeps that work out of the main context.

**Layer 3. How.** Claude spawns the subagent. It runs in parallel, does the exploring, and returns a summary.

**Layer 4. Exam edge.** The main context gets the answer, not the whole journey. Know the two folders where subagent files go.
:::

```mermaid
flowchart LR
  A[Main agent] --> B[Subagent with own context]
  B --> C[Exploring and work]
  C --> D[Summary back to main agent]
```

**Subagent files.** Subagents are defined in Markdown files with YAML frontmatter. The easiest way is to ask Claude to make one. Example request from the source:

```text
Create a code-reviewer subagent in .claude/agents/ that reviews code for bugs and readability. Make it read-only.
```

| Folder | Where the subagent works |
|---|---|
| .claude/agents/ | The current project |
| ~/.claude/agents/ | All your projects |

Claude creates a name, a description, and a prompt. The description tells Claude when to call the subagent.

**Customize.**

- Persistent memory keeps the memory of the subagent across conversations.
- Preloading skills: add the skills key and list the skill names. The entire skill loads into context. This differs from skills in the main conversation.

::: example
**Example.** Ask Claude to explore where the authentication endpoints are. The subagent does the search. Only the answer returns to your main context.
:::

::: trap
**Watch out.** Expecting a new subagent to load at once. The right idea: if its folder did not exist when the session started, restart Claude Code.
:::

::: trap
**Watch out.** Thinking the subagent returns its full work. The right idea: it returns only a summary.
:::

::: key
**Remember.** A subagent runs in its own context window and returns only a summary.
:::

The source points to a dedicated course: Introduction to subagents.

### L10 · Skills

Video only. Content: Not in source.

Text in source: "Want to go deeper? Check out our dedicated course: Introduction to agent skills"

Related points in other lessons:

- L9: Skills can be preloaded into subagents. The entire skill loads into context there.
- L11: A Skill has a name and description in context. Claude loads the full contents only when it needs the Skill.

### L11 · MCP

::: doll
**Layer 1. The idea.** MCP connects Claude Code to outside tools and data sources.

**Layer 2. Why.** Much of your context lives outside the codebase. It sits in databases, productivity apps, or public repositories.

**Layer 3. How.** Add a server with the claude mcp add command. Check and disable servers with /mcp.

**Layer 4. Exam edge.** Know the three scopes. Local is only for you. Project uses a shared .mcp.json file.
:::

```mermaid
flowchart LR
  A[Run claude mcp add] --> B[Pick a scope]
  B --> C[Project scope uses .mcp.json file]
  C --> D[Team gets the same servers]
```

**Tools.** Tools let an agent do actions, not only return text. Examples from the source:

- A Linear MCP server brings in the details of your issues.
- A docs MCP server such as Context7 gives up-to-date docs for a dependency.

**Two server types.**

| Type | What it is for |
|---|---|
| HTTP | Remote services hosted by the provider and reached over the network |
| Stdio | Local processes that run on your machine |

**Three scopes.**

| Scope | Where it applies |
|---|---|
| Local | Only the current project, just for you |
| User | All your projects |
| Project | Uses a .mcp.json file you check into version control. Anyone on the codebase gets the same servers. |

**Context costs.** A connected MCP server adds its tool names and instructions to context. This happens even when you do not use it. Run /mcp and disable servers you do not use.

- If a CLI exists, such as gh for GitHub or aws for AWS, the CLI uses less context. It has no listing for each tool.
- Pair an MCP server with a Skill that teaches Claude how to use its tools.
- Tool search is on by default. The full definition of each MCP tool stays out of context until Claude needs it.

::: example
**Example.** Your team uses Linear. Add the Linear MCP server to bring in issue details.
:::

::: trap
**Watch out.** Using Local scope to share servers with the team. The right idea: Project scope uses a .mcp.json file that you check into version control.
:::

::: trap
**Watch out.** Thinking tool search is off. The right idea: the source says tool search is on by default.
:::

::: key
**Remember.** Add servers with claude mcp add. Use .mcp.json to share with your team. Disable unused servers.
:::

### L12 · Hooks

::: doll
**Layer 1. The idea.** Hooks run commands at set points in the lifecycle of Claude Code. They always run.

**Layer 2. Why.** A CLAUDE.md rule might not run every time. A hook makes the action happen every time, with no exceptions.

**Layer 3. How.** Set the event, an optional matcher, and a command in settings.json. The exit code decides if a tool call is blocked.

**Layer 4. Exam edge.** Only exit code 2 blocks the action. Other exit codes give an error, but nothing stops.
:::

**Why use hooks.** Common uses from the source:

```mermaid
mindmap
  root[Hook uses]
    Auto formatting after edits
    Log executed commands for compliance
    Block dangerous operations
    Notify you when Claude finishes
```

**Events.** Some of the most common events:

| Event | When it runs |
|---|---|
| PreToolUse | Before a tool call |
| PostToolUse | After a tool call completes |
| UserPromptSubmit | When you submit a prompt, before Claude processes it |
| Stop | When Claude finishes responding |
| Notification | When Claude sends a notification |

The source says Claude Code supports more events. See the hooks reference for the full list.

**Configure.** Edit settings.json directly. The /hooks command opens a read-only list of your configured hooks.

**Auto formatting example.** Set a PostToolUse hook with a matcher of `Edit|Write`. The command checks the file extension and runs the formatter. Examples: Prettier for TypeScript, gofmt for Go.

**Blocking with PreToolUse.** The hook gets the tool name and input as JSON on stdin.

```mermaid
flowchart LR
  A[Tool call] --> B[PreToolUse hook]
  B --> C[Exit 0 proceed]
  B --> D[Exit 2 block]
  B --> E[Other exit code]
  D --> F[Stderr goes to Claude]
  E --> G[Shown to you and nothing stops]
```

| Exit code | Result |
|---|---|
| 0 | Proceed normally |
| 2 | Block the action. The stderr message goes to Claude as feedback. |
| Any other code | A non-blocking error. It is shown to you. It does not stop anything. |

Uses for hard rules: block writes to a production config directory, block bash commands that contain rm -rf, or block commits to main.

**Share with the team.** Hooks in .claude/settings.json are project-level. Check them into your repo. Use the CLAUDE_PROJECT_DIR environment variable in commands to reference project scripts.

::: example
**Example.** A PostToolUse hook runs a formatter after each Edit or Write. The formatter runs every time, not only when Claude remembers.
:::

::: trap
**Watch out.** Putting a must-run step in a prompt or CLAUDE.md. The right idea: put it in a hook. Hooks always run.
:::

::: trap
**Watch out.** Thinking any non-zero exit code blocks. The right idea: only exit code 2 blocks the action.
:::

::: trap
**Watch out.** Using /hooks to change hooks. The right idea: /hooks is read-only. Edit settings.json directly.
:::

::: key
**Remember.** If something must happen every time, put it in a hook. Use exit code 2 to block.
:::

## Course quiz

### L13 · Course quiz

Quiz questions: Not in source (they load live).

The script in this lesson loads and submits the quiz. It holds no quiz questions or answers.

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Claude Code is only a chat window | It is an agentic coding tool. It reads files, runs commands, and searches the web. | L1 |
| Auto-accept asks for everything | It edits files and runs mkdir, mv, and rm without asking. Other commands still need approval. | L2 |
| Auto mode has no safety check | A background classifier checks most actions. | L2 |
| Plan mode edits source files | Plan mode does not edit source files. It makes a plan. | L2 |
| A new session always starts in one mode | The start mode depends on the version and settings. | L2 |
| Skipping permissions is a safe default | Be cautious. Free rein makes mistakes harder to catch. | L2 |
| Web works with any folder | Web is restricted to GitHub repositories. | L3 |
| Homebrew and winget update by themselves | They do not auto-update by default. | L3 |
| /clear keeps feature memory | /compact keeps memory. /clear removes everything. | L6 |
| /clear stores memory for later sessions | Put rules in CLAUDE.md for later sessions. | L6 |
| /diff works in any folder | /diff needs a git repository. | L7 |
| /code-review edits your files | It edits nothing unless you ask. | L7 |
| /code-review is the team GitHub product | Claude Code Review is a separate product. | L7 |
| CLAUDE.md rules always run | Hooks always run. CLAUDE.md rules are guidance. | L8, L12 |
| Local scope shares servers with the team | Project scope uses a .mcp.json file in version control. | L11 |
| Exit code 1 blocks the tool call | Only exit code 2 blocks the action. | L12 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Lessons in this course | 13 | Course header |
| Permission modes | Four: Manual, Auto-accept, Plan mode, Auto mode | L2 |
| Permission mode key | Shift + Tab | L2, L4 |
| Workflow steps | Explore, Plan, Code, Commit | L5 |
| Compaction command | /compact | L6 |
| Summary command | /context | L6 |
| Reset command | /clear | L6 |
| Review command | /code-review, with low or high | L7 |
| Piles for findings | Three: Fix now, Ask why, Leave it | L7 |
| Rewind keys | Esc twice on an empty prompt | L7 |
| Example stack in CLAUDE.md | Next.js 15 | L8 |
| Example indentation | 2-space indentation | L8 |
| Project memory file | CLAUDE.md, in the project root | L8 |
| Account types | Pro, Max, Ultra, Team, or Enterprise | L3 |
| Subagent folders | .claude/agents/ and ~/.claude/agents/ | L9 |
| Add an MCP server | claude mcp add | L11 |
| MCP scopes | Local, User, Project | L11 |
| Project MCP file | .mcp.json | L11 |
| Hook events in the table | Five | L12 |
| Hook file | settings.json | L12 |
| Block exit code | 2 | L12 |
| Proceed exit code | 0 | L12 |
| Project variable for hooks | CLAUDE_PROJECT_DIR | L12 |

## Self-test

1. What kind of tool is Claude Code?
2. Name the four permission modes.
3. Which mode edits files without asking, but still asks for other commands?
4. Which mode does not edit source files?
5. What are the four steps of the workflow?
6. Which command keeps a memory of the work?
7. Which command removes everything?
8. What does /context show?
9. Does /code-review edit files?
10. Where does the project CLAUDE.md file live?
11. Which MCP scope uses a .mcp.json file?
12. Which hook event runs before a tool call?
13. Which exit code blocks a tool call?
14. Where do you configure hooks?
15. What does /hooks do?

### Answers

1. An agentic coding tool. It reads code, edits files, runs commands, and searches the web.
2. Manual, Auto-accept, Plan mode, and Auto mode.
3. Auto-accept.
4. Plan mode.
5. Explore, Plan, Code, and Commit.
6. /compact.
7. /clear.
8. An overview of context size, the biggest categories, and a visual graphic.
9. No. It edits nothing unless you ask.
10. In the root directory of the project.
11. Project scope.
12. PreToolUse.
13. Exit code 2.
14. In settings.json.
15. It opens a read-only list of your configured hooks.

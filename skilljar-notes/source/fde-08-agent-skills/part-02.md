## Skill settings

Lesson 3. Frontmatter fields, safe pre-approval, and multi-file layout.

```mermaid
flowchart LR
  A[SKILL.md loads] --> B[Simple task]
  B --> C[No extra file is read]
  A --> D[Claude needs more detail]
  D --> E[Reads one reference file]
```

### L3 · Configuration and multi-file skills

::: doll
**Layer 1. The idea.** Frontmatter fields tune a skill. A folder layout keeps SKILL.md short.

**Layer 2. Why.** One very long file takes up much context. It is also hard to maintain. Splitting it fixes both problems.

**Layer 3. How.** The four main fields are in the table below. Supporting files go in folders. Claude reads them only when needed.

**Layer 4. Exam edge.** In Claude Code, every field is optional. Only description is recommended. allowed-tools does not limit Claude.
:::

Frontmatter fields:

| Field | In Claude Code | What it does |
|---|---|---|
| name | Optional. Defaults to the directory name. | Identifies the skill. Upload to Claude.ai or the Claude API requires it. |
| description | Recommended. | Tells Claude when to use the skill. Claude uses it for matching. |
| allowed-tools | Optional. | Pre-approves the listed tools while the skill is active. |
| model | Optional. | Specifies which Claude model to use for the skill. |

Upload limits for name: lowercase letters, numbers, and hyphens, up to 64 characters. Upload limit for description: 1,024 characters.

Other Claude Code fields: Not in source. The source says the frontmatter reference lists the rest.

Example frontmatter:

```yaml
---
name: codebase-onboarding
description: Helps new developers understand the system works.
allowed-tools: Read, Grep, Glob, Bash
model: sonnet
---
```

Writing a good description:
- Answer two questions. What does the skill do? When should Claude use it?
- If the skill does not trigger, add keywords that match how you ask.
- The language of the description matters, because Claude matches on it.

allowed-tools:
- It pre-approves the tools you list. Claude uses them without asking while the skill is active.
- The grant clears when you send your next message.
- Claude is not limited to those tools.
- Other tool calls still follow your normal permission settings.
- Bash on its own pre-approves shell commands in general. Narrow it, such as Bash(git status *).
- Without allowed-tools, nothing is pre-approved.

disallowed-tools is a separate field. It removes the listed tools from the set Claude can use.

Progressive disclosure:

| Folder | Holds |
|---|---|
| scripts/ | Executable code |
| references/ | Additional documentation |
| assets/ | Images, templates, or other data files |

```mermaid
flowchart LR
  A[Keep SKILL.md short] --> B[Link to supporting files]
  B --> C[Claude reads a file only when needed]
  C --> D[Smaller context window use]
```

Rules from the source:
- Keep SKILL.md under 500 lines. If longer, split it into reference files.
- Scripts run without loading their contents into context.
- Tell Claude to run a script, not to read it.
- Good script uses: environment validation, consistent data transformations, and tested operations.

::: example
**Example.** Claude reads architecture-guide.md only when someone asks about system design. Asking where to add a component does not load that file.
:::

::: key
**Remember.** Key takeaways from the source:
- In Claude Code, every frontmatter field is optional. Only description is recommended.
- A good description answers what the skill does and when to use it.
- allowed-tools pre-approves listed tools while the skill is active. It does not limit Claude to them.
- Progressive disclosure: keep SKILL.md under 500 lines and link to supporting files.
- Scripts run without loading their contents into context. Only output uses tokens.
:::

::: trap
**Watch out.** Tempting idea: allowed-tools limits Claude to the listed tools. Right idea: it only pre-approves them. Other tools keep normal permissions.
:::

::: trap
**Watch out.** Tempting idea: disallowed-tools is the same as allowed-tools. Right idea: disallowed-tools removes tools from the set Claude can use.
:::

::: trap
**Watch out.** Tempting idea: a script's contents fill the context window. Right idea: the script runs, and only its output uses tokens.
:::

## Skills and other features

Lesson 4. Where skills fit next to CLAUDE.md, subagents, hooks, and MCP servers.

```mermaid
flowchart LR
  A[Need a rule for every chat] --> B[Use CLAUDE.md]
  C[Need task knowledge on demand] --> D[Use a skill]
  E[Need a separate context] --> F[Use a subagent]
  G[Need an action on an event] --> H[Use a hook]
  I[Need an outside tool] --> J[Use an MCP server]
```

### L4 · Skills vs. other Claude Code features

::: doll
**Layer 1. The idea.** Claude Code has five customization tools. Each one solves a different problem.

**Layer 2. Why.** The wrong tool adds complexity. Skills are not the answer to everything.

**Layer 3. How.** Compare the five options in the table below. Use each tool for its own job. You can use several at once.

**Layer 4. Exam edge.** Skills add knowledge to the current conversation. Subagents work in a separate context. Hooks are event-driven. Skills are request-driven.
:::

| Feature | What it does | Best for |
|---|---|---|
| CLAUDE.md | Loads into every conversation | Always-on project standards |
| Skills | Load on demand when the request matches | Task-specific expertise |
| Subagents | Run in an isolated context when delegated | Delegated work with its own tools |
| Hooks | Fire on events, such as file saves or tool calls | Automatic actions on events |
| MCP servers | Provide external tools and integrations | Outside tools and data |

Use CLAUDE.md or a skill?

- CLAUDE.md is for project-wide standards that always apply.
- Example from source: TypeScript strict mode goes in CLAUDE.md.
- Skills are for task-specific expertise and detailed procedures.
- Skills are for knowledge that is only sometimes relevant.

Skills or subagents?

- Skills add knowledge to your current conversation.
- Subagents get a task, work on it alone, and return results.
- Use subagents to delegate, to use different tools, or to keep work isolated.
- Use skills to improve Claude's knowledge for the current task.

Skills or hooks?

- Hooks fire on events. For example, a linter runs on every file save.
- Skills activate based on what you ask.
- Use hooks for every-save actions and checks before certain tool calls.
- Use skills for knowledge that shapes how Claude handles requests.

::: example
**Example.** A typical setup from the source. CLAUDE.md holds always-on standards. Skills hold on-demand expertise. Hooks handle events. Subagents do delegated work. MCP servers provide tools.
:::

::: key
**Remember.** Key takeaways from the source:
- CLAUDE.md loads into every conversation. It suits always-on project standards.
- Skills load on demand. They suit task-specific expertise.
- Subagents run in isolated contexts. Skills add knowledge to the current conversation.
- Hooks are event-driven. Skills are request-driven.
- MCP servers provide external tools and integrations. Each feature has its own specialty.
:::

::: trap
**Watch out.** Tempting idea: a skill can run on every file save. Right idea: hooks fire on events like file saves. Skills are request-driven.
:::

::: trap
**Watch out.** Tempting idea: a subagent is just a skill with a new name. Right idea: a subagent runs in a separate context. A skill adds knowledge to the current one.
:::

::: trap
**Watch out.** Tempting idea: put every standard into a skill. Right idea: always-on project standards belong in CLAUDE.md.
:::

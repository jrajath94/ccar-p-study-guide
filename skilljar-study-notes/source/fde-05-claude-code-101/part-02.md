## Workflow

### L5 · The explore → plan → code → commit workflow

::: doll
**Layer 1. The idea.** Explore, plan, code, then commit. Four steps, in that order.

**Layer 2. Why.** Most people ask for code right away. That leads to more course-correcting later.

**Layer 3. How.** Explore and plan in Plan Mode. Code after you approve the plan. Commit after you test and review.

**Layer 4. Exam edge.** The plan step is the best place to course-correct. It happens before any code is written.
:::

```mermaid
flowchart LR
  A[Explore] --> B[Plan]
  B --> C[Code]
  C --> D[Commit]
```

**Explore and Plan.**

- Use Plan Mode. Press Shift + Tab until the status bar shows plan mode on.
- Claude reads files, runs some web searches, and gives you a plan.
- Review the plan. Ask Claude to revise specific areas if needed.
- You can also run the explore subagent without Plan Mode, for a general summary.

::: example
**Example.** Prompt: add WebP conversion to an image upload pipeline. Ask Claude to find where it fits, whether new dependencies are needed, and how to approach it.
:::

**Code.** After you approve the plan, Claude works through the list items. Your permission mode decides how often Claude asks you.

Tips for the coding phase:

| Tip | Why it helps |
|---|---|
| Define a success criteria | Claude needs to know what correct looks like |
| Add tools | Tools remove back and forth. Example: the Claude in Chrome extension to test a web UI |
| Include a test suite | Claude can check its work against tests. Make sure the tests are reliable. |

Quick tip: if Claude keeps running into the same issue, ask it to save the solution to its CLAUDE.md file.

**Commit.** Test the changes yourself first. Then run a subagent code reviewer. Then ask Claude for a commit message in your style.

```mermaid
flowchart LR
  A[You test the changes] --> B[Subagent reviews the code]
  B --> C[Claude writes commit message]
  C --> D[Push the code]
```

::: trap
**Watch out.** Asking the main session to review its own work. The right idea: a subagent gets a fresh view. It does not carry the bias of the main session.
:::

::: trap
**Watch out.** Thinking Plan Mode writes the code. The right idea: Plan Mode cannot edit files. Code comes after you approve the plan.
:::

::: key
**Remember.** Explore, Plan, Code, Commit.
- Explore gives Claude the context it needs.
- Plan creates a plan Claude uses to measure success.
- Code is the back and forth until the final outcome.
- Commit helps you review and push your code.
:::

### L6 · Context management

::: doll
**Layer 1. The idea.** Context is the working memory of Claude. Every file, command, and message uses space.

**Layer 2. Why.** The space is limited. When it fills up, Claude Code compacts the conversation. Compaction can lose details.

**Layer 3. How.** Use /compact to summarize, /clear to start fresh, and /context to check the size.

**Layer 4. Exam edge.** /compact keeps a memory of the work. /clear removes everything. Choose by whether you still need the history.
:::

```mermaid
flowchart LR
  A[Context fills up] --> B[Automatic compaction]
  B --> C[Details summarized]
  C --> D[Some details may be lost]
```

| Command | What it does | Use it when |
|---|---|---|
| /compact | Compacts everything up to that point. Keeps a memory of the work. | You are on one feature, near the limit, and must continue |
| /clear | Removes everything. Starts with no memory of the previous session. | You start a new feature and do not want old context to bias it |
| /context | Gives an overview of context size, the biggest categories, and a visual graphic | You want to see what uses space |

**Tips for saving context space.**

| Tip | What to do | Why |
|---|---|---|
| Be specific | Write clear prompts | A vague prompt costs more context in the long run |
| Manage MCP servers | Turn off servers you do not need | Each server still takes some space |
| Use subagents | Delegate tasks where you only need the answer | The subagent has its own context and returns a summary |

::: example
**Example.** You are near the limit while building one feature. Run /compact and keep going. Your feature memory stays.
:::

::: trap
**Watch out.** Using /clear to save memory for the next session. The right idea: put things to remember across sessions in your CLAUDE.md file.
:::

::: trap
**Watch out.** Using /clear to free space in the middle of a feature. The right idea: /compact keeps the memory of that feature.
:::

::: key
**Remember.** /compact summarizes and keeps memory. /clear starts fresh with no memory.
:::

### L7 · Code review

::: doll
**Layer 1. The idea.** Look at each change yourself. Then ask Claude for a review in a clean context.

**Layer 2. Why.** The session that wrote the code is not the best judge of it. A reviewer with no session history reads the change cold.

**Layer 3. How.** Read the diff with /diff. Run /code-review for a second opinion. Sort each finding into one of three piles.

**Layer 4. Exam edge.** /code-review edits nothing unless you ask. Look hardest at unrequested changes, weaker tests, and new packages.
:::

**Read the actual changes.** A diff is the before and after of a change. The /diff command opens an interactive viewer of your uncommitted changes. Use the up and down arrows to move between files. Press Enter to open one.

**Check these first.**

| Look for | Example from the source |
|---|---|
| Changes you did not ask for | A config value edited while Claude was in the file. A rewritten helper method you did not mention. |
| Tests that got weaker | Tests that were skipped, deleted, or loosened until they passed |
| New packages and hard-coded values | A dependency added for one function. A URL or key written straight into the code. |

**Git is needed.** /diff and /code-review read the git record of changes. If the project is not in git, ask Claude to set it up and make a first commit. On another version control system, ask Claude in plain words to review the files it touched.

**Undo a bad change.** Run /rewind, or press Esc twice on an empty prompt. Pick the prompt that produced the change. Choose Restore code and conversation.

Limit: files changed by shell commands, such as a package install, are not rolled back.

**Ask for a second opinion.** /code-review reviews the change in a clean context. It reports findings and edits nothing unless you ask. It can take seconds to a few minutes. It counts against your usage.

| Command | Result |
|---|---|
| /code-review low | Reports only the findings it is most confident about. Fewer false alarms. |
| /code-review high | Casts a wider net. May include findings it is less sure of. |

The level you type is remembered for later reviews until you type a different one.

**Sort each finding into one of three piles.**

```mermaid
flowchart LR
  A[Finding] --> B[Fix now]
  A --> C[Ask why]
  A --> D[Leave it]
```

- Fix now: a real problem that matters and must be fixed.
- Ask why: a finding you cannot verify, or one that seems off. Quote it back and ask Claude to check again.
- Leave it: a real but small problem. Batch these into one future session.

Ask for evidence with every fix. If a fix grows into a large change, run the review again.

**When it pays off.** Use a human review and a Claude review when:

- the change is bigger than you could hold in your head,
- it touches something sensitive or does something destructive, or
- you hand the work to a teammate.

A one-line change often needs only a quick look at the diff.

::: example
**Example.** Ask Claude: fix the first finding, then run the tests and show the output. Ask for evidence with the fix.
:::

::: trap
**Watch out.** Thinking Claude Code Review is the same as /code-review. The right idea: Claude Code Review is a separate team product. It posts findings on pull requests. This lesson does not need it.
:::

::: trap
**Watch out.** Expecting /diff to show changes in any folder. The right idea: /diff needs the project to be in a git repository.
:::

::: trap
**Watch out.** Thinking /rewind undoes everything. The right idea: shell command changes, such as a package install, are not rolled back.
:::

::: check
**Checkpoint.** Sort the four findings into fix now, ask why, or leave it.

**Answer.** Not in source.

**Why.** The four findings are not in the source text. The lesson gives only the three piles.
:::

::: key
**Remember.**
- Read the actual diff before you trust the summary.
- Get a second opinion with /code-review. It edits nothing unless asked.
- Treat each finding as fix now, ask why, or leave it. Ask for evidence with each fix.
:::

### L8 · The CLAUDE.md file

::: doll
**Layer 1. The idea.** CLAUDE.md is a Markdown file that gives Claude memory about your project.

**Layer 2. Why.** Without it, Claude starts fresh each session. It re-explores the codebase and may make wrong assumptions.

**Layer 3. How.** Put the file in the project root. Claude Code reads it at the start of each session. Its contents are appended to your prompt.

**Layer 4. Exam edge.** There are two levels. The project file is shared with the team. The user file is only for you.
:::

```mermaid
flowchart LR
  A[Session starts] --> B[Claude reads CLAUDE.md]
  B --> C[Contents added to your prompt]
  C --> D[Claude follows your rules]
```

**Example file.** The source shows this file.

```markdown
# Project

This is a Next.js 15 app using the App Router, Tailwind, and Drizzle ORM.

# Commands
- Dev server: `pnpm dev`
- Run tests: `pnpm test`
- Lint: `pnpm lint`

# Code Style
- Use 2-space indentation
- Prefer named exports
- All API routes go in app/api/
- Use server actions instead of API routes where possible
```

With this file, a request for a React component uses Tailwind and your conventions.

**Two levels of memory files.**

| File | Where it lives | Who it is for |
|---|---|---|
| Project-level CLAUDE.md | Root directory of your project | Shared with the team. Commit it to version control. |
| User-level CLAUDE.md | Your configuration folder | Just you, across all your projects |

**Tips.**

- Save corrections to memory. Ask Claude to save a rule you repeat, such as using server actions.
- Reference project docs with the @ symbol and a file path, such as @README.md.
- Start without a CLAUDE.md file. See where you keep correcting Claude. Then add only what is needed.
- Run /init to have Claude generate one.

::: example
**Example.** Ask Claude to save the rule to memory. The next time you open the project, it knows the rule.
:::

::: trap
**Watch out.** Thinking CLAUDE.md rules always run. The right idea: CLAUDE.md is guidance. Hooks always run. The source says Claude follows a CLAUDE.md rule most of the time, but sometimes it will not.
:::

::: trap
**Watch out.** Writing a long CLAUDE.md at the start. The right idea: start without one, then keep it compact and focused.
:::

::: key
**Remember.** Start with your stack, your preferences, and your commands. Build from there.
:::

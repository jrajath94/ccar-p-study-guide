# Claude Code in Action, part 02

::: meta
Course: Claude Code in Action · Path: Claude Forward Deployed Engineer · Lessons: 10 · Lessons in this file: L4 to L6 · Source: Skilljar course text file fde-claude-code-in-action.txt
:::

## Control and automation

```mermaid
flowchart LR
  A[Pick a permission mode] --> B[Add hooks for hard rules]
  B --> C[Run on a schedule]
  C --> D[Run in pull requests]
```

### L4 · Permission Modes

::: doll
**Layer 1. The idea.** A permission mode sets what Claude runs without stopping to ask you.

**Layer 2. Why.** Approving every action one prompt at a time is slow. A mode sets your trust level once.

**Layer 3. How.** There are six modes. Shift-tab cycles through manual, accept edits, plan, and auto. The status bar shows the current mode.

**Layer 4. Exam edge.** Auto checks intent, not correctness. Bypass permissions belongs only in isolated containers or VMs.
:::

| Mode | What runs without asking |
| --- | --- |
| Manual | Reads only, without prompting. Everything else asks first. |
| Accept edits | Reads, file edits, and common file system bash commands. For code you review after the fact. |
| Plan | Research and proposals, with no edits. Reads run freely. |
| Auto | Everything. A separate classifier model reviews most actions before they run. |
| Don't ask | File reads inside your working directories, and pre-approved tools. Anything that would prompt is auto-denied. |
| Bypass permissions | All checks skipped. Same as the dangerously-skip-permissions flag. |

**Shift-tab.** Cycles through manual, accept edits, plan, and auto. You do not need to memorize a command for each mode.

**Auto mode.** The classifier guards intent. It watches for moves that go beyond what you asked for.

```mermaid
flowchart TD
  A[Claude wants an action] --> B[Classifier checks intent]
  B --> C[Dangerous action blocked]
  B --> D[Everyday work runs]
```

| Auto blocks | Auto lets through |
| --- | --- |
| Production deploys and migrations | Local edits in your project |
| Force pushing, or piping downloaded code straight into a shell | Installing dependencies from your lock file |
| Sending sensitive data to external endpoints | Read-only requests |
| Irreversibly destroying files that existed before the session | Pushing to your own branch |

**Limit.** The classifier checks intent, not correctness. Broken code can pass, because broken is not dangerous. Pair auto mode with a stop hook that runs your tests.

**Don't ask for unattended runs.** Use it in CI pipelines, scheduled jobs, and overnight batches. Nobody is there to approve, so prompts get auto-denied and the pipeline keeps moving.

::: trap
**Watch out.** Thinking auto mode proves the code works. Right idea: the classifier checks intent only. A stop hook checks correctness after the run.
:::

::: key
**Remember.** Auto is the hands-off mode. Don't ask covers unattended pipelines. Bypass permissions belongs only inside isolated containers and VMs.
:::

::: example
**Example.** The source case: an auto-mode classifier lets broken authentication code through, because broken is not dangerous. A stop hook that runs tests catches it.
:::

::: check
**Checkpoint.** Which mode fits an unattended CI pipeline?

**Answer.** Don't ask.

**Why.** Don't ask auto-denies anything that would prompt, so the pipeline never hangs. Auto is wrong here. It is hands-off, but the source names Don't ask for runs with no human present.
:::

### L5 · Hooks

::: doll
**Layer 1. The idea.** A hook is fixed code that runs at a set point in Claude's loop.

**Layer 2. Why.** A CLAUDE.md line is a request. On a long run, usually is not enough. A hook makes the rule one Claude cannot skip.

**Layer 3. How.** Pick an event. Return a JSON decision or an exit code. PreToolUse can allow, deny, or ask. Exit code 2 blocks.

**Layer 4. Exam edge.** Exit code 1 does not block. Use exit code 2 to stop something.
:::

Claude Code fires around 30 hook events. A small handful covers most work.

| Event | When it fires |
| --- | --- |
| PreToolUse | Before a tool call. The enforcement primitive. |
| PostToolUse | After a successful tool call. Often auto-formatting or auto-lint. |
| Stop | When Claude wants to end its turn. You can refuse. |
| SubagentStop | When a sub-agent finishes. |
| PreCompact | Before compaction. |
| PostCompact | After compaction. |
| InstructionsLoaded | When a CLAUDE.md or rule file loads. |
| SessionStart | At the start of a session. Prepares the environment. |

**PreToolUse decisions.** Print JSON to standard out and exit 0.

| permissionDecision | Effect |
| --- | --- |
| allow | Let the call through |
| deny | Stop the call |
| ask | Hand it back to the user to decide |
| defer | Only for non-interactive -p runs where a calling process resumes the tool later |

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "...",
    "updatedInput": {
      "command": "..."
    }
  }
}
```

**updatedInput.** Rewrites the call instead of blocking it. It replaces the whole input object. Echo back every field you do not change.

**Exit codes.** Use these when a hook does not return JSON.

| Exit code | Result |
| --- | --- |
| 0 | Success. JSON on standard out is parsed. Plain text goes into context on SessionStart, UserPromptSubmit, and UserPromptExpansion. |
| 2 | Blocking error. Standard error goes back to Claude as context. |
| Any other, including 1 | Non-blocking. Standard error is logged. Claude carries on. |

```mermaid
flowchart TD
  A[Bash tool call requested] --> B[PreToolUse hook runs]
  B --> C[Secret found]
  C --> D[updatedInput swaps in placeholder]
  D --> E[Command runs without the secret]
```

**Redact, do not only block.** The source case: a command holds a live-looking key with the sk_live_ pattern. The hook swaps it for a placeholder before the command runs. The work still gets done.

**Keep state across compaction.** Use SessionStart with the compact matcher. It runs right after compaction. Its output goes back into context.

**Blocking limits.**
- Exit code 2 can block Stop. That tells Claude it is not done.
- PostToolUse fires after the tool already ran. Blocking there is too late to stop the call.
- Notification and SessionStart ignore blocking. SessionStart shows its standard error to you only.

::: trap
**Watch out.** Using exit code 1 to block a call. It feels like an error, but Claude runs the command anyway. Right idea: exit 2.
:::

::: trap
**Watch out.** Using PostCompact to re-inject context. Right idea: use SessionStart with the compact matcher, because that output reaches the conversation.
:::

::: key
**Remember.** Exit 0 is success. Exit 2 is a blocking error. Any other code is non-blocking.
:::

::: example
**Example.** A Bash PreToolUse hook spots sk_live_ in a command. It returns updatedInput with a placeholder. The command runs, and the secret never reaches it.
:::

::: check
**Checkpoint.** Which exit code blocks a tool call?

**Answer.** 2.

**Why.** Standard error from exit 2 goes back to Claude. Exit 1 looks like an error but does not block. Any other code is non-blocking too.
:::

### L6 · Scheduled tasks and headless

::: doll
**Layer 1. The idea.** Scheduled tasks run a saved prompt on a trigger. Headless mode runs Claude from your own scripts.

**Layer 2. Why.** Repeat work should not need a manual start every time. Pick the option that gives only as much control as the job needs.

**Layer 3. How.** A scheduled task bundles a prompt, a repo, connectors, and a trigger. Headless mode uses the -p flag. The Agent SDK embeds Claude Code in your app.

**Layer 4. Exam edge.** A recurring schedule runs at most hourly. Start with cloud scheduled tasks.
:::

```mermaid
flowchart LR
  A[Cloud scheduled tasks] --> B[Headless mode]
  B --> C[Agent SDK]
```

| Option | What it is |
| --- | --- |
| Cloud scheduled tasks | Runs on Anthropic's managed infrastructure. No script and no server. |
| Headless mode with -p | Runs as a one-shot command from your own pipeline. |
| --bare | Skips auto-discovery. Same setup on every CI machine. |
| Agent SDK | Embeds Claude Code in your own TypeScript or Python app. |

**Scheduled tasks.** Triggers can be a cron schedule, an HTTP POST to its API endpoint, or a GitHub event. Create one at claude.ai/code/routines, or run /schedule.

```
/schedule daily dependency audit at 9am
```

**Three limits.**
- Cloud scheduled tasks are a research preview.
- A recurring schedule runs at most hourly.
- Runs start from a fresh clone of your default branch. They push to a claude/ branch, unless your prompt names another branch.

**Branch rules.** Use branch protection rules or rulesets on GitHub to control where a run can push. A rule your access can bypass will not block the push.

**Headless mode.** The docs now call it non-interactive mode. -p is short for --print. It reads standard in and writes standard out.

```
claude -p "summarize the changes in this diff"
```

On its own, -p loads the same context as an interactive session. That includes hooks, skills, plugins, MCP servers, and CLAUDE.md. Add --bare to skip them.

**Structured output.** Pair a JSON schema with the JSON output format. The matching object lands in the structured_output field.

```
claude -p "Extract the exported function names from src/core/style.js" \
--output-format json \
--json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}' \
| jq '.structured_output.functions'
```

**Multi-step work.** Capture the session ID from the JSON output. Resume it later with full context.

```
claude --resume "$(jq -r .session_id /tmp/plan.json)"
```

**--bare for CI.** Skips auto-discovery of hooks, skills, plugins, MCP servers, and the CLAUDE.md file. You get the Bash, file read, and file edit tools. Pass in setup with --settings or --mcp-config. Bare mode does not use your subscription login, so set ANTHROPIC_API_KEY first.

**Agent SDK.** A library for TypeScript and Python. You pass a prompt and options, then iterate over the messages Claude streams back. Options include allowedTools, a system prompt, and a permission mode.

**Which one.** Start with cloud scheduled tasks. Drop down only when the job needs your environment or extra control.

::: trap
**Watch out.** Thinking a cloud scheduled task can run every minute. Right idea: a recurring schedule runs at most hourly. Use another tool for more frequent runs.
:::

::: trap
**Watch out.** Thinking a scheduled run pushes to your main branch. Right idea: it pushes to a claude/ branch, unless the prompt names another.
:::

::: key
**Remember.** The quick decision guide:
- Cloud scheduled tasks are the default for repeat work.
- Headless mode with -p is for when the job needs your pipeline.
- --bare is for when CI needs the same setup on every machine.
- The Agent SDK is for when the work belongs inside your own product.
:::

::: example
**Example.** Source command: /schedule daily dependency audit at 9am. It creates a scheduled task from inside Claude Code.
:::

::: check
**Checkpoint.** How often can a recurring cloud scheduled task run?

**Answer.** At most hourly.

**Why.** The source says a recurring schedule runs at most hourly. For more frequent runs, a cloud scheduled task is not the tool. Every minute is the wrong idea.
:::

## Exam traps

| Trap | Right idea | Lesson |
| --- | --- | --- |
| Auto mode proves the code works | Auto checks intent. A stop hook checks correctness | L4 |
| Bypass permissions is fine at work | Use it only in isolated containers or VMs | L4 |
| Exit code 1 blocks a tool call | Only exit code 2 blocks | L5 |
| PostToolUse stops the call before it runs | It fires after the tool ran | L5 |
| CLAUDE.md rules are always enforced | A hook enforces. A CLAUDE.md line requests | L5 |
| Scheduled tasks run every minute | A recurring schedule runs at most hourly | L6 |
| Scheduled runs push to the default branch | They push to a claude/ branch by default | L6 |
| --bare keeps hooks and CLAUDE.md | It skips auto-discovery of both | L6 |

## Numbers and names to memorize

| Item | Value | Lesson |
| --- | --- | --- |
| Permission modes | 6 | L4 |
| Shift-tab cycle | Manual, accept edits, plan, auto | L4 |
| Hook events | Around 30 | L5 |
| Exit code for blocking | 2 | L5 |
| Exit code 1 | Non-blocking | L5 |
| permissionDecision values | allow, deny, ask, defer | L5 |
| Recurring schedule limit | At most hourly | L6 |
| Scheduled branch | claude/ | L6 |
| Scheduled task page | claude.ai/code/routines | L6 |
| Structured output field | structured_output | L6 |

## Self-test

1. Which mode fits an unattended CI pipeline?
2. What does the auto mode classifier guard?
3. What does auto mode not check?
4. Which hook event can refuse to end a turn?
5. Which permissionDecision value hands a call to the user?
6. What does updatedInput replace?
7. Which exit code blocks a tool call?
8. What is the job of SessionStart with the compact matcher?
9. How often can a recurring cloud scheduled task run?
10. Where does a scheduled run push by default?
11. What does --bare skip?
12. What must you set before using --bare?

### Answers

1. Don't ask.
2. Whether an action goes beyond what you asked for.
3. Correctness. Broken code can pass.
4. Stop.
5. ask.
6. The whole input object. Echo back the fields you do not change.
7. 2.
8. It re-injects context after compaction.
9. At most hourly.
10. A claude/ branch, unless the prompt names another.
11. Hooks, skills, plugins, MCP servers, and the CLAUDE.md file.
12. ANTHROPIC_API_KEY.

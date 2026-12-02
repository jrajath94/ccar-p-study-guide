## Permissions and Verification

This section covers how much Claude may do alone. It also covers how to check the work after.

### L4 · Permission modes

::: doll
**Layer 1. The idea.** A permission mode sets what Claude may run without asking you first.

**Layer 2. Why.** Approving each action is slow. A mode sets the trust level for the job.

**Layer 3. How.** Six modes exist. Shift-tab cycles the everyday ones. The status bar shows the current mode.

**Layer 4. Exam edge.** Auto is the hands-off mode. Bypass permissions is only for an isolated container or VM. Do not ask is for runs with no one to approve.
:::

The six modes from the source:

| Mode | What runs freely | Note from the source |
|---|---|---|
| Manual | Reads only, without prompting | Everything else asks first. |
| Accept edits | Reads, file edits, and common file system bash commands | For code you review after the fact. |
| Plan | Reads, plus research and proposals | Edits nothing. With auto available, the classifier reviews exploration commands. |
| Auto | Accepts everything | A separate classifier model reviews most actions before they run. |
| Do not ask | File reads inside working directories and pre-approved tools | Anything that would prompt is auto-denied. |
| Bypass permissions | Skips all checks | Same as the dangerously-skip-permissions flag. Use only in an isolated container or VM. |

Shift-tab cycles through manual, accept edits, plan, and auto. You do not need to memorize a command for each mode.

```mermaid
flowchart TD
  A[Type of job] --> B[Hands on edits]
  A --> C[Hands off with a classifier]
  A --> D[Unattended CI job]
  A --> E[Isolated VM only]
  B --> F[Manual or accept edits]
  C --> G[Auto]
  D --> H[Mode for unattended runs]
  E --> I[Bypass permissions]
```

For unattended runs, the mode in the table is Do not ask.

#### How auto mode works

Auto runs on its own. A classifier reviews most actions first. The classifier guards intent. It watches for moves beyond what you asked for.

The classifier blocks:
- Production deploys and migrations.
- Force pushing, or piping downloaded code straight into a shell.
- Sending sensitive data to external endpoints.
- Irreversibly destroying files that existed before the session.

The classifier lets through:
- Local edits in your project.
- Installing dependencies from your lock file.
- Read-only requests.
- Pushing to your own branch.

::: trap
**Watch out.** "Auto mode checked it, so the code works." No. The classifier checks intent, not correctness. Broken code can pass.
:::

Pair auto mode with a stop hook that runs your tests. Auto guards intent during the run. The stop hook guards correctness after it.

The source says auto mode's guardrails are still changing. Check the docs for the current block and allow lists.

#### Do not ask, for unattended runs

Use Do not ask when no human can approve prompts. Examples from the source: CI pipelines, scheduled jobs, overnight batches.

- Claude still runs file reads inside your working directories.
- Claude still runs the tools you pre-approved.
- Anything that would prompt is auto-denied. The pipeline keeps moving.

::: trap
**Watch out.** Do not ask does not pause for approval. It denies. A pipeline will not hang on it.
:::

::: trap
**Watch out.** Bypass permissions is not a faster auto mode. It skips every check. Keep it inside a container or VM.
:::

::: key
**Remember.** Auto for hands-off work. Do not ask for unattended runs. Bypass only in an isolated container or VM.
:::

::: check
**Checkpoint.** Which mode auto-denies anything that would ask for approval?

**Answer.** Do not ask.

**Why.** The source says anything that would otherwise prompt gets auto-denied. Auto sends most actions to a classifier, not a denial. Plan edits nothing, so it is not the answer.
:::

### L5 · Trust it: Verifying unsupervised runs

::: doll
**Layer 1. The idea.** After an unattended run, check the work before you ship it.

**Layer 2. Why.** You did not watch the run. A tidy summary can hide a file you did not expect Claude to touch.

**Layer 3. How.** Read the diff. Run /code-review. Turn tests into a stop hook. Add a lint and type check hook. Get a cold second opinion.

**Layer 4. Exam edge.** The classifier never judges correctness. Your verification bar must match how unsupervised the run was.
:::

Rule from the source: verify in proportion to the rope you gave the run. The less you watched, the more you verify.

Keep unattended runs in auto mode. Do not use bypass permissions at work. Auto mode still flags dangerous actions. It does not check correctness.

```mermaid
flowchart LR
  A[Unattended run ends] --> B[Read the diff]
  B --> C[Run code review]
  C --> D[Stop hook runs tests]
  D --> E[Cold second opinion]
  E --> F[Ship or fix]
```

#### Start with the diff, not the summary

- Run /code-review to walk the changes and flag issues.
- Then read git diff yourself.
- Read the planned files first.
- Then look for anything outside the plan.

The trap is a tidy summary. The diff can show a file you did not expect to change. The summary will not show it.

#### Turn tests into a gate

Wire the checks as hooks, so Claude cannot skip them.
- A stop hook runs your tests. It refuses to end the turn on a failure.
- A post-tool-use hook lints and type checks after every edit.
- Exit 2 feeds the failure straight back to Claude. Claude reads it and fixes it.

The real gate is whether the tests passed. It also matters whether Claude ran them or only said it did.

#### Get a cold second opinion

Open a fresh session or sub-agent. Have it review the changed code. It has no memory of how the code was built. It has no stake in the approach. It can catch what the first run talked itself past.

#### Putting it together

Make the check as serious as the run was unsupervised.
- Read the diff yourself.
- Turn the tests into a hook that gates the turn.
- Verify headless runs by their JSON result and exit code.
- Get a cold second opinion on anything that matters.

::: trap
**Watch out.** "A clean write-up is proof of clean code." The source says no. Read the diff.
:::

::: key
**Remember.** Hooks run the tests every time. A reviewer with fresh eyes finds what the author rationalized away.
:::

::: check
**Checkpoint.** A post-tool-use hook fails a lint check. What exit code makes Claude fix it?

**Answer.** Exit 2.

**Why.** Exit 2 feeds the failure back to Claude, and Claude fixes it. Any other non-zero exit code only gets logged. The source says exit 1 does not block.
:::


# Agent Fleet Operations for Software Delivery

::: meta
Course: Agent Fleet Operations for Software Delivery · Path: Claude Certified Developer - Professional Prep Courses · Lessons: 8 · Source: Skilljar text file devpro-agent-fleet-operations-for-software-delivery.txt
:::

## In one minute
- One engineer can run several Claude sessions at once. Each one works in its own Git worktree.
- Give Claude a way to check its own work. Use tests, a build, or a screenshot.
- Claude reviews pull requests. Humans judge intent and risk.
- Start with the managed Code Review service. Use the GitHub Action for jobs that do more.
- Start repeat work with cloud scheduled tasks. Use headless mode when you need your own environment.
- Long sessions need a plan, steering, and worktrees.
- Governance sets who can build, share, and scale customizations.

## Course map

```markmap
# Agent Fleet Operations
## Running many sessions
### Parallel sessions and subagents
### Feedback loop checks work
## Pull requests and CI
### Claude reviews pull requests
### Code Review and GitHub Action
## Scheduled and long work
### Cloud scheduled tasks and headless
### Steering long sessions
## Governance and routines
### Governing customizations
### Recurring channel routines
```

## Running many sessions

### L1 · Parallel sessions and subagents

::: doll
**Layer 1. The idea.** Run several Claude sessions at once, each in its own worktree.

**Layer 2. Why.** Traditionally, one engineer works one task at a time. Builds, tests, and reviews take a large share of the week. Switching tasks while waiting is possible, but it is tiring. Parallel sessions let one engineer keep more tasks in flight.

**Layer 3. How.** A parallel session is a full Claude Code instance on its own task. A subagent is a scoped helper inside one session. It has its own context window and tool limits.

**Layer 4. Exam edge.** Parallel sessions know nothing about each other. The engineer steering them is the only thing they share. Subagents suit jobs that recur across tasks.
:::

| Topic | Traditional | AI-native |
|---|---|---|
| Work at once | One task at a time. | Several sessions, each on its own task in its own worktree. |
| Role of the engineer | Builds, tests, and reviews. | Orchestrating, then building and monitoring loops. |

Getting started:
- Prerequisites: a CLAUDE.md file, because all sessions read it. Also the feedback loop from L2.
- Infrastructure: a Git repository. Permission settings tuned so sessions do not wait on approval prompts for safe commands.

How to run it:
- Split the work into tasks that touch different files. Use the plan from plan mode to see what is independent.
- Tasks that share files run in one session, one after another.
- Give each parallel task its own worktree. Example: `claude --worktree feature-auth`.
- Start with two or three sessions. Add more only while review keeps up.
- Turn repeated jobs into subagents. Define them in `.claude/agents/`. Check them into Git.

Subagent examples from the source:

| Subagent | Job |
|---|---|
| Code simplifier | Strips needless complexity after the main agent finishes. |
| Verifier | Runs the app and checks behavior. |
| Researcher | Explores the codebase and reports back. It does not flood the main context. |

```mermaid
flowchart LR
  A[Split work by files] --> B[Give each task a worktree]
  B --> C[Run two or three sessions]
  C --> D[Add sessions only if review keeps up]
```

::: trap
**Watch out.** A subagent is not a second full session. It is a scoped helper inside one session. A parallel session is the full instance.
:::

::: key
**Remember.** Start with two or three sessions. A worktree stops sessions from colliding on files.
:::

::: example
**Example.** The source shows a `verifier.md` subagent file:

```markdown
---
name: verifier
description: Runs the app and checks the change works before the session reports done
tools: Bash, Read
---
Start the app with make run. Exercise the changed behavior and the two nearest neighboring flows. Report what you ran, what you saw, and any behavior that does not match plan.md. Do not fix anything. Report only.
```
:::

Governance: repo hooks and permission settings apply to all sessions. Each session is logged and tied to the engineer who ran it.

How to measure it:
- Leading indicator: concurrent sessions per engineer, while review quality holds. Counted from the OpenTelemetry export.
- Lagging indicator: changes merged per engineer per week, read with the rework rate from PR history.

::: check
**Checkpoint.** What isolates two parallel sessions from each other?

**Answer.** Each session gets its own Git worktree.

**Why.** A worktree is a separate checkout on its own branch. A shared folder is the wrong idea, because sessions would collide on files.
:::

### L2 · Give Claude a feedback loop

::: doll
**Layer 1. The idea.** Give Claude a way to check its own work before a person sees it.

**Layer 2. Why.** A late signal is slow. CI runs minutes later. A tester finds issues days later. Production shows them weeks later. With an agent writing code, a person must check all the output. That person becomes the bottleneck.

**Layer 3. How.** Wrap the check in one command, such as `make test` or `npm test`. The command exits non-zero on failure. Claude runs it until it passes. Then Claude reports the result.

**Layer 4. Exam edge.** The feedback loop runs through the whole task. A verifier subagent is different. It runs once, at the end, in a fresh context window. Its verdict is not colored by the assumptions that produced the code.
:::

Setup steps from the source:
- List each command in the Commands section of CLAUDE.md. Add an example of healthy output.
- State a target that can be measured. Example: "the endpoint returns 200 with the new field."
- Make verification part of "done." Put it in CLAUDE.md. Ask Claude to show the output.
- Give Claude a browser or screenshot tool for UI work. Two or three rounds of change is normal.

The CLAUDE.md verifying block in the source has three checks:

| Check | Command | Pass rule |
|---|---|---|
| Build | make build | Must finish with "Build succeeded" |
| Test | make test | All green. Never skip or delete a failing test. |
| Lint | make lint | Zero warnings |

Bug fixes follow a fixed order:

| Step | What to do |
|---|---|
| 1 | Ask Claude to reproduce the bug as a test. Run it. |
| 2 | Confirm the test fails for the reason you expect. |
| 3 | Commit that test. |
| 4 | Ask Claude to make it pass without editing the test. |

A hook can block edits to test files during a fix task. That stops the agent from weakening the check.

```mermaid
flowchart LR
  A[Claude changes code] --> B[Run the check]
  B --> C[Fix own mistakes]
  C --> B
  B --> D[Engineer sees passing output]
```

Governance: hooks can enforce verification where the organization wants it guaranteed. The evidence is the literal output Claude ran and pasted. It shows up in the session transcript and in the PR check run. The code owner approves.

How to measure it:
- Leading indicator: first-pass CI success rate for agent-written changes.
- Lagging indicator: review time per PR, and the change failure rate from an incident tracker.

::: trap
**Watch out.** A verifier subagent is the same thing as the feedback loop. It is not. The loop runs all task long. The verifier is one final check in a fresh context.
:::

::: key
**Remember.** Run the tests before reporting a task complete. Show the output.
:::

::: example
**Example.** The CLAUDE.md block says: run all three checks before reporting any task complete, and paste the output. If a test fails, fix the code, not the test.
:::

::: check
**Checkpoint.** A bug is fixed. What is the proof?

**Answer.** A test that existed before the fix, and that the agent could not rewrite.

**Why.** Claude saying it works is not proof. The source asks for the literal output of the check. A test written before the fix shows the bug is gone.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| A subagent is a second full session. | A subagent is a scoped helper inside one session. | L1 |
| Parallel sessions can edit the same files at once. | Tasks that share files run in one session, one after another. | L1 |
| A late CI signal is enough. | Give Claude a check it can run before a person sees the work. | L2 |
| A verifier subagent replaces the feedback loop. | The loop runs all task long. The verifier is one final check. | L2 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Sessions to start with | Two or three | L1 |
| Worktree example | `claude --worktree feature-auth` | L1 |
| Subagent folder | `.claude/agents/` | L1 |
| Build check | `make build`, must finish with "Build succeeded" | L2 |
| Test check | `make test`, all green | L2 |
| Lint check | `make lint`, zero warnings | L2 |

## Self-test

1. How many parallel sessions does the source suggest to start with?
2. What isolates parallel sessions on the same repo?
3. What is a subagent?
4. Where are subagent definitions kept?
5. Why does a feedback loop help the engineer?
6. What must a check command do on failure?
7. Where do the check commands go in CLAUDE.md?
8. What does a verifier subagent do, and what does it not do?
9. What is the first step in a bug fix?
10. What is the proof that a bug is gone?
11. What must "done" include for Claude?
12. Who sets up the feedback loop?

### Answers

1. Two or three.
2. Git worktrees.
3. A scoped helper inside one session, with its own context window and tool limits.
4. In `.claude/agents/`, checked into Git.
5. Claude checks its own work before a person sees it.
6. Exit non-zero.
7. In the Commands section, with an example of healthy output.
8. It runs the app and reports. It does not fix anything.
9. Ask Claude to reproduce the bug as a test, and confirm it fails.
10. A test that existed before the fix and that the agent could not rewrite.
11. Running the tests and showing the output.
12. The engineer running the session.

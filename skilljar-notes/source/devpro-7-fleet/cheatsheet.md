# Agent Fleet Operations for Software Delivery cheatsheet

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

## Running many sessions (L1, L2)

| Concept | What to pick or do | Trap |
|---|---|---|
| Parallel sessions | One worktree per task. Start with two or three. | Two tasks that share files run in parallel. |
| Subagent | Scoped helper in `.claude/agents/`. | A second full session. |
| Feedback loop | One command that exits non-zero on failure. | The verifier subagent is the same thing. |
| Bug fix | Failing test first. Commit it. Make it pass without editing it. | Editing the test. |
| Done | Run the checks and show the output. | Saying done with no output. |

## Pull requests and CI (L3, L4)

| Concept | What to pick or do | Trap |
|---|---|---|
| Claude PR review | REVIEW.md sets passes. A human code owner approves. | Findings approve or block the PR. |
| Managed Code Review | An Owner turns it on. It posts findings only. | It pushes fixes for you. |
| GitHub Action | Run /install-github-app. Tune with claude_args. | A scheduled run posts a comment on its own. |
| Fix check | Run /code-review from the terminal. | Expecting Code Review to fix the code. |

## Scheduled and long work (L5, L6)

| Concept | What to pick or do | Trap |
|---|---|---|
| Cloud scheduled task | Default for repeat work. Nothing to host. | Running more often than hourly. |
| Headless -p | Scripts and pipes. Add --json-schema for structured output. | Thinking -p skips CLAUDE.md. |
| --bare | Same setup on every CI machine. Set ANTHROPIC_API_KEY. | Expecting it to use your subscription login. |
| Agent SDK | Work inside your own product. | Starting here for simple repeat work. |
| Plan mode | Scope the work first. Read the plan. | Skimming the plan. |
| Compact | Add instructions after /compact. | Running /compact alone. |
| Rewind | Double tap escape on an empty prompt. | Choosing Restore code when you need the chat rolled back. |
| Goal | A checkable condition in the output. | A vague "done". |
| Loop | Polls a CI run or deploy. | Expecting a fixed loop to stop by itself early. |

## Governance and routines (L7, L8)

| Concept | What to pick or do | Trap |
|---|---|---|
| Posture | Open build reviewed spread, Centralized, or Fully open. | One posture fits every group. |
| Skill sharing | On by default unless the organization set a preference. | Skills run with code execution off. |
| Publishing | Off, Requires review, or Open. | A stricter setting removes old skills. |
| Public projects | Turning it off makes public projects private. | They come back when you turn it on. |
| Routine | One setup message with read, look, post, and when. | It stops when the setup person leaves. |
| Quiet routine | It posts nothing when nothing needs attention. | A quiet day means it failed. |

## Decision rules

1. If you run several tasks, then start two or three sessions, each in its own worktree.
2. If tasks share files, then run them in one session, one after another.
3. If a job repeats across tasks, then make it a subagent in `.claude/agents/`.
4. If you fix a bug, then write the failing test first and commit it.
5. If Claude says it is done, then ask for the test output.
6. If you want automatic review on each PR, then use managed Code Review.
7. If Code Review posts findings, then fix the code and push it yourself.
8. If you want a fix checked before you push, then run /code-review from your terminal.
9. If Nit volume is high, then cap Nits in REVIEW.md.
10. If a PR needs approval, then a human code owner approves through branch protection.
11. If review flags the same mistake twice, then add the correction to CLAUDE.md.
12. If Claude must act in CI, not only comment, then use the GitHub Action.
13. If a job repeats on a schedule, then start with a cloud scheduled task.
14. If you need your own environment or pipeline, then use headless mode with -p.
15. If you need structured output, then use --output-format json with --json-schema.
16. If CI needs the same setup on every machine, then use --bare and set ANTHROPIC_API_KEY first.
17. If the work belongs inside your own product, then use the Agent SDK.
18. If a long task needs direction, then scope it in plan mode first.
19. If you run /compact, then add instructions after the command.
20. If Claude drifts, then use the rewind menu.
21. If you can describe done, then set a goal with a checkable condition.
22. If you need to poll a CI run or deploy, then use loop.
23. If each worktree needs git-ignored files, then list them in .worktreeinclude.
24. If members should build freely with a review gate, then choose Open build, reviewed spread.
25. If a group must approve before sharing, then use approve-first for that group.

## Checkpoint answers

| Lesson | Question in 10 words | Answer |
|---|---|---|
| L1 | What isolates two parallel sessions from each other? | Each session gets its own Git worktree. |
| L2 | A bug is fixed. What is the proof? | A test that existed before the fix, which the agent could not rewrite. |
| L3 | Who approves a PR that Claude reviewed? | A human code owner, through branch protection. |
| L4 | Want automatic review on each PR. Which path? | The managed Code Review service. |
| L5 | CI needs the same Claude setup everywhere. Which flag? | --bare. |
| L6 | Which goal condition can the evaluator check? | All tests in src/billing pass, and the type checker reports zero errors. |
| L7 | Which Pluto group runs approve-first? | Payments & Trust. |
| L8 | A routine posted nothing today. What does it mean? | Nothing needed attention. |

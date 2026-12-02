# Claude Code in Action

::: meta
Course: Claude Code in Action · Path: Claude Forward Deployed Engineer · Lessons: 10 · Source: Skilljar course text file fde-claude-code-in-action.txt
:::

## In one minute
- Long tasks need two habits. Scope first. Then steer while Claude runs.
- CLAUDE.md is guidance, not enforced config. Keep it short and specific.
- Hard rules belong in hooks. A PreToolUse hook can block an action before it runs.
- Verification skills check the work every run. No one has to remember to ask.
- Permission modes set what runs without a prompt. Auto mode uses a classifier for intent.
- Start with cloud scheduled tasks. Headless mode and the Agent SDK give more control.
- Read the diff and gate tests with hooks. Read a plugin before you install it.

## Course map

```markmap
# Claude Code in Action
## Long sessions and rules
### Plan mode and steering
### CLAUDE.md stays lean
### Verification skills
## Control and automation
### Permission modes
### Hooks enforce rules
### Scheduled tasks and headless
### GitHub Actions and Code Review
## Trust and sharing
### Verify unattended runs
### Plugins
### Course quiz
```

## Long sessions and rules

```mermaid
flowchart LR
  A[Scope with plan mode] --> B[Read the plan]
  B --> C[Steer while Claude works]
  C --> D[Compact or rewind]
  D --> E[Set a goal or loop]
```

### L1 · Steering Long Sessions

::: doll
**Layer 1. The idea.** Scope long Claude Code work first, then steer it while it runs.

**Layer 2. Why.** Long tasks take hours. The more you steer, the longer they drag on. Good planning cuts surprises.

**Layer 3. How.** Use plan mode, compact, rewind, goal, loop, and worktrees. Each one is a steering tool.

**Layer 4. Exam edge.** Plan mode does not edit source files. Goal and loop suit less hands-on work.
:::

**Plan mode.** Claude researches and proposes changes without editing source files. Read the plan. Do not skim it. Ask Claude to add anything missing.

**Compact.** Compact summarizes the conversation, uses the summary as new context, and deletes old messages. Add instructions after the command to shape the summary.

```
/compact Focus on the --version flag implementation
```

**Rewind.** Every user prompt creates a checkpoint. Double tap escape on an empty prompt to open the menu.

| Option | What it does |
| --- | --- |
| Restore code and conversation | Rolls back both together |
| Restore conversation | Rolls back just the chat |
| Restore code | Rolls back just the files |
| Summarize from here | Summarizes everything after the checkpoint |
| Summarize up to here | Summarizes everything before the checkpoint |

**Goal.** Goal sets a completion condition. Claude keeps working across turns until a fast evaluator confirms it. The evaluator reads only the transcript.

```
/goal all tests in src/billing pass, and the type checker reports zero errors
/goal clear
```

**Loop.** Loop runs a prompt on an interval between turns. Use it to poll something external, like a CI run or a deploy.

| Loop type | How it stops |
| --- | --- |
| Self-paced | Press escape while it waits for its next run |
| Fixed interval | Runs until you ask Claude to cancel, or seven days pass |

**Worktrees.** Each agent gets its own independent file tree. They cannot clobber each other's changes. A clean worktree is removed when its session exits. A .worktreeinclude file at the repo root lists git-ignored files to copy into each worktree.

::: trap
**Watch out.** Running /compact with no words after it. The summary may drop what matters. Right idea: add instructions after the command.
:::

::: key
**Remember.** The recap from this lesson:
- Scope your work first, then steer.
- Direct your compaction so the summary keeps what matters.
- Use the rewind menu to course correct when Claude drifts.
- Set a goal when you can describe "done" better than the steps.
- Run parallel work in worktrees.
:::

::: example
**Example.** The goal condition in the code block above. Clear it with /goal clear.
:::

::: check
**Checkpoint.** Which rewind option rolls back both code and chat?

**Answer.** Restore code and conversation.

**Why.** Restore conversation rolls back only the chat. Restore code rolls back only the files. Summarize from here does not roll back anything.
:::

### L2 · A CLAUDE.md That Follows

::: doll
**Layer 1. The idea.** CLAUDE.md is guidance. Keep it short, specific, and easy to check.

**Layer 2. Why.** Rules pile up over time. Every line competes with every other line for attention. The longer the file, the less reliably Claude follows one rule.

**Layer 3. How.** Move hard rules to hooks. Keep softer conventions in CLAUDE.md, in the right location. Use imports to organize. Write specific rules and name the replacement.

**Layer 4. Exam edge.** Imports do not reduce context. Everything still loads at launch.
:::

**Hard rule or guidance.** A hook is code that runs before Claude takes an action. It can block the action. A CLAUDE.md line is only a request.

**Four locations.** Claude loads all four together at launch. Nothing gets dropped. They stack.

| Location | What it is for |
| --- | --- |
| Managed policy | Org-level file your platform team controls. Always in play. |
| User | Your personal preferences. They follow you across every project on your machine. |
| Project | Shared with your team. Checked into the repo. |
| Local | Ignored by git. Your personal notes for one repository only. |

**Imports.** Split a long file with the path-to-file import syntax.

```
@.claude/conventions/code-style.md
@.claude/conventions/testing.md
@.claude/conventions/workflow.md
```

Imports expand inline at launch. They help you organize. They do not shrink the load.

**Phrasing.** A rule sticks when it is specific and checkable. Name the replacement. Do not ban without a replacement.

| Weak | Strong |
| --- | --- |
| Follow best practices for API routes. | Put new API routes in src/api/handlers, one per file. |
| Avoid default exports. Then what? | Use named exports, not default exports. |

**Emphasis is a budget.** Words like IMPORTANT and YOU MUST raise priority only relative to quieter rules. Spend emphasis on two or three rules that hurt most when broken.

::: trap
**Watch out.** Putting a hard rule in CLAUDE.md and trusting it. Right idea: move it to a pre-tool-use hook, which can block the action.
:::

::: key
**Remember.** The bottom line from this lesson:
- Move hard rules to hooks, where they are enforced.
- Organize long files with imports. Imports do not reduce context.
- Make every rule specific and checkable, and name the replacement.
- Spend your emphasis budget on the few rules that matter most.
- Keep revising the file whenever Claude gets something wrong.
:::

::: example
**Example.** Weak rule: "Follow best practices for API routes." Strong rule: "Put new API routes in src/api/handlers, one per file."
:::

::: check
**Checkpoint.** Where does a rule that must never be broken belong?

**Answer.** In a hook.

**Why.** CLAUDE.md is guidance that Claude usually follows. A hook is code that runs and can block the action. CLAUDE.md is the top wrong choice because it only asks.
:::

### L3 · Verification Skills

::: doll
**Layer 1. The idea.** A verification skill checks Claude's work every time, without a reminder.

**Layer 2. Why.** Checking depends on you remembering. Skip it once and bad code slips through.

**Layer 3. How.** A skill is a folder with a SKILL.md file. Its description triggers it. It runs the tests, reads the diff, checks no test was weakened, and reports pass or fail.

**Layer 4. Exam edge.** A green test run is not the whole check. Reading the diff is also part of it.
:::

```mermaid
flowchart LR
  A[Refactor finishes] --> B[Skill fires]
  B --> C[Run test suite]
  C --> D[Read the diff]
  D --> E[Check no test weakened]
  E --> F[Report pass or fail with evidence]
```

**Skill folder.** The folder can hold more than instructions. Keep SKILL.md lean.

- reference.md holds detailed material. Claude reads it only when it needs that depth.
- Scripts, like a check.sh, run without loading their contents into context.

**Rule of thumb.** If you have typed the same multi-step instruction twice, that is a skill. Check the skill into .claude/skills so the whole team gets it.

**Which surface owns which rule.**

| Surface | What it owns |
| --- | --- |
| CLAUDE.md | Conventions that apply all the time, like naming and file locations |
| Skill | Procedures and reference for one kind of task |
| Hook | Rules Claude must not be able to skip |

::: trap
**Watch out.** Putting the long explanations and scripts inside SKILL.md. Right idea: keep SKILL.md lean and push depth into side files.
:::

::: key
**Remember.** A skill is a folder with a SKILL.md. Only the descriptions load until a skill is needed.
:::

::: check
**Checkpoint.** What must a verification skill check beyond a green test run?

**Answer.** That no test was weakened. It also reads the diff.

**Why.** A test can be loosened so it passes no matter what. Reading the diff catches that. A green run alone is the wrong bar.
:::

## Exam traps

| Trap | Right idea | Lesson |
| --- | --- | --- |
| Running /compact with no instructions | Add what the summary must keep, after the command | L1 |
| Goal ends when Claude says it is finished | The evaluator confirms the condition. Claude keeps going | L1 |
| A fixed loop runs forever | It stops when you cancel, or after seven days | L1 |
| Parallel agents in one folder are fine | Use worktrees. Each agent gets its own file tree | L1 |
| Hard rules in CLAUDE.md are enforced | CLAUDE.md is guidance. Use a hook to block | L2 |
| Imports reduce what Claude reads | Imports expand at launch. They organize only | L2 |
| Shouting IMPORTANT on every rule | Emphasis is a budget. Spend it on two or three rules | L2 |
| A green test run is enough | Also read the diff and check no test was weakened | L3 |
| A long SKILL.md is best | Keep SKILL.md lean. Push depth into side files | L3 |

## Numbers and names to memorize

| Item | Value | Lesson |
| --- | --- | --- |
| Plan mode | Does not edit source files | L1 |
| Open the rewind menu | Double tap escape on an empty prompt | L1 |
| Rewind menu options | 5 | L1 |
| Fixed loop stops after | Cancel, or seven days | L1 |
| Worktree file to copy git-ignored files | .worktreeinclude | L1 |
| CLAUDE.md locations | 4: Managed policy, User, Project, Local | L2 |
| Skill main file | SKILL.md | L3 |
| Skill side file example | reference.md | L3 |
| Skill folder for team sharing | .claude/skills | L3 |

## Self-test

1. What are the two habits for long sessions?
2. What does plan mode not do?
3. What must you add after /compact?
4. Which key opens the rewind menu?
5. What does Restore code do?
6. Who decides when a goal is done?
7. How does a self-paced loop stop while it waits?
8. What does each worktree get?
9. Where do hard rules belong?
10. What are the four CLAUDE.md locations?
11. Do imports reduce what Claude reads?
12. What does too much emphasis do?
13. What must a verification skill check besides test results?
14. Which surface owns conventions that apply all the time?
15. When should a repeated multi-step instruction become a skill?

### Answers

1. Scope the work first. Then steer while it runs.
2. Edit source files.
3. Instructions that say what the summary must keep.
4. Escape, double tapped on an empty prompt.
5. It rolls back the files only.
6. The fast evaluator, after it confirms the condition.
7. Press escape.
8. Its own independent file tree.
9. In a hook.
10. Managed policy, User, Project, and Local.
11. No. Everything still loads at launch.
12. Quieter rules stop standing out, so the emphasis means nothing.
13. That no test was weakened. It also reads the diff.
14. CLAUDE.md.
15. When you have typed the same multi-step instruction twice.

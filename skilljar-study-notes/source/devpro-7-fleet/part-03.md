# Agent Fleet Operations for Software Delivery (part 3 of 3)

## Scheduled and long work

### L6 · Steering long sessions

::: doll
**Layer 1. The idea.** Scope the work first. Then steer Claude while it runs.

**Layer 2. Why.** Long tasks run for hours. More steering is needed as they go on. A thorough plan means fewer surprises. Fixing a plan is faster than letting Claude run and cleaning up the mess.

**Layer 3. How.** Use plan mode first. Steer with compact, rewind, goal, loop, and worktrees. Each tool fixes a different problem.

**Layer 4. Exam edge.** The evaluator of a goal only reads the transcript. So the condition must be checkable from the output of Claude. Compact with no instructions can drop what matters.
:::

Tools for long sessions:

| Tool | What it does | Watch out |
|---|---|---|
| Plan mode | Claude researches and plans. It does not edit source files. | Read the plan. Do not skim it. |
| Compact | Summarizes the chat and replaces old messages with the summary. | Add instructions after the command. |
| Rewind | Returns to your last checkpoint. | Each user prompt creates a checkpoint. |
| Goal | Keeps Claude working until a fast evaluator confirms the condition. | The evaluator reads only the transcript. |
| Loop | Runs a prompt on an interval between turns, fixed or self-paced. | A fixed loop runs until cancelled or seven days pass. |
| Worktrees | Gives each agent its own file tree. | Add a .worktreeinclude file for git-ignored files that each worktree needs. |

Rewind menu options from the source:

| Option | Effect |
|---|---|
| Restore code and conversation | Rolls back both together |
| Restore conversation | Rolls back just the chat |
| Restore code | Rolls back just the files |
| Summarize from here | Summarizes everything after the checkpoint |
| Summarize up to here | Summarizes everything before the checkpoint |

```mermaid
flowchart LR
  A[Scope with plan mode] --> B[Read the plan]
  B --> C[Set a goal]
  C --> D[Steer with compact or rewind]
```

How to use each tool:
- Compact: type /compact with instructions. Example: /compact Focus on the --version flag implementation.
- Rewind: double tap escape on an empty prompt to open the menu.
- Goal: /goal all tests in src/billing pass, and the type checker reports zero errors. Run /goal clear to cancel.
- Loop: press escape to stop a self-paced loop while it waits. Use loop to poll something external, like a CI run or a deploy.
- Worktrees: when a session exits, a clean worktree is removed automatically.

::: trap
**Watch out.** Running /compact alone is risky. Something important can drop from the summary, and Claude drifts. Add instructions after the command.
:::

::: trap
**Watch out.** A goal can check anything. It cannot. The evaluator reads only the transcript, so the condition must show up in the output.
:::

::: key
**Remember.** Scope your work first, then steer. Direct your compaction. Use the rewind menu to correct drift. Set a goal when you can describe done. Run parallel work in worktrees.
:::

::: example
**Example.** A working goal condition from the source: all tests in src/billing pass, and the type checker reports zero errors.
:::

::: check
**Checkpoint.** Which goal condition can the evaluator check?

**Answer.** All tests in src/billing pass, and the type checker reports zero errors.

**Why.** The evaluator reads only the transcript. Test results and checker output appear there. A vague claim that the code is clean cannot be confirmed from the output.
:::

## Governance and routines

### L7 · Governing customizations

Estimated time: 11 minutes.

::: doll
**Layer 1. The idea.** Governance decides who can create, share, and use customizations.

**Layer 2. Why.** Shared skills spread good work. Ungoverned sharing causes sprawl. The source lists near-duplicate skills, untested workflows, and sensitive data shared organization-wide.

**Layer 3. How.** Three questions set the rules. What can a customization do when it runs? Who can create and use it? How does it move to everyone else? Four distribution controls answer the third question.

**Layer 4. Exam edge.** Loosening is free. Tightening needs care. A stricter Publishing setting does not remove skills already published.
:::

Three customization types from the source:
- Skills and plugins. A skill is a folder of instructions, scripts, and resources. A plugin bundles skills with connectors and sub-agents.
- Projects. A project is a workspace with its own context and files.
- Organization instructions. Always-on guidance for members' conversations.

Three governance questions:
- What can customizations do when they run?
- Who can create them, and who can use them?
- How do they move from the builder to everyone else?

Settings named in the source:
- Cloud code execution and file creation. Some consoles show it as Code execution and file creation.
- Skills. Members cannot use a skill until this is on.
- Public projects. Sharing setting for projects.
- Organization instructions. The always-on guidance.

A skill runs only when the capability it needs is on. Check the capability and the skills that need it together. Skills require code execution.

Three postures from the source:

| Posture | When to choose it | Settings |
|---|---|---|
| Open build, reviewed spread | Members build freely. A CoE or champions group vets what spreads. | Skill sharing on. Publishing set to Requires review. |
| Centralized | A staffed central team builds and vets everything. | Skill sharing off. Publishing set to Off. Owner provisioning only. |
| Fully open | A small or high-trust organization. Formal review would slow people. | All sharing on. Publishing set to Open. |

Four distribution controls:

| Control | What it does | Default or note |
|---|---|---|
| Owner provisioning | An Owner uploads a skill. It reaches the skills list of every member. | Enabled by default. Members can toggle it off for themselves. |
| Skill sharing | Members share a skill or plugin with specific colleagues. Colleagues can use it, not edit it. | On by default unless the organization set a skills preference. |
| Share with groups | Members share with a whole group that has "Share resources with this group" on. | Off by default. |
| Publishing | Members submit to the organization library. Values: Off, Requires review, Open. | A default applies. It is not the same for every organization. |

Publishing rules from the source:
- Off: members cannot submit. Owners can still add skills for the whole organization.
- Requires review: each submission and each later version waits for an Owner or a "Can manage" Libraries role. No one approves their own.
- Open: submissions can publish without review.

```mermaid
flowchart LR
  A[Member builds a skill] --> B[Member submits to library]
  B --> C[Reviewer approves]
  C --> D[Skill reaches the organization]
```

Pluto example from the source. Pluto runs a split posture. Most groups build freely and share within their group. Anything headed beyond the group goes through a named reviewer. Payments & Trust runs approve-first. Nothing built there is shared until approved.

Pluto organization instructions, as the source writes them:

"You are assisting Pluto, a fintech with five business units: Retail, B2B, Payments & Trust, Platform, and Ops. Customer-facing writing is plain and short, in Pluto's house style."

Changing the posture later:
- Most posture settings are freely reversible.
- Turning off Public projects makes public projects private. They stay private if you turn it back on.
- A stricter Publishing setting leaves published skills in the library. Owners must remove the ones that no longer meet the rule.

Where the settings live. The source points to these topics, all in Organization settings:

| Topic | What it covers |
|---|---|
| What are skills? | What a skill is and does, from the member side |
| Provision and manage skills for your organization | Creating, enabling, and governing skills |
| What are projects? | What a project holds |
| Manage project visibility and sharing | Project sharing settings |
| Control project sharing for your organization | Turning Share projects or Public projects off, by role |
| Set organization instructions | Where instructions live, who sets them, the character limit |
| Claude Enterprise consumption guide | The standing guidance section |
| Scaling workflows with Claude Cowork at your organization | Scaled sharing in practice |

::: trap
**Watch out.** Turning on skills is enough. It is not. Skills also need code execution on. Without it the skill is not available.
:::

::: trap
**Watch out.** A stricter Publishing setting removes old skills. It does not. Owners must remove skills that no longer meet the rule.
:::

::: key
**Remember.** Loosening is free. Tightening needs care. Turning off Public projects reaches what already exists.
:::

::: example
**Example.** Payments & Trust in the Pluto case is approve-first. Nothing built there is shared until it is approved.
:::

::: check
**Checkpoint.** Which Pluto group runs approve-first?

**Answer.** Payments & Trust.

**Why.** Nothing built there is shared until approved. Most other Pluto groups build freely and share within their group, so they are the wrong answer.
:::

::: check
**Checkpoint.** The lesson activity asks you to check your posture. Which three questions come first?

**Answer.** Not in source.

**Why.** The source lists three questions about your company, your reviewer, and your organization instructions. The answers depend on your own company. The source says to record them in the work-along companion, section Lesson 8.
:::

Work-along companion files: the source lists a Word and a PDF version of the rollout plan. The contents of those files are Not in source.

### L8 · Put recurring work on a schedule

Estimated time: 10 minutes.

::: doll
**Layer 1. The idea.** Claude runs recurring work in a channel on a schedule you set once.

**Layer 2. Why.** Asking Claude for the same task every week wastes time. A routine runs on its own. Claude can keep watch in channels that nobody has time to check.

**Layer 3. How.** Write one message. Say what to read, what to look for, what to post, and when. Reply in the thread of the first post to shape it.

**Layer 4. Exam edge.** Routines belong to the channel. Anyone in the channel can list, change, pause, or stop one. A routine that finds nothing to report posts nothing.
:::

What you will learn in this lesson: set up a routine in one message with day, time, and format. Shape a routine by replying to its first post. List, change, pause, or stop routines in a channel.

Types of routines:

| Type | What it does |
|---|---|
| Weekly or daily reports | A status digest, a summary of decisions, a list of what is blocked or waiting |
| Continuous monitoring | Watches a channel or repository for specific changes and posts an alert or summary |
| Regular checks | Reviews what is pending, flags anything overdue or at risk |

The setup message in the source, in plain words:

- Every weekday at 9am, Claude compares the onboarding tracker with what the channel said yesterday.
- It posts only what needs attention. That means two kinds of item. Anything overdue. Anything the thread says has slipped, while the tracker still shows it on time.
- It names the owner, links the message, and suggests a next step.
- If nothing needs attention, it posts nothing.

```mermaid
flowchart LR
  A[Post one setup message] --> B[Routine runs on schedule]
  B --> C[Needs attention]
  C --> D[Post result in channel]
  C --> E[Post nothing]
```

Managing routines:

| Action | How |
|---|---|
| List | Ask @Claude what routines do you have set up in this channel? Or send @Claude !scheduled. |
| Change or pause | Describe the change. Example: "pause the Monday digest until I say I am back." |
| Stop | Name the routine. Example: "stop the Friday status." |

Feedback on the first post: reply in its thread with what you want different. Claude reads the feedback and applies it to every later run.

::: trap
**Watch out.** A quiet day means the routine is broken. It does not. On a quiet day the routine posts nothing by design.
:::

::: trap
**Watch out.** A routine stops when its setup person leaves the channel. It does not. It keeps running. Anyone in the channel can pause or stop it.
:::

::: key
**Remember.** Work that recurs can run without anyone asking.
:::

::: example
**Example.** The practice in the source: pick one small weekly task. Send one message. Say what to read, what to post, when, the format, and what to do when there is nothing to report.
:::

::: check
**Checkpoint.** A routine posted nothing today. What does that mean?

**Answer.** Nothing needed attention.

**Why.** The setup message says to post nothing when nothing needs attention. A post from the routine always means something needs a look.
:::

::: check
**Checkpoint.** Practice: put one small task on a schedule. When is it done?

**Answer.** The routine list shows what you meant, and the thread of the first post has your change.

**Why.** The source lists these two checks as the done condition. The practice is in your workspace and takes about 5 minutes.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Use /compact with no instructions. | Add instructions after the command. | L6 |
| A goal can use any condition. | The evaluator reads only the transcript. The condition must show in output. | L6 |
| Turning on skills is enough. | Skills also need code execution on. | L7 |
| A stricter Publishing setting removes old skills. | It does not. Owners must remove them. | L7 |
| Routines stop when the setup person leaves. | They keep running. Anyone in the channel can stop them. | L8 |
| A quiet day means the routine failed. | The routine posts nothing when nothing needs attention. | L8 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Goal example | All tests in src/billing pass, and zero type errors | L6 |
| Loop limit (fixed) | Seven days | L6 |
| Rewind menu options | 5 options | L6 |
| Estimated time | 11 minutes | L7 |
| Publishing values | Off, Requires review, Open | L7 |
| Postures | 3: Open build reviewed spread, Centralized, Fully open | L7 |
| Estimated time | 10 minutes | L8 |
| Setup example time | Every weekday at 9am | L8 |
| Practice time | 5 minutes | L8 |

## Self-test

1. Why should you add instructions after /compact?
2. Who or what reads a goal condition?
3. What does /goal clear do?
4. When does a fixed loop stop on its own?
5. Name the three posture names.
6. What does Owner provisioning do?
7. What does a Requires review Publishing setting require?
8. What happens to published skills when Publishing gets stricter?
9. Which setting must be on for skills to run?
10. Who can list or change a routine?
11. What does a routine post when nothing needs attention?
12. What is the first step to set up a routine?
13. Where do routines post their results?

### Answers

1. The instructions shape what the summary keeps.
2. The evaluator, which reads only the transcript.
3. It cancels the goal.
4. After seven days.
5. Open build, reviewed spread. Centralized. Fully open.
6. An Owner uploads a skill, and it reaches the skills list of every member.
7. Each submission and each later version waits for an Owner or a Can manage Libraries role.
8. They stay in the library until an Owner removes them.
9. Cloud code execution and file creation, together with Skills.
10. Anyone in the channel.
11. Nothing.
12. Write one message that says what to read, look for, post, and when.
13. In the channel.

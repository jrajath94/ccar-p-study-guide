# Agent Fleet Operations for Software Delivery (part 2 of 3)

## Pull requests and CI

### L3 · AI in the PR review loop

::: doll
**Layer 1. The idea.** Claude reviews incoming PRs. It also addresses review comments on its own PRs.

**Layer 2. Why.** A PR waits for a reviewer to read all of it. Review quality changes with the load on the reviewer. The author chases while the backlog grows. AI review gives every PR the same passes.

**Layer 3. How.** The repo holds REVIEW.md at the root. It sets the passes and what counts as Important. Findings are ranked by severity. A human then judges intent and risk.

**Layer 4. Exam edge.** Findings never approve or block a PR on their own. Branch protection still needs approval from a code owner. The agent that wrote the code cannot approve it.
:::

Prerequisites: an updated CLAUDE.md, skills that enforce written policies, and defined subagents.

REVIEW.md passes from the source example:

| Pass | Looks for |
|---|---|
| Bugs | Logic errors, broken edge cases, subtle regressions |
| Security | Injection risks, authentication gaps, PII in logs |
| Compliance | The change matches spec.md, plan.md, and design principles |

Severity rules from the source example:

| Severity | Meaning |
|---|---|
| Important | Would break behavior, leak data, or breach a policy |
| Nit | Style and naming. Report at most five nits per review. |

```mermaid
flowchart LR
  A[PR opened] --> B[Claude runs review passes]
  B --> C[Findings ranked by severity]
  C --> D[Human judges intent and risk]
  D --> E[Code owner approves]
```

How the team runs it:
- The tech lead writes REVIEW.md. The tech lead sets the human threshold.
- A reviewer or the author tags @claude on a review comment. Claude addresses the comment and pushes the fix.
- Once a month, the tech lead tunes the setup. Rate findings. Cap Nit volume. Exclude generated paths and anything CI already enforces.
- When a review flags a mistake a second time, the correction goes into CLAUDE.md. Review reads CLAUDE.md, so the mistake is caught from the next PR on.
- A platform engineer can read the severity counts in the check run as a machine-readable tally.

Example from the source. A PR adds a claim status panel to the customer portal of an insurer. The check run lists:

| Severity | File and line | Issue |
|---|---|---|
| Important | portal/src/claims/StatusPanel.tsx:22 | Compliance: the panel fetches on every render. plan.md says it must cache, because claims-core allows 50 requests a second. |
| Important | claims-api/routes/status.py:31 | Security: the error path logs the whole claims-core response, which includes policy_holder_name. |
| Nit | claims-api/tests/test_status.py:8 | Bugs: no test covers a paid claim with no expected date. |

The first finding exists only because the compliance pass reads the committed plan.md. A reviewer looking at the diff alone would not have it open.

Governance: separation of duties holds. Findings, fixes, ratings, and approvals are logged in the PR history. The PR is the audit record.

How to measure it:
- Leading indicator: time to first review, which should fall to minutes. Also the share of review comments resolved without a human touching the branch.
- Lagging indicator: defects and vulnerabilities caught before merge, set against those that reach production.

::: trap
**Watch out.** A review by Claude is not the approval. Findings only inform. A human code owner approves through branch protection.
:::

::: key
**Remember.** Claude judges the mechanics. Humans judge intent and risk. A code owner approves.
:::

::: example
**Example.** The compliance finding on the panel exists because the review reads the committed plan.md. A reviewer looking at the diff alone would miss it.
:::

::: check
**Checkpoint.** Who approves a PR that Claude reviewed?

**Answer.** A human code owner, through branch protection.

**Why.** Findings do not approve or block a PR. The agent that wrote the code has no way to approve it. A review score from Claude is the wrong idea.
:::

### L4 · GitHub Actions and Code Review

::: doll
**Layer 1. The idea.** Code Review reviews PRs for you. The GitHub Action does custom CI work.

**Layer 2. Why.** The pull request is where review happens and where changes land. It is also where much repetitive work lives. Two tools solve two different problems.

**Layer 3. How.** Code Review is managed by Anthropic. An Owner turns it on. The GitHub Action is wired up by you in your own CI.

**Layer 4. Exam edge.** Code Review never approves or blocks. It does not push fixes. The GitHub Action can make changes, so it fits jobs that go beyond review.
:::

The two paths:

| Path | Use it for | Who sets it up |
|---|---|---|
| Code Review (managed) | PR reviews | An Owner of your Claude organization |
| GitHub Action | Custom CI, comment-driven changes, scheduled jobs | You, with /install-github-app |

```mermaid
flowchart LR
  A[Owner enables Code review] --> B[Install Claude GitHub app]
  B --> C[Pick repos and timing]
  C --> D[Inline findings on the PR]
  D --> E[Engineer fixes and pushes]
```

Managed path steps from the source:
- In Claude Code admin settings, find the Code review section. Turn on the Allow code review switch.
- The Owner installs the Claude GitHub app, picks the repos, and sets the timing.
- Timing choices: once when a PR opens, on every push to the PR, or only when someone comments @claude review.
- If the Owner is not also a GitHub organization owner, one must install and link the app first.
- Code Review is available on Team and Enterprise plans.

Code Review does not approve, block, or push fixes. To check a fix before you push, run /code-review from your terminal. Its --fix flag applies the findings of the review to your working tree.

Action setup and inputs:
- Run /install-github-app. You need repo admin. It installs the GitHub app and sets the Anthropic API key secret.
- The action is anthropics/claude-code-action@v1.

| Input | What it does |
|---|---|
| anthropic_api_key | Required when the run calls the Claude API. Not used with the cloud providers. |
| github_token | Optional. Leave it out to act as the Claude GitHub app. |
| trigger_phrase | What the action listens for. Defaults to @claude. |
| use_bedrock, use_vertex, use_foundry | Route the run through Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry. |
| prompt | Instruction for an automated run. Without it, the action waits for the trigger phrase. |
| claude_args | CLI arguments passed straight through to Claude Code. |

A workflow that responds to @claude goes in .github/workflows/claude.yaml. Grant id-token: write under the permissions of the job. The core step:

```yaml
- uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
    trigger_phrase: "@claude"
    claude_args: "--max-turns 5 --model claude-sonnet-5"
```

```mermaid
flowchart LR
  A[PR comment says claude] --> B[Action runs the agent]
  B --> C[Claude pushes commits]
  C --> D[Claude posts a comment]
```

A scheduled workflow runs a daily rollup, for example on a cron trigger at 9:00 UTC. A scheduled run does not post a comment on its own. Read the rollup in the log of that run. You can add workflow_dispatch to start it by hand from the Actions tab.

Tuning with claude_args:

| Knob | Effect |
|---|---|
| --max-turns 5 | Hard cap on the agent loop, so it cannot run forever |
| Permission mode | An unattended job should not stop and ask |
| Allowed tools | Give the job only what it needs. For a report, that means read-only. |

Which one to use: for PR reviews, take the managed path. Reach for the action when Claude must do something in CI, not just comment.

::: trap
**Watch out.** Code Review fixes the code for you. It does not. It posts findings only. You fix the code and push.
:::

::: key
**Remember.** Start with managed Code Review. Move to the action when Claude must act in CI.
:::

::: example
**Example.** A PR comment says @claude implement the spec in the linked Linear issue. The action picks it up. Claude pushes commits and posts a comment that describes the work.
:::

::: check
**Checkpoint.** You want an automatic review on each PR. Which path?

**Answer.** The managed Code Review service.

**Why.** It posts inline findings with no workflow to build. The GitHub Action is for jobs that go beyond review. Using the action only to comment on PRs is the wrong choice.
:::

## Scheduled and long work

### L5 · Scheduled tasks and headless

::: doll
**Layer 1. The idea.** Repeat work runs without you. Cloud tasks need no server. Headless mode runs in your environment.

**Layer 2. Why.** Kicking off the same prompt by hand each time wastes effort. Some jobs can run on Anthropic infrastructure. Other jobs need your environment or logic around the run.

**Layer 3. How.** A cloud scheduled task bundles a prompt, a repo, connectors, and a trigger. Headless mode uses the -p flag to run one shot. Structured output and session resume make it scriptable.

**Layer 4. Exam edge.** Start with cloud scheduled tasks. Drop down the spectrum only when the job needs more control. Bare mode is for CI, where every machine must start from the same setup.
:::

The spectrum, from least to most control:

```mermaid
flowchart LR
  A[Cloud scheduled tasks] --> B[Headless print mode]
  B --> C[Bare mode for CI]
  C --> D[Agent SDK in your app]
```

| Option | Choose it when |
|---|---|
| Cloud scheduled task | Default for repeat work. Nothing to host. |
| Headless mode with -p | The job needs your pipeline and you pipe data through a script. |
| --bare | CI needs the same setup on every machine. |
| Agent SDK | The work belongs inside your own product. |

Cloud scheduled tasks:
- Create one at claude.ai/code/routines, or run /schedule in Claude Code.
- Triggers: a cron schedule, an HTTP POST to its API endpoint, or a GitHub event.
- Examples from the source: a morning dependency audit, a PR triager, a daily scan of Sentry tickets.

Three limits from the source:
- Cloud scheduled tasks are a research preview. Behavior and limits can change.
- A recurring schedule runs at most hourly.
- Runs start from a fresh clone of the default branch. They push to a claude/ branch, unless the prompt names another branch.

Headless mode:
- -p (short for --print) runs one shot with no interactive UI. It reads stdin and writes stdout.
- On its own, -p loads hooks, skills, plugins, MCP servers, and CLAUDE.md.
- --output-format json with --json-schema puts the matching object in the structured_output field.
- claude --resume with the session_id resumes a session. This suits a plan step followed by a work step.
- --bare skips auto-discovery of hooks, skills, plugins, MCP servers, and CLAUDE.md. Bare mode does not use your subscription login. Set ANTHROPIC_API_KEY first.

```bash
claude -p "Extract the exported function names from src/core/style.js" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}' \
  | jq '.structured_output.functions'
```

The Agent SDK embeds Claude Code in TypeScript or Python apps. It exposes a query function. You pass a prompt and options such as allowedTools, a system prompt, and a permission mode.

::: trap
**Watch out.** Plain -p skips nothing. It loads CLAUDE.md and hooks like an interactive session. Only --bare skips them.
:::

::: key
**Remember.** Cloud scheduled tasks are the default for repeat work. Drop down the spectrum only when needed.
:::

::: example
**Example.** The source pipes a structured result into jq. The jq filter .structured_output.functions gives a clean array for the next script.
:::

::: check
**Checkpoint.** A CI job needs the same Claude setup on every machine. Which flag?

**Answer.** --bare.

**Why.** Bare mode skips auto-discovered hooks, skills, plugins, MCP servers, and CLAUDE.md. Plain -p is the wrong choice, because it still loads those files.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| A review by Claude approves the PR. | A human code owner approves. Findings only inform. | L3 |
| Code Review pushes the fix for you. | It posts findings only. The engineer fixes and pushes. | L4 |
| A scheduled run posts a comment on its own. | It does not. Read the rollup in the log of the run. | L4 |
| -p runs with no CLAUDE.md. | Plain -p loads CLAUDE.md. Only --bare skips it. | L5 |
| Start with the Agent SDK for repeat work. | Start with cloud scheduled tasks. Drop down only if needed. | L5 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Action name | anthropics/claude-code-action@v1 | L4 |
| Trigger phrase default | @claude | L4 |
| Max turns example | --max-turns 5 | L4 |
| Model in example | claude-sonnet-5 | L4 |
| Cron example time | 9:00 UTC | L4 |
| Nit cap in example | At most five nits per review | L3 |
| Recurring schedule limit | At most hourly | L5 |
| Pushes to | A claude/ branch | L5 |
| Scheduling page | claude.ai/code/routines | L5 |

## Self-test

1. What is a Code Review finding allowed to do to a PR?
2. Who approves a PR when Claude reviewed it?
3. Where does REVIEW.md live?
4. Name the three REVIEW.md passes.
5. What does Important mean in REVIEW.md?
6. What should a PR comment with @claude do with the action?
7. Which command installs the GitHub app for the action?
8. Name two triggers for a cloud scheduled task.
9. What is the fastest limit on a recurring schedule?
10. Which branch do cloud scheduled task runs push to by default?
11. What does -p do?
12. Which flag skips CLAUDE.md?
13. What does --output-format json with --json-schema return in structured_output?
14. Which tool sits at the far end of the spectrum?

### Answers

1. Nothing. It cannot approve or block. It only posts findings.
2. A human code owner, through branch protection.
3. At the repo root.
4. Bugs, Security, and Compliance.
5. It would break behavior, leak data, or breach a policy.
6. Claude addresses the comment and pushes commits.
7. /install-github-app.
8. A cron schedule, an HTTP POST, or a GitHub event.
9. It runs at most hourly.
10. A claude/ branch, unless the prompt names another branch.
11. It runs Claude Code as a one-shot command with no interactive UI.
12. --bare.
13. The object that matches your schema.
14. The Agent SDK.

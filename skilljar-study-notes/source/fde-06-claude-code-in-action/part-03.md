# Claude Code in Action, part 03

::: meta
Course: Claude Code in Action · Path: Claude Forward Deployed Engineer · Lessons: 10 · Lessons in this file: L7 to L10 · Source: Skilljar course text file fde-claude-code-in-action.txt
:::

## Control and automation, continued

### L7 · GitHub Actions and Code Review

::: doll
**Layer 1. The idea.** Code Review is a managed PR reviewer. The GitHub Action is custom CI that you wire up.

**Layer 2. Why.** Review, changes, and busywork all live in the pull request. Two tools fit two jobs.

**Layer 3. How.** Owners enable Code Review in admin settings. Teams add a GitHub Action with /install-github-app, then trigger it with @claude or a schedule.

**Layer 4. Exam edge.** Code Review never approves or blocks a PR, and it does not push fixes.
:::

```mermaid
flowchart LR
  A[Pull request work] --> B[Review only]
  A --> C[More than review]
  B --> D[Code Review]
  C --> E[GitHub Action]
```

**Code Review setup.** An Owner of your Claude organization turns it on. Go to the Claude Code admin settings, then the Code review section, then the Allow code review switch.

- The Owner installs the Claude GitHub app and picks which repos it watches.
- If the Owner is not also a GitHub organization owner, someone must install and link the app first.
- Choose when it runs.

| Timing choice |
| --- |
| Once when a PR opens |
| On every push to the PR |
| Only when someone comments @claude review |

**What it posts.** Review agents analyze the diff against your full codebase. Findings land as inline comments on the right lines. Each is tagged by severity. A summary table appears in the check run. It deduplicates and ranks the findings.

**Limits.** Code Review is available on Team and Enterprise plans. It never approves or blocks the PR. It does not push fixes.

**Check your fix.** Run /code-review from your terminal before you push. Its --fix flag applies that review's findings to your working tree.

**GitHub Action setup.** Run /install-github-app. You need repo admin. The command installs the GitHub app and sets the Anthropic API key secret on the repo. The action is anthropics/claude-code-action@v1.

| Input | What it does |
| --- | --- |
| anthropic_api_key | Required when the run calls the Claude API. Not used with the cloud providers. |
| github_token | Optional. Leave it out to act as the Claude GitHub app. |
| trigger_phrase | What the action listens for in comments. Defaults to @claude. |
| use_bedrock / use_vertex / use_foundry | Route the run through Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry. |
| prompt | Instruction for an automated run. Set it and Claude runs without a mention. |
| claude_args | CLI arguments passed straight through to Claude Code. |

The anthropic_api_key input has two alternatives. Use claude_code_oauth_token, from a Claude subscription. Or use workload identity federation, set up through a Claude Console service account.

**Workflow file.** Put it in .github/workflows/claude.yaml. Grant id-token: write under the job permissions so the action can sign in as the Claude GitHub app.

```yaml
- uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
    trigger_phrase: "@claude"
    claude_args: "--max-turns 5 --model claude-sonnet-5"
```

**Scheduled workflow.** A cron trigger fires, for example at 9:00 UTC. You can add workflow_dispatch to run it by hand from the Actions tab. A scheduled run does not post a comment on its own.

**claude_args knobs.**
- --max-turns 5 caps the agent loop.
- Set permission mode so an unattended job does not stop and ask.
- Allow only the tools the job needs. For a report, that means read-only.

::: trap
**Watch out.** Thinking Code Review will approve or fix the PR. Right idea: it posts findings only. A human decides, and you push the fix.
:::

::: trap
**Watch out.** Giving an unattended job every tool. Right idea: allow exactly what it needs and nothing more.
:::

::: key
**Remember.** The short version:
- For PR reviews, take the managed path. Enable Code Review, then fix the code and push.
- Reach for the action when the job is more than review.
- Move to the action the moment Claude must act in CI, not only comment.
:::

::: example
**Example.** Workflow trigger: someone writes @claude implement the spec in the linked Linear issue on a PR. The action picks it up and pushes commits.
:::

::: check
**Checkpoint.** Does Code Review approve or block a pull request?

**Answer.** No.

**Why.** The source says it never approves or blocks. The judgment call stays with a human. Saying it blocks bad PRs is the top wrong idea.
:::

## Trust and sharing

```mermaid
flowchart LR
  A[Unsupervised run done] --> B[Read the diff]
  B --> C[Tests gate in a hook]
  C --> D[Cold second opinion]
  D --> E[Ship or fix]
```

### L8 · Trust It: Verifying Unsupervised Runs

::: doll
**Layer 1. The idea.** Check an unsupervised run in proportion to how much you let it run alone.

**Layer 2. Why.** Nobody watched the run. You must rebuild what happened. A tidy summary can hide a changed file you did not expect.

**Layer 3. How.** Keep unattended runs in auto mode. Read the diff. Turn tests into a hook. Get a cold second opinion from a fresh session or sub-agent.

**Layer 4. Exam edge.** The classifier never judges correctness. Your verification bar stays where it was.
:::

**Auto mode is still the base.** Keep unattended work in auto mode, not bypass permissions. The classifier still flags dangerous actions. It does not check whether the code is correct.

**Start with the diff.** Do not start with Claude's summary.

- Run /code-review to walk the changes and flag issues.
- Then read git diff yourself.
- Read the files in the plan first. Then look for anything outside it.

**Tests as a gate.** Wire tests as a hook so Claude cannot skip them. Two hooks do the job.

- A stop hook that runs your tests and refuses to end the turn on a failure.
- A post-tool-use hook that lints and type checks after every edit.

Exit code 2 feeds the failure back to Claude. Claude reads it and fixes it without you asking.

**Cold second opinion.** Open a fresh session or sub-agent. Have it review the changed code with no memory of how it was built. A second reviewer finds what the author talked itself past.

**Headless runs.** Verify them by their JSON result and exit code.

| Step | What to do |
| --- | --- |
| 1 | Read the diff yourself |
| 2 | Turn the tests into a hook that gates the turn |
| 3 | Verify headless runs by their JSON result and exit code |
| 4 | Get a cold second opinion on anything that matters |

::: trap
**Watch out.** Trusting the summary because it reads well. Right idea: the diff shows what changed. The summary does not.
:::

::: trap
**Watch out.** Asking Claude whether the tests passed. Right idea: Claude may only claim it ran them. A hook makes the test run real.
:::

::: key
**Remember.** Make the check as serious as the run was unsupervised:
- Read the diff yourself.
- Turn the tests into a hook that gates the turn.
- Verify headless runs by their JSON result and exit code.
- Get a cold second opinion on anything that matters.
:::

::: example
**Example.** A stop hook runs the tests. On a failure it exits with code 2. Claude gets the failure as context and fixes the code.
:::

::: check
**Checkpoint.** What does exit code 2 do in a stop or lint hook?

**Answer.** It feeds the failure back to Claude.

**Why.** Claude reads the failure and fixes it. The check fires on every run. Saying the failure is only logged is the top wrong idea, because only other codes are non-blocking.
:::

### L9 · Plugins

::: doll
**Layer 1. The idea.** A plugin is one installable unit that packages a Claude Code setup for others.

**Layer 2. Why.** Copying .claude files between machines drifts out of sync. A plugin moves one version to everyone.

**Layer 3. How.** Install with /plugin install. Add a team marketplace with /plugin marketplace add. Package your .claude folder. The manifest at .claude-plugin/plugin.json is optional.

**Layer 4. Exam edge.** Plugin hooks stack with yours. Read the plugin before you install it.
:::

A plugin bundles these parts.

```mermaid
mindmap
  Plugin
    Skills
    Subagents
    Hooks
    MCP server configs
    LSP servers
    Background monitors
    Themes
    Slice of settings
```

**Install inside a session.**

```
/plugin install github@claude-plugins-official
```

The command opens the details first, so you can review them and pick a scope. If the reload warns that your next message would re-read the whole conversation, run /reload-plugins --force.

**Team marketplace.** A marketplace is a shared source that plugins resolve through. Add one once.

```
/plugin marketplace add your-org/claude-plugins
```

Use the Discover tab to browse the plugins on your marketplaces.

**Read before you install.** A plugin runs code on your machine with your privileges. Its hooks fire on every matching tool call.

- Claude Code shows what it will install and estimates the context cost.
- Anthropic does not control what is inside third-party plugins.
- A plugin is on the community marketplace because its writer sent it to Anthropic. The official marketplace is curated on its own track.
- Listed is not the same as trusted.

**Components run alongside yours.** Nothing is overwritten.

- Hooks stack. A plugin PreToolUse hook and your own both fire.
- Skills, agents, and commands are namespaced under the plugin name.
- A plugin settings.json is honored only for two keys: the agent key and the subagent status line key.
- The agent key promotes a plugin subagent to the main thread, with its system prompt, tool restrictions, and model.

**Packaging your own plugin.** Use the same .claude shape you already have.

| Part | Place |
| --- | --- |
| One folder per skill | skills folder |
| One markdown file per subagent | agents folder |
| Hooks | hooks/hooks.json, at the plugin root |
| MCP server configs | .mcp.json, at the plugin root |
| Manifest | .claude-plugin/plugin.json, optional |

```json
{
  "name": "svg-splitter-review",
  "version": "0.1.0",
  "description": "Reviews the SVG Splitter repo",
  "author": {
    "name": "Lewis Menelaws"
  }
}
```

- name is the only required field. A skill in this plugin runs as /svg-splitter-review:<skill-name>.
- Version it like any other dependency. That makes updates and tracking work.

::: trap
**Watch out.** Thinking a plugin hook replaces yours. Right idea: hooks stack. Both fire on every matching tool call.
:::

::: trap
**Watch out.** Thinking a listed plugin is trusted. Right idea: check what it does before you turn it on.
:::

::: key
**Remember.** Two simple rules:
- When you use plugins, read before you install.
- When you build one, package your .claude folder the moment it works.
:::

::: example
**Example.** A plugin named svg-splitter-review runs its skills as /svg-splitter-review:<skill-name>.
:::

::: check
**Checkpoint.** Which plugin settings.json keys does Claude Code honor?

**Answer.** The agent key and the subagent status line key.

**Why.** The source says Claude Code honors just these two keys. Thinking every settings key applies is the top wrong idea.
:::

### L10 · Course Quiz

::: doll
**Layer 1. The idea.** The course quiz is a live quiz at the end of the course.

**Layer 2. Why.** Not in source.

**Layer 3. How.** The page script starts the quiz, answers a question, and moves to the previous or next question. It holds no questions or answers.

**Layer 4. Exam edge.** Quiz questions: Not in source (they load live).
:::

```mermaid
flowchart LR
  A[Start quiz] --> B[Show question]
  B --> C[Answer question]
  C --> D[Next question]
  D --> B
```

The script also has a previous question control. It has a show answers toggle for the response list.

::: check
**Checkpoint.** What are the quiz questions?

**Answer.** Not in source.

**Why.** The quiz loads its questions live. The script holds no questions or answers. Guessing them from lessons L1 to L9 is the top wrong idea.
:::

## Exam traps

| Trap | Right idea | Lesson |
| --- | --- | --- |
| Code Review blocks bad PRs | It never approves or blocks | L7 |
| A scheduled run posts a comment | It does not post a comment on its own | L7 |
| Giving an unattended job every tool | Allow exactly what it needs and nothing more | L7 |
| Trusting the summary of an unsupervised run | Read the diff first | L8 |
| Asking Claude if the tests passed | Gate the tests with a hook that exits 2 on failure | L8 |
| The classifier checks correctness | It checks intent. Correctness needs tests and review | L8 |
| A plugin hook replaces yours | Hooks stack. Both fire | L9 |
| A listed plugin is trusted | Listed is not trusted. Read it first | L9 |
| Every plugin settings key applies | Only the agent key and subagent status line key | L9 |
| The quiz questions are in the source | They load live. Not in source | L10 |

## Numbers and names to memorize

| Item | Value | Lesson |
| --- | --- | --- |
| Action | anthropics/claude-code-action@v1 | L7 |
| Workflow file | .github/workflows/claude.yaml | L7 |
| Max turns example | 5 | L7 |
| Scheduled time example | 9:00 UTC | L7 |
| Plans for Code Review | Team and Enterprise | L7 |
| Exit code that feeds failure back | 2 | L8 |
| Hooks in the verification gate | Stop hook and post-tool-use hook | L8 |
| Install command | /plugin install github@claude-plugins-official | L9 |
| Marketplace command | /plugin marketplace add your-org/claude-plugins | L9 |
| Reload with force | /reload-plugins --force | L9 |
| Manifest path | .claude-plugin/plugin.json | L9 |
| Hooks file path | hooks/hooks.json | L9 |
| MCP config file | .mcp.json | L9 |
| Plugin settings keys honored | 2 | L9 |
| Skill command pattern | /plugin-name:skill-name | L9 |
| Quiz questions | Not in source (they load live) | L10 |

## Self-test

1. Does Code Review push fixes?
2. Which workflow file holds the @claude listener?
3. What does --max-turns 5 do in claude_args?
4. What do you read first on an unsupervised run?
5. What does a stop hook do on a failed test?
6. Why keep unattended runs in auto mode?
7. What is a cold second opinion?
8. How do you verify a headless run?
9. What do plugin hooks do next to yours?
10. What does a listed plugin prove?
11. Which file is the optional plugin manifest?
12. What is the only required manifest field?
13. Which two settings keys does a plugin honor?
14. What does the agent key do?
15. Where do plugin hooks live?
16. What command adds a team marketplace?
17. Where does the course quiz get its questions?

### Answers

1. No.
2. .github/workflows/claude.yaml.
3. It caps the agent loop at five turns.
4. The diff itself, not the summary.
5. It refuses to end the turn. Exit code 2 feeds the failure back to Claude.
6. The classifier still flags dangerous actions in auto mode. Bypass permissions skips that check.
7. A fresh session or sub-agent that reviews the code with no memory of how it was built.
8. By its JSON result and its exit code.
9. They stack. Both fire on every matching tool call.
10. That it is trusted. Listed is not the same as trusted.
11. .claude-plugin/plugin.json.
12. name.
13. The agent key and the subagent status line key.
14. It promotes one of the plugin's subagents to the main thread.
15. hooks/hooks.json, at the plugin root.
16. /plugin marketplace add your-org/claude-plugins.
17. Not in source. They load live.

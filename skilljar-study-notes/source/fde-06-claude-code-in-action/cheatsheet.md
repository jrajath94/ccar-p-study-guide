# Claude Code in Action cheatsheet

```markmap
# Claude Code in Action
## Long sessions and rules
### Plan, compact, rewind
### Goal and loop
### Worktrees
### CLAUDE.md is guidance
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

| Concept | What to pick or do | Trap |
| --- | --- | --- |
| Plan mode | Research and plan, no source edits. Read the plan | Skimming the plan |
| Compact | /compact plus instructions on what to keep | Running /compact with no words |
| Rewind | Double tap escape on an empty prompt | Expecting Restore code to roll back chat |
| Goal | Condition the evaluator can check in the output | Thinking Claude decides it is done |
| Loop | Fixed interval or self-paced. Escape stops self-paced | Expecting a fixed loop to run forever |
| Worktrees | One independent file tree per agent | Two agents in one folder |
| CLAUDE.md | Specific, checkable, lean. Name the replacement | Putting hard rules here |
| Imports | Organize a long file | Thinking they reduce context |
| Verification skill | Tests, diff check, weakened check, evidence | Trusting a green test run alone |

## Control and automation

| Concept | What to pick or do | Trap |
| --- | --- | --- |
| Permission modes | Pick by job. Shift-tab cycles manual, accept edits, plan, auto | Thinking auto proves correctness |
| Don't ask | Unattended pipelines. Prompts are auto-denied | Expecting a prompt to appear |
| Bypass permissions | Isolated container or VM only | Using it on a work machine |
| PreToolUse | allow, deny, ask, or defer in JSON | Confusing it with PostToolUse |
| Exit code 2 | Blocking error | Using exit code 1 to block |
| updatedInput | Rewrite a call, for example redact a secret | Dropping fields, since it replaces the whole object |
| SessionStart, compact matcher | Re-inject context after compaction | Using PostCompact for this |
| Headless mode, -p | One-shot run, pipe in and out | Thinking it skips hooks or CLAUDE.md |
| --bare | Same setup on every CI machine | Expecting your subscription login to work |
| Cloud scheduled task | Default for repeat work, at most hourly | Expecting runs every minute |
| Agent SDK | Claude Code inside your TypeScript or Python app | Starting here before cloud tasks |
| Code Review | Managed review findings on PRs | Expecting it to approve or block |
| GitHub Action | Custom CI with claude_args | Giving the job every tool |

## Trust and sharing

| Concept | What to pick or do | Trap |
| --- | --- | --- |
| Unsupervised run | Read the diff before the summary | Trusting a tidy summary |
| Test gate | Stop hook that exits 2 on failure | Asking Claude if tests passed |
| Cold second opinion | Fresh session or sub-agent | Reusing the author's context |
| Plugin install | Read hooks, agents, MCP servers first | Thinking a listed plugin is trusted |
| Plugin hooks | They stack with yours | Thinking they replace yours |
| Plugin settings | Only the agent key and subagent status line key | Expecting every key to apply |
| Plugin packaging | One skill folder each, hooks/hooks.json, .mcp.json | Assuming the manifest is required |
| Course quiz | Not in source. Questions load live | Guessing quiz answers |

## Decision rules

1. If you need to review a plan, then use plan mode first.
2. If you run /compact, then add what the summary must keep.
3. If Claude drifts, then use the rewind menu.
4. If you can describe done but not the steps, then set a goal.
5. If agents share one repo, then give each its own worktree.
6. If a rule must never break, then put it in a hook.
7. If a rule is a soft convention, then keep it in CLAUDE.md.
8. If CLAUDE.md grows long, then trim it. Imports only organize.
9. If you type the same multi-step instruction twice, then make a skill.
10. If a tool call must not run, then return deny or exit with code 2.
11. If a secret must be removed but the command must run, then return updatedInput.
12. If context is lost after compaction, then use SessionStart with the compact matcher.
13. If no human can approve prompts, then use the Don't ask mode.
14. If you want Bypass permissions, then use it only in an isolated container or VM.
15. If a run was unattended, then read the diff before the summary.
16. If tests must gate the turn, then add a stop hook.
17. If you want a fresh review, then use a new session or sub-agent.
18. If a PR needs review only, then enable Code Review.
19. If CI must act on @claude comments, then use the GitHub Action with a workflow file.
20. If the work is repeat work with no own environment, then use a cloud scheduled task.
21. If you need runs more often than hourly, then cloud scheduled tasks are not the tool.
22. If you need structured output, then pair a JSON schema with JSON output.
23. If CI needs the same setup everywhere, then use --bare and set ANTHROPIC_API_KEY.
24. If your team needs one setup, then package it as a plugin.
25. If a plugin comes from the community, then read its hooks before you install it.

## Checkpoint answers

| Lesson | Question | Answer |
| --- | --- | --- |
| L1 | Which rewind option rolls back code and chat? | Restore code and conversation |
| L2 | Where must a never-break rule go? | In a hook |
| L3 | What beyond green tests must verification check? | That no test was weakened, and the diff |
| L4 | Which mode fits an unattended CI pipeline? | Don't ask |
| L5 | Which exit code blocks a tool call? | 2 |
| L6 | How often can a recurring scheduled task run? | At most hourly |
| L7 | Does Code Review approve or block PRs? | No |
| L8 | What does exit code 2 do in a test hook? | Feeds the failure back to Claude |
| L9 | Which plugin settings keys are honored? | The agent key and subagent status line key |
| L10 | What are the quiz questions? | Not in source |

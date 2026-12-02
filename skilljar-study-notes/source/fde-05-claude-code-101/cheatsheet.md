# Claude Code 101 cheatsheet

```markmap
# Claude Code 101
## Basics
### Agentic coding tool
### Loop gather act check repeat
### Five surfaces to install
### Four permission modes
## Workflow
### Explore Plan Code Commit
### Compact clear context
### Diff then code review
### CLAUDE.md project memory
## Extend
### Subagents return summaries
### MCP servers and scopes
### Hooks always run
## Course quiz
### Quiz loads live
```

## Basics

| Concept | What to pick or do | Trap |
|---|---|---|
| Agent loop | Let Claude gather context, act, verify, and repeat | Thinking it only returns text |
| Permission modes | Manual, Auto-accept, Plan mode, or Auto mode | Auto-accept still asks for other commands |
| Plan Mode | Press Shift + Tab until plan mode shows | Expecting it to edit source files |
| Install surfaces | Terminal gets new features first. Web needs GitHub. | Using web with any folder |
| Prompt | Be as descriptive as possible | Vague prompts cost more context |

## Workflow

| Concept | What to pick or do | Trap |
|---|---|---|
| Explore and Plan | Use Plan Mode. Review and revise the plan. | Coding before the plan is approved |
| Code | Define success criteria. Add tools. Include a test suite. | Tests that are not reliable |
| Commit | Test yourself. Run a subagent reviewer. Ask for a commit message. | Reviewing in the same session |
| Context | /compact keeps memory. /clear starts fresh. /context checks size. | Using /clear in the middle of a feature |
| Review | /diff, then /code-review. Sort findings into three piles. | Expecting /diff to work without git |
| Undo | /rewind, then Restore code and conversation | Shell changes are not rolled back |
| CLAUDE.md | Project file for the team. User file for you. | Assuming it always runs |

## Extend

| Concept | What to pick or do | Trap |
|---|---|---|
| Subagent | Use for work where you only need the answer | Expecting the full journey back |
| Skills | Source has only a course pointer | Content is not in source |
| MCP | claude mcp add. Scopes: Local, User, Project. | Local scope shares with the team |
| Hooks | Configure in settings.json. Exit code 2 blocks. | Other exit codes do not block |

## Decision rules

1. If you want to see a plan before any edit, then use Plan Mode.
2. If you want edits without prompts, then use Auto-accept. Other commands still ask.
3. If you want a safety check on most actions, then use Auto mode.
4. If the project is not in git, then ask Claude to set it up first.
5. If context is near the limit mid-feature, then run /compact.
6. If you start a new feature, then run /clear.
7. If you want to see what uses context, then run /context.
8. If you want a second opinion on a change, then run /code-review.
9. If you want a lighter review, then use /code-review low.
10. If a finding is real and must be fixed, then choose fix now.
11. If a finding is real but small, then choose leave it.
12. If a finding seems off, then ask why and quote it back.
13. If a change is bigger than you can hold in your head, then review it by hand and with Claude.
14. If a change is one line, then a quick look at the diff is enough.
15. If a change went wrong, then run /rewind and choose Restore code and conversation.
16. If a rule must carry across sessions, then put it in CLAUDE.md.
17. If the rule is for the whole team, then use the project-level CLAUDE.md.
18. If the rule is only for you, then use the user-level CLAUDE.md.
19. If you need only a result from exploration, then use a subagent.
20. If a new subagent folder appears mid-session, then restart Claude Code.
21. If a server is needed for the whole team, then use Project scope with .mcp.json.
22. If a server is not in use, then turn it off with /mcp.
23. If a CLI exists for a service, then the CLI uses less context.
24. If a step must happen every time, then put it in a hook.
25. If a hook must block a tool call, then exit with code 2.

## Checkpoint answers

| Lesson | Question in 10 words | Answer |
|---|---|---|
| L7 | Sort the four findings into three piles. | Not in source. |
| L13 | Course quiz questions. | Not in source (they load live). |

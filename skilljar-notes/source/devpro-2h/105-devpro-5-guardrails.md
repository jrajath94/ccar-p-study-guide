## 5 Runtime Guardrails and Production Security


```markmap
# Runtime Guardrails
## Hooks
### Fixed code at fixed points
### Exit 2 blocks only
### Approval gates in managed settings
## Permissions and Verification
### Auto mode checks intent only
### Do not ask for unattended runs
### Read the diff, then test
## MCP and Connectors
### Provider-maintained MCP servers
### Three connector gates
### Read-only before read-write
## Claude Tag
### Pair, fund, then launch
### Scopes stack downward
### PHI needs an allowlist
## Multiplayer Agents
### Own identity and shared memory
```

### Hooks

| Concept | What to pick or do | Trap |
|---|---|---|
| Hook events | PreToolUse stops a call. PostToolUse formats. Stop gates the turn. | PostToolUse is too late to stop a call. |
| Blocking | Exit 2, or permissionDecision deny | Exit 1 does not block. |
| Rewrite a call | updatedInput | It replaces the whole input object. |
| Context after compact | SessionStart with the compact matcher | Not PostCompact. |
| Team hooks | .claude/settings.json, checked into Git | Engineers can change them. |
| Non-negotiable hooks | Managed settings | allowManagedHooksOnly blocks project hooks. |
| Secrets | Redact with updatedInput | The command still runs. |

### Permissions and Verification

| Concept | What to pick or do | Trap |
|---|---|---|
| Hands-off work | Auto mode | The classifier checks intent, not correctness. |
| Unattended work | Do not ask | Anything that would prompt is auto-denied. |
| Bypass permissions | Isolated container or VM only | Never on a work laptop. |
| Unattended run check | Read git diff. Run /code-review. | A clean summary is not proof. |
| Tests | Stop hook refuses to end on failure | Claude may only claim tests ran. |
| Second opinion | Fresh session or sub-agent | The first run rationalized problems. |

### MCP and Connectors

| Concept | What to pick or do | Trap |
|---|---|---|
| Third-party service | Connect the provider's MCP server | Do not write a wrapper yourself. |
| Tool scope | default_config enabled False, then configs | The default enables all tools. |
| MCP beta | Send the beta header | The connector is in beta. |
| Connector gates | Organization, role, and member gates, all open | A granted connector is not usable until the member connects. |
| Old custom roles | Check each role's Connectors tab | Old roles were set to Always allow. |
| Write access | Start read-only. Phase in write with sign-off. | Narrowing later breaks workflows. |

### Claude Tag

| Concept | What to pick or do | Trap |
|---|---|---|
| Pairing | Owner plus Slack admin, code used within 15 minutes | The Built-in Admin role cannot pair. |
| Who can invoke | Member-access toggle | Scope switches do not control who can invoke. |
| Where it answers | Scope switches and Inherit | A scope's own On stays on when the scope above is off. |
| Credentials | Access bundles on the narrowest scope | No fallback after a 401 or 403. |
| Guests | Restrict, Channel only, or Full access | Full access still has no workspace search with a guest. |
| Identity | Channel uses service accounts. Connected DMs use the person's account. | Personal connectors record the member's name. |
| PHI | Allowlist approved channels. Turn off DMs. | Claude Tag is not HIPAA eligible. |
| Quieting | Respond automatically, !mute, !unmute | These are guidance, not enforced controls. |
| Hard limit | Spend limit, member toggle, enable switch | Limits are per organization and per channel. |
| Deletion | Disconnect deletes the workspace data | It does not delete records in your tools. |

### Multiplayer Agents

| Concept | What to pick or do | Trap |
|---|---|---|
| Multiplayer agent | Own identity, shared memory, shared context | It does not use your sign-in. |
| Tool or teammate | Ask: own name, memory, and shared spaces? | Your sign-in means a personal tool. |

### Decision rules

1. If a step must never be skipped, then use a hook, not a prompt.
2. If a call must not run, then return exit 2 or permissionDecision deny.
3. If a call must run with a safer input, then return updatedInput.
4. If you need context after compaction, then use SessionStart with the compact matcher.
5. If an ask would run unattended, then expect a deny instead.
6. If a production release lacks an approved ticket, then deny the release.
7. If engineers must not switch off a gate, then put it in managed settings.
8. If allowManagedHooksOnly is on, then put each gate in the managed hooks block.
9. If work is hands-off, then use auto mode with a stop hook for tests.
10. If no person can approve prompts, then use Do not ask.
11. If you need bypass permissions, then use only an isolated container or VM.
12. If an unattended run ends, then read the diff before the summary.
13. If tests must pass, then run them in a stop hook.
14. If a service publishes an MCP server, then connect it instead of writing a wrapper.
15. If a service should be read-only, then set default_config to enabled False.
16. If a granted connector does not work for one member, then check the member gate.
17. If a group needs write access, then start read-only and add write with sign-off.
18. If Claude Tag is silent on a Team plan, then check that the usage balance is funded.
19. If a channel needs a hard limit, then use the spend limit, not Respond automatically.
20. If PHI may be present, then turn off DMs and approve only PHI-free channels.
21. If a channel is noisy, then turn off Respond automatically first.
22. If a scope has two credentials for one host, then the narrowest scope wins.
23. If a member wants to see a channel's access, then read its Claude's access table.

### Checkpoint answers

| Lesson | Question in 10 words | Answer |
|---|---|---|
| L1 | Which event runs before a tool call and can stop it? | PreToolUse |
| L2 | Which exit codes block, and which only log? | Exit 2 blocks. Any other code, including 1, is non-blocking. |
| L3 | Production release has no approved ticket. What does the gate return? | deny |
| L4 | Which mode auto-denies anything that would prompt? | Do not ask |
| L5 | Lint fails after an edit. Which exit code makes Claude fix it? | Exit 2 |
| L6 | How do you make a Slack MCP server read-only? | default_config enabled False, then enable only read tools in configs |
| L7 | Role grants a connector, but a member cannot use it. Which gate? | The member gate |
| L7 | Group is read-only. What must happen before write? | Phased write with the risk owner's sign-off |
| L8 | Team plan is paired, but Claude Tag is silent. Why? | The usage balance is not funded |
| L8 | How long is a pairing code valid? | 15 minutes after generation |
| L8 | Channel scope is removed. Are shared workspace notes deleted? | No |
| L8 | Channel reaches its own spend limit. Does work continue? | No. It declines new work. |
| L9 | Does a multiplayer agent use your credentials? | No. It operates as itself. |
| L9 | What are the three key capabilities? | Identity and credentials, shared memory, shared context |

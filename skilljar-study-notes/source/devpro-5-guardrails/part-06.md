## Multiplayer Agents

This section covers the last lesson. It explains how a shared agent differs from a personal tool.

### L9 · How is a multiplayer agent different from traditional AI tools?

::: doll
**Layer 1. The idea.** A multiplayer agent has its own identity, its own memory, and shared context.

**Layer 2. Why.** A personal tool uses your sign-in. A team needs an agent that works as itself and that the team shares.

**Layer 3. How.** The team decides what the agent can access and which tools it can use. Its memory grows from every person who works with it.

**Layer 4. Exam edge.** A tool that acts under your name is a personal tool. A teammate acts under its own name and sign-in.
:::

The source says a single-player agent works as an extension of you. A multiplayer agent works as itself.

| Feature | Single-player agent | Multiplayer agent |
|---|---|---|
| Identity | An extension of you. It has the credentials you have. | Operates as itself, with its own identity |
| Access | The credentials you have | The team decides what it can access and use |
| Memory | Not described in the source | Grows from every person who works with it |
| Context | Knows what you know | Shared context keeps it current |

```mermaid
flowchart LR
  A[Single player agent] --> B[Acts as you]
  C[Multiplayer agent] --> D[Acts as itself]
  D --> E[Team sets access]
  D --> F[Shared memory grows]
```

::: key
**Remember.** A multiplayer agent has three key capabilities. It has its own identity and credentials. It has shared memory. It has shared context.
:::

::: trap
**Watch out.** "The AI in my chat uses my sign-in, so it is a teammate." No. Acting under your sign-in makes it a personal tool.
:::

#### Try it: take a capability away

The source has an interactive widget here. It switches one capability off at a time. The widget's content is not in the source text.

**Answer.** Not in source.

#### Exercise: tool or teammate

The source asks you to do this.
1. Pick one AI tool your team relies on. A chat assistant, a meeting notetaker, or an AI feature in your documents all count.
2. Open the prompt in the source. It asks three questions, one at a time.
3. Note the smallest change the tool suggests.

The three questions in the prompt:
1. Does it act under its own name and sign-in, or under mine?
2. Does it remember our goals between conversations, or start fresh each time?
3. Can it read what my team writes in shared spaces, or only what I paste in?

**Answer.** Not in source. The answer depends on your own tool.

#### Lesson reflection

The source asks two questions:
- Which tasks on your team would benefit from a shared set of instructions and context?
- Which recent decision was made out loud and never written down?

**Answer.** Not in source. These are your own reflections.

::: check
**Checkpoint.** A multiplayer agent does what, with its credentials?

**Answer.** It operates as itself. It has its own identity and credentials.

**Why.** The source says a single-player agent has the credentials you have. A multiplayer agent has its own identity, so the team sets what it can reach.
:::

::: check
**Checkpoint.** What are the three key capabilities of a multiplayer agent?

**Answer.** Its own identity and credentials, shared memory, and shared context.

**Why.** These are the key takeaways in the source. The wrong idea is a single-player agent that uses your credentials.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| A CLAUDE.md rule means the step always runs. | It is a request. A hook is the guarantee. | L1, L2 |
| Exit code 1 blocks the tool call. | Exit 2 blocks. Exit 1 is a non-blocking error. | L2 |
| PostToolUse stops a bad call before it runs. | It fires after the tool ran. Use PreToolUse to stop it. | L2 |
| Re-inject context with PostCompact. | Use SessionStart with the compact matcher. | L2 |
| updatedInput adds one field. | It replaces the whole input object. Echo back unchanged fields. | L2 |
| Redacting a secret means blocking the call. | Redact with updatedInput. The command still runs. | L2 |
| Ask pauses a CI run for a human. | A non-interactive run denies the ask. | L3 |
| A project hook always runs. | allowManagedHooksOnly blocks project hooks. Put the gate in managed settings. | L3 |
| A deny rule on WebFetch stops shell network calls. | Only the sandbox domain allowlist blocks that egress. | L3 |
| Engineers can switch off a team gate. | Non-negotiable hooks go in managed settings. Engineers cannot change them. | L3 |
| Auto mode proves the code is correct. | The classifier checks intent. Run the tests in a stop hook. | L4, L5 |
| Bypass permissions is fine on a work laptop. | Use it only in an isolated container or VM. | L4 |
| Do not ask waits for approval. | It auto-denies anything that would prompt. | L4 |
| A clean summary means clean code. | Read the diff. Look for files outside the plan. | L5 |
| I write and maintain the MCP wrapper. | The provider publishes and maintains its MCP server. | L6 |
| MCP exposes only the tools I pick. | The default is all tools. Set default_config enabled to False. | L6 |
| A granted connector is usable by members. | The member gate must also be open. The member connects. | L7 |
| Older custom roles are narrow. | Older roles were set to "Always allow". Check each Connectors tab. | L7 |
| Write access needs the same sign-off as read. | Write needs the risk owner's sign-off. | L7 |
| Narrowing a connector costs nothing. | Narrowing breaks workflows. Announce access changes. | L7 |
| The member toggle and scope switches do the same job. | The toggle sets who can invoke. Switches set where it answers. | L8 |
| Claude Tag retries with another credential after a 401. | No fallback. The narrowest scope credential is final. | L8 |
| The Built-in Admin role can pair a workspace. | Pairing needs an Owner. | L8 |
| Turning off DMs keeps connectors out of channels. | Members' own connectors can still serve channel requests. | L8 |
| Disconnect removes one channel's data. | Disconnect deletes the whole workspace's Claude Tag data. | L8 |
| Removing a channel scope deletes shared workspace notes. | It does not reach them. Disconnecting the workspace does. | L8 |
| Respond automatically is an enforced boundary. | It is guidance. Use the enforced controls for a hard limit. | L8 |
| Spend can be capped per user. | Limits are per organization and per channel. | L8 |
| Full access gives full workspace search to guests. | Workspace search is unavailable while a guest is present. | L8 |
| Grid-shared channels get workspace bundles. | Only the Slack page settings reach them. | L8 |
| Legacy still answers in channels. | Legacy no longer answers in channels. Set version to New. | L8 |
| "Lesson 2" in the source is a lesson in these notes. | Source lesson numbers belong to the source course. | L7 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Exit code that blocks a hook | 2 | L2 |
| Exit code that means success | 0 | L2 |
| Exit code 1 | Non-blocking | L2 |
| Hook events Claude Code fires | Around 30 | L2 |
| permissionDecision values | allow, deny, ask, and defer for p runs | L2 |
| Permission modes | 6 | L4 |
| Shift-tab modes | Manual, accept edits, plan, auto | L4 |
| Mode that auto-denies prompts | Do not ask | L4 |
| Release ticket format | CHG followed by digits | L3 |
| Release version format | 7 to 40 lowercase hex characters | L3 |
| Example staging version | 4f2c9e1 | L3 |
| requiredMinimumVersion example | 2.1.193 | L3 |
| Connector gates | 3. Organization, role, member. | L7 |
| Write and delete tool settings | Always allow, Needs approval, Blocked | L7 |
| MCP example model | claude-opus-5 | L6 |
| MCP beta header | mcp-client-2025-11-20 | L6 |
| MCP example server URL | https://mcp.linear.app/mcp | L6 |
| Claude Tag decisions you own | 6 | L8 |
| Claude Tag settings surfaces | 5 | L8 |
| Claude Tag scopes | 3. Slack page, workspace, channel. | L8 |
| Claude Tag guest settings | Restrict, Channel only, Full access | L8 |
| Pairing code expiry | 15 minutes | L8 |
| Minimum usage credit purchase | $5 | L8 |
| DM limit: time | 7 days | L8 |
| DM limit: usage | $50 | L8 |
| DM limit: sessions | 50 sessions | L8 |
| Approving reviews to require | Two | L8 |
| Claude Tag admin page path | Organization settings › Products › Claude Tag | L8 |
| Usage page path | Organization settings › Usage | L8 |
| Scheduled tasks path | Organization settings › Capabilities › Remote sessions | L8 |
| Rollout rings | 3 | L8 |
| Multiplayer agent capabilities | 3 | L9 |

## Self-test

1. What makes a hook different from a CLAUDE.md rule?
2. Which exit code blocks a tool call?
3. Which event runs before a tool call?
4. What does updatedInput replace?
5. Which SessionStart matcher re-injects context after compaction?
6. What happens to an ask in a non-interactive run?
7. Where do non-negotiable hooks go?
8. What does allowManagedHooksOnly do?
9. Which permission mode auto-denies anything that would prompt?
10. Where should bypass permissions run?
11. What does the auto mode classifier check?
12. Which hook runs your tests before a turn ends?
13. How do you make an MCP server read-only?
14. Which beta header does the MCP example send?
15. Which connector gate does the member control?
16. Which connector gate sets whether the connector exists in the organization?
17. What are the three Claude Tag guest settings?
18. When two scopes share a host, which credential wins?
19. How long is a pairing code valid?
20. What are the three key capabilities of a multiplayer agent?

### Answers

1. A hook always runs. It is deterministic code. A CLAUDE.md rule is a request.
2. Exit code 2.
3. PreToolUse.
4. The whole input object.
5. SessionStart with the compact matcher.
6. It is denied.
7. Managed settings.
8. Only hooks defined in managed settings run.
9. Do not ask.
10. Only in an isolated container or VM.
11. Intent, not correctness.
12. A stop hook.
13. Set default_config to enabled False, then enable only the tools you need in configs.
14. mcp-client-2025-11-20.
15. The member gate.
16. The organization gate.
17. Restrict, Channel only, and Full access.
18. The narrowest scope. There is no fallback.
19. 15 minutes after it is generated.
20. Its own identity and credentials, shared memory, and shared context.

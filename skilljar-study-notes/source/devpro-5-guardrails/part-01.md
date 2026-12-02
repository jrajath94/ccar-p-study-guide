# Runtime Guardrails and Production Security

::: meta
Course: Runtime Guardrails and Production Security · Path: Claude Certified Developer - Professional Prep Courses · Lessons: 9 · Source: Skilljar text file devpro-runtime-guardrails-and-production-security.txt
:::

## In one minute
- A hook is fixed code that runs at a set point. It always runs. A prompt is only a request.
- PreToolUse can stop a tool call before it runs. Exit code 2 blocks. Exit code 1 does not block.
- Hooks can also allow, deny, or ask. They can rewrite a call with updatedInput.
- An approval gate is a hook. It checks a rule or a recorded approval before the action runs.
- Auto mode uses a classifier. The classifier checks intent, not whether the code works.
- Unattended runs need a check. Read the diff, run the tests through a stop hook, and get a second review.
- MCP gives you servers that the provider maintains. Turn off all tools, then turn on only the ones you need.
- Claude Tag is a Slack agent with its own accounts. Control it with access scopes, the member toggle, and spend limits.

## Course map

```markmap
# Runtime Guardrails
## Hooks
### Fixed code at fixed points
### Exit codes decide blocking
### Approval gates for releases
## Permissions and Verification
### Six permission modes
### Auto mode classifier limits
### Verify unsupervised runs
## MCP and Connectors
### Maintained servers through MCP
### Three gates for connectors
### Read-only before read-write
## Claude Tag
### Setup, identity, and scopes
### Access, guests, and PHI limits
### Costs, memory, and rollout
## Multiplayer Agents
### Own identity and shared memory
```

## Hooks

Hooks are the first section of this course. They set up the rules that always run. Lessons 1 to 3 cover them.

### L1 · Hooks (Claude Code 101)

::: doll
**Layer 1. The idea.** Hooks run commands at set points in Claude Code. They always run.

**Layer 2. Why.** A rule in CLAUDE.md is a request. Claude usually follows it. A hook makes the step happen every time.

**Layer 3. How.** You pick an event and an optional matcher. Then you give a command. Hooks live in settings.json.

**Layer 4. Exam edge.** Pick a hook when a step must never be skipped. Pick a prompt when guidance is enough.
:::

Common use cases from the source:
- Auto-formatting after file edits.
- Logging all executed commands for compliance.
- Blocking dangerous operations like modifying production files.
- Sending yourself notifications when Claude finishes a task.

Events named in this lesson:

| Event | When it runs |
|---|---|
| PreToolUse | Before a tool call |
| PostToolUse | After a tool call completes |
| UserPromptSubmit | When you submit a prompt, before Claude processes it |
| Stop | When Claude finishes responding |
| Notification | When Claude sends a notification |

The source says Claude Code supports more events. The full list is not in the source.

The most common hook is auto-formatting.
- Set a PostToolUse hook.
- Set the matcher to "Edit|Write".
- The command checks the file extension.
- It runs the right formatter, such as Prettier for TypeScript or gofmt for Go.

PreToolUse hooks can block a call. The hook gets the tool name and input as JSON on stdin.

```mermaid
flowchart LR
  A[Claude wants a tool call] --> B[PreToolUse hook runs]
  B --> C[Exit 0 proceed]
  B --> D[Exit 2 block]
  B --> E[Other exit code not blocking]
```

- Exit code 0 means proceed.
- Exit code 2 means block. The stderr message goes back to Claude.
- Any other exit code is a non-blocking error. You see it, but nothing stops.

Team sharing:
- Hooks in .claude/settings.json are project-level.
- You can check that file into your repo.
- Your whole team gets the same hooks.
- Use the CLAUDE_PROJECT_DIR variable to point at project scripts.

The /hooks command opens a read-only list of your hooks. Use it to check that a new hook shows up.

::: trap
**Watch out.** "I wrote it in CLAUDE.md, so it always happens." No. CLAUDE.md is a request. A hook is the only guarantee.
:::

::: key
**Remember.** If something must happen every time, put it in a hook. Do not put it in a prompt.
:::

::: example
**Example.** PostToolUse hook with matcher "Edit|Write". It formats each file after Claude edits it.
:::

::: check
**Checkpoint.** Which event runs before a tool call and can stop it?

**Answer.** PreToolUse.

**Why.** PreToolUse runs before the call. PostToolUse runs after the call completes, so it is too late to stop it. Stop runs when Claude ends its response.
:::

### L2 · Hooks

::: doll
**Layer 1. The idea.** A hook is deterministic code. It runs at a fixed point in the agent loop.

**Layer 2. Why.** "Usually" is not enough on a long run you are not watching. A hook turns "Claude usually listens" into "Claude cannot skip it."

**Layer 3. How.** Hooks fire at points in the loop. A hook can print JSON or use an exit code to talk back.

**Layer 4. Exam edge.** The exit code decides blocking. Exit 2 blocks. Exit 1 does not block. PostToolUse is too late to stop a call.
:::

The source says Claude Code fires around 30 hook events. A small set matters most.

| Event | Job in the source |
|---|---|
| PreToolUse | Fires before a tool call. The enforcement point. |
| PostToolUse | Fires after a successful tool call. Good for formatting and lint. |
| Stop | Fires when Claude wants to end its turn. You can refuse. |
| SubagentStop | Fires when a sub-agent finishes. |
| PreCompact and PostCompact | Fire before and after compaction. |
| InstructionsLoaded | Fires when a CLAUDE.md or rule file loads. Good for audits. |
| SessionStart | Fires at the start and primes the environment. |

Use SessionStart with the compact matcher to re-inject context after compaction. Do not use PostCompact for this. The source says SessionStart is the one whose output gets back into the conversation.

#### PreToolUse returns a JSON decision

PreToolUse can block a call before it runs. Print JSON and exit zero. The key field is permissionDecision.

- allow lets the call through.
- deny stops the call.
- ask hands the call to the user.
- defer exists, but only applies to non-interactive -p runs. You will rarely use it.

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "...",
    "updatedInput": { "command": "..." }
  }
}
```

updatedInput rewrites the call instead of blocking it. It replaces the whole input object. Echo back every field you do not change, or you lose it.

```mermaid
flowchart TD
  A[PreToolUse hook prints JSON] --> B[permissionDecision value]
  B --> C[allow lets call through]
  B --> D[deny stops call]
  B --> E[ask hands to user]
  B --> F[defer for p mode runs only]
```

#### Exit codes for hooks that do not print JSON

Simple hooks can use exit codes only.

| Exit code | Result | What Claude gets |
|---|---|---|
| 0 | Success | If stdout is JSON, Claude parses it. Plain text is ignored on most events. |
| 2 | Blocking error | Standard error goes back to Claude as context. |
| Any other, including 1 | Non-blocking | Standard error is logged. Claude carries on. |

On SessionStart, UserPromptSubmit, and UserPromptExpansion, plain text on stdout is added to context.

Other rules from the source:
- Exit 2 can block Stop. This tells Claude it is not done.
- PostToolUse fires after the tool already ran. Blocking there cannot stop that call. It can still feed text back.
- Notification ignores blocking.
- SessionStart shows standard error to you only. It carries on regardless.

::: trap
**Watch out.** Exit code 1 feels like an error. It does not block. Claude runs the command anyway. To stop something, exit 2.
:::

#### Redact instead of block

Blocking is one option. Rewriting is another. The source example works like this.
- Claude runs a command that holds a live-looking secret.
- The hook spots the sk_live_ pattern.
- The hook swaps in a placeholder with updatedInput.
- The command still runs. The secret never reaches the command.

::: key
**Remember.** deny stops the call. updatedInput rewrites it. Rewriting keeps the work going.
:::

#### Preserve state across a compact

When Claude compacts a long chat, it drops detail. A SessionStart hook with the compact matcher runs after compaction. It prints a short list of the files you worked on. That text goes back into context.

::: example
**Example.** SessionStart hook, compact matcher. It prints a summary of the files in progress. Claude picks up where it left off.
:::

::: check
**Checkpoint.** Which exit codes block a hook, and which only log an error?

**Answer.** Exit 2 blocks. Any other exit code, including 1, is non-blocking.

**Why.** The source says exit 2 is the blocking code. Exit 1 feels like an error but does not block. Claude runs the command anyway.
:::

### L3 · Hooks as approval gates

::: doll
**Layer 1. The idea.** An approval gate is a hook that allows, asks, or blocks an action before Claude acts.

**Layer 2. Why.** Some actions need a human sign-off, such as a production release. The gate makes the check happen every time, for everyone.

**Layer 3. How.** The hook reads the request. It allows, asks, or denies. When the approver is someone else, it looks for their recorded approval.

**Layer 4. Exam edge.** A non-interactive run cannot answer an ask. Claude Code denies it. Use managed settings for gates that engineers must not switch off.
:::

The source says hooks are not deploy-specific. They run wherever Claude acts. Other examples in the source:
- Block edits to migrations and infra without a change ticket, in Stage 3: Build.
- Stop the agent editing test files during a fix task, in Stage 4: Test.

Prerequisite: a written list of the approvals your change process requires.

How to build it:
1. Engineering leadership, with change management and compliance, lists the human gates. Examples: change management sign-off, release authorization, edits to protected paths.
2. The platform engineer writes each gate as a hook. The hook can allow, ask, or block.
3. Team hooks go in .claude/settings.json in Git.
4. Non-negotiable hooks go in managed settings. The platform or IT admin owns them. Engineers cannot switch them off.
5. A block must explain itself. The reason and the route to approval must show up in Claude's output.

#### The release gate example

The example is an insurer's customer portal. It releases to dev, staging, and production. Each environment has its own MCP server with a release tool.

The matcher catches release on every server:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "mcp__deploy-.*__release",
        "hooks": [
          {
            "type": "command",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/release-gate.sh",
            "args": []
          }
        ]
      }
    ]
  }
}
```

The empty args list makes Claude Code run the script directly, not through a shell.

| Tool | Rule in the gate | Decision |
|---|---|---|
| mcp__deploy-dev__release | dev needs no approval | allow |
| mcp__deploy-staging__release | GITHUB_REF is refs/heads/main | allow, pipeline release from main |
| mcp__deploy-staging__release | any other case | ask |
| mcp__deploy-prod__release | ticket is CHG plus digits, version is 7 to 40 lowercase hex characters, and the ticket is approved for that version | allow |
| mcp__deploy-prod__release | any other case | deny |
| any other tool | no rule | deny |

```mermaid
flowchart TD
  A[Release call] --> B{Which environment}
  B --> C[dev allow]
  B --> D[staging from main allow]
  B --> E[staging other ask]
  B --> F[prod with approved ticket allow]
  B --> G[prod without ticket deny]
```

Staging with ask:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "ask",
    "permissionDecisionReason": "This ships 4f2c9e1 to staging. Approve only if you own this release."
  }
}
```

Production with no ticket:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Production needs an approved change ticket. Open a change ticket at https://change.example.com/new for version 4f2c9e1, wait for the release manager to approve it, then call release again with that ticket number."
  }
}
```

Points to remember from the source:
- In a non-interactive run, nobody can answer an ask. Claude Code denies the call.
- The gate lets staging through from the pipeline on main. The approved merge is the approval there.
- The reason on an ask is shown to the person. The reason on a deny is shown to Claude. The deny reason names the route to approval.
- Limit: an engineer can set GITHUB_REF by hand in their own session. That skips only the prompt they would answer themselves.

::: trap
**Watch out.** "Ask" in a CI pipeline does not pause for a human. It becomes a deny. Use a rule that allows or denies with a recorded approval.
:::

::: key
**Remember.** A gate decides from a rule and a record. The agent must have no way to write to that record.
:::

#### Managed settings for a regulated enterprise

The platform team deploys managed settings by MDM or the admin console. Engineers cannot edit or override them.

| Setting | What it does in the source |
|---|---|
| permissions.deny | Keeps secrets out of context. Blocks arbitrary network egress through tools. |
| permissions.allow | Pre-approves the safe inner loop. This avoids prompt fatigue. |
| disableBypassPermissionsMode | Set to "disable". Blocks bypass mode. |
| allowManagedPermissionRulesOnly | Stops any file or flag from widening the rules. |
| sandbox | OS-level layer. Enforces the network domain allowlist. |
| sandbox.failIfUnavailable | Claude Code refuses to start if the sandbox cannot start. |
| sandbox.allowUnsandboxedCommands | Set to false. A failed sandbox command cannot retry outside it. |
| sandbox.credentials | Denies reads of ~/.ssh and ~/.aws/credentials. Strips GITHUB_TOKEN from sandboxed commands. |
| allowManagedHooksOnly | Only managed hooks run. Project and user hooks are blocked. |
| disableSideloadFlags | Rejects flags that load a plugin, agent, or MCP config for one run. |
| strictKnownMarketplaces | Limits plugins to the approved marketplace. |
| allowManagedMcpServersOnly | The tool surface is an allowlist owned by the platform team. |
| requiredMinimumVersion | Set to "2.1.193" in the example. Refuses to start on an older version. |

::: trap
**Watch out.** A deny rule on WebFetch does not stop a shell command from reaching the network. Only the sandbox domain allowlist blocks that egress.
:::

::: trap
**Watch out.** A project hook in .claude/settings.json does not run when allowManagedHooksOnly is set. Put the gate in the managed file's own hooks block.
:::

#### How to measure hook gates

- Leading indicator: time spent waiting on each approval gate. Every hook decision goes to the OpenTelemetry export. It has a timestamp and an allow or block verdict.
- Lagging indicator: gate violations that reach production, before and after hooks. Source: the incident tracker.

::: check
**Checkpoint.** A production release has no approved ticket. What should the gate return?

**Answer.** deny.

**Why.** The source gate returns deny when the ticket is missing or not approved. The deny reason tells Claude the route to approval. Ask would not work here, because an unattended run cannot answer it.
:::

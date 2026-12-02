## CI/CD and deployment

### L2 · CI/CD integration and deployment

::: doll
**Layer 1. The idea.** Claude runs inside the pipeline, in a sandbox, with deployment exposed as MCP tools.

**Layer 2. Why.** Pipelines run fixed scripts. Judgment steps wait for a human. Examples are triaging a flaky test, writing a changelog, and finding why a build broke. Deployment and rollback are runbooks that a human follows under pressure.

**Layer 3. How.** Claude runs without interaction for the judgment steps. It works in a sandbox with scoped credentials. The agent gets deployment tools through MCP. The organization sets the gates for each environment.

**Layer 4. Exam edge.** The agent may act up to the production gate. It cannot pass that gate. Know the three environment tiers. Know that production fails closed.
:::

#### What changes

| Traditional | AI-native |
|---|---|
| Pipelines run deterministic scripts. Judgment waits for a human. Deployment and rollback are runbooks that a human follows under pressure. | Claude runs without interaction in the pipeline for judgment steps. It works in a sandbox with scoped credentials. The workflow that wrote the change can also ship it and roll it back, inside gates that the organization sets per environment. |

#### Prerequisites

| Prerequisite | What it means |
|---|---|
| AI in the PR review loop | Set up first. |
| Hooks as approval gates | Set up first. The gates must exist before automation speeds anything up. |
| CI platform | Has `claude-code-action` installed, or is any runner that can call `claude -p`. |
| Model access | Through the API, or Amazon Bedrock, Microsoft Foundry, or Vertex AI. Use these where traffic must stay on the organization's cloud agreement. |
| MCP servers | Set up for the deployment targets. |
| Sandbox profile | Set up for agent jobs. Agent jobs hold no standing production credentials. |

Not in source: setup steps for `claude-code-action`.

#### Build-up order

The source gives this order. The platform engineer starts with read-only judgment steps.

```mermaid
flowchart TD
  A[Read only judgment steps] --> B[Write steps behind gates]
  B --> C[Agent writes arrive as pull requests]
  C --> D[Sandboxed agent jobs]
  D --> E[Deployment tools through MCP]
  E --> F[Autonomy tiers by environment]
  F --> G[Rehearsed rollback in staging]
```

1. **Read-only judgment steps.** Use `claude -p` in a pipeline job. Triage a failed build, summarize a flaky test, or draft the changelog.
2. **Write steps behind existing gates.** Examples are fixing lint, updating generated docs, and addressing review comments through `@claude` mentions.
3. **Writes arrive as a PR.** Branch protection gates them. The agent has no route to push to main.
4. **Sandboxed execution.** Agent jobs run in containers. A network policy applies. They use short-lived scoped tokens. They hold no production credentials by default.
5. **Deployment as MCP tools.** Deploy, status, and rollback become tools. They are scoped per environment. The agent's powers form an allowlist, not a shell script with credentials.
6. **Tiered autonomy.** In development, the agent deploys freely. In production, the agent prepares the release. The release manager authorizes it. A hook enforces the gate. Staging sits in the middle.
7. **Rehearsed rollback.** Rollback is a single command. The agent can run it. Teams exercise it regularly in staging.

#### Triage step example

The source uses this pipeline step to triage a failed build.

```yaml
- name: Triage failed build
  if: failure()
  run: >
    claude -p "Read the build log at out/build.log. Identify the most likely cause, say whether the failure looks flaky or real, and write a three-line summary for the PR thread." >> triage.md
```

::: trap
**Watch out.** Letting the agent write before the gates exist. The right idea: start with read-only judgment steps. Add write steps only behind gates.
:::

#### One server per environment

The source uses a separate MCP server for each environment. An allowlist rule names the server and the tool. It does not name the arguments. So separate servers let an allowlist tell staging from production.

The servers are set up in the project's `.mcp.json`.

```json
{
  "mcpServers": {
    "deploy-dev": {
      "type": "http",
      "url": "https://deploy.example.com/mcp/dev",
      "headers": { "Authorization": "Bearer ${DEPLOY_DEV_TOKEN}" }
    },
    "deploy-staging": {
      "type": "http",
      "url": "https://deploy.example.com/mcp/staging",
      "headers": { "Authorization": "Bearer ${DEPLOY_STAGING_TOKEN}" }
    },
    "deploy-prod": {
      "type": "http",
      "url": "https://deploy.example.com/mcp/prod",
      "headers": { "Authorization": "Bearer ${DEPLOY_PROD_TOKEN}" }
    }
  }
}
```

Every server offers the same three tools.

| Tool | Input | Returns |
|---|---|---|
| `release` | Version, and in production a ticket | The release ID, once the rollout finishes |
| `status` | None | Waits until five minutes after the last release. Then returns each endpoint's 5xx rate over that time. |
| `rollback` | None | The version that is live again |

::: trap
**Watch out.** Using one MCP server for every environment. The right idea: one server per environment, so the allowlist can tell them apart.
:::

#### Staging job

The staging job runs on a push to main. It pre-approves the three tools on the staging server and no others. It holds only the staging token. So the other two servers give the job no valid token and refuse it.

```mermaid
flowchart TD
  A[Push to main] --> B[Claude runs staging job]
  B --> C[Call release on staging]
  C --> D[Call status after five minutes]
  D --> E[Check 5xx rate against the limit]
  E --> F[Keep the release]
  E --> G[Call rollback]
```

```yaml
- name: Release to staging and roll back if it is unhealthy
  env:
    ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
    DEPLOY_STAGING_TOKEN: ${{ secrets.DEPLOY_STAGING_TOKEN }}
  # no other environment's token
  run: >
    claude -p "Release version ${{ github.sha }} of the claims portal to staging, then call status. If the 5xx rate on any endpoint is over 1%, roll back. Finish with three lines for the release notes: what you released, what status reported, and whether you rolled back." --allowedTools "mcp__deploy-staging__release,mcp__deploy-staging__status,mcp__deploy-staging__rollback" --permission-mode dontAsk >> release-notes.md
```

::: example
**Example.** The staging prompt releases the version to staging and calls `status`. If the 5xx rate on any endpoint is over 1%, it rolls back. It ends with three lines for the release notes.
:::

#### What dontAsk does

- In `dontAsk` mode, Claude Code denies any call that would otherwise prompt.
- A deployment tool that is off the list is refused.
- The job never waits for an answer.

::: trap
**Watch out.** Thinking `dontAsk` lets every call through. The right idea: `dontAsk` denies any call that would otherwise prompt. Tools off the list are refused.
:::

#### Tiers by environment

One PreToolUse hook on the release tools decides per environment. The source writes it out in the hooks as approval gates play. Not in source: the hook code.

| Environment | Tools on the allowlist | What happens to release | Who approves |
|---|---|---|---|
| Dev | `release`, `status`, `rollback` | The hook allows it | Nobody |
| Staging | `release`, `status`, `rollback` | The hook asks, or allows it from the pipeline on main | The engineer, or the approved merge |
| Production | `status`, `rollback` | Denied unless the hook allows it | The release manager, through the change ticket |

- In production, `dontAsk` mode still runs a call that a PreToolUse hook approves.
- With `release` off the allowlist, the hook's allow is the only way through.
- Production fails closed. A release is denied if the hook fails to run.
- `rollback` stays on the allowlist. It is a runbook approved in advance.
- With managed settings that set `allowManagedHooksOnly`, the hook must be in the managed settings.
- With `allowManagedMcpServersOnly`, the servers must be on the managed allowlist.

::: trap
**Watch out.** Assuming a production release goes ahead when the hook breaks. The right idea: production fails closed. The release is denied if the hook fails to run.
:::

::: trap
**Watch out.** Thinking `rollback` needs the same gate as `release`. The right idea: `rollback` stays on the allowlist because it is a runbook approved in advance.
:::

Checkpoints: none. The source has no checkpoint or quiz items for this lesson.

#### Governance

The governing principle: the agent may act up to the production gate. It cannot pass the gate.

- **Branch protection.** Anything the agent writes becomes a PR. There is no direct path to main.
- **Production deploy hook.** The hook blocks the release until a named release manager authorizes it.
- **Agent identity.** Each non-interactive run acts under the agent's own identity. The pipeline log separates what the agent did from what the engineer did.
- **Permission tiers.** Each environment sets how much the agent may do on the way to the gate.

::: key
**Remember.** The agent may act up to the production gate and cannot pass it.
:::

::: trap
**Watch out.** Thinking the agent acts as the engineer who started the run. The right idea: the agent acts under its own identity. The log shows the difference.
:::

#### Measuring it

| Indicator | Type | What to measure | Source |
|---|---|---|---|
| Share of pipeline failures triaged without paging a human | Leading | The share of failures triaged without paging a human | CI/CD pipeline logs |
| DevOps Research and Assessment (DORA) measures | Lagging | DORA measures | The CI system and deployment tooling already emit them |

::: trap
**Watch out.** Calling DORA the leading indicator. The right idea: triage share is leading. DORA is lagging.
:::

::: key
**Remember.** Leading: triage share. Lagging: DORA measures.
:::

::: example
**Example.** The triage step writes a three-line summary to `triage.md` after each failed build. The staging step writes three lines to `release-notes.md`.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Writing a handler for web search | It is a server tool. Add one entry to tools. | L1 |
| Sending a `tool_result` back for web search | Not needed. Anthropic runs the search. | L1 |
| Reading only the first text block | Join every text block. | L1 |
| Writing `https://` in `allowed_domains` | Use bare domains. Subdomains are included. | L1 |
| Treating `pause_turn` as the end | Send the content back with the same tools. | L1 |
| Thinking dynamic filtering is an extra step | It is on by default for Claude 4.6 and later. | L1 |
| Assuming web search is free | Each search is billed on top of token costs. | L1 |
| Assuming every cloud platform offers web search | Not every cloud platform offers it. | L1 |
| Using one MCP server for all environments | One server per environment. The allowlist matches server and tool names. | L2 |
| Thinking `dontAsk` allows everything | `dontAsk` denies calls that would otherwise prompt. | L2 |
| Assuming a failed hook lets production release through | Production fails closed. The release is denied. | L2 |
| Letting the agent push to main | Writes arrive as a PR through branch protection. | L2 |
| Letting the agent release to production alone | The release manager authorizes through the change ticket. | L2 |
| Calling DORA the leading indicator | Triage share is leading. DORA is lagging. | L2 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Tool type | `web_search_20260209` | L1 |
| Tool name | `web_search` | L1 |
| Demo model | `claude-sonnet-5` (Claude Sonnet 5) | L1 |
| Demo recorded | September 2026 | L1 |
| Standards cited by Meridian | Four Canadian engineering standards, by clause | L1 |
| Allowed sites | `csagroup.org`, `cwbgroup.org`, `ontario.ca`, `canada.ca` | L1 |
| Dynamic filtering | Default on Claude 4.6 and later, in `web_search_20260209` and later | L1 |
| Stop reason to continue | `pause_turn` | L1 |
| Search result block | `web_search_tool_result`, with `title` and `url` | L1 |
| Meridian results | Two check out. One checks out except its subclause number. One is wrong. | L1 |
| MCP servers | `deploy-dev`, `deploy-staging`, `deploy-prod` | L2 |
| Tools on each server | `release`, `status`, `rollback` | L2 |
| Status wait | Five minutes after the last release | L2 |
| Rollback limit in the example | 5xx rate over 1% | L2 |
| Permission mode | `dontAsk` | L2 |
| Staging trigger | Push to main | L2 |
| Production allowlist | `status`, `rollback` | L2 |
| Managed setting flags | `allowManagedHooksOnly`, `allowManagedMcpServersOnly` | L2 |
| Model access options | Amazon Bedrock, Microsoft Foundry, Vertex AI | L2 |
| Maintenance stage | Stage 6: Maintain | L2 |
| Files in the examples | `out/build.log`, `triage.md`, `release-notes.md`, `.mcp.json` | L2 |

## Self-test

The source has no checkpoint or quiz items. These questions test recall from the source.

1. What name must the web search entry use?
2. Do you write a handler for web search?
3. Which field limits search results to named sites?
4. Should `allowed_domains` items start with `https://`?
5. Which stop reason means Claude should continue?
6. Which text blocks do you join for the full answer?
7. Which block lists the search results?
8. Which models use dynamic filtering by default for `web_search_20260209`?
9. Why does Meridian use `allowed_domains`?
10. Why does each environment get its own MCP server?
11. What does `dontAsk` mode do with a call that would prompt?
12. What happens to a production release when the hook fails to run?
13. Which tools are on the production allowlist?
14. Who authorizes a production release?
15. How do agent writes reach main?
16. What is the leading indicator for pipeline health?
17. Which measures are the lagging indicator?
18. When does the closing the loop play call rollback?
19. How long does `status` wait after the last release?
20. Which step does the build-up order start with?

### Answers

1. `web_search`.
2. No. It is a server tool. Anthropic runs it.
3. `allowed_domains`.
4. No. Write a bare domain. Subdomains are included.
5. `pause_turn`. Send the content back as an assistant message.
6. Every text block.
7. `web_search_tool_result`.
8. Claude 4.6 and later models.
9. Meridian can stand behind only official sources.
10. The allowlist matches server and tool names, not arguments. Separate servers tell environments apart.
11. It denies the call. The job does not wait.
12. The release is denied. Production fails closed.
13. `status` and `rollback`.
14. The release manager, through the change ticket.
15. As a pull request, through branch protection.
16. The share of pipeline failures triaged without paging a human.
17. DORA measures.
18. When a control band is breached. This is Stage 6: Maintain.
19. Five minutes.
20. Read-only judgment steps.

# Production Integration, Reliability, and Knowledge Grounding cheatsheet

```markmap
# Production Integration and Grounding
## Web search
### Server tool, one entry
### Allowed domains as bare domains
### Join every text block
### Pause turn then continue
## CI/CD and deployment
### Judgment steps first
### Writes arrive as pull requests
### One MCP server per environment
### Tiered gates and fail closed
### Rehearsed rollback and metrics
```

## Web search (L1)

| Concept | What to pick or do | Trap |
|---|---|---|
| Tool entry | Type `web_search_20260209`, name `web_search` | Writing a handler |
| Site limit | `allowed_domains`, bare domains, subdomains included | Writing `https://` |
| Answer text | Join every text block | Reading only the first block |
| Sources | `web_search_tool_result`, each with `title` and `url` | Looking for sources in the text |
| Long turn | `stop_reason` of `pause_turn`, send content back with same tools | Treating it as final |
| Filtering | On by default for Claude 4.6 and later | Adding an extra step |
| Cost | Billed on top of token costs | Assuming it is free |
| Platform | Not every cloud platform offers it | Assuming it is everywhere |

## CI/CD and deployment (L2)

| Concept | What to pick or do | Trap |
|---|---|---|
| Judgment steps | `claude -p`, read-only first | Writing before gates exist |
| Write steps | Behind existing gates, as a PR | Pushing to main |
| Sandbox | Scoped, short-lived tokens, no standing production credentials | Giving standing production access |
| Deployment | MCP tools: `release`, `status`, `rollback` | One server for all environments |
| Allowlist | Names server and tool, not arguments | Expecting `dontAsk` to allow everything |
| Dev | Hook allows `release` | Assuming an approval is needed |
| Staging | Hook asks, or allows from main | Skipping the hook |
| Production | `status` and `rollback` on the list. Release needs the hook and the release manager | Releasing without the release manager |
| Hook failure | Production fails closed. Release is denied | Assuming a failed hook allows release |
| Rollback | Single command, rehearsed in staging | Learning it during an incident |
| Metrics | Leading: triage share. Lagging: DORA measures | Swapping leading and lagging |

## Decision rules

1. If the answer needs facts after training, then add the web search tool.
2. If only official sites are allowed, then list them in `allowed_domains`.
3. If a domain has `https://`, then remove the scheme and keep the bare domain.
4. If `stop_reason` is `pause_turn`, then send the content back with the same tools.
5. If the response has several text blocks, then join all of them.
6. If a reference must be checked, then compare it with the official source.
7. If a pipeline step only needs judgment, then use `claude -p` and keep it read-only.
8. If the agent must change code, then the change arrives as a pull request.
9. If the agent wants to push to main, then block it. Branch protection has no direct route.
10. If a job needs deployment, then expose `release`, `status`, and `rollback` as MCP tools.
11. If there are three environments, then use three MCP servers.
12. If the environment is dev, then the hook allows `release`.
13. If the environment is staging, then the hook asks, or allows from the pipeline on main.
14. If the environment is production, then the release manager authorizes through the change ticket.
15. If the production hook fails to run, then the release is denied.
16. If a tool is off the allowlist in `dontAsk` mode, then the call is refused.
17. If a rollback is needed, then run the rehearsed single command.
18. If a control band is breached, then the closing the loop play calls rollback.
19. If the agent runs non-interactively, then its log shows the agent identity.
20. If you measure pipeline health, then the leading indicator is the triage share.
21. If you need the lagging view, then use DORA measures.
22. If `allowManagedHooksOnly` is set, then define the hook in managed settings.
23. If `allowManagedMcpServersOnly` is set, then the servers must be on the managed allowlist.
24. If traffic must stay on the organization's cloud agreement, then use Amazon Bedrock, Microsoft Foundry, or Vertex AI.
25. If you start a CI pipeline, then set up AI in the PR review loop and hooks first.

## Checkpoint answers

No checkpoint items in source. The table is not needed.

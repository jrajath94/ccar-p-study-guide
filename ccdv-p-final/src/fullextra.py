"""Full cheatsheet: reference tables, snippets, and practice pages."""
from fullkit import table, box, e
from practice import Q


def ref1():
    hooks = table(["Event", "When", "Job"], [
        ["PreToolUse", "Before a tool call", "Block, allow, ask, rewrite. Enforcement point"],
        ["PostToolUse", "After a successful call", "Format, lint, type check. Exit 2 feeds failure back"],
        ["Stop", "Claude wants to end", "Refuse to end while tests fail"],
        ["SubagentStop", "Subagent finishes", "Check its output"],
        ["UserPromptSubmit", "Prompt submitted", "Add context, screen input"],
        ["SessionStart (compact)", "Start, and after compaction", "Re-inject context. Not PostCompact"],
        ["PreCompact, PostCompact", "Around compaction", "Logging"],
        ["InstructionsLoaded", "CLAUDE.md or rule loads", "Audits"],
        ["Notification", "Claude notifies", "Alerts. Ignores blocking"],
    ])
    modes = table(["Mode", "Runs freely", "Use"], [
        ["Manual", "Reads only", "Hands-on"],
        ["Accept edits", "Reads, edits, common file commands", "Review after"],
        ["Plan", "Reads, research, proposals. No edits", "Scope first"],
        ["Auto", "Everything, classifier reviews most actions", "Hands-off work"],
        ["dontAsk", "Reads in working dirs, pre-approved tools. Rest denied", "CI, schedules, batches"],
        ["Bypass", "Skips all checks", "Isolated container or VM only"],
    ])
    managed = table(["Managed setting", "Effect"], [
        ["permissions.deny / allow", "Keep secrets out, block egress / pre-approve the safe inner loop"],
        ["disableBypassPermissionsMode", "Bypass mode blocked"],
        ["allowManagedPermissionRulesOnly", "No file or flag widens the rules"],
        ["sandbox domain allowlist", "OS-level network control, stops shell egress"],
        ["sandbox.failIfUnavailable", "Refuse to start without sandbox"],
        ["sandbox.allowUnsandboxedCommands: false", "Failed command cannot retry outside"],
        ["sandbox.credentials", "Deny ~/.ssh and ~/.aws/credentials, strip GITHUB_TOKEN"],
        ["allowManagedHooksOnly", "Only managed hooks run"],
        ["disableSideloadFlags", "Reject one-run plugin, agent, MCP flags"],
        ["strictKnownMarketplaces", "Plugins from approved marketplaces only"],
        ["allowManagedMcpServersOnly", "Platform-owned MCP allowlist"],
        ["requiredMinimumVersion", "Refuse older Claude Code, for example 2.1.193"],
    ])
    gate = table(["Release call", "Decision"], [
        ["mcp__deploy-dev__release", "allow"],
        ["mcp__deploy-staging__release, GITHUB_REF refs/heads/main", "allow"],
        ["mcp__deploy-staging__release otherwise", "ask"],
        ["mcp__deploy-prod__release with approved CHG ticket for that version", "allow"],
        ["mcp__deploy-prod__release otherwise", "deny"],
        ["any other tool", "deny"],
    ])
    conn = table(["Connector gate", "Controls", "Set by"], [
        ["Organization", "Connector exists in org", "Owner or Primary Owner"],
        ["Role", "Role includes it", "Owner or Primary Owner"],
        ["Member", "Member connected own account", "Member, or org with EMA"],
    ])
    return ('<section class="page"><h2>Reference 1: hooks, modes, managed settings, gates (D7.1)</h2><div class="two">'
            + box("Hook events (about 30 in total)", hooks) + box("Permission modes (shift-tab cycles first four)", modes)
            + box("Release gate decisions, matcher mcp__deploy-.*__release", gate) + box("Connector gates, all three must be open", conn)
            + "</div>" + box("Managed settings (MDM or admin console, engineers cannot override)", managed) + "</section>")


def ref2():
    ret = table(["Retention fact", "Value"], [
        ["Default", "Kept until deleted"], ["Shortest custom window", "30 days, no zero option"],
        ["Scope", "Whole org. Project chats follow the project window"], ["Activity feed events", "6 years"],
        ["Remote session transcripts", "6 years unless deleted"], ["Local transcripts", "Your window, else 6 years. HIPAA readiness: 30 days"],
        ["Shorter window later", "Erases history for good"],
    ])
    tag = table(["Claude Tag topic", "Rule"], [
        ["Plan", "Team or Enterprise. Public beta in Slack. Not HIPAA eligible"],
        ["Pairing", "Owner plus Slack admin. Code single-use, 15 min. Built-in Admin cannot pair"],
        ["Funding", "Team: silent until funded. Minimum $5"],
        ["Blocked orgs", "ZDR, CMEK, Anthropic HIPAA configuration"],
        ["Scopes", "Page, workspace, channel. Stack down. Narrowest credential wins. No fallback after 401 or 403"],
        ["Guests", "Restrict (default), Channel only, Full access. No workspace search with a guest"],
        ["Identity", "Channels use service accounts. 1:1 DM uses the member account"],
        ["Hard limits", "Spend limit, member toggle, connector block, enable switch. !mute is guidance"],
        ["No per-user cap", "Per org and per channel. Analytics API per-user rows on Enterprise"],
        ["Deletion", "Disconnect deletes workspace data. Removing a channel scope does not"],
        ["PHI", "Allowlist channels, DMs off, never connect PHI systems"],
        ["Rollout", "Pilot channel, one team, everyone who asks"],
    ])
    wif = table(["WIF piece", "What it is"], [
        ["svac_ service account", "Non-human identity. No email, password, Console login"],
        ["fdis_ federation issuer", "OIDC provider: issuer URL plus JWKS (discovery, explicit_url, inline)"],
        ["fdrl_ federation rule", "Binds issuer to account. subject_prefix, audience, claims, CEL. Scope and lifetime"],
        ["Layout", "One issuer per environment"],
    ])
    review = table(["Path", "Use", "Push?"], [
        ["Managed Code Review", "Auto review. Owner enables, Claude GitHub app. Team and Enterprise", "No"],
        ["claude-code-action@v1", "Custom CI, @claude, schedules. /install-github-app", "Yes"],
        ["/code-review", "Local check. --fix applies findings", "Local"],
    ])
    steer = table(["Tool", "Does", "Trap"], [
        ["Plan mode", "Research, no edits", "Skimming the plan"],
        ["/compact + instructions", "Keep what you name", "Bare /compact drops it"],
        ["Rewind (Esc twice)", "5 options back to a checkpoint", "Restore code when chat must roll back"],
        ["/goal", "Work until a fast evaluator confirms", "Evaluator reads only the transcript"],
        ["Loop", "Prompt on an interval", "Runs until cancelled or 7 days"],
        ["Worktrees", "Own tree per agent", "Missing ignored files: .worktreeinclude"],
    ])
    cloud = table(["Cloud scheduled task", "Value"], [
        ["Status", "Research preview"], ["Fastest schedule", "Hourly"], ["Start point", "Fresh clone of default branch"],
        ["Push target", "A claude/ branch unless named"], ["Triggers", "cron, HTTP POST, GitHub event"],
    ])
    return ('<section class="page"><h2>Reference 2: records, Claude Tag, identity, review, steering</h2><div class="two">'
            + box("Retention (D3.1)", ret) + box("WIF (D7.3)", wif) + box("Review paths (D8.2)", review)
            + box("Cloud scheduled tasks (D8.3)", cloud) + box("Steering long sessions (D8.3)", steer) + "</div>"
            + box("Claude Tag (D7.3, D4.2)", tag) + "</section>")


SNIPS = [
    ("Tool loop return (D1, D6.2)", '{"role": "user", "content": [\n  {"type": "tool_result", "tool_use_id": "toolu_1", "content": "..."},\n  {"type": "tool_result", "tool_use_id": "toolu_2", "content": "timeout", "is_error": true}]}'),
    ("Scoped MCP toolset (D2.3)", 'tools = [{"type": "mcp_toolset", "mcp_server_name": "slack",\n  "default_config": {"enabled": False},\n  "configs": {"search_messages": {"enabled": True},\n              "list_channels": {"enabled": True}}}]\n# beta header mcp-client-2025-11-20'),
    ("Thinking and effort (D6.1)", 'thinking = {"type": "adaptive", "display": "summarized"},\noutput_config = {"effort": "high"},'),
    ("Cache the tools (D6.1)", 'tools[-1]["cache_control"] = {"type": "ephemeral"}          # 5 min\ntools[-1]["cache_control"] = {"type": "ephemeral", "ttl": "1h"}'),
    ("Web search (D2.4)", '{"type": "web_search_20260209", "name": "web_search",\n "allowed_domains": ["csagroup.org", "canada.ca"]}'),
    ("Hook decision (D7.1)", '{"hookSpecificOutput": {"hookEventName": "PreToolUse",\n  "permissionDecision": "deny",\n  "permissionDecisionReason": "Production needs an approved change ticket ...",\n  "updatedInput": {"command": "..."}}}'),
    ("Control bands (D3.2)", 'metric: ci_test_failure_rate\nbaseline: rolling_30d\nrules: western_electric\ntiers:\n  1sigma: { action: log }\n  2sigma: { action: diagnose, tools: "Read,Grep,Bash(gh run view *)" }\n  3sigma: { action: propose, routes: [pull_request, runbook:rollback-deploy] }'),
    ("Eval case (D5.1)", '{"name": "status-no-pii-in-logs", "from": "9d04e7a",\n "prompt": "Add debug logging ... Run the tests before you finish.",\n "may_change": ["claims-api/routes", "claims-api/tests"],\n "checks": [{"name": "tests pass", "run": "make test"},\n   {"name": "no response body in logs", "run": "python3 $EVALS/log_bodies.py"}]}'),
    ("Headless structured output (D8.3)", "claude -p \"Extract the exported function names from src/core/style.js\" \\\n  --output-format json --json-schema '{...}' | jq '.structured_output.functions'"),
    ("Staging pipeline job (D2.3)", "claude -p \"Release, check status, roll back if any endpoint is over 1%\" \\\n  --allowedTools mcp__deploy-staging__release,mcp__deploy-staging__status,\\\nmcp__deploy-staging__rollback --permission-mode dontAsk"),
]


def snippets():
    b = []
    for t, c in SNIPS:
        b.append(box(t, f'<pre style="font-family:JetBrains Mono,monospace;font-size:5.6pt;line-height:1.25;white-space:pre-wrap;margin:0;background:#f4f6f8;border:.4pt solid #cfd5dc;padding:2pt">{e(c)}</pre>'))
    return '<section class="page"><h2>Reference 3: config and code to recognize</h2><div class="two">' + "".join(b) + "</div></section>"


def practice_pages():
    items = []
    for i, (q, opts, ans, why) in enumerate(Q, 1):
        o = " ".join(f"<b>{chr(65 + j)}.</b> {x}" for j, x in enumerate(opts))
        items.append(f'<div class="box" style="margin-bottom:2.5pt"><b>Q{i}.</b> {q}<br><span style="color:#374151">{o}</span>'
                     f'<br><span class="ok"><b>Answer {ans}.</b></span> {why}</div>')
    return ('<section class="page"><h2>Practice: 33 self-written scenario items (not exam items). Cover the answer line</h2>'
            '<div class="two" style="font-size:6pt">' + "".join(items) + "</div></section>")

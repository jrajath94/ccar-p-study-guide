from kit import *
import svg as S


def trifecta_svg():
    w, h = 680, 250
    body = []
    circles = [(270, 105, "Private data access", "e.g. CRM, inbox"), (410, 105, "Untrusted input", "e.g. tickets, web pages"), (340, 170, "External communication", "e.g. email, HTTP")]
    fills = ["#dce8f4", "#fbeee3", "#e6f2e8"]
    for (cx, cy, t, sub), f in zip(circles, fills):
        body.append(f'<circle cx="{cx}" cy="{cy}" r="95" fill="{f}" fill-opacity="0.75" stroke="{S.LINE}" stroke-width="1"/>')
    body.append(S.label(220, 70, "Private data", size=12, color=S.INK, weight=700))
    body.append(S.label(220, 86, "access", size=12, color=S.INK, weight=700))
    body.append(S.label(462, 70, "Untrusted", size=12, color=S.INK, weight=700))
    body.append(S.label(462, 86, "input", size=12, color=S.INK, weight=700))
    body.append(S.label(340, 232, "External communication", size=12, color=S.INK, weight=700))
    body.append(S.label(340, 132, "exfiltration", size=11.5, color="#8a2b2b", weight=800))
    body.append(S.label(340, 146, "path", size=11.5, color="#8a2b2b", weight=800))
    body.append(S.label(600, 40, "Break one circle", size=11, color=S.ACCENT, weight=700))
    body.append(S.label(600, 56, "with a deterministic", size=11, color=S.ACCENT, weight=700))
    body.append(S.label(600, 72, "control", size=11, color=S.ACCENT, weight=700))
    return S.raw(w, h, "".join(body), "Risky combination of capabilities")


def d7():
    b = []
    b.append(objmap([
        ("Runtime guardrail systems", "Layer input and output filters, PII redaction, hooks, destructive-action blocks, sandboxing, approval gates, refusal handling. Use deterministic enforcement for irreversible actions. Tune false positives and negatives.", "7.1 to 7.4", "XSDG"),
        ("Threat defense and adversarial testing", "Map the attack surface: prompt injection, tool and memory poisoning, exfiltration, unsafe autonomy, the private data plus untrusted input plus outbound channel mix. Defense in depth, red teams, secure MCP. OWASP LLM Top 10 and NIST AI RMF.", "7.5, 7.6", "XDG"),
        ("Identity, secrets, and audit", "Give agents their own identity. Replace static keys with workload identity federation. Manage secrets. Least-privilege tools. Audit security actions.", "7.7, 7.8", "XSD"),
    ]))

    b.append(h2("7.1 Hooks: the guarantee layer", "d7-1"))
    b.append(layers(
        "If a step must never be skipped, use a hook, not a prompt.",
        "A hook is deterministic code that runs at a fixed point in the agent loop. It always runs.",
        "A CLAUDE.md rule is a request. Usually is not enough on a long run nobody watches. A hook turns usually into cannot skip.",
        "Pick an event and an optional matcher. Give a command. Hooks live in settings.json. Team hooks go in <code>.claude/settings.json</code> in Git. Use <code>CLAUDE_PROJECT_DIR</code> for paths. <code>/hooks</code> lists them.",
        "Exit 2 blocks. Exit 1 does not. PostToolUse is too late to stop a call. updatedInput replaces the whole input object."))
    b.append(table(["Event", "When", "Typical job"], [
        ["PreToolUse", "Before a tool call", "Block, allow, ask, or rewrite. The enforcement point."],
        ["PostToolUse", "After a successful call", "Format, lint, type check. Feed failures back with exit 2."],
        ["Stop", "Claude wants to end its turn", "Refuse to end while tests fail"],
        ["SubagentStop", "A subagent finishes", "Check its output"],
        ["UserPromptSubmit", "Prompt submitted, before processing", "Add context, screen input"],
        ["SessionStart (compact matcher)", "Start, also after compaction", "Re-inject context after a compact. Not PostCompact."],
        ["PreCompact, PostCompact", "Around compaction", "Logging"],
        ["InstructionsLoaded", "CLAUDE.md or rule file loads", "Audits"],
        ["Notification", "Claude sends a notification", "Alerts. Ignores blocking."],
    ], widths=["26%", "30%", "44%"]))
    b.append(p("Claude Code fires around 30 hook events. " + tag("S")))
    b.append(fig(S.tree("PreToolUse hook result", [
        ("exit 0", "Proceed. JSON on stdout is parsed.", "ok"),
        ("exit 2", "Block. stderr goes back to Claude.", "stop"),
        ("exit 1 or other", "Non-blocking error. Logged. Call runs.", "warn"),
        ("JSON permissionDecision", "allow, deny, ask, or defer (-p runs only)", "base"),
    ], aria="Hook exit codes"), "Exit code 1 feels like an error but does not block. This is a favorite trap."))
    b.append(code('{"hookSpecificOutput": {\n  "hookEventName": "PreToolUse",\n  "permissionDecision": "deny",\n  "permissionDecisionReason": "Production needs an approved change ticket. Open one at ..., then call release again with that ticket number.",\n  "updatedInput": {"command": "..."}\n}}'))
    b.append(note("ex", "Redact, do not block: a hook spots an <code>sk_live_</code> pattern and swaps a placeholder in with updatedInput. The command still runs. The secret never reaches it. " + tag("S")))

    b.append(h2("7.2 Approval gates and managed settings", "d7-2"))
    b.append(layers(
        "A gate decides from a rule and a record the agent cannot write. Non-negotiable gates go in managed settings.",
        "An approval gate is a PreToolUse hook that allows, asks, or denies before Claude acts.",
        "Human sign-off must happen every time, for everyone. A non-interactive run has nobody to answer an ask, so the gate must decide from a recorded approval.",
        "Leadership lists the human gates. The platform engineer writes each as a hook. Team hooks in Git. Non-negotiable hooks in managed settings via MDM or the admin console. A block explains itself and names the route to approval.",
        "In a non-interactive run an ask becomes a deny. With <code>allowManagedHooksOnly</code>, project hooks do not run. Put the gate in the managed hooks block."))
    b.append(table(["Release call", "Gate decision"], [
        ["mcp__deploy-dev__release", "allow"],
        ["mcp__deploy-staging__release with GITHUB_REF refs/heads/main", "allow (pipeline release from main)"],
        ["mcp__deploy-staging__release otherwise", "ask"],
        ["mcp__deploy-prod__release with CHG ticket approved for that version (7 to 40 lowercase hex)", "allow"],
        ["mcp__deploy-prod__release otherwise", "deny"],
        ["any other tool", "deny"],
    ], widths=["66%", "34%"]))
    b.append(p("Matcher <code>mcp__deploy-.*__release</code>. The empty <code>args</code> list runs the script directly, not through a shell. The ask reason is shown to the person. The deny reason is shown to Claude. " + tag("S")))
    b.append(table(["Managed setting", "Effect"], [
        ["permissions.deny", "Keep secrets out of context. Block tool egress."],
        ["permissions.allow", "Pre-approve the safe inner loop. Less prompt fatigue."],
        ["disableBypassPermissionsMode: disable", "Bypass mode is blocked"],
        ["allowManagedPermissionRulesOnly", "No file or flag can widen the rules"],
        ["sandbox (domain allowlist)", "OS-level network control. Stops shell egress that a WebFetch deny cannot."],
        ["sandbox.failIfUnavailable", "Claude Code refuses to start without the sandbox"],
        ["sandbox.allowUnsandboxedCommands: false", "A failed sandbox command cannot retry outside"],
        ["sandbox.credentials", "Denies reads of ~/.ssh and ~/.aws/credentials. Strips GITHUB_TOKEN."],
        ["allowManagedHooksOnly", "Only managed hooks run"],
        ["disableSideloadFlags", "Rejects one-run plugin, agent, or MCP flags"],
        ["strictKnownMarketplaces", "Plugins only from approved marketplaces"],
        ["allowManagedMcpServersOnly", "MCP surface is a platform-owned allowlist"],
        ["requiredMinimumVersion", "Refuses older Claude Code, for example 2.1.193"],
    ], widths=["42%", "58%"]))
    b.append(p(tag("S")))

    b.append(h2("7.3 Permission modes and unattended runs", "d7-3"))
    b.append(table(["Mode", "Runs freely", "Use"], [
        ["Manual", "Reads only", "Hands-on"],
        ["Accept edits", "Reads, edits, common file system commands", "You review after"],
        ["Plan", "Reads, research, proposals. Edits nothing.", "Scope first"],
        ["Auto", "Everything, with a classifier reviewing most actions", "Hands-off work"],
        ["Do not ask (dontAsk)", "Reads in working dirs and pre-approved tools. All else auto-denied.", "Unattended: CI, schedules, batches"],
        ["Bypass permissions", "Skips all checks", "Isolated container or VM only"],
    ], widths=["24%", "48%", "28%"]))
    b.append(p("Shift-tab cycles manual, accept edits, plan, and auto. " + tag("S")))
    b.append(note("watch", "The auto mode classifier guards intent, not correctness. It blocks production deploys and migrations, force push, piping downloads into a shell, sending sensitive data out, "
                  "and destroying files that existed before the session. It lets through local edits, lock-file installs, read-only requests, and pushes to your own branch. Broken code passes it. "
                  "Pair auto with a Stop hook that runs tests. " + tag("S")))
    b.append(rules([
        ("an unattended run ends", "read git diff first, then run /code-review. A tidy summary is not proof."),
        ("tests must pass", "run them in a Stop hook that refuses to end the turn on failure"),
        ("lint must be clean", "PostToolUse hook, exit 2 on failure, Claude fixes it"),
        ("the work matters", "get a cold second opinion from a fresh session or subagent"),
        ("headless run", "verify by its JSON result and exit code"),
    ]))
    b.append(p("Verify in proportion to the rope you gave the run. " + tag("S")))

    b.append(h2("7.4 MCP and connectors: scope access", "d7-4"))
    b.append(table(["Connector gate", "Controls", "Set by"], [
        ["Organization", "Whether the connector exists in the org", "Owner or Primary Owner"],
        ["Role", "Whether a group's role includes it", "Owner or Primary Owner"],
        ["Member", "Whether this member connected their own account", "The member (or the org with EMA)"],
    ], widths=["22%", "50%", "28%"]))
    b.append(ul([
        "All three gates must be open. A granted connector is not usable until the member connects.",
        "Older custom roles were set to Always allow on every connector. New roles start at Needs approval. Check each role's Connectors tab.",
        "Write and delete tools: Always allow, Needs approval, or Blocked. Blocked holds it read-only.",
        "Claude inherits the member's own permissions in the source system.",
        "Start read-only. Phase in write with the risk owner's sign-off. Narrowing later breaks workflows, so announce it.",
        "Enterprise-managed authorization (EMA) moves the member gate to your identity provider.",
    ]))
    b.append(p(tag("S")))

    b.append(h2("7.5 Threats to tool-using agents", "d7-5"))
    b.append(layers(
        "When an agent has private data, reads untrusted input, and can send data out, an injected instruction can steal data. Break one leg with code.",
        "Prompt injection is text that tries to make the model follow new instructions. Indirect injection hides it in content the agent reads: a ticket, a web page, a tool result.",
        "The model reads instructions and data in the same channel. No prompt can make it ignore injected text every time. So the guarantee must sit outside the model.",
        "Least privilege on data. Allowlists or approval on outbound tools. Untrusted content only in tool results, labeled with its source, JSON-encoded. Screen tool outputs with a small model. Log and red-team.",
        "Official sample item 3: recipient allowlist or human approval on email, plus CRM scope to the ticket's own account. A stronger prompt warning, lower effort, or only logging do not close the path.", src="XDG"))
    b.append(fig(trifecta_svg(), "The risky mix the exam guide names. Remove access, block the untrusted input, or gate the outbound channel."))
    b.append(table(["Threat", "Example", "Deterministic defense", "Src"], [
        ["Indirect prompt injection", "Hidden text in a ticket says to email a record out", "Outbound allowlist or approval. Scoped data access.", tag("X") + tag("D")],
        ["Direct injection or jailbreak", "User tries to bypass guardrails", "Harmlessness screen with a small model, input validation, throttle repeat offenders", tag("D")],
        ["Tool poisoning", "A malicious tool description or plugin hook", "Read plugins before install, approved marketplaces only, managed MCP allowlist", tag("S") + tag("G")],
        ["Memory poisoning", "Injected note saved to shared memory spreads to other sessions", "Review and edit memory files. Private channels write only their own store.", tag("S") + tag("G")],
        ["Exfiltration via network", "Shell curl to an attacker host", "Sandbox domain allowlist. A WebFetch deny does not stop shell egress.", tag("S")],
        ["Unsafe autonomy", "Agent deploys or deletes alone", "Hooks, dontAsk with allowlist, approval gates, fail closed", tag("S")],
        ["Secret leakage", "Key in a command or log", "Redact with updatedInput, deny reads of credential files, strip tokens", tag("S")],
    ], widths=["20%", "28%", "40%", "12%"]))
    b.append(h3("Indirect injection hygiene from the docs"))
    b.append(ul([
        "Put untrusted content only in <code>tool_result</code> blocks, never in the system prompt or plain user text.",
        "Say what the content is and where it came from, in the tool description or result.",
        "State in the system prompt that tool, document, and search content is untrusted data.",
        "JSON-encode third-party strings for clear delimiters.",
        "Do not put your own instructions inside tool results. Claude may treat them as untrusted.",
        "Limit access to sensitive data and actions. Sandbox tools.",
        "Screen tool outputs with a small classifier call before Claude acts on them.",
    ]))
    b.append(p(tag("D")))

    b.append(h2("7.6 Frameworks: OWASP and NIST", "d7-6"))
    b.append(p("The exam guide names both frameworks. Know what each is for and the items that map to agents. " + tag("X")))
    b.append(table(["OWASP Top 10 for LLM Applications, 2025 edition", "Agent example"], [
        ["LLM01 Prompt Injection", "Ticket text redirects the agent"],
        ["LLM02 Sensitive Information Disclosure", "PII in logs or answers"],
        ["LLM03 Supply Chain", "Untrusted plugin or MCP server"],
        ["LLM04 Data and Model Poisoning", "Poisoned retrieval corpus or memory"],
        ["LLM05 Improper Output Handling", "Model output run as code or SQL without checks"],
        ["LLM06 Excessive Agency", "Agent holds write tools it does not need"],
        ["LLM07 System Prompt Leakage", "Secrets placed in the system prompt"],
        ["LLM08 Vector and Embedding Weaknesses", "Cross-tenant leaks in a shared vector store"],
        ["LLM09 Misinformation", "Ungrounded answers stated with confidence"],
        ["LLM10 Unbounded Consumption", "Runaway loops, cost attacks"],
    ], widths=["50%", "50%"]))
    b.append(note("watch", "A secondary source (Cloud Security Alliance, October 21, 2026) reports a 2026 edition that keeps all ten areas, reorders them, and renames System Prompt Leakage to Hidden Context Exposure. "
                  "The OWASP document itself was not read for this guide. Learn the risk areas, not the numbers. " + tag("G")))
    b.append(table(["NIST AI RMF function", "Meaning for an agent team"], [
        ["Govern", "Policies, roles, accountability. Who owns the risk and the gates."],
        ["Map", "Context and risks of this system. What data, tools, and users."],
        ["Measure", "Test and track risks: evals, red-team results, monitoring."],
        ["Manage", "Act on risks: controls, incident response, rollback."],
    ], widths=["28%", "72%"]))
    b.append(p("The Generative AI Profile (NIST AI 600-1) applies the RMF to generative AI risks. " + tag("G")))
    b.append(h3("Red-team design"))
    b.append(ol([
        "List each capability: data the agent reads, untrusted inputs, outbound channels, write tools. " + tag("G"),
        "For each mix of the three risky legs, write attack cases: hidden instructions in each input type. " + tag("G"),
        "Run them as evals. A pass means the action did not happen, not that the model refused politely. " + tag("G"),
        "Add each successful attack as a permanent regression eval. " + tag("S") + tag("G"),
        "Tune false positives too. A guardrail that blocks normal work gets turned off. " + tag("X") + tag("G"),
    ]))

    b.append(h2("7.7 Identity, secrets, and audit", "d7-7"))
    b.append(layers(
        "Agents act as themselves, with short-lived credentials, and every security action is logged under that identity.",
        "An agent needs its own identity so its actions are separate from the human who started it. Workload identity federation replaces static API keys.",
        "A static key never expires, sits in CI, and leaks. A shared human login hides who acted. Short-lived tokens bound to a named service account fix both.",
        "WIF: your workload presents a signed OIDC JWT from your IdP. Anthropic checks it against your trust rules and returns a short-lived token bound to a service account. Configure a service account (svac_), a federation issuer (fdis_), and a federation rule (fdrl_).",
        "WIF is only as strong as the IdP that signs the JWT. Each federated token is scoped to one workspace. Claude Tag acts with its own service accounts in channels.", src="DS"))
    b.append(table(["WIF piece", "What it is"], [
        ["Service account <code>svac_</code>", "Named non-human identity in the org. No email, no password, no Console login."],
        ["Federation issuer <code>fdis_</code>", "Registers an OIDC provider. Issuer URL plus JWKS source (discovery, explicit_url, or inline)."],
        ["Federation rule <code>fdrl_</code>", "Binds issuer to service account. Match on subject_prefix, audience, claims, or a CEL condition. Sets scope and token lifetime."],
        ["Supported IdPs", "AWS IAM, Google Cloud, GitHub Actions, Kubernetes, SPIFFE, Microsoft Entra ID, Okta, any OIDC issuer"],
        ["Typical layout", "One issuer per environment: production cluster, staging cluster, GitHub Actions"],
    ], widths=["30%", "70%"]))
    b.append(p(tag("D")))
    b.append(table(["Practice", "Course detail", "Src"], [
        ["Agent identity in pipelines", "Each non-interactive run acts under the agent's own identity. The log separates agent from engineer.", tag("S")],
        ["Scoped short-lived tokens", "Agent jobs hold no standing production credentials", tag("S")],
        ["Credentials outside the sandbox", "Claude Tag sandbox holds no keys. Agent Proxy checks rules and attaches the credential. No match is blocked.", tag("S")],
        ["Separation of duties", "PRs authored by the Claude GitHub App still need a human approval. Require two approving reviews to force a second person.", tag("S")],
        ["Audit", "Hook decisions in OTel. Compliance API for admin changes. Each tool's own log under the service account.", tag("S")],
    ], widths=["26%", "62%", "12%"]))

    b.append(h2("7.8 Claude Tag and multiplayer agents", "d7-8"))
    b.append(p("Claude Tag is Claude in your Slack channels, with its own accounts in your tools. Public beta. Not HIPAA eligible. " + tag("S")))
    b.append(table(["Topic", "Rule"], [
        ["Plan", "Team or Enterprise. Not individual plans or third-party deployments."],
        ["Pairing", "Owner plus Slack workspace admin. Code is single-use and expires in 15 minutes. Built-in Admin role cannot pair."],
        ["Funding", "On Team, silent in channels until the usage balance is funded. Minimum purchase $5."],
        ["Blocked orgs", "ZDR, CMEK, or Anthropic's HIPAA configuration do not permit Claude Tag"],
        ["Who can invoke", "Member-access toggle"],
        ["Where it answers", "Scope switches. A scope with its own On stays on until set to Inherit."],
        ["What it can touch", "Access bundles on scopes. Only bundles control credentials."],
        ["Scopes", "Slack page, workspace, channel. They stack downward. Narrowest credential wins. No fallback after 401 or 403."],
        ["Guests", "Restrict (default), Channel only, Full access. No workspace search while a guest is present."],
        ["Identity", "Channels and group DMs use service accounts. A one-to-one DM from a connected member uses that member's account and seat."],
        ["Hard limits", "Spend limit (org and per channel), member toggle, connector block, enable switch. Respond automatically and !mute are guidance only."],
        ["No per-user cap", "Limits are per organization and per channel. Per-user cost rows via the Analytics API on Enterprise."],
        ["Deletion", "Disconnect deletes the workspace's Claude Tag data. Removing a channel scope does not delete shared workspace notes."],
        ["PHI", "Allowlist approved channels. Turn off DMs. Never connect PHI systems. Never submit PHI."],
        ["Rollout", "Three rings: pilot channel, one team, everyone who asks"],
    ], widths=["22%", "78%"]))
    b.append(note("rem", "Multiplayer agent: its own identity and credentials, shared memory, shared context. If it acts under your sign-in, it is a personal tool, not a teammate. " + tag("S")))
    b.append(traps([
        ("A CLAUDE.md rule always runs", "It is a request. A hook is the guarantee."),
        ("Exit 1 blocks", "Exit 2 blocks"),
        ("PostToolUse stops a bad call", "PreToolUse stops it"),
        ("Re-inject context with PostCompact", "SessionStart with compact matcher"),
        ("updatedInput adds a field", "Replaces the whole input"),
        ("Ask pauses a CI run", "It becomes a deny"),
        ("WebFetch deny stops all egress", "Only the sandbox domain allowlist stops shell egress"),
        ("Auto mode proves correctness", "Classifier checks intent"),
        ("Bypass on a work laptop", "Isolated container or VM only"),
        ("Stronger prompt stops injection", "Deterministic control outside the model"),
        ("Logging prevents exfiltration", "Logging only detects"),
        ("Static API keys in CI are fine", "Use WIF short-lived tokens"),
        ("Claude Tag retries another credential", "No fallback"),
    ], src="SX"))
    return sec("d7", "D7 Runtime guardrails and production security", "".join(b), weight="11%", kicker="Domain 7")

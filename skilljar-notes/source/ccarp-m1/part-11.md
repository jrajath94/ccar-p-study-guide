## Entry Points and Governance

### S28 · Entry Point, Route, and Governance Selection

::: doll
**Layer 1. The idea.** Pick the entry point, the build-time interface, and the delivery route, in that order. Check regulated constraints first.

**Layer 2. Why.** A wrong entry point does not break the work. It adds daily friction and costly rework later.

**Layer 3. How.** Name the user and the work. Check constraints that rule options out. Pick the entry point. Pick the interface the team codes to. Pick the route the cloud contract already covers.

**Layer 4. Exam edge.** Name the governing constraint first. Let the constraint remove options before preferences do.
:::

```mermaid
flowchart LR
  A[Check regulated constraints] --> B[Pick entry point for the user]
  B --> C[Pick build time interface for the team]
  C --> D[Pick delivery route for cloud commitments]
```

**Entry points.** An entry point is the wrapper. It decides who can talk to Claude, what Claude can touch, and how much engineering is needed.

```mermaid
mindmap
  Claude entry points
    Claude.ai
    Claude Code
    Claude Cowork
    Claude in Chrome
    Claude for Excel
```

| Entry point | What it is | Audience and use | Core trade-off (from the screen) |
|---|---|---|---|
| Claude.ai (web, mobile, and desktop apps) | The end-user chat product. Users open chats, attach files, use Projects, and connect services through built-in connectors. | Knowledge workers for research, drafting, analysis, and review. No code is written. Consumer tiers are Free, Pro, and Max. Claude for Work has two tiers. | Zero build cost, but zero integration. You cannot embed it in another product. |
| Claude Code (terminal, IDE plugin, desktop, web) | An agentic coding tool. It reads files, edits code, runs commands, and runs multi-step engineering tasks under permission boundaries. | Engineers doing real development work. Available in a terminal, IDE plugins (VS Code, JetBrains, others), desktop, and claude.ai/code. | Built for engineering. Can be the wrong shape for a customer-service product or any non-engineering workflow. |
| Claude Cowork | A desktop agent for non-developers. It works with local files and apps on the user's machine. | Operations, admin, and other non-engineering roles. Available on Pro, Max, Team, and Enterprise through the Claude Desktop app on macOS and Windows. Linux support is in beta. | Real system actions. Permission scope and human review matter more than in a chat-only entry point. |
| Claude in Chrome | A browsing agent in the Chrome browser. It navigates pages and takes actions for the user. | Knowledge workers whose tasks live in web apps. | N/A on screen. |
| Claude for Excel | A spreadsheet agent in Excel. It works with cells, formulas, and structured data. | Analysts, finance teams, and spreadsheet-first roles. | N/A on screen. |

**Claude.ai tiers (from the Claude for Work row).**

| Tier | What it adds |
|---|---|
| Team | Admin controls, SSO and SAML, domain capture, and a contractual commitment not to train on customer content. |
| Enterprise | SCIM provisioning, configurable retention, audit logs, a Compliance API, and a HIPAA-ready option with a signed BAA. |

Terms on screen: SSO lets users sign in once for many connected systems. BAA is a contract under HIPAA. It governs how a vendor handles protected health information for a covered entity.

**Build-time interfaces.** How engineers program against Claude. They layer on each other. They are not always alternatives.

| Interface | What it is | Audience and purpose | Trade-off |
|---|---|---|---|
| Direct API | The direct HTTP interface. Send messages, a model name, and parameters. Get a response. | Teams building Claude into their own product. The team owns retries, streaming, tool use, observability, and UI. | Maximum control, maximum responsibility. Use when an SDK lacks a feature. |
| SDKs (Python, TypeScript, Java, Go, Ruby, C#, PHP) | The same capability in language-native types and helpers. Handles auth, formatting, retries, streaming, and tool-use plumbing. | Default choice for embedding Claude in a product. | Ergonomics versus control. SDK releases follow Anthropic's cadence. |
| MCP | An open protocol to expose tools, prompts, and resources from one server. Any MCP-aware client can use them. | Teams that need the same tools in two or more Claude clients. | Reuse across clients versus added complexity. With one client, it adds overhead. |
| Agent SDK (@anthropic-ai/claude-agent-sdk) | A managed agent loop, the same loop that powers Claude Code. It handles iteration, tool execution, and termination. Available in TypeScript (npm) and Python (PyPI, claude-agent-sdk). | Teams that need Claude to act over many turns inside their own product. | Managed loop versus custom orchestration. The partner gives up fine control of the loop. |

Choosing a build-time interface:
- One request, one response: use the API or SDK.
- Tools reused across clients: use MCP.
- Multi-turn action inside the partner's own product: use the Agent SDK.

**Two easy mix-ups.**
- API and SDK are the same entry point. The SDK is a wrapper over the API. The Anthropic SDK does not run an agent loop. The Agent SDK does.
- MCP and API tool use are different layers. MCP exposes tools across clients. API tool use is how Claude calls a tool in one request. An MCP server exposes tools that clients call through API tool use.

::: trap
**Watch out.** Calling both the Anthropic SDK and the Agent SDK "the SDK." Right idea: the Agent SDK runs the loop. The Anthropic SDK does not.
:::

**Delivery routes.** Where API traffic ends up. The model is the same on each route. The route decides which cloud account pays, which identity system signs in, which region is used, and which contract applies.

| Delivery route | What it is | When to pick |
|---|---|---|
| Anthropic first-party | The direct API at api.anthropic.com, billed by Anthropic, with an Anthropic API key. | No binding cloud commitment. Newest features the day they ship. Or spend should stay with Anthropic. |
| AWS Bedrock | Claude as a managed model on AWS. Messages API at /anthropic/v1/messages. Billed on the AWS account and authenticated with IAM. | A committed AWS enterprise agreement. AI spend draws down against it. |
| GCP Vertex AI | Claude in the Vertex AI Model Garden. Billed on the GCP project. Authenticated with Google Cloud credentials. | The partner runs on GCP and wants one billing and audit entry point. |
| Microsoft Foundry (Azure) | Claude in Microsoft's Foundry catalog on Azure. Billed on the Azure subscription and authenticated through Entra ID. | A Microsoft enterprise agreement and identity on Entra ID. |

Foundry hosting forms, from the source:
- Hosted on Azure: generally available. Inference runs in the partner's Azure environment. The source lists Opus 4.8, Sonnet 5, and Haiku 4.5 as of writing. Verify the list at publish time.
- Hosted on Anthropic infrastructure: other models. Inference routes to Anthropic-managed infrastructure.
- Partners with strict residency or GDPR needs must verify the hosting form and posture for each model.

What does not change by route: the model, prompting, evaluation strategy, tool use, and context-window behavior. What changes: model identifiers, regional availability, and CSP features such as inference profiles, Foundry deployments, and Model Garden access controls.

CSP routes (Bedrock, Vertex, Foundry) tend to lag the first-party API on new features by weeks. Sometimes longer for major capabilities.

**Claude Code customization layers.** The layers split into two groups. Shaping layers decide what the agent knows and does. Governing layers decide what it may touch.

| Group | Layer | What it does | When it belongs |
|---|---|---|---|
| Shaping | CLAUDE.md | A markdown file loaded at session start. Standing instructions and conventions. | Context that applies to every task in the project. |
| Shaping | Skills | Markdown procedures Claude Code invokes on demand. | Repeatable workflows, such as a commit-push-PR flow. |
| Shaping | Subagents | Extra agents for isolated sub-tasks. | Read-only work, a restricted tool entry point, or a different system prompt. |
| Shaping | MCP servers | External tools and data over the standard protocol. | A tool entry point reused across clients. |
| Governing | Hooks | Scripts on lifecycle events, such as before or after a tool runs. | Gates the agent must not skip. |
| Governing | Permission boundaries and approval flows | Control what runs without a prompt. | Any place where an unintended action has a real cost. |
| Governing | Sandboxing and restricted execution | Containment: filesystem limits, network egress rules, command limits. | Where a wrong action has real consequences and prompts alone are not enough. |

**Six permission modes (Claude Code).**

| Mode | What it does |
|---|---|
| Default | Asks before each action. |
| acceptEdits | Approves file edits and common filesystem commands (mkdir, touch, rm, mv, cp, sed). Other Bash commands still prompt. |
| Plan | Locks the session to read-only until the user approves a plan. |
| Auto | A classifier approves safe actions and blocks risky ones. A research preview. Works on all plans. Defaults to the Anthropic API as provider. An environment variable enables CSP providers. |
| dontAsk | Auto-denies anything that would prompt. Runs only what the allow rules cover. Used for locked-down CI. |
| bypassPermissions | Skips all checks. Scoped to containers or CI only. |

Rule from the source: permissions govern what the agent may touch. Hooks govern what must happen before or after an action.

**Skills as an integration.** A Skill can attach to a request through the container.skills parameter. It is published and versioned through the /v1/skills endpoint. Skills need the Code Execution Tool, so they carry a sandbox dependency.

**Regulated constraints rule options out first.** Attorney-client privilege, HIPAA, GDPR, FedRAMP, and internal residency policy come before cost or ease.

| Constraint | What it tends to rule out | What usually survives review |
|---|---|---|
| Attorney-client privilege | Consumer tiers of Claude.ai for privileged review. Any surface the firm cannot audit end to end. | An API or SDK behind the firm's own app, with SSO, and routed through a firm-approved gateway that logs every request. |
| HIPAA (PHI handling) | Any entry point without a BAA covering that exact configuration. A BAA for one setup does not cover another. | An API or SDK on a BAA-covered configuration, through the route the partner already uses. Beta features are generally excluded from BAA coverage unless listed as eligible. |
| GDPR and data residency | Routes where the model's region cannot be pinned. Routes where data leaves the approved area. | A CSP route (Bedrock or Vertex) with the region pinned and DPA terms from the existing cloud contract. Check Foundry residency in its own documentation. |
| FedRAMP and government | Any path not on an authorized cloud at the required impact level. | Claude for Government (C4G) for FedRAMP High civilian work. Bedrock GovCloud for FedRAMP High and DoD IL4/5. Vertex Assured Workloads for FedRAMP High and IL2. Newest models arrive later there. |
| Internal data-residency policy | Routes outside the partner's approved cloud list. | The route on the approved CSP. This is a procurement choice. |

Note from the source: always verify the current authorization scope with Anthropic before you commit.

::: key
**Remember.** Name the user first. Then name the constraint. Then pick the entry point.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Each entry point has a real integration cost. Do not pick more than one unless the use case spans them.
- Complexity: The two common mistakes are Claude Code for non-engineering work, and MCP as the default layer.
- Risk: Outgrowing the wrong entry point is expensive. Habits and conventions build up around it.

---

### S29 · Watch Out: Claude Code Picked Outside Engineering

Watch out. A regional bank wanted an assistant for branch staff. The partner asked for a design check. The proposed entry point was wrong.

::: doll
**Layer 1. The idea.** An engineering tool was chosen for a banking workflow.

**Layer 2. Why.** Claude Code is a strong tool. The risk is picking it by default, even when a simpler route fits better.

**Layer 3. How.** The bank proposed Claude Code on laptops with CLAUDE.md, MCP servers for three data sources, and subagents for compliance checks on every interaction. The fit: a custom web app that calls the API directly.

**Layer 4. Exam edge.** Compliance is the highest-consequence path. It must not run on the weakest guarantees.
:::

**The proposal.**
- Claude Code on branch laptops, with a per-branch CLAUDE.md.
- MCP servers for the customer database, the appointment system, and the policy corpus.
- Subagents handling compliance checks on every interaction, with their own restricted tool entry point.

**The annotations on the diagram.**
- Entry point mismatch. Branch staff do not run terminals.
- MCP was not needed. No other Claude clients existed in the bank. MCP earns its place only when a tool entry point is reused across clients.
- High-consequence path on subagents. Subagents give weaker deterministic guarantees than server-side code.

**The right fit (from the screen).** A custom web application that calls the API directly. Compliance lives in deterministic server-side code. The UI uses the bank's SSO. Tool calls are audited at the server boundary.

**Three failure mechanisms.**
- The entry point was chosen before the user was named.
- MCP was carried over from a prior project as the default integration. Its reuse benefit did not apply.
- Compliance, the highest-consequence path, ran on the entry point with the weakest deterministic guarantees.

```mermaid
flowchart LR
  A[Claude Code on branch laptops] --> B[Wrong entry point for staff]
  C[Compliance on subagents] --> D[Weak guarantees on high stakes path]
  E[MCP with no other clients] --> F[Cost with no reuse benefit]
```

::: trap
**Watch out.** Choosing an entry point because the last project used it. Right idea: the entry point follows the user and the work.
:::

---

### S30 · Pick the Entry Point and Name the Deciding Trade-off

Checkpoint. Six partner scenarios. Scenario 1 is a worked example. Choose the option that names both the right entry point and the right trade-off. A right entry point with the wrong reason is still wrong. Answer 5 scenarios (2 to 6). The pass rule is all five correct.

::: example
**Example (scenario 1).** A non-engineering operations team needs a chat assistant over approved internal docs.

**Correct choice.** claude.ai with a Project. The deciding trade-off is audience. Non-technical teams need a ready-made entry point, not a build-time interface.
:::

::: check
**Checkpoint.** Pick the entry point and the deciding trade-off for scenarios 2 to 6.

**Answer.**

| Scenario (short form) | Answer | Deciding trade-off | Why the other options fail |
|---|---|---|---|
| 2. Regional bank loan officer assistant. Pulls account data from a core banking system. Runs on AWS with an enterprise agreement. | A. AWS Bedrock | Integration depth. The assistant needs programmatic access, inside the AWS estate. | B (claude.ai Enterprise) cannot do programmatic retrieval from core banking. C (Direct API) ignores the AWS agreement that should drive the route. |
| 3. Law firm. Attorneys review privileged documents. All AI must run behind the firm's own audit infrastructure. | B. Direct API or SDK behind the firm's own app and gateway | Governance and control. The firm must own the audit trail end to end. | A (claude.ai Enterprise) keeps the audit trail in Anthropic's infrastructure. C (Bedrock) is a residency answer, not an audit-ownership answer. |
| 4. Warehouse staff. Shift handoff notes and checklists. Non-technical, on shared tablets. | B. claude.ai with a Project | Audience. Staff need a ready-made interface with no training. Projects share context. | A (custom build) adds cost the use case does not need. C (Claude Code) is built for developers in a terminal. |
| 5. Healthcare network. Clinical documentation assistant for patient records. Existing BAA with AWS covers Bedrock. A rival proposes the direct API with a new BAA. | C. AWS Bedrock | Governance and control. The existing BAA covers this configuration. The compliance risk is gone before other trade-offs count. | A (US region) is not the deciding factor. BAA coverage is. B (new BAA) adds procurement work with no compliance gain. D (claude.ai Enterprise) adds a new entry point with no benefit. |
| 6. Trading firm. Trade commentary in 400 milliseconds. Runs on GCP. | A. Google Vertex AI | Latency. The 400 ms budget and the GCP estate point to a route inside Google Cloud. Verify inference placement at publish time. | B (direct API) adds cross-network overhead. C (Bedrock) is AWS, not the firm's cloud. |
:::

Feedback on a miss: a right entry point with the wrong reason is still wrong. Re-read each scenario's constraints and reselect.

Note: option A for scenario 5 argues data residency. The source's own rationale for C says BAA coverage decides. Use C.

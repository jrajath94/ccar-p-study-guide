## Integration

### S11 · Enterprise integration patterns

::: doll
**Layer 1. The idea.** Compliance rules pick the entry point first. Five layers then shape the build.

**Layer 2. Why.** A design that works technically can still fail a legal or security review. Constraints come first.

**Layer 3. How.** Filter the entry points by compliance. Pick the pattern. Then decide identity, authorization, data handling, and observability.

**Layer 4. Exam edge.** Compliance eliminates options before any other decision. Redesign later is very costly.
:::

**Order of work.** Work through the constraints in this order. Skipping a step risks a failed review.

```mermaid
flowchart TD
  A[Identify governing regulation or policy] --> B[Find entry point and route still available]
  B --> C[Choose the integration pattern]
  C --> D[Document identity data handling and observability]
```

**Five entry points.** Each one has a use case and a trade off.

| Entry point | Use it when | What you trade off |
|---|---|---|
| Direct API | You need full control over requests, responses, and errors. | You build and maintain retries, streaming, tools, and error handling. |
| SDK (Python/TypeScript) | You want a convenience layer. You keep control of the design. | Less granular control than the raw API. SDK upgrades can change behavior. |
| Claude Code | The main user is a developer working on code. | Not for multi-user or customer-facing products. |
| Agent SDK | Claude must act across turns inside your product. The SDK runs the loop. | Less control over each step. A raw API loop gives more control. |
| MCP (Model Context Protocol) | You connect Claude to existing tools or services through a standard. | A protocol layer makes tool calls harder to debug. |

::: trap
**Watch out.** The tempting idea: Claude Code is the easiest backend for a customer product. The right idea: Claude Code is for developer workflows. Products use the API, client SDK, or Agent SDK.
:::

**Constraint to integration matrix.** The source table is large. This version keeps the key points. Each row is a constraint.

| Constraint | Route | Identity | Data handling | Logging |
|---|---|---|---|---|
| Attorney-client privilege | Firm application behind a firm-approved gateway that logs every request. | SSO login. Server assigns identity and permissions. | All privileged content flows through the gateway, the official record. | Every request and response logged and kept per firm policy. |
| HIPAA (PHI handling) | Configuration covered by a BAA. Eligible: Claude API with signed BAA, AWS Bedrock, Google Vertex AI. | Partner authentication. Access limited to the minimum necessary. | PHI stripped to what the task needs. Reference IDs used where possible. | Request, model version, user identity, data scope. Kept per HIPAA. |
| GDPR and data residency | Execution in an approved region. Cloud route (AWS Bedrock or Google Vertex AI), or Claude API with inference_geo. | Users verified within the approved region. | Personal data processed only in the pinned region. | Who accessed what, legal basis, and deletion date. |
| FedRAMP and government | Cloud config with the right FedRAMP authorization and impact level. | Agency identity provider. Role and policy layer. | Agency classification rules. Controlled unclassified information stays inside the boundary. | Meets the agency continuous monitoring requirements. |
| Internal data-residency policy | Cloud provider the partner already approved. | Partner standard SSO. Roles per existing policy. | Partner existing classification scheme. | Partner existing logging infrastructure. |

The source notes this is not legal guidance. Work with your own legal and compliance team.

**Matrix facts to remember.**

- inference_geo supports "us" and "global" as values. It does not support EU pinning directly.
- For EU data residency, the source says use a cloud route, not the direct API.
- Microsoft Foundry EU data residency is listed as Coming 2026 with no confirmed timeline at publish.
- FedRAMP paths: Claude for Government, AWS Bedrock GovCloud, Google Vertex Assured Workloads.
- Claude Enterprise on the direct API is not FedRAMP authorized.
- Privilege preservation depends on contract terms, retention settings, and internal policies.

::: key
**Remember.** Compliance comes first. Only the routes that pass the constraint stay on the list.
:::

**The five layers.** Each layer is one architecture decision. The first layer filters the rest.

| Layer | The architectural decision | What breaks when it is wrong |
|---|---|---|
| Compliance and regulated-industry constraints | Which routes and entry points survive the rule? | The build fails the next legal or security review. |
| Identity and SSO | Where is the user identity boundary? How is identity passed safely? | Claude cannot scope answers to what the user may see. A raw field in the message is manipulable. |
| Authorization and policy | Which capabilities and data can this user or role access? | Claude gives access the underlying system would have blocked. |
| Data handling and PII | What goes into the context window? | PII in the message appears in plaintext in request logs. |
| Observability and audit logging | What must you reconstruct after an incident? | An unlogged path is invisible. There is no evidence later. |

```mermaid
mindmap
  Integration layers
    Compliance
    Identity and SSO
    Authorization
    Data handling
    Observability
```

**Least privilege for tools.** Every connected tool is an attack surface and a cost. For each tool, ask if it is essential or only convenient. Remove tools outside scope. Record the reason. In orchestrator-worker setups, scope each subagent to its own task.

**Identity goes on the server.** Verify identity before the Claude call. Inject the user role into the system prompt from your server. Do not accept a role claim from the user message. A user can type "As a senior manager" and that claim is not verified.

Add only needed context, such as department or account IDs. Do not add it by default.

**Data handling.** The context window is not a data governance boundary. Ask for each field whether the language task needs it. Reference IDs often do the routing job without exposing the full field.

**Observability.** A production Claude system logs four things.

1. The request: model version, input token count, prompt identifier.
2. The response: output token count, latency, stop reason.
3. The context: user role, session ID, whether caching was applied.
4. The outcome: whether the downstream system accepted the output, and any rejection signals.

Security teams treat audit trails as the precondition for agents. An action that is not logged cannot be allowed.

**Cost, complexity, risk.**

- Cost: Redacting PII later across old logs is the most expensive fix. Redact before the call.
- Complexity: Build logging that answers the questions you will need to answer.
- Risk: A shared API key cannot attribute a rate limit breach. Use separate keys per tenant.

::: trap
**Watch out.** The tempting idea: one shared API key is simpler. The right idea: separate API keys per tenant give attribution and isolation.
:::

::: trap
**Watch out.** The tempting idea: identity in the user message is good enough. The right idea: identity comes from your authentication layer, injected server side.
:::

### S12 · Watch Out: PII in prompt

::: doll
**Layer 1. The idea.** Passing all the data you have into the prompt is a data handling failure.

**Layer 2. Why.** Extra fields add no capability. They do add risk in every request log.

**Layer 3. How.** Pass only the fields the language task needs. Redact the rest on the server before the call.

**Layer 4. Exam edge.** The test is necessity. If the task does not need a field, the field stays out.
:::

**The demo trap.** Passing data straight into the prompt is the fastest way to a working demo. Redaction, identity injection, and logging add time. They add no visible capability. The cost appears at the first audit.

**The case.** A team built a patient intake summary tool in a healthcare-adjacent deployment. The summary worked. The data handling did not.

- The user message held a patient name, date of birth, SSN, Insurance ID, and a chief complaint.
- The SSN and Insurance ID were not needed to summarize the complaint.
- They traveled with every API request. They appeared in plain text in application request logs.

**What broke.** Several fields counted as Protected Health Information (PHI) under HIPAA. They were passed to the API and captured in logs. Review found thousands of log entries with patient SSNs.

**The fix.** A server-side redaction step removes non-essential PII before the call. A retrieval function supplies only the fields the task needs. Both belonged in the original design.

::: example
**Example.** The summary needed presenting concerns, medications, and allergies. None of those needed the SSN or Insurance ID.
:::

::: trap
**Watch out.** The tempting idea: pass what is convenient to pass. The right idea: pass only what is necessary for the language task.
:::

::: key
**Remember.** Necessity is the filter. If the task does not need the field, do not send it.
:::

### S13 · Checkpoint: Critique the integration diagram

::: doll
**Layer 1. The idea.** Find the integration problems in a multi-tenant customer service design.

**Layer 2. Why.** Silent problems pass tests. They show up in audits and in tenant incidents.

**Layer 3. How.** Check each link. Ask three questions. Is identity verified on the server? Does non-essential PII cross the boundary? Is the path logged?

**Layer 4. Exam edge.** Check the entry point too. A customer-facing product does not use Claude Code.
:::

**The task.** Select every component that is an integration problem. Leave the sound components unselected. A correct answer selects all five problems and no sound items.

::: check
**Checkpoint.** Select all integration problems in the customer service diagram.

**Answer.** Problems: items 1, 2, 3, 4, and 5. Sound: items 6 and 7.

**Why.** The table gives each item. The sound items are correct patterns.

| Item | Component | Answer | Why |
|---|---|---|---|
| 1 | Shared API key used for all tenants | Problem | One tenant spike rate limits everyone. The load cannot be attributed by tenant. Isolate tenants with Workspaces. Organizations are capped at 100 workspaces, so group tenants when counts run high. Workload Identity Federation is authentication, not isolation. |
| 2 | Capability check based on "I am a premium customer" in the user message | Problem | An unverified claim is not authorization. The server must inject the role from the authentication layer. |
| 3 | Account number and email passed in the user message and appearing in request logs | Problem | These are not needed for the language task. They should stay out of the context window. |
| 4 | Claude response passed to the downstream CRM with no logging | Problem | An unlogged CRM write cannot be audited or diagnosed. Log every agentic action that writes downstream. |
| 5 | Claude Code used as the backend for the customer-facing chat product | Problem | Claude Code is built for one developer and code tasks. Use the Claude API, client SDK, or Agent SDK. |
| 6 | Tenant data isolated per tenant at the storage layer | Sound | Tenant isolation at storage is the correct baseline. |
| 7 | Server-side authentication layer in front of the API | Sound | Users must be authenticated by the partner system before they reach Claude. |
:::

::: trap
**Watch out.** The tempting idea: the two silent problems look minor. The right idea: the forged identity and the unlogged response are the ones people miss.
:::

::: key
**Remember.** Identity comes from the server. PII stays out unless needed. Every path is logged.
:::

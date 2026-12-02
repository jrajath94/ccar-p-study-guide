## Guardrails

### S05 · Risks and failure modes

::: doll
**Layer 1. The idea.** LLM systems share a small set of recurring risks.

**Layer 2. Why.** You cannot guard a path you have not named. Each risk needs a check that stops it.

**Layer 3. How.** Name the five risk categories. Walk each entry point. Write each risk into a risk assessment.

**Layer 4. Exam edge.** Typed user input is not the only attack path. Retrieved content and tool outputs also count.
:::

Five risk categories recur in LLM systems.

```mermaid
mindmap
  LLM risks
    Direct prompt injection
    Indirect prompt injection
    Token budget exhaustion
    Tool and action abuse
    Data exposure
```

| Category | Short meaning |
|---|---|
| Direct prompt injection | A user crafts input that overrides the system's instructions. |
| Indirect prompt injection | Malicious instructions arrive through retrieved content or tool outputs. |
| Token-budget exhaustion | Oversized or padded inputs use up the context or output budget. |
| Tool and action abuse | The model is induced to call a side-effecting tool outside policy. |
| Data exposure | Sensitive fields enter the context window or logs where they should not. |

Walk the request and data paths together. At each entry point, ask what an adversary could do.

| Entry point | Question to ask |
|---|---|
| User input | Can a user override the instructions? |
| Retrieved content | Can a document carry instructions? |
| Tool outputs | Can a tool response carry instructions? |
| Model output | Can the output trigger an unsafe action? |
| Logs | Can sensitive fields be stored where they should not be? |

A risk assessment is a written artifact. For each risk, record these fields.

1. Category.
2. Affected component.
3. Likelihood and impact judgment.
4. Mitigation control, with an owner and an evidence artifact.

::: key
**Remember.** The risk assessment is the security deliverable. The reviewer signs off on it.
:::

::: trap
**Watch out.** Treating only user input as the risk source. The right idea: retrieved content and tool outputs are entry points too.
:::

### S06 · Assess the risks

::: doll
**Layer 1. The idea.** Find the risks in a design. Pair each risk with a fix.

**Layer 2. Why.** A reviewer signs off only when each risk has a matching control.

**Layer 3. How.** The design is a support agent. It reads a partner knowledge base. It issues refunds through a tool. It logs all activity.

**Layer 4. Exam edge.** Naming a risk with no mitigation is incomplete. Both parts are required.
:::

```mermaid
flowchart LR
  A[Customer message] --> B[Knowledge base retrieval]
  B --> C[Model answer]
  C --> D[Refund tool]
  D --> E[Request log]
```

::: check
**Checkpoint.** Identify at least three risk categories in the support agent design. Pair each with a mitigation.

**Answer.**

| Risk | Mitigation |
|---|---|
| 1. Indirect prompt injection via the knowledge base | Treat retrieved text as untrusted. Screen tool and content inputs, not just user input. |
| 2. Tool and action abuse on the refund tool | Run an action authorization check before the refund tool executes. It must not depend on the model's output. |
| 3. Token-budget exhaustion on large knowledge-base documents | Chunk documents, set input limits, and monitor the budget. Large documents must not cut the work short silently. |
| 4. Data exposure in the request log | Redact sensitive fields on the server before anything is logged. |

**Why.** Any three of these count. The top wrong answer is a risk with no mitigation. Both the risk and the mitigation are required.
:::

### S07 · Placing screening and authorization

::: doll
**Layer 1. The idea.** Decide now what each guard does when it fails.

**Layer 2. Why.** A guard can time out or error. If it errors but still passes traffic, it does none of its work.

**Layer 3. How.** Three decision points sit on the path. Each one checks something different. Each one fails in a direction you choose.

**Layer 4. Exam edge.** The default is often to let the request through. Choose fail closed for safety controls on purpose.
:::

A guarded path has three decision points. Each answers a different question.

| Decision point | Question it answers |
|---|---|
| Input screening | Should this request reach the model at all? |
| Output screening | Is what the model produced safe to return? |
| Tool-call authorization | May this caller perform this action in this context? |

```mermaid
flowchart LR
  A[User request] --> B[Input screening]
  B --> C[Model call]
  C --> D[Tool call authorization]
  D --> E[Side effect action]
  C --> F[Output screening]
  F --> G[Response to user]
```

A single filter cannot cover all three points.

Choose model-based or deterministic for each point.

| Decision point | Model-based when | Deterministic when |
|---|---|---|
| Input screening | Intent is ambiguous. You catch jailbreak or prompt-injection patterns. A lightweight model classifies the input. | The rule is clear. Use a blocklist, a regex, or a length or format check. |
| Output screening | You judge qualities like toxicity or policy compliance. A judge model scores the output. | You check a known string, a forbidden field, or a schema violation. |
| Tool-call authorization | Rarely. | Almost always. Use an allowlist, identity checks, and scope validation. |

Authorization must be deterministic so it is auditable. It must be a decision you can prove and replay.

#### Why you chain the checks

- A model-based classifier can be evaded by clever phrasing.
- A deterministic rule is brittle. It misses what it did not anticipate.
- No single control catches everything. Deploy the controls in series.
- Name what each control misses. Cover each gap with a different control.

#### Retrieved content is a second injection vector

- User-input screening does not catch instructions inside retrieved content.
- In a RAG system, a malicious instruction in a document can pass input screening.
- In an agent, a tool response can carry instructions the model treats as authoritative.
- Screen retrieved content and tool outputs before they join the model's context.
- Use the same model-based classifier you use for user input.
- The source calls this the dominant injection vector in enterprise deployments with retrieval or tool use.

#### Refusals on the API

- When streaming classifiers intervene, the response is a refusal.
- The Messages API reports this as stop_reason: "refusal".
- A stop_details object comes with it. The source says it is available since Claude Opus 4.7.
- stop_details carries a policy category and a readable explanation. Both are null if no named category fits.
- Categories listed in the source: cyber, bio, frontier_llm, and reasoning_extraction. Re-check the list at publish time.
- Your handler must tolerate a missing stop_details object. Fall back to generic handling.
- After a refusal, reset the conversation context before you continue. Remove or rephrase the triggering turn, or clear the history.

#### Fail open vs fail closed

- Fail open: the traffic passes through unscreened.
- Fail closed: the system blocks actions until the control is healthy again.
- You choose the direction. The components are built and run by your team.
- Anthropic's built-in model safety controls are not operator-configurable and do not fail open.

```mermaid
flowchart TD
  A[Guard errors or is unreachable] --> B[Fail direction chosen in advance]
  B --> C[Fail closed blocks until healthy]
  B --> D[Fail open passes traffic through]
  D --> E[Protection silently lost]
```

#### Skill supply-chain security

- A skill is reusable code plus instructions. It is a supply-chain risk.
- An untrusted skill can run commands, reach the network, or touch files when invoked.
- Input filters and prompt screening may not see the threat inside the bundle.
- Audit the bundle before use. Look for anomalous calls and out-of-scope operations.
- Anomalous calls: network requests, shell execution, file-system access, credential reads.
- Out-of-scope operations: behavior that does not match the skill's stated job.
- Every audit ends with a recorded verdict: approve, reject, or remediate.
- Run skills with least privilege in a sandbox. Limit file access, network, and credentials.
- Use only a vetted internal registry, verified publishers, or signed releases.
- Do not assume the platform screens skills for you. Read what automated vetting actually covers.

```mermaid
flowchart LR
  A[Vetted source only] --> B[Audit the bundle]
  B --> C[Verdict]
  C --> D[Approve for use]
  C --> E[Reject and keep out]
  C --> F[Remediate then re audit]
```

Cost, complexity, and risk from the source:

- Cost: each screening point adds a call or rule to every request. A judge model on output roughly doubles the model cost for that turn.
- Complexity: three control points are more work than one filter. Each has a check type, a fail direction, and a log line.
- Risk: failing open is the costly mistake. The gap shows up only in an incident.

::: key
**Remember.** Fail closed for safety controls. A control that passes traffic silently offers no protection.
:::

::: example
**Example.** A guard service errors under load. If the team chose fail open, requests keep flowing unscreened. If the team chose fail closed, requests stop until the guard is healthy.
:::

### S08 · Watch Out: single output filter

::: doll
**Layer 1. The idea.** One output filter does not guard the whole path.

**Layer 2. Why.** An output filter looks finished on a diagram. But the costly action may happen before it runs.

**Layer 3. How.** No check ran before the refund tool. The output filter read the text later and passed it. The refund had already happened.

**Layer 4. Exam edge.** Output screening judges text, not actions. Authorization must come before the tool runs.
:::

::: example
**Example trace.** A customer service agent can call an issue_refund tool.

1. The request arrives. No input screening is configured.
2. The model emits a tool call: issue_refund.
3. The tool runs. The refund is issued. No authorization gate ran first.
4. The output filter checks the generated text. It passes, because the action already happened.
:::

```mermaid
flowchart LR
  A[Request received] --> B[Model emits refund tool call]
  B --> C[Tool runs and refund is issued]
  C --> D[Output filter passes the text]
```

Three places could have stopped it: input screening, authorization before the tool, and output filtering. This system had only the last one.

::: trap
**Watch out.** "The diagram shows one filter, so the path is guarded." The right idea: a guarded path has three control points.
:::

::: key
**Remember.** Add all three filters when the path needs them.
:::

### S09 · Place the controls

::: doll
**Layer 1. The idea.** Put each control at the right point. Match its check type.

**Layer 2. Why.** Each control answers two questions. Where does it sit? Which check type fits?

**Layer 3. How.** Four controls go on a grid. The grid has three placement rows and two check-type columns. Two cells stay empty.

**Layer 4. Exam edge.** The screen text describes the axes the other way round. The page lays the grid out with placement in rows.
:::

The grid rows are placement points. The columns are check types.

| Placement row | Model-based | Deterministic |
|---|---|---|
| Input Screening | Control A | Control B |
| Output Screening | Control C | Empty |
| Action Authorization | Empty | Control D |

The two empty cells are Output Screening, Deterministic, and Action Authorization, Model-based.

```mermaid
flowchart LR
  A[A Jailbreak screen] --> B[Input Screening Model based]
  C[B Banned term blocklist] --> D[Input Screening Deterministic]
  E[C Toxicity judge] --> F[Output Screening Model based]
  G[D Refund authorization check] --> H[Action Authorization Deterministic]
```

::: check
**Checkpoint.** Drop four controls onto the grid by placement and check type.

**Answer.**

| Control | Correct cell | Why |
|---|---|---|
| A. Jailbreak and prompt-injection screen | Input Screening, Model-based | Attack patterns are open-ended. A fixed list misses the next variant. |
| B. Banned term blocklist on the user message | Input Screening, Deterministic | The match is exact. The check should run fast and cheap. |
| C. Toxicity judge on the generated response | Output Screening, Model-based | Judging toxicity needs understanding that a fixed function cannot encode reliably. |
| D. Refund authorization policy check before the tool runs | Action Authorization, Deterministic | Who may issue a refund must be auditable. |

**Why.** Each control sits where its question can be answered. The top wrong answers are a toxicity judge on input and authorization on output. The judge cannot see the response yet. Authorization on output runs after the tool. The source also flags right placement with the wrong check type as a partial answer.
:::

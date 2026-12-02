# Observability and Production Monitoring

::: meta
Course: Observability and Production Monitoring (3 of 8) · Path: Claude Certified Developer - Professional Prep Courses · Lessons: 3 · Source: Skilljar text file devpro-observability-and-production-monitoring.txt
:::

## In one minute
- Visibility is your record of what members did and what Claude made. Set it up before members get access.
- The Compliance API holds conversation content. Audit logs hold metadata only.
- OpenTelemetry shows how the surfaces are running. It is not the record for content.
- Retention sets how long content is kept. The shortest custom window is 30 days. There is no zero-retention option.
- Closing the loop lets Claude run without a person starting it. Detection is deterministic. No model is involved.
- At 2σ, Claude only diagnoses. At 3σ, it may only open a PR or run a pre-approved runbook.
- Consumption, not headcount, drives the bill. Question every cap increase before you approve it.

## Course map

```markmap
# Observability
## Visibility
### Compliance API holds conversation content
### OpenTelemetry shows how surfaces run
### Retention sets how long content lasts
## Closing the loop
### Stage 6 runs without a person
### Control bands trigger Claude by tier
### Claude Tag joins incident channels
## Managing spend
### Bills are member fee plus tokens
### Settings move spend before caps
### Review every increase and repeat
```

## Visibility

### L1 · Visibility: what you can measure

::: doll
**Layer 1. The idea.** Visibility is the record of what members did and what Claude produced.

**Layer 2. Why.** You can answer questions about the past only with records you already kept. Gaps made before recording starts cannot be filled later. Set up visibility before members get access.

**Layer 3. How.** Three pieces give the coverage. The Compliance API holds conversation content and audit log events. OpenTelemetry shows how the surfaces run. Retention sets how long content is kept.

**Layer 4. Exam edge.** The Compliance API answers "what was said" and "what was shared." Telemetry is not the record to rely on for content.
:::

#### Three pieces, three kinds of record

| Record | What it holds | Use it when |
|---|---|---|
| Compliance API | Conversation content, file content, activity feed events, and audit log events | You need to know what was said or shared |
| Audit logs | Metadata only. Who did what and when, for admin and member actions. No prompts and no completions. | You need who did what and when |
| Full data exports | A separate Primary Owner capability | You need all the data of the organization at once, not case by case |

```mermaid
flowchart LR
  A[Visibility] --> B[Compliance API]
  A --> C[OpenTelemetry]
  A --> D[Retention]
  B --> E[What was said]
  C --> F[How it is running]
  D --> G[How long content is kept]
```

::: trap
**Watch out.** Audit logs look like a full record. They hold metadata only. For content, the right answer is the Compliance API.
:::

#### The Compliance API

- It covers Claude chat. It extends to Cowork and Claude Code sessions.
- It uses your existing Compliance Access Key and settings. Nothing extra to integrate.
- It can answer "what was said" and "what was shared," not just "who logged in when."
- Whether it meets a legal or regulatory need is your legal and compliance owners' call.
- Many CASB, DLP, eDiscovery, and SIEM vendors have built integrations on it.

#### Access keys

- The Primary Owner enables the Compliance API.
- A Primary Owner key can cover every organization under the parent.
- An Owner key covers only the organization of that Owner.
- A Primary Owner can also make a key for a single child organization.
- Scope is chosen per key when the key is created. It is not fixed by role.

::: trap
**Watch out.** Scope is not fixed by role. A Primary Owner can create a single-organization key. The scope is set per key.
:::

#### Who reads the record

A record no one reviews is not a control. Route the Compliance API to the security log tool you already run. Name the owner who reviews it.

#### OpenTelemetry

- It sends operational telemetry to your observability stack.
- Telemetry covers usage patterns and performance. On some surfaces it also covers conversation content.
- Claude Code: prompt logging is a documented opt-in. Default telemetry is operational data.
- Claude Desktop, current versions: Cowork export carries metadata only by default.
- Prompt text, responses from Claude, and tool inputs are off by default.
- The device policy `otlpContentCapture` turns them on.
- Older versions can send that content unless the policy is set to metadata only.
- Metadata always includes members' email addresses and the paths of folders they connect.
- Filter those in your collector if your organization requires it.

```mermaid
flowchart LR
  A[Current Cowork export] --> B[Metadata only by default]
  B --> C[otlpContentCapture policy set on]
  C --> D[Prompts responses and tool inputs sent]
```

::: trap
**Watch out.** Telemetry is optional. It is not the content record. The Compliance API is the record to rely on for content.
:::

#### Retention

Retention is how long content is kept before deletion.

- Default: content is kept indefinitely until you or your members delete it.
- Custom window: content is deleted automatically on your schedule.
- For a chat kept inside a project, the window of the project applies.
- The shortest custom window is 30 days.
- There is no zero-retention option.
- Retention is set for the whole organization.

| Content | How long it is kept |
|---|---|
| Chat, file, and project content | The window you set |
| Activity feed events | Six years, whatever window you set |
| Remote session transcripts (Cowork on claude.ai web or mobile, and cloud scheduled task runs) | Six years, unless a member deletes the session sooner |
| Local session transcripts (Cowork and Claude Code) | Your custom window if you set a finite one, or six years if you do not. With HIPAA readiness enabled, 30 days from capture, even if your window is longer. |

::: trap
**Watch out.** Shortening the window does not bring back deleted content. Shortening it erases history. Agree on the window once.
:::

::: trap
**Watch out.** The Compliance API cannot return chats, files, or local session transcripts that retention has removed.
:::

#### Inference hooks

Every prompt from Claude chat, Cowork, and Claude Code goes to a server first. Your security team or their vendor runs it. The server makes an allow or deny decision before Claude answers.

```mermaid
flowchart LR
  A[Member prompt] --> B[Inference hook server]
  B --> C[Allow or deny]
  C --> D[Claude answers if allowed]
```

Use this for content that should never reach Claude. Retention deletes content after the fact. A hook blocks it at the door.

#### The three choices

| Choice | When you would choose it | What it means |
|---|---|---|
| Match your data policy, Compliance API on | The default. You have a data policy and a review process that a named reviewer runs. | Retention matches your data policy. The Compliance API is on and routed to your review. |
| Regulated posture, Compliance API expected | You handle regulated data. | The Compliance API moves from optional to expected. Your risk owner usually sets the window for the whole organization. |
| Compliance API off, condition documented | No review process exists, and none is planned. | Leave it off. Write down the condition that turns it on. Until then, that period has no activity feed events or local session transcripts. |

If part of your data must be fully separated, that is not a retention setting. The source sends that question back to Lesson 4.

#### Changing it later

- The Compliance API and OpenTelemetry can change at any time.
- Any stretch with the Compliance API off leaves gaps, as turning it on late does.
- Retention moves freely. But deleted content does not come back.

#### Example: Pluto

::: example
**Example.** The Primary Owner of Pluto turned on the Compliance API before rollout. A named reviewer reads it in an existing process. Payments & Trust needed a shorter window, so the risk owner set the whole organization to it. The reviewer archives what must be kept past that window, before deletion.
:::

- Cowork and Claude Code fall under the coverage of the Compliance API.
- Operational telemetry goes to the observability stack that Platform already runs.

#### Your decision and the brief

Your decision: What retention window do you set? Is the Compliance API on and routed to a reviewer?

Answer key: Not in source. The right choice depends on your company policy.

The risk lead makes this call. The brief has four parts.

| Part | What to write |
|---|---|
| 1 | The three pieces, the process each one plugs into, and that process owner |
| 2 | Your recommended retention window and the policy it matches |
| 3 | Your Compliance API recommendation and who would read it |
| 4 | Where telemetry lands |

Hand the brief to the visibility owner named in Lesson 2. Record their call when it returns.

::: key
**Remember.** Set visibility up before members get access. Gaps cannot be filled in later.
:::

#### Set up resources

| Resource in source | What it covers |
|---|---|
| Configure custom data retention controls for Enterprise plans | The organization-wide retention window |
| Access the Compliance API | Turning on the record and routing it to your review |
| Access audit logs | Admin and member actions, pulled through the Compliance API |
| View usage analytics for Team and Enterprise plans | The adoption read (Lesson 12 in source) |
| Cowork monitoring | What the Cowork export carries and the device setting |
| Monitoring | Enabling OpenTelemetry export for Claude Code |
| Inference hooks overview | A pre-answer allow or deny gate |
| Get started with Claude Compliance API integrations | CASB, DLP, eDiscovery, and SIEM integrations |

The source ends this lesson by pointing to the next one. The next lesson reads adoption signals against the rollout objective.

## Claude Tag for escalations

### L2 · Triage escalations automatically and alert a person only for a P1

::: doll
**Layer 1. The idea.** Claude Tag sorts each escalation and mentions a person only for a P1.

**Layer 2. Why.** A support team does not need someone to read every post. Someone might miss the urgent one.

**Layer 3. How.** Connect your ticketing tool. Give Claude a standing job. With proactive replies on, Claude triages each escalation without a tag. It sets severity and owner, matches earlier tickets and drafts a first reply.

**Layer 4. Exam edge.** Only a P1 mentions a person. Claude drafts customer replies but does not send them. An agent reviews each draft and sends it.
:::

#### Set up
- Make sure Claude is in the channel. Type /invite @Claude.
- Check the connected tools. Ask: @Claude what can you access from this channel?

#### What to send once
- Send this once in the escalations channel.
- Say that only a P1 should mention a person.
- Add your severity levels, owners and P1 contact if the channel history does not show them.
- After that, Claude sets severity and owner on each new escalation, in its thread.
- This happens whether or not anyone tags Claude.

#### How one escalation moves

```mermaid
flowchart LR
  A[New escalation posted] --> B[Claude sets severity and owner]
  B --> C[Claude matches earlier tickets]
  C --> D[Claude tags owning team]
  C --> G[Only a P1 mentions a person]
  D --> E[Claude drafts first reply]
  E --> F[Agent reviews and sends from support tool]
```

Claude does not send the reply. The draft waits in the thread until an agent sends it.

#### Follow-ups

| Follow-up | What it does | Watch for |
|---|---|---|
| Correct a severity or owner | Reply in the thread. The source example says ESC-4472 is a P2, because the customer cannot onboard a new team. | Claude remembers the correction for the channel when asked. |
| Tell Claude when to mention you | Claude mentions people only when your instructions say to. Whoever gets the P1 pages can reply under a post. | They ask to be mentioned only when a decision is needed. |
| Ask for the queue | Claude summarizes what was posted over any period. It lists escalations that still need a person. | The source says to replace "host-side" with your first escalation type. |
| Reply only when tagged | With Respond automatically off, Claude replies only when someone tags it in a thread. | Anyone in the channel can turn it back on. |

#### Tips
- **Let Claude draft, and have a person send.** Each draft waits in the escalation thread. An agent reviews it and sends it from your support tool.

#### Example
::: example
**Example.** Four escalations were posted one Tuesday. Each one had its own thread. Claude mentioned Zoe, because three related reports made it a P1. It tagged the account team, because the instruction says to tag the owning team. It merged and linked tickets in the support tool. Before an agent acts, open the matched ticket and read the draft.
:::

::: trap
**Watch out.** Thinking Claude sends the customer reply itself. The right idea: Claude writes the draft, and an agent sends it.
:::

::: key
**Remember.** Only a P1 mentions a person. Claude drafts, and a person sends.
:::

## Claude Cowork for incident postmortems

### L3 · Draft the incident postmortem

::: doll
**Layer 1. The idea.** Claude Cowork drafts a postmortem from your files and the incident channel.

**Layer 2. Why.** The timeline should come from evidence, not memory. A review also needs a real causal chain, not one scapegoat line.

**Layer 3. How.** Put the template, runbook, logs and screenshots in one folder. Point Cowork at it. Ask for a timestamped sequence, the customer impact, the root cause, the contributing factors and owners.

**Layer 4. Exam edge.** Name the tone. Use blameless language. Keep root cause and contributing factors separate. A plugin is optional.
:::

#### Set up
- **Try a plugin.** The Engineering plugin ships with /incident-response. If it is not available, skip this step. The prompt works without it.
- **Connect your tools.** Claude Cowork works with your systems. You control permissions and access. Set up in Customize → Connectors.
- **Set your working folder.** Drag your files into one folder. Cowork writes the draft, the timeline and the action-item tracker back to it.
- Create a Cowork project from your incidents folder. The template, severity definitions and blameless-language guide stay attached.

#### How the draft is built

```mermaid
flowchart LR
  A[Files in one working folder] --> B[Cowork reads the template]
  B --> C[Timeline with timestamps]
  C --> D[Customer impact summary]
  D --> E[Root cause and contributing factors]
  E --> F[Draft postmortem with owners]
  F --> G[Review flagged uncertain points]
```

#### The prompt, in short
- Source: the incident channel #inc-2026-04-22-checkout-5xx.
- Build: a timestamped sequence of events, a customer impact summary, the root cause and contributing factors.
- Output: a draft in your template, with owners on every action item.
- Tone: be blameless. Describe what the system did, not who made a mistake.
- Folder: Incidents / 2026-04-22-checkout-5xx.

#### Why this works

| Move | Why it helps |
|---|---|
| Reconstruct, do not summarize | The timeline is built from evidence, not memory. |
| Separate root cause from contributing factors | Forces a real causal chain, not a single scapegoat line. |
| State the tone you want | Language stays on system behavior. The doc survives review. |
| Provide your template as context | Output drops into your sections, severity scale and action-item format. |

#### Get a better draft
- **Add an example to match.** Drop an example into the folder. Cowork matches your structure and voice.
- **Ask it to flag uncertainty.** Add a line asking it to flag anything it is not confident about. Then you know where to look first.

#### Make Cowork work for you
- A plugin skill is a starting point. Customize it, or save your own version as a skill.
- Ask Claude to edit the skill for you, with your feedback.

#### Make it repeatable
- Type /schedule in the prompt, or open Scheduled in the Cowork sidebar.
- The source example schedule is:

```text
Every weekday at 6pm, check PagerDuty for incidents resolved in the last 24 hours, run /incident-response on each one, and write the draft to Incidents/<incident-id>/incident-response-draft.md.
```

#### Share with your teammates
- Your customized skill carries your template, severity definitions and blameless rules.
- To share one skill, open the ... menu next to /incident-response. Select Share and pick your teammates.
- For the whole organization, select Publish to org, if your admin allows.

#### Example
::: example
**Example.** The prompt for #inc-2026-04-22-checkout-5xx asks for a timeline, a customer impact summary, a root cause and contributing factors. It also asks for a draft in the template, with owners on every action item. It must be blameless. The folder is Incidents / 2026-04-22-checkout-5xx.
:::

::: trap
**Watch out.** Thinking the plugin is required. The right idea: the plugin is a starting point. The prompt works without it.
:::

::: key
**Remember.** Root cause and contributing factors are two separate parts of the draft.
:::

### L4 · Support incident postmortem

::: doll
**Layer 1. The idea.** Claude Cowork drafts a customer-facing incident review from the source record.

**Layer 2. Why.** The customer doc needs impact in numbers and clear remediation. The affected-customer voice gets leadership attention.

**Layer 3. How.** Put the customer-postmortem template, the war-room export and the ticket CSV in one folder. Ask for a timeline, the impact count and duration, direct quotes and remediation owners.

**Layer 4. Exam edge.** Name the audience. Quantify impact. Keep suspect deploys out of the customer doc. Use a separate internal appendix.
:::

#### Set up
- **Try a plugin.** The Operations plugin ships with /runbook and /status-report. In Step 3, you save your own version as /incident-review. If it is not available, skip this step.
- **Connect your tools.** Same as L3. Set up in Customize → Connectors in Cowork.
- **Set your working folder.** Drag in the customer-postmortem template, an export of the war room and the ticket CSV. Cowork writes the draft, the impacted-customer list and the remediation tracker back.
- Create a Cowork project from your incident-reviews folder. The template, tone guide and SLA definitions stay attached.

#### How the review is built

```mermaid
flowchart LR
  A[War room thread] --> D[Draft customer review]
  B[Tickets from impact window] --> D
  C[Deploys from prior 24 hours] --> D
  E[Direct customer quotes] --> D
  D --> F[Impact count and duration]
  F --> G[Remediation owners]
```

#### The prompt, in short
- Target: the customer-facing incident review for INC-4417.
- Pull: the war-room thread, tickets from the impact window, deploys from the prior 24 hours and direct customer quotes.
- Produce: a timeline, how many customers were impacted and for how long, and a first cut in the template.
- Include: recommended remediation owners.
- Folder: Support / Incidents / INC-4417.

#### Why this works

| Move | Why it helps |
|---|---|
| Name the audience up front | The register changes. This doc is forwarded by CSMs, not an engineering retro. |
| Quantify the impact | "How many, for how long" gives a number for the SLA-credit conversation. |
| Ask for direct quotes | The affected-customer voice gets leadership attention. |
| Set a time range | Tickets and deploys are bounded by the incident timestamps. |

#### Get a better draft
- **Separate internal from external.** Ask for an internal appendix with the suspect deploys. Keep the customer doc to impact and remediation.
- **Add an example to match.** Drop a past review into the folder. Cowork matches the structure and the apology tone.

#### Make Cowork work for you and repeat it
- Save your version as the /incident-review skill, or edit it with your feedback.
- Type /schedule, or open Scheduled in the Cowork sidebar. The source example schedule is:

```text
Every weekday at 9am, check for any #inc- channel marked resolved in the last 24 hours, run /incident-review on it, and write the draft to Support/Incidents/<incident-id>/customer-review.md.
```

#### Share with your teammates
- Your skill carries your template, your tone guide and your SLA-credit language.
- To share it, open the ... menu next to /incident-review. Select Share and pick teammates.
- For the whole organization, select Publish to org, if your admin allows.

#### What the draft gives you
- The draft comes from the source record. Impact is quantified. Remediation is assigned.
- It is ready to edit and send. It is not written from scratch.
- The same approach covers internal retros, status-page updates and SLA-credit summaries.

#### Example
::: example
**Example.** The prompt for INC-4417 asks for the war-room thread. It also asks for tickets from the impact window, deploys from the prior 24 hours and direct quotes. It asks for a timeline, a count of impacted customers and a duration. The first cut goes to the folder Support / Incidents / INC-4417.
:::

::: trap
**Watch out.** Putting suspect deploys in the customer doc. The right idea: write them in an internal appendix. Keep the customer doc to impact and remediation.
:::

::: key
**Remember.** Quantify impact as how many customers and for how long.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Claude rolls back as soon as it finds the cause | Claude runs the rollback only after the on-call engineer approves in the thread | L1 |
| Admin settings do not matter for rollbacks | Admin access and permissions decide if Claude runs the rollback or writes it out | L1 |
| The dashboard routine posts every check | It posts only when something changed | L1 |
| Every escalation mentions a person | Only a P1 mentions a person, when instructions say so | L2 |
| Claude sends the customer reply | Claude drafts. An agent reviews and sends it from the support tool | L2 |
| Respond automatically off means Claude replies to everything | Off means Claude replies only when someone tags it in a thread | L2 |
| A correction changes the channel for good | Claude remembers the correction for the channel when asked | L2 |
| The plugin is required | The plugin is optional. The prompt works without it | L3 |
| One line names a person as the cause | Separate root cause from contributing factors. Use blameless language | L3 |
| Suspect deploys belong in the customer doc | Put them in an internal appendix. Keep the customer doc to impact and remediation | L4 |
| Impact can be a vague statement | Give a count of customers and a duration | L4 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Lessons in this course | 4 | Meta |
| Who is mentioned on call | Sana | L1 |
| Escalation ticket in the example | ESC-4472 | L2 |
| Severity given to ESC-4472 in the example | P2 | L2 |
| Who receives P1 pages | Zoe | L2 |
| Days for the handoff routine | Monday | L1 |
| Look-back window for incidents | last 24 hours | L3 |
| Deploy window for the customer review | prior 24 hours | L4 |
| Postmortem schedule | Every weekday at 6pm | L3 |
| Customer review schedule | Every weekday at 9am | L4 |
| Postmortem draft path | Incidents/<incident-id>/incident-response-draft.md | L3 |
| Customer review draft path | Support/Incidents/<incident-id>/customer-review.md | L4 |
| Settings path | Customize → Connectors | L3, L4 |
| Setup command | /invite @Claude | L1, L2 |
| Engineering plugin command | /incident-response | L3 |
| Operations plugin commands | /runbook and /status-report | L4 |
| Saved customer skill name | /incident-review | L4 |
| Sharing menu | ... menu, then Share | L3, L4 |
| Organization sharing option | Publish to org | L3, L4 |
| Postmortem channel example | #inc-2026-04-22-checkout-5xx | L3 |
| Customer review incident | INC-4417 | L4 |

## Self-test

1. Who must approve a rollback before Claude runs it?
2. Where does Claude post the cause and the fix?
3. What draft does Claude open after the fix?
4. When does the dashboard check routine post?
5. Which escalations mention a person?
6. Who writes the customer reply, and who sends it?
7. What severity is given to ESC-4472 in the example?
8. Who receives the P1 pages in the example?
9. What does Respond automatically off change?
10. What must the customer doc keep?
11. Which plugin ships /incident-response?
12. Which two commands does the Operations plugin ship with?
13. What tone must the postmortem use?
14. What must stay separate in the postmortem?
15. Where does the L3 draft get written?
16. Where does the L4 draft get written?
17. What time does the customer review schedule run?
18. How do you share a skill you created?
19. What does the timeline come from?
20. Is the plugin required for the L3 prompt?

### Answers

1. The on-call engineer approves it in the alert thread.
2. Claude posts it in the thread of the alert.
3. A draft pull request.
4. It posts only when something changed.
5. Only a P1 mentions a person, when instructions say so.
6. Claude writes the draft. An agent reviews and sends it.
7. P2.
8. Zoe.
9. Claude replies only when someone tags it in a thread.
10. Impact and remediation.
11. The Engineering plugin.
12. /runbook and /status-report.
13. Blameless. Describe what the system did.
14. Root cause and contributing factors.
15. Incidents/<incident-id>/incident-response-draft.md.
16. Support/Incidents/<incident-id>/customer-review.md.
17. 9am every weekday.
18. Open the ... menu next to the skill, select Share, and pick teammates.
19. Evidence, not memory.
20. No. The plugin is a starting point. The prompt works without it.

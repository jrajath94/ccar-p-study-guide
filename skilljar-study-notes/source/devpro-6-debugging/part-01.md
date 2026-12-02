# Advanced Debugging and Incident Response

::: meta
Course: Advanced Debugging and Incident Response (6 of 8) · Path: Claude Certified Developer - Professional Prep Courses · Lessons: 4 · Source: Skilljar text file devpro-advanced-debugging-and-incident-response.txt
:::

## In one minute
- Lessons 1 and 2 use Claude Tag in a channel.
- Lessons 3 and 4 use Claude Cowork to draft incident documents.
- Claude Tag posts what broke, why and a proposed fix in the alert thread.
- Claude runs a rollback only after the on-call engineer approves it.
- In escalations, Claude sets a severity and an owner on each post.
- Claude mentions a person only for a P1, when your instructions say so.
- Cowork drafts postmortems from your files. A person reviews and sends them.

## Course map
```markmap
# Advanced Debugging and Incident Response
## L1 On-call alert triage
### Claude posts cause and fix
### Rollback waits for approval
### Draft pull request after fix
## L2 Escalation triage
### Severity and owner on each post
### Mention a person only for P1
### Drafts wait for an agent
## L3 Engineering postmortem with Cowork
### Timeline from evidence
### Root cause apart from factors
### Save as skill and share
## L4 Customer incident review with Cowork
### Quantify impact and duration
### Internal appendix stays separate
### Schedule drafts after war room closes
```

## Claude Tag for on-call alerts

### L1 · Triage on-call alerts and diagnose incidents

::: doll
**Layer 1. The idea.** Claude Tag checks each paging alert and posts a diagnosis in its thread.

**Layer 2. Why.** The on-call engineer must learn if the alert is real and what changed. That means reading dashboards, logs and recent deploys.

**Layer 3. How.** Add Claude Tag to the on-call channel. Connect monitoring, paging and the code host. Give Claude the job and the runbook once. Claude posts the diagnosis. A person approves any rollback in the thread.

**Layer 4. Exam edge.** Claude does not roll back on its own. The on-call engineer must approve first. Admin permissions decide if Claude runs the rollback step itself.
:::

#### Set up
- Make sure Claude is in the channel. Type /invite @Claude.
- Check the connected tools. Ask: @Claude what can you access from this channel?
- For help, ask your admin or visit the troubleshooting docs.

#### What to send once
- Send this as a new message in the on-call channel.
- Say who to mention when something breaks.
- Say that Claude waits for approval from a person before a rollback.
- Link the runbook and owner list if they are not in the channel.
- After that, Claude investigates each paging alert that tags it.

#### How one alert moves

```mermaid
flowchart LR
  A[Paging alert tags Claude] --> B[Claude posts cause and fix in thread]
  B --> C[On-call engineer approves rollback]
  C --> D[Claude runs rollback step]
  D --> E[Claude confirms recovery]
  E --> F[Claude opens draft pull request]
```

Claude runs the rollback only after the on-call engineer approves it in the thread.

#### Follow-ups

| Follow-up | What it does | Watch for |
|---|---|---|
| Approve the rollback from the thread | Reply in the thread to steer Claude. After approval, Claude runs the rollback step and confirms recovery. | Only after approval. A draft pull request and an incident summary page follow. |
| Check the alerting dashboard on a schedule | A routine compares the dashboard with its state at the last check. It investigates anything new. | It posts only when something changed. |
| Post the on-call handoff every Monday | A scheduled routine builds the handoff for the incoming engineer. It uses the alert threads of the week in this channel. | Keep a time zone in the message. |
| Ask which routines are set up | Claude lists the routines of a channel when asked. | Anyone in the channel can change or disable one by naming it. |

#### Tips
- **Tailor proactive replies in high-volume channels.** With proactive replies on, Claude looks at every new post. In a noisy channel, say which post types to check and which to ignore.
- **Decide what Claude is allowed to change.** The access and permissions your admin gives decide the outcome. They decide if Claude runs the rollback or writes it out for a person to run.
- The source uses two names for the automatic reply setting: proactive replies and Respond automatically.

#### Example
::: example
**Example.** Two alerts posted one Tuesday morning. Nobody tagged Claude. Claude replied in the thread of the checkout alert and covered both. It mentioned Sana, because the instruction says to mention whoever is on call. Before approving, open the linked pull request and the latency dashboard. Check that the deploy came before the latency rise.
:::

::: trap
**Watch out.** Thinking Claude rolls back as soon as it finds the cause. The right idea: Claude waits for the on-call engineer to approve in the thread.
:::

::: key
**Remember.** Approval happens in the alert thread. Then Claude opens the fix as a draft pull request.
:::

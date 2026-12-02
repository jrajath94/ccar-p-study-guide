# Advanced Debugging and Incident Response cheatsheet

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

## L1 · Claude Tag for on-call alerts

| Concept | What to pick or do | Trap |
|---|---|---|
| Standing job | Send it once in the on-call channel | Tagging Claude each time |
| Alert replies | Claude picks up each paging alert that tags it | Waiting for a person to tag it |
| Cause and fix | Claude posts them in the alert thread | Looking for them in the channel |
| Rollback | Wait for the on-call engineer to approve in the thread | Rolling back before approval |
| Channel permissions | Admin access decides if Claude runs the rollback step | Assuming Claude always runs it |
| Fix | Claude opens a draft pull request | Assuming the fix is merged |
| Dashboard routine | Posts only when something changed | Expecting a post at every check |
| Monday handoff | Scheduled routine, keep a time zone in the message | Leaving out the time zone |
| Routines list | Ask Claude which routines are set up | Assuming no one can change them |

## L2 · Claude Tag for escalations

| Concept | What to pick or do | Trap |
|---|---|---|
| Severity and owner | Claude sets them in each escalation thread | Expecting a tag first |
| Person mention | Only a P1 mentions a person | Mentioning a person for every escalation |
| Owning team | Claude tags the team that owns the escalation | Waiting for someone to tag the team |
| Customer reply | Claude drafts it, an agent sends it | Expecting Claude to send it |
| Correction | Reply in the thread to fix a severity or owner | Expecting the change without a reply |
| Channel memory | Claude remembers a correction when asked | Assuming it remembers by itself |
| Respond automatically off | Claude replies only when tagged in a thread | Expecting replies to every post |
| Queue summary | Ask for a summary over any period | Expecting it without asking |

## L3 · Claude Cowork for incident postmortems

| Concept | What to pick or do | Trap |
|---|---|---|
| Plugin | Engineering plugin, /incident-response, optional | Thinking it is required |
| Connect tools | Customize → Connectors. You control access | Skipping permissions |
| Working folder | One folder with template, runbook, logs | Leaving out the template |
| Timeline | Build it from evidence with timestamps | Writing it from memory |
| Root cause | Keep it apart from contributing factors | One scapegoat line |
| Tone | Blameless. Describe what the system did | Naming who made a mistake |
| Uncertainty | Ask Claude to flag what it is unsure of | Trusting the draft unread |
| Repeat | Use /schedule, 6pm on weekdays in the example | Forgetting to save the skill |
| Share | ... menu, Share, or Publish to org | Sharing the prompt only |

## L4 · Claude Cowork for customer incident reviews

| Concept | What to pick or do | Trap |
|---|---|---|
| Plugin | Operations plugin, /runbook and /status-report, optional | Thinking it is required |
| Save skill | Save your version as /incident-review in Step 3 | Forgetting the skill name |
| Audience | Name the audience up front. CSMs forward this doc | Writing an engineering retro |
| Impact | How many customers and for how long | A vague impact statement |
| Quotes | Ask for direct customer quotes | Leaving quotes out |
| Time range | Tickets and deploys inside the incident window | An open-ended search |
| Internal appendix | Suspect deploys go in an internal appendix | Suspect deploys in the customer doc |
| Schedule | Every weekday at 9am, for channels resolved in the last 24 hours | Running on channels not marked resolved |
| Output path | Support/Incidents/<incident-id>/customer-review.md | Saving to the wrong folder |

## Decision rules

1. If a paging alert tags Claude, then Claude posts the cause and fix in the thread.
2. If a rollback is needed, then wait for the on-call engineer to approve it in the thread.
3. If the channel permissions allow it, then Claude runs the rollback step itself.
4. If the channel permissions do not allow it, then Claude writes the rollback out for a person.
5. If the fix is ready, then Claude opens a draft pull request.
6. If the dashboard routine finds nothing new, then it posts nothing.
7. If you want a Monday handoff, then schedule it and keep a time zone in the message.
8. If an escalation is a P1, then Claude mentions a person.
9. If an escalation is not a P1, then do not expect a person mention.
10. If a customer reply is drafted, then an agent reviews it and sends it.
11. If a severity or owner is wrong, then reply in the thread to correct it.
12. If you want Claude to keep a correction, then ask it to remember for the channel.
13. If Respond automatically is off, then tag Claude in the thread to get a reply.
14. If you start a postmortem, then put the template, runbook and logs in one folder.
15. If you need a timeline, then ask for one built from evidence.
16. If root cause and factors are unclear, then ask Claude to flag uncertain points.
17. If the Engineering plugin is missing, then skip it and use the prompt.
18. If you write a postmortem, then keep the tone blameless.
19. If you want to reuse a prompt, then save it as a skill and share it.
20. If the review goes to customers, then quantify impact as how many and how long.
21. If suspect deploys come up, then put them in the internal appendix.
22. If the customer review should run on a schedule, then set it for 9am on weekdays.

## Checkpoints

| Lesson | Question in 10 words | Answer |
|---|---|---|
| All | No checkpoint items in the source | Not in source |

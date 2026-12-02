## Measure the ROI

### L3 · ROI measurement

::: doll
**Layer 1. The idea.** Capture baselines before Day 1, then measure the same things at Day 30.

**Layer 2. Why.** A baseline rebuilt from memory is disputed. Sponsors remember the past as better or worse. Captured data is objective.

**Layer 3. How.** Capture three data points before kickoff. Track four metric categories. Lock one headline number and translate it into business terms.

**Layer 4. Exam edge.** A baseline captured after the pilot starts is already contaminated. Data collection is pre-work.
:::

#### Three data points before kickoff

| Data point | Type in source |
|---|---|
| PR cycle time from ticket-to-merge for the target use case | Objective |
| Self-reported hours on the specific task category | Listed with the first two. Lesson 1 scenario says self-reported data is harder to audit. |
| Developer NPS or satisfaction score | Directional |

Source says "two to three data points are enough." The first two are called objective. The third is directional.

::: trap
**Watch out.** Tempting: the baseline can be estimated after the pilot starts. Right: an estimated baseline is a negotiation. Capture it before kickoff.
:::

#### Four metric categories

| Category | What it measures | Where the data comes from |
|---|---|---|
| 01 Developer Productivity | New feature development time, prototyping velocity, suggested code acceptance rate. | PR analytics, JIRA, or sprint data. |
| 02 Code Quality | First-pass review success rate, security fix velocity, code coverage changes. | PR review data and static analysis tools. |
| 03 Usage and Adoption | Daily or weekly active users, % using Claude Code after 30 days, hours in tool. | Claude usage analytics. |
| 04 Sentiment and Culture | Developer NPS, qualitative feedback, other-team interest. | Short surveys of 3-5 questions. |

```mermaid
flowchart LR
  A[Capture baselines before Day 1] --> B[Track four metric categories]
  B --> C[Lock headline metric]
  C --> D[Add business translation]
  D --> E[Build Day 30 scorecard]
```

#### Closing the loop: three steps

1. Lock the headline metric. Pick one metric that reflects the use case. For a migration pilot, this is PR cycle time. State it as a before and after comparison.
2. Add one business translation. Example: "PR cycle time dropped 34%" becomes "engineering team can ship the equivalent of 1.4x the features in the same sprint."
3. Build the Day 30 scorecard. It is one page. Include a use case story, the headline metric with before and after, and supporting metrics from the other three categories. Add champion anecdotes and a proposed Day 60 goal. Source calls this the Activation Summary deck.

::: example
**Example.** Source translation: "PR cycle time dropped 34%" becomes "engineering team can ship the equivalent of 1.4x the features in the same sprint." The CIO quotes the translation.
:::

::: key
**Remember.** The Day 30 readout has one job. Give the sponsor one number they can repeat.
:::

#### Simulation: The Voxfield ROI Review

Voxfield is a 30-day pilot at an enterprise SaaS company. The use case is new feature development velocity. Day 28. Three decisions, up to 6 points.

Data in the review: PR cycle time dropped from 8.2 days to 5.4 days (34% improvement). Developer satisfaction went from 6.2 to 7.8 out of 10. Lines of code produced per developer per week increased 55%.

::: check
**Checkpoint. Decision 1.** Which metric leads the Day 30 readout: PR cycle time, developer satisfaction, or lines of code?

**Answer.** PR cycle time: 34% improvement from 8.2 to 5.4 days.

**Why.** It is objective, auditable, and tied to the use case. Satisfaction is soft, so use it as support. Lines of code is misleading, because more code faster does not mean faster delivery.
:::

::: check
**Checkpoint. Decision 2.** Which business translation of "PR cycle time dropped 34%" is most defensible?

**Answer.** Features now ship in 5.4 days, not 8.2. That accelerates the roadmap by roughly 35% for this use case.

**Why.** It is precise, scoped to the use case, and tied to roadmap velocity. "Developers are 34% more productive" overstates the result. "Transforming our engineering culture" cannot be tested.
:::

::: check
**Checkpoint. Decision 3.** The data is strong at Day 28. What is the right expansion recommendation for the next 30 days?

**Answer.** Expand the same use case to 20 developers, plus one new use case with its own baseline.

**Why.** Controlled expansion keeps building evidence. Phase 2 starts with a clean baseline. Rolling out to all 60 developers loses clean measurement. A second 30-day pilot with the same 8 developers is unnecessary.
:::

## Roll out and adjust

### L4 · Phased rollout and change management

::: doll
**Layer 1. The idea.** Adoption follows a predictable curve. Read the curve before you act.

**Layer 2. Why.** Teams often misread early data. A slow start can look like failure. Acting too early can send adoption backward.

**Layer 3. How.** Expect the curve below. Test each stuck developer for a technical problem or a workflow design problem. Then pick one intervention for that week.

**Layer 4. Exam edge.** A developer who stopped experimenting is not a success story. Plateau looks like adoption, but the ceiling is lower.
:::

#### The progression

Source calls this a three-phase curve. It lists four steps, and the last step is the target state.

| Phase | What it looks like |
|---|---|
| Week 1: Supervised use | Manual approval for every action. Trust and prompting style are being built. Velocity is often slower than without Claude. This is expected. |
| Weeks 2-3: Increasing autonomy | More actions approved in advance. Larger task chunks. Plan mode use rises. Some try auto-accept on low-risk tasks. CLAUDE.md quality starts to matter. |
| Week 3-4: Agentic mode for defined task classes | Developers hand off reliable task types with minimal supervision. PR cycle time improvement becomes visible. |
| Day 30+: Institutionalized pattern | Usage is routine. The team has norms on what to delegate and how to brief Claude. This is the target state. It cannot be forced earlier. |

```mermaid
flowchart LR
  A[Supervised use] --> B[Increasing autonomy]
  B --> C[Agentic mode for task classes]
  C --> D[Institutionalized pattern]
```

#### Two dynamics unique to AI tool rollouts

| Dynamic | What happens | What to do |
|---|---|---|
| The Week 1 dip | Velocity slows before it accelerates. Developers learn a new interaction model. | Do not intervene with training. It is a sign that calibration is happening. |
| The plateau effect | Usage stabilizes at a sub-optimal level with no catalyst. | Champion intervention or a structured Week 2 or 3 session. Plateau can look like adoption. |

#### When to intervene

Ask one question: is the developer stuck on a Claude Code problem, or a workflow design problem?

```mermaid
flowchart TD
  A[Developer is stuck] --> B[Check problem type]
  B --> C[Claude Code problem]
  C --> D[Help now with technical fix]
  B --> E[Workflow design problem]
  E --> F[Rethink the delegation pattern]
```

- Technical problem: hallucinated output, prompt failures, context issues. Help now.
- Workflow problem: same tasks as before, with Claude as a faster autocomplete. Change the delegation pattern, not the prompting technique.

| Week | Intervene with |
|---|---|
| Week 1 | Technical calibration, CLAUDE.md setup, first CLAUDE.md commit. Do not push for velocity. |
| Week 2 | Delegation pattern review, plan mode encouragement, Code 201 session. Watch for plateau. |
| Week 3 | Auto-accept mode for defined task classes, hook configuration, agentic task structuring. Compare teams still climbing with teams that plateaued. |
| Week 4 | Document usage patterns. What worked, what broke, and what CLAUDE.md should add. |

Not in source: what the Code 201 session covers in full. The source only names its focus areas in this lesson.

::: key
**Remember.** Plateau is not adoption. Acting on a plateau is a workflow fix, not more monitoring.
:::

::: trap
**Watch out.** Tempting: more daily check-ins fix a plateau. Right: monitoring shows the plateau. It does not change the delegation pattern.
:::

#### Simulation: The Helios Software Day 16

Helios Software is on Day 16 of a 30-day pilot. It has 10 developers and a Java-to-Kotlin migration use case. Three decisions, up to 6 points.

Data: PR cycle time is flat compared to baseline. Developers average 45 minutes per day in Claude Code. Prompting patterns have not changed since Week 1.

::: check
**Checkpoint. Decision 1.** What does the data mean?

**Answer.** The team has plateaued and needs a Code 201 session to advance delegation patterns.

**Why.** Flat cycle time with steady usage is the plateau signature. The tool is in the workflow, but the ceiling has not been raised. "Adoption is failing" is wrong, because the usage data contradicts it. "Too early" is wrong, because Day 16 is when plateau shows.
:::

::: check
**Checkpoint. Decision 2.** Which intervention breaks the plateau at Day 16?

**Answer.** Schedule a Code 201 session focused on plan mode and auto-accept for low-risk migration subtasks.

**Why.** It directly addresses the delegation ceiling. Sharing other teams' examples only gives motivation. Daily standups add monitoring, and monitoring does not change behavior.
:::

::: check
**Checkpoint. Decision 3.** Priya's PR cycle time is down 40% from baseline. How do you use her progress?

**Answer.** Have Priya run a 30-minute demo of her CLAUDE.md setup, delegation patterns, and two before and after PR examples.

**Why.** A peer demo is concrete, credible, and easy to copy. Featuring her in a CTO report does not change how others work, so use it alongside the demo. One-on-one mentoring does not scale.
:::

## Enable the champion

### L5 · Champion enablement and internal documentation

::: doll
**Layer 1. The idea.** A champion keeps the deployment working after the consultant leaves.

**Layer 2. Why.** Without an owner, adoption drops, CLAUDE.md goes stale, and new developers are not onboarded.

**Layer 3. How.** Name a champion with influence and motivation. Hand over three artifacts. Treat CLAUDE.md as a living file. Source suggests 30 minutes a week on it.

**Layer 4. Exam edge.** The champion does not need to be the most technical developer. Influence and motivation matter more.
:::

#### The champion role

| Part | What it means |
|---|---|
| What they do | Maintain and evolve CLAUDE.md files. Run weekly office hours or a standing team channel. Onboard new developers. Escalate blockers that need consultant support. |
| What they do not do | Be the only expert. If they become the sole knowledge holder, the deployment is fragile. |
| What they need | A documented handoff and escalation path. A populated CLAUDE.md, at least three to five custom commands, and a clear line to the consultant. |
| What makes a good candidate | Influence and intrinsic motivation. Senior enough to shape team norms. Technical enough to write CLAUDE.md. Motivated, not assigned. |

Source: the handoff conversation happens before Day 30, not on it.

#### Three handoff components

```mermaid
flowchart LR
  A[Champion plan] --> B[Enterprise CLAUDE.md]
  A --> C[Repo CLAUDE.md for the pilot project]
  A --> D[Custom command catalogue]
  A --> E[Escalation path]
```

- Enterprise-level CLAUDE.md for company conventions.
- At least one repo-specific CLAUDE.md for the project the pilot cohort worked on.
- Custom command catalogue of at least three to five commands, with frontmatter, parameter descriptions, and example invocations. Source says these are covered in Courses 4 and 5.

::: key
**Remember.** The quality of a deployment 90 days after you leave depends on the CLAUDE.md you hand over.
:::

::: trap
**Watch out.** Tempting: CLAUDE.md should be finished before the engagement ends. Right: it is a living document with a clear owner.
:::

Source note: the page code for this lesson includes a sort exercise. Its items are not in the source. Answer: Not in source.

#### Check your understanding: true or false

::: check
**Checkpoint 1.** "The champion should be the most technically advanced developer on the team."

**Answer.** False.

**Why.** Technical fluency matters, but influence and motivation matter more. The most advanced developer may have unusual workflows that do not generalize.
:::

::: check
**Checkpoint 2.** "CLAUDE.md should be finalized and stable before the engagement ends."

**Answer.** False.

**Why.** CLAUDE.md should evolve as the codebase and practices change. The handoff needs a good-enough version and a clear owner.
:::

::: check
**Checkpoint 3.** "Custom commands are optional at handoff if the team is small."

**Answer.** False.

**Why.** Commands encode best practices in a reusable form. A small team that skips them in the first 30 days usually never builds them. Three to five commands is a low bar.
:::

#### Course artifact: Delivery Plan Pack, champion plan section

1. Name the champion candidate. Give the role and why they fit: influence, motivation, technical fit. Note whether they were selected or identified themselves in Phase 2.
2. List three handoff artifacts: CLAUDE.md (enterprise and repo level), a command catalogue of at least three commands, and an escalation path.
3. Write one sentence on how you measure champion effectiveness at the 30-day check-in. Name the metric or signal.

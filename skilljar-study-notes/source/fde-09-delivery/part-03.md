## Prevent failure

### L6 · Preempting common failure modes

::: doll
**Layer 1. The idea.** Most deployments fail at the handoff, not in the technology.

**Layer 2. Why.** Six process gaps appear before Day 30. They grow after the consultant leaves. None of them is technical.

**Layer 3. How.** Learn the six failure modes. Each one has a symptom and one preemption action. Check the four artifacts at close.

**Layer 4. Exam edge.** All six are process gaps. Check for a missing baseline, champion, or command set first.
:::

#### Six failure modes

| Failure | What it looks like | Preemption |
|---|---|---|
| 1. No baseline captured | The ROI case falls apart at Day 30. There is no before state. | Baseline sprint in the week before kickoff. Non-negotiable. |
| 2. Champion not identified | Adoption drops 30 to 60 days after the engagement ends. No one owns CLAUDE.md. | Name the champion by Day 15. Begin handoff prep in Phase 2. |
| 3. Use case too marginal | Metrics look flat at Day 30, even with high usage. The sponsor expected transformational impact. | Run the structural vs marginal qualification from Lesson 1 before scoping. |
| 4. Supervised mode stagnation | Usage is low or plateaus after week one. PR cycle time does not change. | Weekly CoE touchpoint with usage review. Workflow-fit coaching for stalled developers in Phase 2. |
| 5. CLAUDE.md not maintained | Claude reverts to generic behavior as the codebase evolves. Adoption regresses. | Weekly CLAUDE.md review as a named champion responsibility. |
| 6. Readout not tied to business outcome | Usage metrics and testimonials, but no business translation. The talk moves to cost. | Align the CIO narrative with the sponsor in week one. Use the Lesson 3 framework. |

```mermaid
flowchart TD
  A[Six failure modes] --> B[No baseline captured]
  A --> C[Champion not identified]
  A --> D[Use case too marginal]
  A --> E[Supervised mode stagnation]
  A --> F[CLAUDE.md not maintained]
  A --> G[Readout not tied to business outcome]
```

::: trap
**Watch out.** Tempting: wait for a champion to appear. Right: name the champion by Day 15 and begin handoff prep in Phase 2. Source gives week three for the candidate in Lesson 7.
:::

#### A clean engagement close has four artifacts

1. **Delivery Plan Pack (complete).** Four sections: qualification, pilot design, ROI scorecard, and champion plan.
2. **CLAUDE.md and custom command catalogue.** An enterprise CLAUDE.md, at least one repo CLAUDE.md, and three to five documented commands.
3. **Day 30 readout with metrics against success criteria.** Headline number, supporting data, and the CIO narrative. The client gets it 48 hours before the showcase.
4. **Named champion with documented escalation path.** A person, a role description, a line to the consultant, and the 30-day check-in date.

::: key
**Remember.** If any of the four artifacts is missing at Day 30, the 90-day health is at risk.
:::

#### Simulation: Which items put this deployment at risk?

A Day 30 readout is two days away on a 12-developer pilot. Select the 3 items that show renewal risk.

::: check
**Checkpoint. Which 3 of 6 items are risks?**

**Answer.** No baseline captured. No champion identified. No custom commands built.

**Why.** No baseline means the ROI case has no before state. No champion means no owner after Day 30. No custom commands means the handoff lacks the configuration the champion needs.
:::

Item by item:

| Item (short form) | Risk? | Why |
|---|---|---|
| ROI measurement: no baseline in the week before kickoff | Yes (HIGH) | The ROI case has no before state. |
| Adoption: 4 of 12 still supervised at Day 28 | No (LOW) | Normal pilot variance. Expected at this stage. |
| Champion plan: no champion as of Day 28 | Yes (HIGH) | The deployment has no owner after Day 30. |
| Productivity: PR cycle time improved 20% for migration cohort | No (LOW) | A good result. It should anchor the CIO narrative. |
| Configuration: no custom commands built | Yes (HIGH) | The handoff lacks the infrastructure the champion needs. |
| Usage telemetry: three developers at high weekly session counts | No (LOW) | They are champion candidates, not a risk signal. |

::: check
**Checkpoint. Item 1, baseline.** Is "no baseline captured in the week before kickoff" a risk?

**Answer.** Yes (HIGH).

**Why.** Without a before state, the ROI case cannot be proven at Day 30.
:::

::: check
**Checkpoint. Item 2, supervised mode.** Is "4 of 12 still supervised at Day 28" a risk?

**Answer.** No (LOW).

**Why.** Some developers still in supervised mode at Day 28 is normal pilot variance.
:::

::: check
**Checkpoint. Item 3, champion.** Is "no champion identified as of Day 28" a risk?

**Answer.** Yes (HIGH).

**Why.** The deployment has no owner after Day 30.
:::

::: check
**Checkpoint. Item 4, productivity.** Is "PR cycle time improved 20% vs. baseline" a risk?

**Answer.** No (LOW).

**Why.** It is a good result for the migration cohort. Source says it should anchor the CIO narrative.
:::

::: check
**Checkpoint. Item 5, commands.** Is "no custom commands built during the pilot" a risk?

**Answer.** Yes (HIGH).

**Why.** The handoff needs the configuration infrastructure that the champion uses to keep quality up.
:::

::: check
**Checkpoint. Item 6, telemetry.** Is "three developers at high weekly session counts" a risk?

**Answer.** No (LOW).

**Why.** Source calls them champion candidates, not a risk signal.
:::

## Run the 30 days

### L7 · 30-day Claude Code activation

::: doll
**Layer 1. The idea.** Thirty days in five phases, with a weekly rhythm and a Day 30 showcase.

**Layer 2. Why.** A deployment happens once and drifts. An activation has a structured cadence that holds the adoption curve in place.

**Layer 3. How.** Move through five phases, each with an exit condition. Hold two recurring touchpoints. Run the Day 30 readout in three parts.

**Layer 4. Exam edge.** Demo developers at Stage 3 or 4. Stage 1 demos show supervised mode and undersell the tool.
:::

#### Five phases

| Phase | What happens | Exit condition |
|---|---|---|
| 1. Pre-kickoff discovery | Qualify the use case (Lesson 1). Confirm cohort and availability. Collect baseline data from version control. Draft CLAUDE.md for the pilot project. | Baseline captured, CLAUDE.md drafted, cohort confirmed, kickoff date set. |
| 2. Week 1: Onboarding sprint | Install Claude Code. Connect to the approved deployment configuration from Course 3. Run first tasks in supervised mode. First office hours on Day 3 or 4. | Full cohort active. No installation blockers. |
| 3. Weeks 2 to 3: Active pilot | Weekly CoE touchpoint on Day 8 and Day 15. Usage review. Workflow coaching for stalled developers. Champion candidate identified in week three. | At least half the cohort past supervised mode. Champion candidate identified. |
| 4. Week 4: Ramp and showcase prep | Compile metrics against success criteria. Draft the Day 30 readout and CIO narrative. Champion handoff prep. | Readout sent, champion briefed, four artifacts complete. |
| 5. Day 30: Showcase and readout | Live demo from two or three cohort developers. Metrics readout. Renewal conversation. Sponsor in the room. | If the sponsor is not available, reschedule. |

```mermaid
flowchart LR
  A[Pre kickoff discovery] --> B[Week 1 onboarding sprint]
  B --> C[Weeks 2 to 3 active pilot]
  C --> D[Week 4 ramp and showcase prep]
  D --> E[Day 30 showcase and readout]
```

Sample Activation Plan (bonus artifact): source suggests the consultant owns the exit conditions for phases 1 and 5. The champion candidate owns phases 2 to 4.

#### Two weekly touchpoints

| Touchpoint | Format | Purpose |
|---|---|---|
| CoE touchpoint | 30 minutes, consultant-led. Day 8 and Day 15. With the champion candidate or engineering lead. | Review last week's usage. Find stalled developers. Agree one coaching action each. Check CLAUDE.md. |
| Office hours | 60 minutes, open attendance. Developer Q and A with no fixed agenda. | Developers bring real tasks. The consultant leads session one. The champion co-facilitates from session two and runs it by session three. |

Source: book both on the calendar with video links before the kickoff meeting. Treat them as fixed until Day 30.

::: trap
**Watch out.** Tempting: schedule the touchpoints after kickoff, once things are clear. Right: scheduling late adds friction and signals that the structure is not fixed.
:::

#### The Day 30 readout: three parts, 30 minutes

```mermaid
flowchart LR
  A[Live demo 10 minutes] --> B[Metrics readout 10 minutes]
  B --> C[Renewal conversation 10 minutes]
```

1. **Live demo, 10 minutes.** Two or three cohort developers show Claude Code on a real pilot task. Pick developers at Stage 3 or 4 on the adoption curve.
2. **Metrics readout, 10 minutes.** Lead with the headline number. Example from source: "PR cycle time dropped 36% for the migration cohort over 30 days." Frame every metric against the agreed success criteria. If criteria were not met, say so first.
3. **Renewal conversation, 10 minutes.** Phase two plan, who the champion is, the 90-day health check, and one specific next step.

::: example
**Example.** "PR cycle time dropped 36% for the migration cohort over 30 days." This is the headline line from the source.
:::

::: key
**Remember.** The readout goes to the sponsor 48 hours before the showcase. It is not shared during the meeting.
:::

::: trap
**Watch out.** Tempting: demo the developers who are most active. Right: use Stage 3 or 4 developers. Stage 1 developers show supervised mode, which undersells the capability.
:::

#### Practice (no answers in source)

The lesson ends with a "Try this" task. Take a sample client brief. Qualify the use case, sketch a pilot design, define the ROI scorecard with real baselines, and draft a champion plan. No checkpoint answers are in source for this task.

Checkpoints in this lesson: none. The source has no quiz or sort here.

Not in source: what Stage 1 to Stage 4 mean on the adoption curve. What Code 101, Code 201, and CoE stand for. What "Course 3" covers in detail.

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Pick a use case because it is easy or high in complexity | Pick a structural gain that passes all four criteria, especially measurability | L1 |
| Choose the cohort with the most enthusiasm | Choose use case owners. Ownership beats availability | L2 |
| Mix two use cases in one pilot | Keep one scoped use case so the ROI signal stays clear | L1, L2 |
| Lead the readout with lines of code | Lead with PR cycle time, an objective, auditable metric | L2, L3 |
| Estimate the baseline after the pilot starts | Capture the baseline before Day 1. Estimates are contested | L3 |
| Claim "34% more productive" | Scope the claim: PR cycle time dropped 34% for the use case | L3 |
| Roll out to everyone at once | Run a controlled expansion with a new use case baseline | L3 |
| Read flat PR cycle time as adoption failure | Flat metrics plus steady usage is a plateau. Run a Code 201 session | L4 |
| Add more check-ins to fix a plateau | Change the delegation pattern. Monitoring does not change behavior | L4 |
| Treat plateau as adoption | Plateau is not adoption. A developer who stopped experimenting is not a success | L4 |
| The most technical developer should be champion | Influence and motivation matter more than technical skill | L5 |
| CLAUDE.md is finished at handoff | CLAUDE.md is living. It needs a clear owner | L5 |
| Custom commands are optional for small teams | Commands are required at handoff. Three to five is a low bar | L5 |
| Name the champion late | Name the champion by Day 15. Source gives week three in Lesson 7 | L6, L7 |
| Schedule the touchpoints after kickoff | Book both before kickoff. Treat them as immovable | L7 |
| Demo the most active or Stage 1 developers | Demo Stage 3 or 4 developers | L7 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Lessons in this course | 7 | All |
| Mode 1 | 2-day training activation | L1 |
| Mode 2 | 30-45 day program | L1 |
| Mode 2 midpoint check | Day 20-25 | L1 |
| Arvana engineering team | 60 developers | L1 |
| Arvana coverage in the unit test option | 82% | L1 |
| Migration cohort in the Arvana answer | 8-10 developers | L1 |
| Migration team in the example | a team of four, six weeks, two developers, two weeks | L1 |
| Task cycle for duration | At least two complete task cycles per developer | L2 |
| Pilot duration for most migration work | 25-30 days | L2 |
| Kellner engineering team | 45 developers | L2 |
| Kellner migration cohort | 8 developers | L2 |
| Data points before kickoff | Two to three | L3 |
| Metric categories | Four | L3 |
| Survey length | 3-5 questions | L3 |
| Voxfield PR cycle time | 8.2 days to 5.4 days, 34% | L3 |
| Voxfield satisfaction | 6.2 to 7.8 out of 10 | L3 |
| Voxfield lines of code | Up 55% | L3 |
| Voxfield translation | Roughly 35% roadmap acceleration | L3 |
| Business translation example | 1.4x the features in the same sprint | L3 |
| Helios | Day 16, 10 developers, 45 minutes per day | L4 |
| Priya PR cycle time | Down 40% from baseline | L4 |
| Priya demo length | 30 minutes | L4 |
| Steps listed in the adoption curve | Four (source calls it a three-phase curve) | L4 |
| Custom commands at handoff | Three to five | L5 |
| Champion named by | Day 15 | L6 |
| Adoption drop after engagement | 30 to 60 days | L6 |
| Failure modes | Six | L6 |
| Clean close artifacts | Four | L6 |
| Readout sent before showcase | 48 hours | L6, L7 |
| 12-developer pilot | Risk scenario in L6 | L6 |
| CoE touchpoints | Day 8 and Day 15, 30 minutes each | L7 |
| Office hours | 60 minutes, first on Day 3 or 4 | L7 |
| Showcase length | 30 minutes, three parts of 10 minutes | L7 |
| Migration cohort headline in L7 | PR cycle time down 36% | L7 |
| Scenario scoring | 2 strong, 1 defensible, 0 costly. 6 points max per scenario | L1-L4 |

## Self-test

1. What is the difference between structural and marginal gain?
2. Name the three engagement patterns that produce structural gains.
3. What are the four qualification criteria?
4. Which use case fails if measurability is weak?
5. Who should be in the pilot cohort?
6. When must success criteria exist?
7. What is the design rule for success criteria?
8. Which baseline metric did Lesson 2 and Lesson 3 treat as the core metric?
9. Name the four metric categories.
10. What are the three steps to close the ROI loop?
11. What does the Week 1 dip mean?
12. How do you tell a technical problem from a workflow problem?
13. What are the three components of the champion handoff?
14. Name the six failure modes in short form.
15. Name the four clean-close artifacts.
16. What are the three parts of the Day 30 readout?

### Answers

1. Structural gain changes the unit of work. Marginal gain makes the same work faster.
2. Code modernization, new feature build, and code migration.
3. Volume, complexity, measurability, and developer readiness.
4. A use case that fails measurability is not a pilot candidate.
5. Use case owners, not willing participants or everyone in the team.
6. Before the pilot starts. Baselines are captured before Day 1.
7. A criterion you cannot measure before Day 1 is a hypothesis, not a commitment.
8. PR cycle time from ticket-to-merge.
9. Developer Productivity, Code Quality, Usage and Adoption, Sentiment and Culture.
10. Lock the headline metric, add one business translation, then build the Day 30 scorecard.
11. Calibration is happening. Do not intervene with training.
12. A technical problem is a Claude problem, like bad output or prompt failure. A workflow problem is when the same tasks run as before with Claude as a faster autocomplete.
13. Enterprise CLAUDE.md, repo-level CLAUDE.md, and a custom command catalogue.
14. No baseline, no champion, marginal use case, supervised mode stagnation, CLAUDE.md not maintained, readout not tied to business outcome.
15. Delivery Plan Pack, CLAUDE.md and command catalogue, Day 30 readout, named champion with escalation path.
16. Live demo, metrics readout, renewal conversation. Ten minutes each.

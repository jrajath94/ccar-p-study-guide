# Delivery Methodology

::: meta
Course: Delivery Methodology · Path: Claude Forward Deployed Engineer · Lessons: 7 · Source: Skilljar lesson text file fde-delivery-methodology.txt
:::

## In one minute
- Pick use cases that change the work. Small speed gains are hard to prove at Day 30.
- A pilot needs use case owners, one scope, a set duration, and success criteria.
- Capture baselines before Day 1. An estimate made later is a negotiation.
- Adoption follows a three-phase curve. A slow Week 1 is calibration, not failure.
- Plateau is not adoption. Fix plateau with a workflow change.
- A named champion and a maintained CLAUDE.md keep the deployment working after the consultant leaves.
- A 30-day activation ends with a Day 30 readout, a renewal talk, and four finished artifacts.

## Course map

```markmap
# Delivery Methodology
## Qualify the use case
### Structural gain changes the work
### Marginal gain is hard to prove
### Four criteria decide pilot fit
## Design the pilot
### Cohort owns the use case
### Lock scope and success criteria
### Baseline before Day 1
## Measure the ROI
### Four metric categories
### One headline number
### Translate metric to business terms
## Roll out and adjust
### Adoption follows a three-phase curve
### Week 1 dip is calibration
### Plateau is not adoption
## Enable the champion
### Champion needs influence and motivation
### CLAUDE.md is a living artifact
### Custom commands at handoff
## Prevent failure
### Six failure modes
### Four artifacts at clean close
## Run the 30 days
### Five phases with exit conditions
### Two weekly touchpoints
### Three-part Day 30 readout
```

## Qualify the use case

### L1 · Use case identification and qualification

::: doll
**Layer 1. The idea.** Pick use cases that change the work itself, not just speed it up.

**Layer 2. Why.** A pilot must show a result at Day 30. Small gains are hard to prove in 30 days. Structural gains give a clear ROI story.

**Layer 3. How.** Label the use case as structural or marginal. Score it on four criteria. Then pick an engagement mode and a pattern.

**Layer 4. Exam edge.** A use case can look strong and still fail. If measurability fails, it is not a pilot candidate.
:::

#### Two types of gain

| Type | What it means | Examples and value |
|---|---|---|
| Marginal gain | The same work goes faster. The unit of work does not change. | Autocomplete, boilerplate generation, inline documentation. Good for adoption momentum. Hard to anchor a CIO-level business case. |
| Structural gain | The unit of work shifts. Work becomes possible that was not possible before. | Legacy migration at scale, new feature loops with full Claude participation, framework-level modernization. ROI is measurable before Day 30. Anchors a renewal conversation. |

```mermaid
flowchart LR
  A[Use case] --> B[Same work faster]
  A --> C[Unit of work changes]
  B --> D[Marginal gain]
  C --> E[Structural gain]
```

::: example
**Example.** A task that needed a team of four and six weeks now needs two developers and two weeks. That is structural gain.
:::

#### Two engagement modes

| Mode | What it is | ROI data? |
|---|---|---|
| Mode 1 | 2-day training activation. Code 101 and admin setup, as a standalone event. | No. It gives adoption signals only. No use case owner. No baselined metrics. |
| Mode 2 | 30-45 day program. Training plus pre-kickoff setup, use case definition, a midpoint check at Day 20-25, and a closeout readout. | Yes. The measurement setup is built before Day 1. |

#### Three patterns that produce structural gains

| Pattern | What it covers | Metric or signal |
|---|---|---|
| 01 Code modernization | Migrate legacy stacks, translate languages, upgrade dependencies across a large codebase. | Ratio of Claude-assisted commits to total commits. Directly measurable. |
| 02 New feature build | Scaffolding, implementation, tests, review prep. | PR cycle time before and after. Works best with a clear scope and a well-invested CLAUDE.md. |
| 03 Code migration | Move between frameworks, cloud providers, or architectural patterns. | Velocity gain is visible within the first two weeks. |

#### Four qualification criteria

| Criterion | Meaning | Weak sign |
|---|---|---|
| Volume | The task recurs often enough to make data in 30 days. | A one-off project does not qualify, however complex. |
| Complexity | Claude adds real value, not just speed. | A junior developer could do it in an afternoon. Claude adds little. |
| Measurability | You can capture a baseline before Day 1. | No baseline means no ROI close at Day 30. This is non-negotiable. |
| Developer readiness | The team will change its workflow, not just try the tool. | Occasional use around existing habits gives flat metrics. |

```mermaid
flowchart TD
  A[Candidate use case] --> B[Label structural or marginal]
  B --> C[Score four criteria]
  C --> D[Any weak criterion]
  D --> E[Reframe or deprioritize]
  C --> F[All criteria strong]
  F --> G[Pilot candidate]
```

::: key
**Remember.** Structural gain changes the unit of work. Marginal gain only speeds it up.
:::

::: trap
**Watch out.** Tempting: a strong complexity score is enough. Right: a use case that fails measurability is a risk, not a pilot candidate.
:::

#### Course artifact: Delivery Plan Pack, qualification section

1. Name the use case in one sentence. Say what Claude Code does in a specific codebase or workflow.
2. Label it structural or marginal. Explain why in two sentences.
3. Score it on the four criteria. Flag weak criteria and note if they can be fixed before the pilot.

#### Simulation: The Arvana Technologies Qualification

Arvana Technologies has a 60-developer engineering team. The CTO wants a Claude Code pilot. Three decisions, up to 6 points.

::: check
**Checkpoint. Decision 1.** Which use case qualifies: unit tests on 82% coverage, or a Java-to-Spring Boot migration scoped for eight months?

**Answer.** Java-to-Spring Boot migration.

**Why.** It has high volume, a pre-scoped plan, and a clear structural change. Unit tests add speed, not structural change. "Both in parallel" is also wrong, because it dilutes the ROI signal.
:::

::: check
**Checkpoint. Decision 2.** Which baseline metric gives the most defensible ROI story at Day 30?

**Answer.** PR cycle time from ticket-to-merge for migration tasks.

**Why.** It is measurable before the pilot starts and captures the full Claude-assisted loop. Developer hours are self-reported and easier to bias. Lines of code is a vanity metric.
:::

::: check
**Checkpoint. Decision 3.** Which cohort gives the most signal by Day 30?

**Answer.** 8-10 developers who own the migration backlog.

**Why.** They do the real work, so metrics trace to real tasks. Twenty developers across four teams gives thinner attribution. Starting with all 60 developers gives no owners and no starting baseline.
:::

Scoring for every scenario: 2 points for the strong call, 1 for defensible, 0 for costly.

## Design the pilot

### L2 · Pilot design

::: doll
**Layer 1. The idea.** Design the pilot so it can prove a result at Day 30.

**Layer 2. Why.** Without a clear cohort, scope, and measures, a pilot gives a good feeling, not evidence. The Day 30 answer needs a fixed design.

**Layer 3. How.** Pick use case owners. Define one target use case. Set the duration from task cycle time. Lock scope and success criteria before Day 1.

**Layer 4. Exam edge.** Choose the cohort by ownership, not by availability or enthusiasm. Eager early adopters do not represent the team.
:::

#### Cohort choice

| Option | What it means | Result |
|---|---|---|
| Wrong cohort: willing participants | Early adopters and enthusiasts. High usage and positive feedback. | Not typical developers. Metrics do not extrapolate. Weak in a CIO readout. |
| Right cohort: use case owners | Developers who already own the target work. Active tickets and a real starting baseline. | Before-and-after data is attributable. The metric story is clear. |

#### Four steps to scope the pilot

```mermaid
flowchart TD
  A[Define target use case precisely] --> B[Choose cohort by ownership]
  B --> C[Set duration from task cycle time]
  C --> D[Lock scope before Day 1]
  D --> E[Log new ideas for Phase 2]
```

1. Define the target use case precisely. Example: "Java-to-Spring Boot migration of the auth service module," not "code modernization."
2. Choose the cohort by ownership. Pick the developers working on the scoped use case.
3. Set the duration by task cycle time. Allow at least two complete task cycles (ticket-to-merge) per developer. For most migration work, 25-30 days is enough.
4. Lock the scope before Day 1. If a new use case appears, log it for Phase 2.

#### Four success criteria, set before Day 1

| Item | Meaning | Note from source |
|---|---|---|
| 01 Baseline metric | The metric you want to move, measured before Day 1. | PR cycle time, task hours, migration velocity. |
| 02 Target threshold | The number that counts as a win. | "25% reduction in PR cycle time" is a claim. "PR cycle time improved" is not. |
| 03 Measurement method | How you capture the data. | Git, JIRA, and PR analytics beat self-reporting. |
| 04 Target date | The date you assess. | Day 30 is a milestone, not a deadline. Name it before the pilot starts. |

::: key
**Remember.** A success criterion you cannot measure before Day 1 is a hypothesis, not a commitment.
:::

::: trap
**Watch out.** Tempting: run the pilot for a month and see what happens. Right: explicit scope and duration give a closing argument. A default run gives inconclusive data.
:::

#### Course artifact: Delivery Plan Pack, pilot design section

1. Name the cohort: number of developers, team, and why they own the use case.
2. Write the primary success criterion as: "[Metric] will [improve/decrease] by [threshold] compared to the Day 1 baseline by [date]."
3. State how the baseline is captured and from which system.
4. Define scope protection: what is out of scope for the pilot period.

#### Simulation: The Kellner Industries Pilot Design

Kellner Industries has a 45-developer engineering team. The C++-to-Rust migration project is approved for a pilot. Three decisions, up to 6 points.

::: check
**Checkpoint. Decision 1.** Which cohort gives the most defensible Day 30 result: 8 migration developers, 15 across migration and two other teams, or all 45?

**Answer.** The 8 developers who own the C++-to-Rust migration backlog.

**Why.** They have direct ownership, so PR data is attributable and baselines are clean. Mixed use cases dilute the migration data. All 45 produce adoption data, not ROI data.
:::

::: check
**Checkpoint. Decision 2.** Which success criterion gives the most defensible Day 30 story?

**Answer.** PR cycle time from ticket-to-merge, with Day 1 baseline captured.

**Why.** It is auditable and tied to the use case. Developer satisfaction is useful but does not close a business case. Lines of Rust code per developer per week is a vanity metric.
:::

::: check
**Checkpoint. Decision 3.** In Week 2, two developers want to add a documentation project. What do you do?

**Answer.** Log documentation for Phase 2 and protect the migration scope.

**Why.** Scope expansion mid-pilot weakens the ROI story. Tracking time separately still thins the migration data. Expanding the pilot gives two mixed stories with no clean before and after.
:::

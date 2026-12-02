## 9 Delivery Methodology


```markmap
# Delivery Methodology
## Qualify the use case
### Structural gain changes the work
### Four criteria decide fit
## Design the pilot
### Use case owners form the cohort
### Lock scope and success criteria
## Measure the ROI
### Baseline before Day 1
### One headline number
## Roll out and adjust
### Week 1 dip is calibration
### Plateau is not adoption
## Enable the champion
### Influence beats raw skill
### CLAUDE.md is living
## Prevent failure
### Six failure modes
### Four artifacts at close
## Run the 30 days
### Five phases with exit conditions
### Three-part Day 30 readout
```

### Qualify the use case (L1)

| Concept | What to pick or do | Trap |
|---|---|---|
| Gain type | Structural: the unit of work changes | Marginal gain is hard to prove at Day 30 |
| Engagement mode | Mode 2, 30-45 day program, for ROI data | Mode 1 gives adoption signals only |
| Qualification | Pass volume, complexity, measurability, developer readiness | Strong complexity alone is not enough |

### Design the pilot (L2)

| Concept | What to pick or do | Trap |
|---|---|---|
| Cohort | Use case owners | Willing early adopters are not typical |
| Scope | One target use case, locked before Day 1 | Mid-pilot expansion dilutes the story |
| Duration | Enough task cycles, 25-30 days for most migration work | Running a month and seeing what happens |

### Measure the ROI (L3)

| Concept | What to pick or do | Trap |
|---|---|---|
| Baseline | Capture before Day 1 | An estimate after the start is contested |
| Headline metric | PR cycle time, before and after | Lines of code is a vanity metric |
| Translation | Scoped roadmap or capacity statement | "34% more productive" overstates |

### Roll out and adjust (L4)

| Concept | What to pick or do | Trap |
|---|---|---|
| Curve | Expect Week 1 slowness | Reading the dip as failure |
| Plateau | Workflow fix, such as a Code 201 session | More monitoring does not change behavior |
| Stuck developer | Technical problem: help now. Workflow problem: rethink the pattern | Fixing the wrong type of problem |

### Enable the champion (L5)

| Concept | What to pick or do | Trap |
|---|---|---|
| Champion | Influence and intrinsic motivation | Picking the most technical developer |
| CLAUDE.md | A living artifact with a clear owner | Treating it as finished at handoff |
| Custom commands | At least three to five at handoff | Optional for small teams |

### Prevent failure (L6)

| Concept | What to pick or do | Trap |
|---|---|---|
| Baseline | Baseline sprint in the week before kickoff | Skipping it |
| Champion | Name by Day 15 | Waiting for the champion to appear |
| Clean close | Four artifacts at Day 30 | Missing one artifact |

### Run the 30 days (L7)

| Concept | What to pick or do | Trap |
|---|---|---|
| Phases | Five phases, each with an exit condition | Moving on without the exit condition |
| Touchpoints | CoE on Day 8 and Day 15, office hours | Scheduling after kickoff |
| Readout | Three parts of 10 minutes, sent 48 hours before | Distributing it during the meeting |

### Decision rules

1. If a use case is a one-off project, then do not pilot it.
2. If a use case fails measurability, then it is not a pilot candidate.
3. If the change only speeds up the same work, then expect a marginal gain.
4. If you need an ROI story, then choose a structural gain.
5. If you only need adoption signals, then choose Mode 1.
6. If you need ROI data, then choose Mode 2.
7. If you pick a cohort, then pick use case owners, not enthusiasts.
8. If a success criterion cannot be measured before Day 1, then it is a hypothesis.
9. If a new use case appears mid-pilot, then log it for Phase 2.
10. If the baseline is captured after the start, then the ROI case is contaminated.
11. If you present the readout, then lead with the headline number.
12. If the CIO asks about value, then translate the metric into business terms.
13. If usage is steady but the metric is flat, then suspect a plateau.
14. If a developer is stuck on a Claude problem, then help now.
15. If a developer does the same tasks as before, then rethink the delegation pattern.
16. If it is Week 1 and velocity is slow, then do not intervene on velocity.
17. If a developer stopped experimenting, then do not count them as a success.
18. If you choose a champion, then pick influence and motivation over technical skill.
19. If the handoff CLAUDE.md is weak, then the 90-day health suffers.
20. If custom commands are missing at handoff, then the handoff is at risk.
21. If you need a demo at Day 30, then use developers at Stage 3 or 4.
22. If the sponsor is not available for the showcase, then reschedule.
23. If you schedule touchpoints after kickoff, then expect friction.
24. If the readout is ready, then send it 48 hours before the showcase.
25. If any clean-close artifact is missing, then 90-day health is at risk.

### Checkpoint answers

| Lesson | Question in 10 words | Answer |
|---|---|---|
| L1 | Which use case qualifies: unit tests or Java-to-Spring Boot migration? | Java-to-Spring Boot migration |
| L1 | Which baseline metric gives the strongest Day 30 ROI story? | PR cycle time from ticket-to-merge for migration tasks |
| L1 | Which cohort gives most signal by Day 30? | 8-10 developers who own the migration backlog |
| L2 | Which Kellner cohort gives the most defensible Day 30 result? | The 8 developers who own the C++-to-Rust migration backlog |
| L2 | Which success criterion gives the most defensible Day 30 story? | PR cycle time from ticket-to-merge, with Day 1 baseline captured |
| L2 | Two developers want documentation work mid-pilot. What now? | Log documentation for Phase 2 and protect migration scope |
| L3 | Which Voxfield metric leads the Day 30 readout? | PR cycle time, 34% improvement from 8.2 to 5.4 days |
| L3 | Which translation of the 34% result is most defensible? | Features now ship in 5.4 days, not 8.2. Roadmap accelerates by roughly 35% for this use case |
| L3 | Day 28 data is strong. Which expansion do you recommend? | Same use case to 20 developers, plus one new use case with its own baseline |
| L4 | Flat PR cycle time and steady usage at Day 16: what does it mean? | The team has plateaued and needs a Code 201 session |
| L4 | Which intervention breaks the Helios Day 16 plateau? | Code 201 session on plan mode and auto-accept for low-risk subtasks |
| L4 | Priya is down 40% from baseline. How do you use her progress? | Have her run a 30-minute demo of her setup and PR examples |
| L5 | Champion should be the most technically advanced developer? | False |
| L5 | CLAUDE.md should be finalized before the engagement ends? | False |
| L5 | Custom commands are optional at handoff for a small team? | False |
| L6 | No baseline captured before kickoff: is it a risk? | Yes (HIGH) |
| L6 | Four of 12 still supervised at Day 28: is it a risk? | No (LOW), normal pilot variance |
| L6 | No champion identified as of Day 28: is it a risk? | Yes (HIGH) |
| L6 | PR cycle time improved 20% for the migration cohort: is it a risk? | No (LOW), a good result |
| L6 | No custom commands built during the pilot: is it a risk? | Yes (HIGH) |
| L6 | Three developers at high weekly session counts: is it a risk? | No (LOW), champion candidates |

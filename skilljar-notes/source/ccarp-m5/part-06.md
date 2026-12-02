## Module Complete

### CERT · Module Complete

::: doll
**Layer 1. The idea.** The completion screen for Module 5, with the five-module path.

**Layer 2. Why.** It shows where Module 5 sits in the path.

**Layer 3. How.** Module 5 covers team tooling configuration, developer workflow design, and operational support. The path has five modules:

| Module | Name | Topics |
|---|---|---|
| M1 | Claude Platform and Solution Design | Model selection, prompt architecture, tool design, and platform-layer tradeoffs. |
| M2 | Enterprise Integration and Production | Deployment patterns, integration architecture, and production reliability. |
| M3 | Responsible AI, Safety and Risk | Safety frameworks, risk identification, and governance practices. |
| M4 | Stakeholder Engagement, Lifecycle and Go-to-Market | Stakeholder communication, lifecycle management, and go-to-market strategy. |
| M5 | Team Enablement and Operational Productivity | Team tooling configuration and operational support practices. You are here. |

**Layer 4. Exam edge.** The checkpoint counter reads 0 of 0 in the static text. The script sets the count to the checkpoints passed, out of 3 checkpoints.
:::

```mermaid
flowchart LR
  A[M1] --> B[M2] --> C[M3] --> D[M4] --> E[M5 You are here]
```

::: key
**Remember.** Module 5 has three checkpoints: S03, S05, and S07.
:::

## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Org-provisioned Skill for a procedure that needs rollback | It has no version pinning or native rollback. Use a plugin or an API Skill with pinning. | S02 |
| Skills mechanism chosen for simplicity alone | Name the factor first: who must reach the asset, and who must update or revoke it. | S03 |
| Plugin or project Skill for programmatic partner calls | Partner products call an API Skill in code. | S03 |
| Org-provisioned Skill for a convention of one team | A project Skill lives in the repo and is scoped to the team projects. | S03 |
| Server-managed settings counted as a Skills path | They are a separate settings channel. They are not a Skills distribution path. | S02 |
| Mass rollout to all departments at once | One champion per department first. Then seed adoption in batches. | S02 |
| Strongest model for everyone, to encourage use | Set model defaults, allowlists, and caps on purpose. | S02, S07 |
| Keeping default spend settings | Set the spend posture before the first bill. | S02 |
| Access given, so the team has adopted | Access is not adoption. Configure for real enablement in current workflows. | S04 |
| AI flags treated as the final verdict | AI flags are input. A human makes the call. | S04 |
| AI code ships because it looks right | Hold it to correctness, security, maintainability, and understanding. | S04 |
| Passing tests proves correctness | The behavior must also match the requirement, including edge cases. | S05 |
| Green tests, so merge it | Green tests are not understanding. The author must explain the behavior. | S07 |
| A linter covers the security gap | A linter catches known patterns. The checklist must include security and understanding. | S07 |
| Escalate every merge to the Architect | Hold the change until the author explains it. Escalation is not the gate. | S07 |
| Fix the incident yourself | Teach the symptom-to-cause path and add a runbook entry. | S06 |
| Bigger model fixes quality drift | Check for a model or prompt change, or retrieval drift. Compare against an eval set. | S06, S07 |
| Cost rose, so usage must have grown | Cost can rise with no usage change. Check model tier and cache hit rate. | S06 |
| Slow degradation waits for a scheduled review | Connect the degradation to a cause as soon as it starts. | S06 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Screens in this course | 10 | meta |
| Course sections | 6 | meta |
| Learning objectives | 3 | S01 |
| Checkpoints | 3 (S03, S05, S07) | CERT |
| Team distribution mechanisms | 4 | S02 |
| Install preferences | required, installed-by-default, available, not available | S02 |
| Org-provisioned Skill path | Organization settings > Skills | S02 |
| Project Skill folder | .claude/skills/ | S02 |
| Server-managed settings refresh | Hourly polling cycle | S02 |
| Worked example size | 200-person engineering org, four departments | S02 |
| Champion time to convert a workflow | Two weeks | S02 |
| Champion first-batch session | 45 minutes, five peers | S02 |
| Config drift example | Forty configurations | S02 |
| Verification dimensions | 4: correctness, security, maintainability, human understanding | S04 |
| Failure modes in workflows | 2: lumpy adoption, stalling at basic chat | S04 |
| AI Fluency competencies | 4 (Diligence is one) | S04 |
| Quiz questions | 5 | S07 |
| Quiz pass mark | 4 of 5 | S07 |
| Module path | M1 to M5 | CERT |
| Support symptoms in the table | 4 | S06 |

## Self-test

1. Which Skills option reaches everyone in the organization at once?
2. Which Skills option has no native rollback?
3. Where do Claude Code project Skills live?
4. Which Skills option is called in code by partner products?
5. How often do server-managed settings refresh?
6. What does a champion do first in the rollout?
7. How long does each champion have to convert a workflow in the example?
8. How many peers attend the first batch session of each champion in the example?
9. Name the four verification dimensions.
10. What does deployment diligence mean?
11. What is lumpy adoption?
12. What is stalling at basic chat?
13. What should you compare first for quality drift with no code change?
14. What is a runbook?
15. What is an escalation path?
16. How many of the five quiz questions must you get right to pass?
17. A developer cannot explain an AI change, but the tests pass. What should happen?

### Answers

1. Org-provisioned Skill (Organization settings > Skills).
2. Org-provisioned Skill.
3. In the project repository, at .claude/skills/.
4. API Skill (Messages API container).
5. On an hourly polling cycle.
6. Proves the workflow in practice, with access granted first.
7. Two weeks.
8. Five peers.
9. Correctness, security, maintainability, and human understanding.
10. Verifying and vouching for the outputs you use or share.
11. A few developers use AI heavily while the rest barely touch it.
12. The team uses Claude as a question box and never moves to higher-value workflows.
13. The eval set. Check what changed in the model, prompt, or corpus.
14. Captured symptom-to-cause-to-action paths that let a team resolve recurring issues.
15. Who handles what, and when an issue leaves the team.
16. Four of five.
17. Hold it until the author can explain the behavior and its rationale.

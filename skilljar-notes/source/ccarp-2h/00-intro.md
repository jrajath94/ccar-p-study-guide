# CCAR-P in 2 hours

::: meta
Reader: Rajju, exam on December 3, 2026. Use: one last full pass. Source: the 5 Skilljar prep modules (read December 2, 2026) plus the earlier CCAR-P gap closer (official Anthropic pages, read December 1, 2026).
:::

## The 2-hour plan

| Time | Block | What to do |
|---|---|---|
| 0:00 to 0:05 | Exam map | Look at the two maps below. Say each module name aloud. |
| 0:05 to 0:30 | M1 Solution Design | Read the decision rules. Cover the answers. Say the checkpoint answers. |
| 0:30 to 0:45 | M2 Integration and Production | Same method. Learn the eval types and the experiment rules. |
| 0:45 to 1:00 | M3 Safety and Risk | Same method. Learn the guardrail grid and review routing. |
| 1:00 to 1:15 | M4 Stakeholders and Lifecycle | Same method. Learn discovery, feedback loops, handoff evidence. |
| 1:15 to 1:25 | M5 Team Enablement | Same method. Learn the 4 Skill distribution paths. |
| 1:25 to 1:45 | Docs facts | Evals, agent patterns, pass@k, retrieval, injection. |
| 1:45 to 2:00 | Traps and recall | Read the trap list. Answer the recall questions. Reread only the misses. |

::: tip
**How to read fast.** Read the "If, then" rules first. They are the exam. Read a table only when a rule is not clear. Skip a block you can say from memory.
:::

## Exam map

```mermaid
mindmap
  root((CCAR-P))
    M1 Solution Design
      What Claude owns
      Shape of the work
      Reference architecture
      Entry point and model
      Context strategy
    M2 Integration and Production
      Evals as acceptance
      POC to production cost
      Sizing and feasibility
      Integration patterns
      AB tests and observability
    M3 Safety and Risk
      Alignment
      Guardrails
      Fairness
      Review routing
      Compliance
    M4 Stakeholders and Lifecycle
      Discovery
      Tradeoffs and GTM
      Feedback loops
      Documentation
      Outcomes
    M5 Team Enablement
      Team setup
      Developer workflows
      Operational support
```

```mermaid
flowchart TB
  A[Business problem] --> B[M1 Design the solution]
  B --> C[M2 Prove it and run it]
  C --> D[M3 Make it safe]
  D --> E[M4 Agree and hand off]
  E --> F[M5 Enable the team]
  F -.-> C
```

::: key
**Remember.** The 5 modules are one lifecycle. Design, prove, protect, agree, enable. A question about one stage often has a wrong answer from another stage.
:::

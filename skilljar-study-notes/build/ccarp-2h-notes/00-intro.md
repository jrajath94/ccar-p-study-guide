# CCAR-P in 2 hours

::: meta
Reader: Rajju, exam on December 3, 2026. Use: one last full pass. Source: the 5 Skilljar prep modules (read December 2, 2026), the CCAR-P curriculum and cheatsheet Skilljar edition, and 1,349 practice questions. Edition: matches the Skilljar edition of the curriculum and cheatsheet, with its 11 corrections.
:::

## The 2-hour plan

| Time | Block | What to do |
|---|---|---|
| 0:00 to 0:05 | Exam map and corrections | Look at the two maps. Read the corrections page. |
| 0:05 to 0:25 | M1 Solution Design | Read the decision rules. Cover the answers. Say the checkpoint answers. |
| 0:25 to 0:40 | M2 Integration and Production | Same method. Learn the eval types and the experiment rules. |
| 0:40 to 0:52 | M3 Safety and Risk | Same method. Learn the guardrail grid and review routing. |
| 0:52 to 1:04 | M4 Stakeholders and Lifecycle | Same method. Learn discovery, feedback loops, handoff evidence. |
| 1:04 to 1:12 | M5 Team Enablement | Same method. Learn the 4 Skill distribution paths. |
| 1:12 to 1:25 | Docs facts | Evals, agent patterns, pass@k, retrieval, injection. |
| 1:25 to 1:35 | Numbers to memorize | Cover the right column. Say each number. |
| 1:35 to 1:50 | Practice question rules | Read the top rules for each domain. Say the move before you read it. |
| 1:50 to 2:00 | Traps and recall | Read the trap list. Answer the recall questions. Reread only the misses. |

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

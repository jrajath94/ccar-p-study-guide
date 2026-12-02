# Enterprise Integration & Production

::: meta
Course: Enterprise Integration & Production · Path: Claude Certified Architect - Professional Prep Course · Screens: 21 · Source: Skilljar SCORM file ccarp-m2.html
:::

## In one minute
- Write evals before production code. Evals are your acceptance tests.
- Grade with code first. Use a model judge only for judgment calls. Use humans last.
- Estimate cost and latency at production volume before you build.
- Build retries, fallbacks, and circuit breakers into the design from day one.
- Sizing gives one verdict: feasible as scoped, feasible with constraints, or not feasible.
- Check identity on the server. Send only the data the task needs. Log every step.
- Pick one primary metric and a big enough sample before any A/B test.

## Course map

```markmap
# M2 Enterprise Integration
## Module Introduction
### Five production skills
### Disclaimer and scope
## Evals
### Evals before code
### Code versus model grading
### Grading ladder and judges
## POC to Prod
### Cost and latency modeling
### Reliability controls
### Failure modes by architecture
## Sizing
### Four AI properties
### Feasibility verdicts
### ROI mapping
## Integration
### Entry point selection
### Identity and PII
### Observability and audit logs
## AB and Observability
### Hypothesis and primary metric
### Shadow testing
### Failure taxonomy
## Exercise
### Eval framework exercise
## Wrap-up
### Production readiness builder
### Glossary and takeaways
### Certification and modules
```

## Module Introduction

### S01 · Orientation

::: doll
**Layer 1. The idea.** This module shows how to make a Claude system production ready.

**Layer 2. Why.** A demo works on clean inputs. Production needs proof of quality, cost, speed, safety, and value.

**Layer 3. How.** The module teaches five skills. Each skill has its own section in these notes.

**Layer 4. Exam edge.** Module 1 covers the basics. This module goes deeper on production decisions.
:::

The module teaches five skills. Each skill ends with a checkpoint or exercise.

| No. | Skill | Notes section |
|---|---|---|
| 1 | Evals and success criteria | Evals |
| 2 | POC to production checklist, cost, latency, reliability | POC to Prod |
| 3 | Use case sizing and feasibility | Sizing |
| 4 | Enterprise integration patterns | Integration |
| 5 | A/B tests and observability | A/B and Obs |

```mermaid
flowchart LR
  A[Prototype] --> B[Evals]
  B --> C[Cost and reliability]
  C --> D[Sizing and feasibility]
  D --> E[Integration]
  E --> F[AB tests and monitoring]
  F --> G[Production]
```

::: key
**Remember.** A prototype proves the system can work. Production proves it works at scale, safely, and affordably.
:::

The course is educational only. It is not legal, financial, or other professional advice. Check facts on Anthropic's website or docs. The course examples are often fictional.

::: trap
**Watch out.** The tempting idea: a working demo means the system is ready. The right idea: a demo answers only "can it do this".
:::

## Module Introduction: exam edge

- This module assumes a strong systems background. It goes straight to production decisions.
- The five skills map to the five sections of the course.
- Each skill has a trap, a worked example, and a checkpoint.

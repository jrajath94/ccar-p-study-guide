# Responsible AI, Safety, and Risk for Architects

::: meta
Course: Responsible AI, Safety, and Risk for Architects · Path: Claude Certified Architect - Professional Prep Course · Screens: 22 · Source: Skilljar SCORM file ccarp-m3.html
:::

## In one minute

- Safety is a stack of layers. Each layer covers something the layer below cannot.
- Training reduces broad harm. It never saw your partner's domain rules, so you enforce those yourself.
- Check requests at three points: input screening, output screening, and tool-call authorization.
- Fail closed on purpose. A guard that fails open gives false comfort.
- Log every decision. Then you can explain it to users, regulators, and your own team.
- Route review by stakes, not volume. Use confidence, reversibility, and cost of a wrong answer.
- Every compliance rule needs a control, a named owner, and an evidence artifact.

## Course map

```markmap
# Responsible AI, Safety, and Risk
## Module Introduction
### Safety is a stack of layers
### Five topics build on each other
## Alignment
### Training reduces broad harm
### Domain rules need your own layer
### Trained refusals are not policy
## Guardrails
### Name the risks first
### Three check points on the path
### Fail closed on errors
### One output filter is not enough
## Fairness
### Unequal outcomes enter at four points
### Log every decision
## Review routing
### Route by stakes not volume
### Show reviewers inputs and reasons
## Compliance
### Each obligation needs control owner evidence
### A compliant route is not proof
## Wrap-up
### Assemble a full deployment
### Glossary of key terms
### Recap of five ideas
## Module Complete
### Module 3 of five
```

## Module Introduction

### S01 · Orientation

::: doll
**Layer 1. The idea.** This module covers how to control what an AI system does.

**Layer 2. Why.** A system can refuse a valid request, treat people unfairly, or act without approval. Controls stop each of these problems.

**Layer 3. How.** Each control covers one part of the request path. Each control has a blind spot. The next control must catch it. The Architect places each control and decides what happens when it fails.

**Layer 4. Exam edge.** This module starts after the earlier modules. The system already works. Now the question is safety, fairness, review, and compliance.
:::

The source lists five goals. Read them as a short table.

| # | You will be able to |
|---|---|
| 1 | Tell what training reduces from what your app must still enforce. |
| 2 | Place input screening, output screening, and tool-call authorization. Pick model-based or deterministic checks. Fail closed. |
| 3 | Find where unequal outcomes arise. Define the explanations people need. |
| 4 | Route decisions to the right reviewer by confidence, reversibility, and cost. |
| 5 | Map each compliance obligation to a named control, an owner, and an evidence artifact. |

The module is for an Architect who already has a working system. Claude does not know the partner's data rules, authorization model, or domain policy.

```mermaid
flowchart LR
  A[Alignment boundary] --> B[Guardrail placement]
  B --> C[Fairness and transparency]
  C --> D[Human review routing]
  D --> E[Compliance control register]
  E --> F[Cumulative task]
```

::: key
**Remember.** Claude arrives with broad safety behavior. It does not know your partner's rules.
:::

::: trap
**Watch out.** Assuming Claude enforces a rule it was never given. The right idea: draw the boundary and own each layer.
:::

The source adds a short disclaimer. The course is educational. It is not legal, financial, or professional advice. Verify details on Anthropic's website or docs.

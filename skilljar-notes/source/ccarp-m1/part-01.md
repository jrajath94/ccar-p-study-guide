# Claude Platform & Solution Design

::: meta
Course: Claude Platform & Solution Design · Path: Claude Certified Architect - Professional Prep Course · Screens: 34 · Source: Skilljar SCORM file ccarp-m1.html
:::

## In one minute
- Decide the split first. What does Claude do, what do existing systems do, and what do humans do?
- Pick the simplest pattern. Augmented call first, then workflow. Agent only when steps cannot be listed in advance.
- Retrieval is for stable documents. Live state, like order status, needs a tool call to the system that owns it.
- A rule the business counts on belongs in code or a rules table. Do not hide it inside the model.
- Start with Sonnet. Move up or down only when an eval set says so. Set the pass line before the test.
- Choose the entry point by the user and the work. Check regulated constraints before cost or ease.
- Keep three layers apart: entry point, build-time interface, delivery route.

## Course map

```markmap
# Claude Platform and Solution Design
## Module Introduction
### Four decisions before building
### Six learning goals
## How Claude Behaves
### Non-determinism and context limits
### Confidence is not validity
## Platform Map and Primitives
### Entry points, interfaces, delivery routes
### Seven primitives and their jobs
## Decomposition
### Claude, systems, or humans
### Delegation by reversibility, stakes, accountability
### Deterministic rules drift in models
## Pattern Selection
### Augmented call, workflow, agent
### Five factors decide the pattern
### Multi-agent fan-out needs a coverage check
## Reference Architectures
### Five shapes already proven
### Retrieval must not own live state
## RAG Pipeline Design
### Chunk by corpus structure
### Index by query pattern
## Model and Context Strategy
### Sonnet default, eval gates every swap
### Context window is a hard edge
### Progressive versus monolithic context
## Prompting as Architecture
### System prompts and guardrails
### Technique by task complexity
### Caching and Skills for reuse
## Entry Points and Governance
### Entry point follows the user
### Regulated constraints rule options out
## Assembly and Recap
### Cumulative architecture check
### Glossary of key terms
## Module Complete
### 11 checkpoints in this module
```

# Claude Platform & Model Foundations

::: meta
Course: Claude Platform & Model Foundations · Path: Claude Forward Deployed Engineer · Screens: 14 · Source: Skilljar SCORM file fde-platform-model-foundations.html
:::

## In one minute
- Module 1 teaches four decisions. Make them before you write a prompt.
- The four decisions are entry point, capability layer, model, and context management.
- Entry points are Chat, Projects, Artifacts, and Research. Pick one by task type.
- Projects carry context. Skills define procedures. Code Execution verifies numbers. Memory keeps continuity.
- Haiku is fast for structured work. Sonnet covers most work. Opus is for high-stakes quality.
- Context is a budget. Restart, summarize, or persist when a session drifts.
- Responses vary. Review stays in every workflow.

## Course map
```markmap
# Claude Platform & Model Foundations
## Module Introduction
### Four decisions shape every session
### Module 1 of the Associate path
## How Claude Behaves
### Responses vary between runs
### Fluency is not accuracy
## Core Entry Points
### Chat for one-off work
### Projects for recurring work
## Capability Layer
### Projects Skills Code Execution Memory
### Skills reduce variance, not eliminate it
## Choosing Models
### Model tiers trade speed for capability
## Context Management
### Restart summarize or persist
## Exercise
### Match scenarios to configurations
## Quiz
### Five scenario questions with pass rule
## Key Takeaways
### Variation is inherent review is structural
## Module Complete
### Course path M1 to M8
```

## Module Introduction

### S01 · Module overview

::: doll
**Layer 1. The idea.** Four decisions shape every Claude session. Make them before you write a prompt.

**Layer 2. Why.** Many people learn one or two features. That works for simple tasks. Recurring work and team deliverables need more setup. Early decisions set the quality ceiling.

**Layer 3. How.** The module covers four decisions:

- Entry point.
- Capability layer.
- Model.
- Context management.

**Layer 4. Exam edge.** Learning outcome 1 covers entry point and features. Outcomes 2 and 3 cover models. Outcome 4 covers context and memory.
:::

```mermaid
flowchart TD
  A[Entry point] --> B[Capability layer]
  B --> C[Model]
  C --> D[Context management]
```

::: trap
**Watch out.** Learning one or two features is enough for all work. Right idea: recurring work needs the four decisions made up front.
:::

::: key
**Remember.** The four decisions are entry point, capability layer, model, and context management.
:::

## How Claude Behaves

### S02 · What to expect from generative AI

::: doll
**Layer 1. The idea.** Five behaviors apply to Claude in every feature.

**Layer 2. Why.** Knowing them early prevents common frustration. It also prevents wrong expectations.

**Layer 3. How.** The five properties:

| # | Property | What it means | What to do |
|---|----------|---------------|------------|
| 1 | Responses vary | Same question, different answers. Output comes from probability. | Plan for variation. Build review in. |
| 2 | Confident tone is not accuracy | Fabricated facts sound as sure as true facts. | Verify. Module 3 covers verification. |
| 3 | Context is a budget | Each chat has a working-memory limit. | Watch long sessions. Lesson 6 covers strategies. |
| 4 | Knowledge has a training boundary | Training data has a cutoff date. | Connect a current source or use web search or Research. |
| 5 | Configured procedures still vary | A Skill reduces variance but does not remove it. | Keep review in the workflow. |

**Layer 4. Exam edge.** Properties 2 and 5 are the common traps. Fluency does not check facts. A Skill does not replace review.
:::

```mermaid
mindmap
  Five properties
    Responses vary
    Confident tone is not accuracy
    Context is a budget
    Training boundary
    Skills still vary
```

::: trap
**Watch out.** A confident answer must be correct. Right idea: confident tone is not a signal of accuracy. Verify facts.
:::

::: key
**Remember.** Context is a budget. Long sessions can lose early instructions.
:::

## Core Entry Points

### S03 · Chat, Projects, Artifacts, Research

::: doll
**Layer 1. The idea.** Four entry points: Chat, Projects, Artifacts, and Research. Pick one before you start.

**Layer 2. Why.** The entry point decides how the session runs. It also decides whether today's context carries forward.

**Layer 3. How.** Use this table:

| Entry point | Use it for | Key feature |
|-------------|------------|-------------|
| Chat | One-off questions, quick drafts, exploration, tasks you will not repeat | Saved to history. No Project persistence. |
| Projects | Recurring work with stable background and a consistent format | Standing instructions, knowledge base, own conversation list |
| Artifacts | A deliverable the recipient will open and read | Separate editable block beside the chat |
| Research | Deep investigation across many sources, or synthesis | Multi-step search and synthesis. Paid plans. |

A Project holds three things. Standing instructions come first. The knowledge base comes second. Each Project keeps its own conversation list. Conversations in one Project do not share context with each other.

**Layer 4. Exam edge.** Quick current lookups use web search in Chat, not Research. On Team and Enterprise, an Owner or Primary Owner enables web search first. Whether the toggle is on by default: Not in source.
:::

```mermaid
flowchart TD
  A[One off question with no plan to reuse] --> B[Chat]
  C[Recurring work with stable context] --> D[Project]
  E[Deliverable the recipient will read] --> F[Artifact]
  G[Deep multi source investigation] --> H[Research]
```

::: trap
**Watch out.** Pasting the same background into a new Chat each week. Right idea: that workstream has outgrown Chat. Build a Project.
:::

::: trap
**Watch out.** Using Artifacts for a quick answer. Right idea: use inline replies for answers you act on in the chat.
:::

::: key
**Remember.** Projects hold standing instructions, a knowledge base, and their own conversation list.
:::

### S04 · A worked comparison

::: doll
**Layer 1. The idea.** Build a Project once for a setup that repeats each week.

**Layer 2. Why.** Re-typing the same setup costs time every session. A Project keeps that background ready.

**Layer 3. How.** The three-question test for a Project:

- Does this task recur?
- Is the background context the same across sessions?
- Is the output format consistent?

If two or more answers are yes, build the Project. Setup time is recovered within two or three sessions.

**Layer 4. Exam edge.** The gain is less setup, not better output. The source says the report quality is the same in both setups.
:::

::: example
**Example.** A project coordinator writes weekly status reports. In a new Chat each Monday, the session takes 40 minutes. About 12 of those minutes load context. In a Project, the same report takes 25 minutes.
:::

```mermaid
flowchart LR
  A[New Chat each Monday] --> B[Retype the same opener]
  B --> C[40 minutes]
  D[Project with saved context] --> E[Paste the week updates]
  E --> F[25 minutes]
```

::: trap
**Watch out.** A Project gives better report quality. Right idea: the quality is the same. The Project removes the setup tax.
:::

::: key
**Remember.** Two or more yes answers means build the Project.
:::

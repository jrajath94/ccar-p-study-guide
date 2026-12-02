# AI Fluency for Builders

::: meta
Course: AI Fluency for Builders · Path: Claude Forward Deployed Engineer · Lessons: 10 · Source: Skilljar text file fde-ai-fluency-for-builders.txt
:::

## In one minute

- Builders own the full path from customer problem to shipped solution.
- AI Fluency means working with AI effectively, efficiently, ethically, and safely.
- The 4D Framework has four parts: Delegation, Description, Discernment, and Diligence.
- Delegating implementation is usually safe. Delegating judgment is usually not.
- Most AI failures trace back to earlier description, discernment, or diligence failures.
- Discernment checks AI output through five lenses before you act on it.
- Prototype freely. Ship selectively. You own the outcome, not the output.

## Course map

```markmap
# AI Fluency for Builders
## Start and the 4D Framework
### Builder owns the full arc
### Builder brief for AI
### Four Ds shape every AI task
## AI capabilities and limits
### Generative AI creates new content
### Strengths and limits
### Test the edges yourself
## Delegation and the builder toolkit
### Six toolkit capabilities
### Delegate implementation, keep judgment
### Acceptance tests define done
## Description
### Description Chain links
### Tests are the most precise description
### Clinic project part 2
## Discernment
### Five lenses for AI output
### UX: clarity, hierarchy, accessibility, feedback
## Shipping and next steps
### Ship with full ownership
### Pick one real task this week
## Course quiz
### Quiz questions load live
```

## Lesson list

| Lesson | Title | Time in source |
|---|---|---|
| L1 | Welcome to AI Fluency for builders | Video 4 minutes |
| L2 | The 4D Framework | Estimated 20 minutes. Video 7 minutes |
| L3 | AI capabilities & limitations | Estimated 25 minutes. Video 12 minutes |
| L4 | Delegation & the builder's toolkit | Estimated 45 minutes. Video 5 minutes |
| L5 | Description & building great things | Estimated 45 minutes. Video 5 minutes |
| L6 | Discernment for code | Estimated 30 minutes. Video 5 minutes |
| L7 | Discernment for user experience | Estimated 45 minutes. Video 2 minutes |
| L8 | Stand behind what you build | Estimated 45 minutes. Video 3 minutes |
| L9 | Closure & looking forward | Estimated 15 minutes. Video 4 minutes |
| L10 | Course quiz | Not in source. Quiz questions: Not in source |

## Start and the 4D Framework

Section map. The 4Ds form two loops.

```mermaid
flowchart TB
  O[Outer loop] --> DL[Delegation]
  O --> DI[Diligence]
  I[Inner loop] --> DE[Description]
  I --> DC[Discernment]
```

### L1 · Welcome to AI Fluency for builders

::: doll
**Layer 1. The idea.** The course intro. It explains AI Fluency for builders and previews the 4D Framework.

**Layer 2. Why.** Builders own the full arc, from customer problem to shipped solution. The course starts by naming that ownership.

**Layer 3. How.** You learn three things. You define AI Fluency. You build a reusable builder brief. You decide when and where to delegate to AI.

**Layer 4. Exam edge.** AI Fluency means working with AI effectively, efficiently, ethically, and safely. Know all four words.
:::

::: key
**Remember.** Key takeaways from the source:

- Builders own the full arc from customer problem to shipped solution.
- AI Fluency means working with AI effectively, efficiently, ethically, and safely.
- The 4D Framework (Delegation, Description, Discernment, Diligence) anchors every lesson in this course.
- Delegating implementation is usually safe. Delegating judgment is usually not.
- Most AI failures trace back to description, discernment, or diligence failures made earlier.
:::

**Exercise: Build your builder brief.** You write a reusable context document. You paste it into future AI sessions.

Part I. Answer four questions before you open AI:

- What are you building? Name the product, the users, and the problem.
- What is your role? What are you personally responsible for shipping?
- Where do you already use AI? Where have you avoided it, and why?
- Complete this sentence: "If AI could handle ___, I could spend more time on ___."

Part II. Ask AI to draft the brief. Review it and add what is missing.

The brief covers:

| Part of the brief | What to include |
|---|---|
| What you build | What you are building and who it is for |
| Your role | What you own |
| Constraints | Team size, stack, timelines, non-negotiables |
| AI involvement | Where you want AI involved, and where you do not |

```mermaid
flowchart LR
  A[Part I self reflection] --> B[Part II draft brief with AI]
  B --> C[Review and add what is missing]
  C --> D[Reusable builder brief]
```

::: trap
**Watch out.** Treating the brief as a one-time prompt. The brief is a reusable context document. You give it to AI at the start of any project.
:::

::: example
**Example.** Part I, question four completes a sentence about AI and your time. The source says the answer shows where your energy goes.
:::

### L2 · The 4D Framework

::: doll
**Layer 1. The idea.** Four competencies behind AI work: Delegation, Description, Discernment, Diligence.

**Layer 2. Why.** Daily AI use needs a clear method. The 4Ds cover what to hand off, how to ask, how to check, and who owns the result.

**Layer 3. How.** The inner loop guides daily AI interactions. It has Description and Discernment. The outer loop guides bigger decisions about when and how to use AI. It has Delegation and Diligence.

**Layer 4. Exam edge.** Diligence means owning the final result fully, regardless of AI's role. Delegation is about what AI handles and what stays with you.
:::

| Competency | Meaning in the source | Loop |
|---|---|---|
| Delegation | Deciding what AI handles and what stays with you | Outer |
| Description | Communicating clearly what you need and how you want AI to approach it | Inner |
| Discernment | Evaluating what AI gives back before acting on it | Inner |
| Diligence | Owning the final result fully, regardless of AI's role | Outer |

::: key
**Remember.** Key takeaways from the source:

- The inner loop (Description and Discernment) guides daily AI interactions. The outer loop (Delegation and Diligence) guides bigger decisions about when and how to use AI.
- Delegation means deciding what AI handles and what stays with you.
- Description means communicating clearly what you need and how you want AI to approach it.
- Discernment means evaluating what AI gives back before acting on it.
- Diligence means owning the final result fully, regardless of AI's role.
:::

**Exercise: Map your builder brief to the 4Ds.**

- Part I. Tag each goal, concern, or task in your brief with one competency.
- Part II. Pick one real task. Before you use AI, write which competencies apply and what good enough looks like.
- Part III. Take one round with AI. Note one thing you would do differently next time.

::: trap
**Watch out.** The 4Ds as a fixed step order. The source says the 4Ds are dynamic, not a sequence. Move between them as you build.
:::

::: example
**Example.** Part II of the exercise: pick one task from your brief. Write what good enough looks like. Then get a useful starting point from AI. Do not aim for a finished product.
:::

::: check
**Checkpoint.** Which two Ds make up the inner loop?

**Answer.** Description and Discernment.

**Why.** The inner loop guides daily AI interactions. The wrong option, Delegation and Diligence, is the outer loop for bigger decisions.
:::

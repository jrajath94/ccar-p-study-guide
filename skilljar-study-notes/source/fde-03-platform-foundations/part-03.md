## Exercise

### S11 · Exercise: pick the right feature

::: doll
**Layer 1. The idea.** Match six scenarios to six configuration cards. Each card is used once.

**Layer 2. Why.** Real tasks mix entry point, layer, model, and context choices. This exercise practices them together.

**Layer 3. How.** The six cards:

| Card | Configuration | Reason |
|------|---------------|--------|
| A | Project + Skill, Sonnet | Recurring structured task, stable context, fixed output format |
| B | Research, Sonnet | Current-information task. The window post-dates reliable training-data recall. |
| C | Code Execution, Haiku or Sonnet | Calculation on a defined dataset. The result must be accurate. |
| D | Project (knowledge base) + Artifact, Opus | Multi-source analysis needing subtle judgment, ambiguous inputs, high-stakes deliverable |
| E | Chat + Artifact, Sonnet | One-off drafting task. No capability layer needed. |
| F | Project + Code Execution + Skill, Sonnet | Recurring workflow with verified numeric outputs and consistent format |

Scoring from the screen: five or six correct is strong. Three or four means review. Part 2 opens after any submit.

**Layer 4. Exam edge.** Code Execution signals are numeric accuracy. Project signals are recurring work with stable context. Research signals current information.
:::

```mermaid
flowchart TD
  A[Current information needed] --> B[Card B Research]
  C[Number must be accurate] --> D[Card C Code Execution]
  E[Recurring with fixed format] --> F[Card A Project and Skill]
  G[High stakes ambiguous analysis] --> H[Card D Opus]
```

::: check
**Checkpoint.** S1: A marketing director needs competitor product launches from the last 90 days, summarized.

**Answer.** B. Research, Sonnet.

**Why.** The task needs current, multi-source information. Top wrong option: E. A one-off Chat draft has no current research step. Research fits "beyond a quick lookup".
:::

::: check
**Checkpoint.** S2: A project coordinator drafts weekly meeting notes in the same fixed format for six months.

**Answer.** A. Project + Skill, Sonnet.

**Why.** The task recurs with stable context and a fixed format. Top wrong option: E. A one-off Chat fits a task you will not repeat.
:::

::: check
**Checkpoint.** S3: A consultant drafts a 15-page board analysis from four reports, with ambiguous signals.

**Answer.** D. Project (knowledge base) + Artifact, Opus.

**Why.** The task needs careful judgment across sources, and the output is high stakes. Top wrong option: A or Sonnet. Sonnet fits routine or time-critical work, not this case.
:::

::: check
**Checkpoint.** S4: An HR analyst has 800 survey responses. She needs completion rates by department, flagging any below 60%.

**Answer.** C. Code Execution, Haiku or Sonnet.

**Why.** It is a calculation on a defined dataset. Top wrong option: A. A Project with a Skill does not verify the numbers.
:::

::: check
**Checkpoint.** S5: A monthly variance analysis. Upload actuals, compare to budget, flag variances over 10%, use the standard template.

**Answer.** F. Project + Code Execution + Skill, Sonnet.

**Why.** It recurs, the numbers must be verified, and the format is consistent. Top wrong option: A. Card A has a Skill but no Code Execution.
:::

::: check
**Checkpoint.** S6: A procurement manager needs a quick one-off reply to a vendor's payment-terms question.

**Answer.** E. Chat + Artifact, Sonnet.

**Why.** It is a one-off drafting task with no capability layer needed. Top wrong option: A. A Project is for recurring work with stable context.
:::

::: check
**Checkpoint.** Part 2: Type the model for S3 and one sentence on the trade-off.

**Answer.** Opus.

**Why.** Opus buys depth on ambiguous signals. It costs speed. Sonnet fits routine or time-critical work. Haiku under-resources the interpretation. The screen says the honor system completes the checkpoint after the model answer shows.
:::

::: trap
**Watch out.** Picking the letter without knowing why. Right idea: the trade-off in your one sentence matters more than the letter.
:::

::: key
**Remember.** Current information means Research. Accurate numbers mean Code Execution.
:::

## Quiz

### S12 · Quiz: platform and model selection

::: doll
**Layer 1. The idea.** Five scenario questions. Pick the answer that fits the selection framework.

**Layer 2. Why.** The quiz checks whether you can choose features from a real situation.

**Layer 3. How.** Pass rule from the screen: four of five correct passes. Five of five shows "All five correct".

**Layer 4. Exam edge.** Read the scenario for signals: recurring, stable reference, number accuracy, context drift, and client separation.
:::

```mermaid
flowchart LR
  A[Score five questions] --> B[Four or more correct]
  B --> C[Pass and answers shown]
  A --> D[Three or fewer correct]
  D --> E[Try again]
```

::: check
**Checkpoint.** Q1: An operations analyst runs a weekly inventory reconciliation with a stable threshold document and a formatted exception report. Which configuration fits?

**Answer.** B. Project with the threshold document in the knowledge base, standing instructions, and Code Execution.

**Why.** The task recurs, the reference is stable, the format is fixed, and the comparison must be accurate. Top wrong option: A. Pasting files into a new Chat each week repeats the setup.
:::

::: check
**Checkpoint.** Q2: A financial planner needs compound interest on a scenario with five inputs. Which approach is most trustworthy?

**Answer.** C. Code Execution to run the calculation and return a verified result.

**Why.** Code Execution gives a verified result. Top wrong option: A. Source says prose generation gives a plausible estimate that may contain errors.
:::

::: check
**Checkpoint.** Q3: A legal team classifies 500 vendor agreements as low, medium, or high risk with a clear rubric. Which model?

**Answer.** C. Haiku, for fast and efficient structured classification at volume.

**Why.** Structured classification at volume with a clear rubric is Haiku's use case. Top wrong option: A. Opus fits only when the classification needs subtle judgment.
:::

::: check
**Checkpoint.** Q4: A two-hour session stopped following the framework from the start. What is the best response?

**Answer.** C. Start a new conversation, paste a summary of decisions and progress, and continue.

**Why.** The session hit context degradation. Top wrong option: B. Repeating instructions extends a degraded session. Option A does not address context exhaustion.
:::

::: check
**Checkpoint.** Q5: Two client accounts must not share context. What is the correct configuration?

**Answer.** C. Separate Projects for each client, with Project-scoped Memory.

**Why.** Project-scoped Memory keeps each Project's Memory separate. Top wrong option: A. Incognito stops Memory for a session. It does not separate clients by Project.
:::

::: trap
**Watch out.** Changing model tier to fix a bad session. Right idea: start a new conversation from a summary.
:::

::: key
**Remember.** Four of five correct passes the quiz.
:::

## Key Takeaways

### S13 · Recap: five takeaways

::: doll
**Layer 1. The idea.** Five ideas hold across Module 1. Use them on every task.

**Layer 2. Why.** These five ideas tie the four decisions together.

**Layer 3. How.** The five takeaways:

- Select the entry point before writing the prompt.
- Four capability layers solve four different problems.
- Model tiers reflect a speed and capability trade-off.
- Context is a budget. Restart, summarize, or persist.
- Variation is inherent. Review is structural.

Module 3 builds the review skills. The Module 1 framework picks the entry point and layer. The Module 3 framework decides what to do with the output.

**Layer 4. Exam edge.** Takeaway 5 is the trap. A configured Skill still varies. Review does not stop when the setup is good.
:::

```mermaid
mindmap
  Five takeaways
    Entry point first
    Four capability layers
    Model tiers trade speed
    Context is a budget
    Variation is inherent
```

Source note: product behavior is described as of June 2026. Verify features against current Anthropic documentation at publish. Verify the model lineup in product. Not in source: the exact model lineup for your plan.

::: trap
**Watch out.** A good Skill means review is optional. Right idea: review is structural. Every output needs checking.
:::

::: key
**Remember.** Select the entry point before you write the prompt.
:::

## Module Complete

### S14 · Module complete

::: doll
**Layer 1. The idea.** You finished Module 1 of the Associate path.

**Layer 2. Why.** The screen shows where Module 1 fits in the full path.

**Layer 3. How.** The path modules:

| Module | Title | Summary |
|--------|-------|---------|
| M1 | Product and Model Selection | Choose the right entry point, model, and features for any given task. |
| M2 | Prompting | Build structured prompts and adapt them to the task type. |
| M3 | Output Evaluation | Validate output and know when human review is non-negotiable. |
| M4 | Workflow Integration | Map a workflow against Delegation criteria and redesign it safely. |
| M5 | Configuration | Configure and maintain Projects, instructions, and knowledge. |
| M6 | Governance | Apply use-case, data, policy, and ethics judgment responsibly. |
| M7 | Troubleshooting | Diagnose underperformance and optimize workflows when results fall short. |
| M8 | Course Summary and Next Steps | Recap the journey, prepare for the exam, and recognize escalation boundaries to the Developer and Architect tracks. |

The screen shows "0 of 3 checkpoints passed" as a display count. The checkpoints are S08, S11, and S12.

**Layer 4. Exam edge.** M1 is one module, not the whole course. Module 1 is labeled "You Are Here" on the screen.
:::

```mermaid
flowchart LR
  A[M1 Product and Model Selection] --> B[M2 Prompting]
  B --> C[M3 Output Evaluation]
  C --> D[M4 Workflow Integration]
  D --> E[M5 Configuration]
  E --> F[M6 Governance]
  F --> G[M7 Troubleshooting]
  G --> H[M8 Course Summary and Next Steps]
```

::: trap
**Watch out.** Module 1 is the full course. Right idea: it is one of eight modules in the path.
:::

::: key
**Remember.** The checkpoints are S08, S11, and S12.
:::

## Exam traps

| Trap | Right idea | Screen |
|------|------------|--------|
| Pasting the same background into new Chats | Use a Project for recurring work | S03, S04 |
| Artifacts for a quick answer | Use inline replies for answers you act on | S03 |
| Web search is Research | Quick lookups use web search in Chat. Deep synthesis uses Research. | S03 |
| Confident tone means correct | Verify facts. Fluency is not accuracy. | S02 |
| A Skill gives the same output | Skills reduce variance. Review stays. | S02, S05 |
| Skill lives in one Project | Skills live at the account level | S05 |
| Project gives better quality | The quality is the same. The Project saves setup time. | S04 |
| Incognito separates clients | Project-scoped Memory separates Projects. Incognito does not. | S06, S12 |
| Incognito overrides retention | It does not override organization data retention | S06 |
| Standing instructions and knowledge base are the same | Instructions say what to do. Knowledge base says what to know. | S08 |
| Opus is always best | Opus is slower and uses more usage. Sonnet covers most work. | S09 |
| Legal review needs Opus | A clear rubric at volume is Haiku | S09, S12 |
| Repeat instructions in the same chat | Start a new conversation from a summary | S10, S12 |
| A better model fixes drift | Model tier does not fix context exhaustion | S10, S12 |
| Faster means skip checks | The verification step still runs | S07 |
| Review is optional with a good setup | Review is structural | S13 |

## Numbers and names to memorize

| Item | Value | Screen |
|------|-------|--------|
| Module screens | 14 | S01 to S14 |
| Entry points | Chat, Projects, Artifacts, Research | S03 |
| Projects hold | Standing instructions, knowledge base, own conversation list | S03 |
| Project test | Two or more yes answers | S04 |
| Setup time in worked example | 40 minutes Chat, 25 minutes Project | S04 |
| Capability layers | Projects, Skills, Code Execution, Memory | S05 |
| Memory review | At least once per month for active users | S06 |
| Memory import plans | Free, Pro, Max, and Team. Not Enterprise. | S06 |
| Scenario time | 65 minutes to 30 minutes | S07 |
| Errors caught | Two in month one, one in month two | S07 |
| Sort pass | Five of five | S08 |
| Model tiers | Haiku, Sonnet, Opus | S09 |
| Usage limit | Short rolling session window | S10 |
| Matching scenarios | Six | S11 |
| Matching cards | Six. Each used once. | S11 |
| Score strong | Five or six correct | S11 |
| Quiz questions | Five | S12 |
| Quiz pass | Four of five correct | S12 |
| Quiz full score | Five of five | S12 |
| Path modules | M1 to M8 | S14 |
| Checkpoints | Three: S08, S11, S12 | S14 |
| Fourth tier note | Claude Fable 5, GA 2026-06-09. Not exam-relevant. | S09 |

## Self-test

1. Name the four decisions at the front of every session.
2. Which entry point fits a recurring weekly report with the same background?
3. Which entry point fits a deliverable the recipient will open?
4. What does Research handle that quick web search in Chat does not?
5. What is the main job of Skills?
6. Why does Code Execution matter for numbers?
7. Where do Skills live?
8. What does Project-scoped Memory do?
9. Which model fits structured classification at volume?
10. Which model fits complex judgment and high-stakes output?
11. What three actions manage a drifting session?
12. What does Restart carry forward?
13. What does Summarize keep?
14. What is the pass rule for the quiz?
15. Which three checkpoints are in this module?
16. What does a confident tone tell you?
17. Does a Skill remove the need for review?
18. What setup keeps two client contexts apart?

### Answers

1. Entry point, capability layer, model, and context management.
2. Project.
3. Artifact.
4. Deep multi-source investigation or synthesis beyond a quick lookup.
5. Define a consistent procedure that Claude follows the same way every time.
6. Code Execution gives a verified result. Prose can give a plausible but wrong number.
7. At the account level, not inside one Project.
8. Keeps Memory contexts separate for each Project.
9. Haiku.
10. Opus.
11. Restart, summarize, or persist.
12. Project standing instructions and knowledge base. The conversation thread does not carry forward.
13. Decisions made, work in progress, and open questions.
14. Four of five correct.
15. S08, S11, and S12.
16. Nothing about accuracy. Verify facts.
17. No. A Skill reduces variance but does not remove the need for review.
18. Separate Projects, each with its own Project-scoped Memory.

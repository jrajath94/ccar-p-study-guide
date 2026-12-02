## Module Introduction

### S01 · Orientation

::: doll
**Layer 1. The idea.** Good Claude design is more than picking a model. It needs four decisions first.

**Layer 2. Why.** A partner asks for something vague. Early choices that look fine often fail later, in an audit or with users.

**Layer 3. How.** Work through four decisions in order. Each one answers a different question. The module then covers six goals.

**Layer 4. Exam edge.** This module does not teach production code. It teaches the decisions above the code.
:::

Screen headline: Designing solutions with Claude goes beyond just choosing a model.

The four decisions:

| No. | Decision | Question to answer |
|---|---|---|
| 01 | What part of the work should Claude own? | What goes to Claude, what stays with existing systems, and what stays with a human? |
| 02 | What shape is the work? | Is it augmenting a live call, automating a workflow, or running an agent that acts on its own? |
| 03 | Can you name the reference architecture? | Which known blueprint fits the problem? |
| 04 | Where does your work interact with Claude? | Which entry point, model, and context strategy keep it accurate and affordable? |

```mermaid
flowchart LR
  A[Who owns the work] --> B[Shape of the work]
  B --> C[Reference architecture]
  C --> D[Entry point model and context]
```

**Learning goals (six).** The screen lists these under the heading "By the end of this module, you will be able to":

| No. | Goal, in short |
|---|---|
| 1 | Break a partner request into Claude, system, and human parts, using the four properties. |
| 2 | Choose an augmented call, a workflow, or an agent by naming the cost of each. |
| 3 | Pick a reference architecture. Spot when retrieval does a job that live state should own. |
| 4 | Make model, context window, and context strategy choices. Use evals as the gate before a model swap. |
| 5 | Place each platform entry point and say what customization belongs at each layer. |
| 6 | Tell apart entry points, build-time interfaces, and delivery routes. Rule out options that governance blocks first. |

**Who the module is for.** The Architect. This person turns a partner's vague request into a buildable, fundable solution.

**The sample engagement.** Partners are enterprise buyers. Many work in high-stakes or regulated settings. A clean demo design can fail in an audit three months later.

::: trap
**Watch out.** Thinking the module teaches coding. It teaches the decisions that sit above the code.
:::

::: key
**Remember.** Decision 01 is "what part of the work should Claude own?" Start there.
:::

Disclaimer on the screen (short form): the course is educational. It is not legal, financial, or professional advice. Products change fast. Verify on Anthropic's website or docs.

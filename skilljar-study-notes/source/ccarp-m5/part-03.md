## Dev Workflows

### S04 · Improving developer workflows with AI tooling

::: doll
**Layer 1. The idea.** AI helps most when it fits the workflow and the review discipline holds.

**Layer 2. Why.** A team can set up Claude well and still get little value. The difference is how the team works with it. Raising the workflow bar must not lower the quality bar.

**Layer 3. How.** Three steps:

1. Put Claude inside the existing workflow: the editor, the review process, and the test loop.
2. Turn team conventions and repeated procedures into Skills and project configuration.
3. Require a verification checklist before AI output reaches production.

**Layer 4. Exam edge.** Two ideas decide most answers. Access is not adoption. AI flags are input, not a verdict.
:::

#### Integrate assistance into the workflow that already exists

AI tooling pays off when it lives inside the current workflow. A separate chat window that people visit now and then adds little. The Architect looks for real friction that AI can remove.

| Workflow stage | Where Claude can help | Review discipline it still needs |
|---|---|---|
| Writing code | Drafting boilerplate, tests, and first-pass code from a clear spec. | Correctness and security review. The author must understand what was generated. |
| Reviewing code | Summarizing a diff, flagging likely issues, explaining unfamiliar code. | Human judgment makes the call. AI flags are input, not a verdict. |
| Debugging | Proposing hypotheses from a symptom and a trace. | Verify the hypothesis against evidence before acting on it. |

```mermaid
flowchart LR
  A[AI draft inside workflow] --> B[Human review]
  B --> C[Verification checklist]
  C --> D[Tests and evals on each change]
  D --> E[Production]
```

Good practice travels with the tooling when it is written down. Conventions and review standards become Skills and project configuration.

#### Two failure modes

- **Lumpy adoption.** A few developers use AI heavily. The rest barely touch it. The team never sees the full gain. The champion-and-batch rollout from S02 prevents this.
- **Stalling at basic chat.** The team uses Claude as a question box. It never reaches tool use, repo-aware help, or packaged Skills. Access is not adoption.

::: trap
**Watch out.** Access equals adoption. The right idea: configure the team for real enablement inside its current workflows.
:::

#### Diligence: the discipline that keeps AI work trustworthy

- Diligence is one of the four AI Fluency competencies.
- Anthropic defines it as taking responsibility for what we do with AI and how we do it.
- Deployment diligence means verifying and vouching for the outputs you use or share.
- Hold AI-generated code to the same standards as other code. Check correctness, security, and maintainability.
- The subtle failure: engineers accept output they no longer understand, because it looks right and passes a check.

#### The verification checklist

The checklist is the concrete output of diligence. A team writes its own checklist for its needs. It must cover four dimensions:

```mermaid
mindmap
  Verification checklist
    Correctness
    Security
    Maintainability
    Human understanding
```

Automatic checks turn judgment into a gate. A regression test suite and an eval set run on every change. The checklist says what must be true. Tests and evals prove it again and again.

- **Cost.** AI lowers the cost of writing code. Volume reaching review goes up. The checklist keeps that volume from overwhelming the quality bar.
- **Complexity.** The hard part is cultural. Hold AI code to the same review standard as hand-written code.
- **Risk.** Judgment erosion. A team ships output it no longer understands, until an input no one reasoned about reaches production.

::: trap
**Watch out.** AI code looks right and passes a check, so ship it. The right idea: hold it to correctness, security, maintainability, and author understanding.
:::

::: key
**Remember.** Four verification dimensions: correctness, security, maintainability, human understanding.
:::

### S05 · Exercise: define the verification checklist

::: doll
**Layer 1. The idea.** Write one concrete check for each of four dimensions.

**Layer 2. Why.** A checklist turns trust by default into a repeatable gate.

**Layer 3. How.** Four dimensions: correctness, security, maintainability, and human understanding. Each one gets one check that you can verify.

**Layer 4. Exam edge.** The human understanding check separates a quality gate from a rubber stamp.
:::

Checkpoint. The source asks you to write the four checks, then reveal the model answer.

::: check
**Checkpoint.** Write one check for each dimension: correctness, security, maintainability, human understanding.

**Answer.** Model answer from the source:

| Dimension | Model check |
|---|---|
| Correctness | Tests exist and pass. The behavior matches the stated requirement, including edge cases. |
| Security | No secrets in code. Inputs are validated. Tools and external calls use least-privilege access. |
| Maintainability | The code reads clearly, follows team conventions, and has no unexplained complexity. |
| Human understanding | The submitter can explain what the code does and why. This includes inputs not explicitly tested. |

**Why.** A reviewer can then trust AI output without redoing every line. Nothing ships that its author cannot account for. The top wrong idea is that passing tests prove correctness. The behavior must also match the requirement.
:::

::: trap
**Watch out.** Tests pass, so the code is correct. The right idea: the behavior must also match the requirement, including edge cases.
:::

## Capability Layer

### S05 · Skills and Code Execution

::: doll
**Layer 1. The idea.** Entry points set where you work. The capability layer sets what Claude can do.

**Layer 2. Why.** Prose generation gives plausible numbers. They may or may not be accurate. Skills add a repeatable procedure. Code Execution adds verified results.

**Layer 3. How.** The four layers and their jobs:

| Layer | Job | Use when |
|-------|-----|----------|
| Projects carry context | Background knowledge and standing instructions | Each conversation needs the same background |
| Skills define procedures | Run a task the same way every time | The procedure must repeat consistently |
| Code Execution verifies computations | Run real calculations | The result must be correct, not only plausible |
| Memory persists continuity | Carry relevant facts forward | Facts should carry across sessions |

The layers are independent. Use any combination.

Skills details:

- Built-in Skills cover Excel, Word, PowerPoint, and PDF.
- Custom Skills can be added through settings.
- Skills live at the account level, not inside one Project.
- Claude invokes a Skill when it is relevant.

Code Execution details: Claude writes and runs code inside a sandbox, then returns the result. You do not write the code.

**Layer 4. Exam edge.** Skills reduce variance but do not eliminate it. Anthropic-provided Skills and organization-approved Skills are the lower-risk start. Module 6 covers the full evaluation.
:::

```mermaid
mindmap
  Capability layer
    Projects carry context
    Skills define procedures
    Code Execution verifies computations
    Memory persists continuity
```

Use Code Execution instead of asking Claude to calculate when:

- A numeric output will be used or reported.
- Data needs to be transformed or cleaned.
- The output needs to be a chart or visualization.
- The output needs to be a real downloadable file (.xlsx, .pptx, .docx, .pdf).

::: trap
**Watch out.** A Skill gives the same output every time. Right idea: a Skill reduces variance. Review stays in the workflow.
:::

::: trap
**Watch out.** A Skill lives inside one Project. Right idea: Skills live at the account level. Claude uses them in any conversation where relevant.
:::

::: key
**Remember.** Use Code Execution for any number that will be used or reported.
:::

### S06 · Memory

::: doll
**Layer 1. The idea.** Memory keeps work facts across sessions, so you do not re-enter them.

**Layer 2. Why.** Re-entering the same context every session wastes time. Memory keeps stable facts ready.

**Layer 3. How.** Examples of what to store:

- Recurring role context.
- Preferences for output format.
- Names of frequent collaborators.
- Standing constraints that apply across projects.

Curation rules:

- Review stored memories at least once per month for active users.
- Delete or update entries that no longer hold.
- Keep the set focused on facts that recur.

Project-scoped Memory keeps each Project separate. Set up separate Projects for separate workstreams.

Incognito mode keeps a standalone chat out of Memory and chat history. It applies outside Projects. It does not override your organization's data retention.

Memory import from other AI platforms is experimental as of June 2026. It is documented for Free, Pro, Max, and Team plans, not Enterprise. If automatic import is not available, add the key facts to Memory manually through memory settings.

**Layer 4. Exam edge.** Project-scoped Memory separates clients. Incognito does not. Incognito is for sensitive work, not for client separation.
:::

```mermaid
flowchart TD
  A[Client A work] --> B[Project A with its own Memory]
  C[Client B work] --> D[Project B with its own Memory]
  B --> E[Client A context stays in Project A]
  D --> F[Client B context stays in Project B]
```

::: trap
**Watch out.** Incognito mode keeps client contexts apart. Right idea: separate Projects with Project-scoped Memory keep them apart.
:::

::: trap
**Watch out.** Incognito mode removes all retention. Right idea: it does not override organization data retention.
:::

::: key
**Remember.** Review Memory at least once per month for active users.
:::

### S07 · Scenario: a monthly report that got faster

::: doll
**Layer 1. The idea.** Moving a repeat task into the capability layer made it faster. Accuracy held.

**Layer 2. Why.** Repeated uploads, re-pasting, and re-typing cost time. Stable parts belong in the right layer.

**Layer 3. How.** The scenario is illustrative. A business analyst ran a monthly regulatory tracking report.

- Months one and two in Chat: she re-uploaded, re-pasted, and re-typed each session. She checked every number. She caught two errors in month one and one in month two.
- Month three: she moved the context and format into a Project. Prior reports went into the knowledge base. A Skill handled the output format. Numeric calculations moved to Code Execution.

The four questions she asked:

| Question | Layer it pointed to | Why |
|----------|---------------------|-----|
| Which parts are the same every time? | Standing instructions and a Skill | Fixed steps and format repeat. |
| Which reference material recurs? | Knowledge base | The same material is used each session. |
| Which outputs must be computed correctly? | Code Execution | Numbers must be right, not just sound right. |
| Which context should carry across sessions? | Memory | Facts carry forward without re-entry. |

**Layer 4. Exam edge.** The verification step still ran after the rebuild. Speed did not remove checks.
:::

::: example
**Example.** Time per session dropped from 65 minutes to 30. No errors were found in months three through eight.
:::

```mermaid
flowchart LR
  A[Months one and two in Chat] --> B[65 minutes per session]
  B --> C[Month three rebuild]
  C --> D[Project Skill and Code Execution]
  D --> E[30 minutes per session]
```

::: trap
**Watch out.** Faster means checks can go. Right idea: the verification step still ran after the rebuild.
:::

::: key
**Remember.** Stable instructions, reference files, numbers, and continuity each map to one layer.
:::

### S08 · Checkpoint: capability layer sort

::: doll
**Layer 1. The idea.** Sort five contract review parts into the correct layer.

**Layer 2. Why.** Each layer solves a different problem. Mixing them up gives a weak setup.

**Layer 3. How.** The four layers are standing instructions, knowledge base, Skill, and Code Execution. Each layer is used at least once.

**Layer 4. Exam edge.** Standing instructions tell Claude what to do. Knowledge base tells Claude what to know. Both live in a Project.
:::

```mermaid
flowchart TD
  A[Telling Claude what to do] --> B[Standing Instructions]
  C[Reference material to know] --> D[Knowledge Base]
  E[Repeatable format procedure] --> F[Skill]
  G[Number that must be accurate] --> H[Code Execution]
```

::: check
**Checkpoint.** Item 1: "Flag any clause that departs from the playbook and explain the departure in one sentence."

**Answer.** Standing Instructions.

**Why.** It is a behavior rule for every session. Top wrong option: knowledge base. It tells Claude what to do, not what to know.
:::

::: check
**Checkpoint.** Item 2: A procedure that extracts flagged clauses and formats them into the standard review report template.

**Answer.** Skill.

**Why.** It is a repeatable procedure with a fixed output format. Top wrong option: standing instructions. Instructions set behavior, not a repeated procedure.
:::

::: check
**Checkpoint.** Item 3: The company's standard contract playbook with acceptable terms and risk thresholds.

**Answer.** Knowledge Base.

**Why.** It is stable reference material. Top wrong option: standing instructions. The playbook is facts to read, not a directive.
:::

::: check
**Checkpoint.** Item 4: Financial exposure from a penalty clause with a variable rate structure.

**Answer.** Code Execution.

**Why.** The number must be accurate and not generated as prose. Top wrong option: knowledge base. A reference file does not calculate the result.
:::

::: check
**Checkpoint.** Item 5: The contract documents for this review cycle, uploaded at the start of each session.

**Answer.** Knowledge Base.

**Why.** Claude reads these as reference material each session. They are not a directive. Top wrong option: standing instructions.
:::

Scoring from the screen: five of five passes. Three or four gives a retry. Zero to two gives a retry with a review of the four-layer model.

::: trap
**Watch out.** Standing instructions and knowledge base are the same kind of thing. Right idea: instructions tell Claude what to do. Knowledge base tells Claude what to know.
:::

::: key
**Remember.** Five of five correct passes this checkpoint.
:::

## Choosing Models

### S09 · Haiku, Sonnet, Opus

::: doll
**Layer 1. The idea.** Three model tiers trade speed for capability. Match the tier to the task.

**Layer 2. Why.** Opus on routine work wastes speed. Haiku on high-stakes work under-delivers. The fit is the goal.

**Layer 3. How.** The three tiers:

| Tier | Best for | Trade off |
|------|----------|-----------|
| Haiku | Fastest and most efficient. Classification, extraction, formatting, simple summaries, high-volume routine work | Best when speed matters and the cost of an imperfect output is low. |
| Sonnet | Balanced. Drafting, synthesis, analysis, research assistance, document review | The starting point for most knowledge work |
| Opus | Higher capability. Complex judgment, multi-step reasoning, ambiguous inputs, quality over speed | Slower. Uses more usage per call. |

Decision logic:

| Task profile | Model |
|--------------|-------|
| Routine, structured extraction or classification at volume | Haiku |
| Most professional drafting, synthesis, and analysis | Sonnet |
| Complex judgment, high-stakes output, ambiguous or multi-layered inputs | Opus |

Rule of thumb: if Sonnet falls short on a complex task, upgrade to Opus.

**Layer 4. Exam edge.** On metered or API plans, a higher tier costs more per call. On claude.ai subscriptions, treat speed and usage headroom as the cost proxy. The model picker, default model, and auto-switching change over time. Default model: Not in source. Verify them in the product.
:::

```mermaid
flowchart TD
  A[Structured high volume work] --> B[Haiku]
  C[Most professional drafting and analysis] --> D[Sonnet]
  E[Complex judgment or high stakes] --> F[Opus]
```

::: trap
**Watch out.** Opus is always the best choice. Right idea: Opus is slower and uses more usage. Sonnet covers most work.
:::

::: trap
**Watch out.** Legal review needs Opus. Right idea: 500 agreements with a clear rubric is a Haiku task.
:::

::: key
**Remember.** Haiku for structured volume. Sonnet for most work. Opus for high stakes.
:::

::: example
**Example.** Source note: a fourth tier above Opus is named as of June 2026, with a GA date of 2026-06-09. The certification teaches the three-tier frame. Not exam-relevant.
:::

## Context Management

### S10 · Context limits and memory management

::: doll
**Layer 1. The idea.** Context is a budget. Restart, summarize, or persist to keep sessions sound.

**Layer 2. Why.** Long sessions drift. Early instructions lose force as the context fills and older messages are summarized.

**Layer 3. How.** Signs a session needs action:

- Claude stops following instructions it followed earlier.
- Responses ignore earlier decisions.
- Accuracy drops in ways that match missing early context.

The three actions:

| Action | What to do | When |
|--------|------------|------|
| Restart | Start a new conversation. Project instructions and knowledge base carry forward. The thread does not. | The session drifted beyond recovery, or a new task starts in the same workstream |
| Summarize | Ask Claude for decisions, work in progress, and open questions. Paste the summary into the new chat. | You want thread continuity without a degraded window |
| Persist | Save facts to Memory or update the Project knowledge base. | Facts should be available in all future sessions |

Usage limits: a short rolling session window applies. Paid plans also have weekly limits across models. The highest tier has a separate weekly pool. Exact limit numbers: Not in source. Verify them in the Help Center at publish.

**Layer 4. Exam edge.** Restart does not carry the thread. Summary paste keeps the thread. A better model tier does not fix a drifting session.
:::

```mermaid
flowchart TD
  A[Session stops following instructions] --> B[Restart or summarize]
  B --> C[New conversation with summary]
  C --> D[Persist key facts in Memory or Project]
```

::: example
**Example.** A consultant works two hours in one session. Responses stop reflecting her framework. She starts a new conversation and pastes a summary. Source answer: option C in quiz Q4.
:::

::: trap
**Watch out.** Repeating the framework in the same long chat fixes drift. Right idea: that extends a degraded session. Start a new conversation from a summary.
:::

::: trap
**Watch out.** Switching to Opus fixes drift. Right idea: a model tier does not address context exhaustion.
:::

::: key
**Remember.** Restart clears the thread. Project instructions and knowledge base carry forward.
:::

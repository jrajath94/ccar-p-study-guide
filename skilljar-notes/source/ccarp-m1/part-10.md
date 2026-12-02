## Prompting as Architecture

### S24 · System Prompts, Templates, and Guardrails

::: doll
**Layer 1. The idea.** At scale, a prompt is a designed asset. It has a system prompt, a template, and guardrails.

**Layer 2. Why.** A prompt used by hundreds of requests a day turns any ambiguity into a defect in every request.

**Layer 3. How.** Give the system prompt a role and scope, constraints, and an output contract. Build templates with fixed scaffolding and variable slots. Check every requirement is stated, not hoped for.

**Layer 4. Exam edge.** An underspecified guardrail is worse than none. It looks like a control but is not one.
:::

**Key terms on the screen.**
- System prompt: instructions set once per deployment. They shape behavior across every request. They are separate from the user's per-turn message.
- Guardrail: a rule or check, in a prompt, code, or pipeline, that keeps output within set limits.

**System prompt for reuse.** A one-off chat prompt and a reused prompt are different assets. The reused one needs structure:
- A clear role and scope.
- Constraints: what the model must not do, and what it must always do.
- An output contract: the shape the response must take.

**Templates.** A template is a system prompt with parameterized slots and fixed scaffolding.

```mermaid
flowchart LR
  A[Fixed scaffolding with constraints] --> C[Final prompt]
  B[Variable slots filled per request] --> C
```

The design goal: filling a slot cannot remove a constraint. The safe path is the default path.

**Description (AI Fluency).** Description tells the model exactly what you want. A well-described prompt names three things:

| Part | What it names |
|---|---|
| Scope | What is in and out of bounds. |
| Format | The exact output contract. |
| Constraints | Rules that must never be broken. |

Not in source: the names of the other three AI Fluency competencies.

**Underspecification.** Where the prompt is silent, the model guesses. The guess can differ each time. That is the non-determinism you do not want in a reused asset.

**How to diagnose a gap.** For each requirement the output must meet, ask: does the prompt state it, or only hope for it? Fix it by making the implicit explicit. Restate the goal, name the format, and bound the constraints.

::: trap
**Watch out.** A rule written in the role text that the model can route around. Right idea: put the rule in the output contract, where the format forces it.
:::

**Cost, complexity, risk (from the screen).**
- Cost: A vague prompt costs money in every retry, fix, or cleanup. Designing it once is cheaper.
- Complexity: Templates keep complexity in one reviewed place.
- Risk: An underspecified guardrail creates the look of control with none of the substance.

---

### S25 · Prompt Engineering Techniques Across Models

::: doll
**Layer 1. The idea.** Three techniques: zero-shot, few-shot, and chain-of-thought. Pick the lightest one that meets the need.

**Layer 2. Why.** Each step up adds tokens and latency on every call. Heavy techniques are a tax when they are not needed.

**Layer 3. How.** Start zero-shot. Add examples only if the format is easier to show. Add step-by-step reasoning only if the path matters to the answer.

**Layer 4. Exam edge.** A prompt tuned for one model is a starting point for another. Re-test after a model swap.
:::

**Tokens (term on screen).** The unit Claude uses to process text. Roughly a word fragment. Cost and context limits are measured in tokens.

| Technique | What it is | When it fits |
|---|---|---|
| Zero-shot | Instruction only, no examples. | Well-specified tasks the model already handles. The default to try first. |
| Few-shot | A handful of input and output examples. | Format or judgment is easier to show than to describe. |
| Chain-of-thought | Ask the model to reason step by step before answering. | Multi-step reasoning, or tasks where the path matters to the answer. |

**Progression.** Start zero-shot. Add examples only if needed. Add explicit reasoning only if the task's structure demands it.

**Across models.** The same prompt does not behave the same on every tier. A more capable model may need fewer examples. A less capable model may need more. A model swap is a release, gated by evaluation. The prompt and model pair is what ships.

**Avoiding bias in prompts.** Leading wording, unbalanced examples, and built-in assumptions all steer output. Phrase neutrally. Balance examples across real cases. Check that the prompt does not assume the answer.

**Checkpoint: technique-selection matrix.** Four tasks. Select the technique and type one sentence of reason for each. All four must be right, with a reason. The pass rule is all four correct.

::: check
**Checkpoint.** Choose zero-shot, few-shot, or chain-of-thought for each task.

**Answer.**

| Task (short form) | Technique | Why |
|---|---|---|
| 1. Classify a support ticket into 5 standard categories | Zero-shot | The task is well specified. The categories are named. |
| 2. Extract date, vendor, and amount from receipts with varied layouts | Few-shot | The format is easier to show than to describe, given the layout variation. |
| 3. Decide if a multi-step contract clause creates liability under 3 interacting conditions | Chain-of-thought | The answer depends on a sequence of conditional steps. |
| 4. Summarize a 400-word product description into two sentences | Zero-shot | Standard summarization. Examples or reasoning add cost with no gain. |

**Why (summary).** Match the technique to the task's complexity, not to habit.
:::

**Common wrong picks.**
- Chain-of-thought on classification or summarization. It adds reasoning tokens to every call with no benefit.
- Few-shot where a clear instruction is enough. Old examples can quietly steer the model wrong as the task changes.

::: key
**Remember.** Heavier technique = more tokens and latency on every call.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Chain-of-thought on a task that does not need it is a recurring tax.
- Complexity: Few-shot examples must be maintained as the task changes.
- Risk: Bias in a prompt shows only in the totals, not in any one output. Neutral wording is a design requirement.

---

### S26 · Caching, Modular Prompts, and Skills

::: doll
**Layer 1. The idea.** Caching reuses the fixed part of a prompt. A Skill packages a repeatable procedure as one versioned unit.

**Layer 2. Why.** Repeated prompts waste money if nothing is cached. Copied prompts drift apart across teams.

**Layer 3. How.** Keep the fixed part first and stable. Put the changing part last, after the breakpoint. Choose a prompt library or a Skill by repeatability, distribution, and governance.

**Layer 4. Exam edge.** Dynamic content before the fixed block means the cache never hits.
:::

**Caching in short.**
- Caching works on a stable prefix.
- Place a cache breakpoint between fixed content (cacheable) and variable content (not).
- Keep the fixed part genuinely fixed.
- TTL: match the cache lifetime to how often the fixed content changes and how often the prompt is called.
- Writing to the cache has a cost. A rarely used prompt may never pay back the write.

```mermaid
flowchart LR
  A[Fixed role and rules] --> B[Cache breakpoint]
  B --> C[Per request content last]
```

**Failure example.** A team put the per-request document at the top, ahead of a large fixed block. The prefix changed on every call. The cache never hit. The fix: fixed content first, dynamic content last.

**Modular library or Skill.**
- Modular prompt library: shared fragments and templates that engineers assemble in their own code.
- Skill: a SKILL.md that packages instructions, optional scripts, and version management as one governed artifact.

| Consideration | Lean toward a prompt library | Lean toward a Skill |
|---|---|---|
| Repeatability | An assembled, often-tweaked prompt for each use. | A stable procedure run the same way every time. |
| Distribution | Shared within one codebase or team. | Distributed across teams or products. |
| Governance | Light. Engineers own the fragments. | Needs versioning, approval, and rollback. Skills carry that. |

::: trap
**Watch out.** Turning caching on everywhere. Right idea: model the call frequency and prefix size first.
:::

**Cost, complexity, risk (from the screen).**
- Cost: Caching cuts cost when it hits. It adds cost when it misses.
- Complexity: A Skill holds a procedure in one reviewable, rollback-ready unit.
- Risk: Copied prompts drift into many versions with different behavior. Versioned reuse is the control.

---

### S27 · Author the Reusable Prompt Asset

Exercise. A support organization runs the same task hundreds of times a day. It drafts a reply from a ticket and a manual section. The reply follows tone rules, cites the manual section, and never promises a refund or timeline the agent has not approved.

::: doll
**Layer 1. The idea.** Make three design decisions: breakpoint, guardrail, and packaging.

**Layer 2. Why.** The same task runs at high volume. Each choice affects cost and safety at that volume.

**Layer 3. How.** Put stable rules first. Put the guardrail in the output contract. Package a stable, repeated procedure as a versioned Skill.

**Layer 4. Exam edge.** A rule in the role text can be drifted past. A rule in the output contract shapes the format.
:::

::: check
**Checkpoint (exercise).** Make three decisions for the reply drafting asset.

**Answer (model answer from the source).**

| Decision | Model answer | Why |
|---|---|---|
| Where the stable prefix ends | Put role, tone rules, output contract, and the never-promise guardrail first. Then the ticket and manual section as the only per-request content. | Dynamic content before the breakpoint changes the prefix on every call. The cache never hits. |
| How to enforce the no-promise guardrail | Build it into the output contract as a structural constraint the format requires. | A rule in the role text can be drifted past. A constraint in the output contract cannot be quietly ignored. |
| Template or Skill | A versioned Skill. | The procedure is stable and runs the same way hundreds of times a day. It needs versioning and rollback. |
:::

Note: the source compares the Skill with a pasted template each agent keeps locally. That option has no central governance and cannot be rolled back.

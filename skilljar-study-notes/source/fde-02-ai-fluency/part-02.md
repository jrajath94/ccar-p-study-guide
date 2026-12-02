## AI capabilities and limits

Section map. Training has two stages. Strengths and limits sit side by side.

```mermaid
flowchart LR
  A[Stage one learns patterns] --> B[Stage two follows instructions]
```

### L3 · AI capabilities & limitations

::: doll
**Layer 1. The idea.** Generative AI creates new content rather than analyzing existing data.

**Layer 2. Why.** You need to know what AI can and cannot do reliably. That shapes how you put AI to work as a builder.

**Layer 3. How.** Three developments made modern LLMs possible: the transformer architecture, vast training data, and massive compute. Training has two stages. Pre-training learns patterns from billions of examples. Fine-tuning teaches the model to follow instructions helpfully.

**Layer 4. Exam edge.** Current strengths are versatility across tasks, conversational fluency, and tool use. Current limits are knowledge cutoffs, hallucinations, and unreliable complex reasoning.
:::

| Training stage | What it does (source) |
|---|---|
| Pre-training | Learns patterns from billions of examples |
| Fine-tuning | Teaches the model to follow instructions helpfully |

```mermaid
mindmap
  root[Generative AI]
    Strengths
      a1[Versatility across tasks]
      a2[Conversational fluency]
      a3[Tool use]
    Limits
      b1[Knowledge cutoffs]
      b2[Hallucinations]
      b3[Unreliable complex reasoning]
```

::: key
**Remember.** Key takeaways from the source:

- Generative AI creates new content rather than analyzing existing data.
- Three developments made modern LLMs possible: the transformer architecture, vast training data, and massive compute.
- Training has two stages. Pre-training learns patterns from billions of examples. Fine-tuning teaches the model to follow instructions helpfully.
- Current strengths include versatility across tasks, conversational fluency, and tool use.
- Current limits include knowledge cutoffs, hallucinations, and unreliable complex reasoning.
- The best applications pair your judgment, creativity, and oversight with AI's speed and scale.
:::

**Exercise: Testing the edges.** You test AI on a topic you know well. You watch for errors you would catch.

Part I. Alone, pick a coding domain you know well. Write the topic, two or three things any competent engineer should get right, one common misconception, and one recent change.

Part II. Run three quick chats with AI.

| Test | What you do | What you check |
|---|---|---|
| Versatility test | Ask for the topic three ways in one response: for a PM, a mid-level engineer, and a senior engineer doing code review | Did the depth change, or only the vocabulary? |
| Hallucination test | Ask for specific libraries, packages, or documentation | Spot-check at least one. Does it exist? Is the API accurate? Is the version current? |
| Knowledge cutoff and reasoning check | Ask something time-sensitive. Then ask it to work through the tricky detail | Does it flag possibly outdated info? Did it resolve the confusion? |

Part III. Decide which task you would hand to AI, and which one needs a closer eye.

::: trap
**Watch out.** Trusting a confident answer. The hallucination test exists because AI can recommend things that need a spot-check. Check libraries and versions yourself.
:::

::: example
**Example.** Versatility test: one topic, three audiences, one response. The source asks whether the depth changed or only the words.
:::

::: check
**Checkpoint.** Which limit means the AI may give old information?

**Answer.** Knowledge cutoffs.

**Why.** The knowledge cutoff check asks whether AI flags that its information might be outdated. Hallucinations is the wrong option. That test checks whether recommended libraries exist.
:::

## Delegation and the builder toolkit

Section map. Use the six toolkit steps to decide what AI handles.

```mermaid
flowchart LR
  A[Empathy] --> B[Design] --> C[Architecture] --> D[Implementation] --> E[Judgment] --> F[Shipping]
```

### L4 · Delegation & the builder's toolkit

::: doll
**Layer 1. The idea.** Break the problem down first. Then decide what AI does at each step.

**Layer 2. Why.** Before you write code, you make many decisions. They decide whether what you build will matter. The source reframes delegation. The question is how to break down a customer problem, and what role AI plays.

**Layer 3. How.** The builder's toolkit has six capabilities: Empathy, Design, Architecture, Implementation, Judgment, and Shipping. Each has an AI strength rating. Write acceptance tests before code. They give you and AI one definition of done.

**Layer 4. Exam edge.** Delegating implementation is usually safe. Delegating judgment is usually not. Implementation is AI strong. Judgment is AI weak.
:::

| Step | AI strength | What the source says |
|---|---|---|
| Empathy | AI weak | Understanding who you are building for. AI can surface data and personas. It cannot feel the gap. |
| Design | AI moderate | Turning user needs into an experience. AI generates patterns quickly. You bring taste and context. |
| Architecture | AI moderate | Structuring a system that holds up under real conditions. Your constraints are yours to specify. |
| Implementation | AI strong | Write, debug, and iterate on code. Delegate freely here. |
| Judgment | AI weak | Deciding what is right, good enough, and worth shipping. AI can list options. It cannot own the call. |
| Shipping | AI moderate | Getting it in front of users and iterating. Responsibility stays with you. |

The source lists three AI collaboration modes for each capability:

| Mode | Meaning in the source |
|---|---|
| Automation | AI does it, you check |
| Augmentation | You and AI work it together |
| Agency | AI operates with latitude inside boundaries you set |

::: key
**Remember.** Key takeaways from the source:

- Delegation means decomposing the problem first, then deciding what AI handles at each step.
- Write acceptance tests before code. They give you and AI a shared definition of done.
- As AI accelerates implementation, your value shifts to framing problems and raising the bar.
:::

**Exercise: The Clinic Wait Time Project, Part 1.** You write zero code in this lesson. A community health clinic needs a way for patients to check wait times before coming in.

Deliverable 1. A Problem Brief, one page max. Answer in plain language:

- Who are the users? Which patients? What about staff? Who else touches this?
- What do they actually need?
- What does a great solution feel like to use?
- What are the real constraints? Budget, technical skill at the clinic, patient access to devices, privacy.

Deliverable 2. A Delegation Plan. Map the build to the six toolkit capabilities. Pick one mode for each: Automation, Augmentation, or Agency. Make a table with six rows.

Deliverable 3. Acceptance Tests. Write five to seven statements that define done. A stranger must tell if the product passes or fails.

| Test quality | Example from the source |
|---|---|
| Good | A patient with a basic smartphone finds the current wait time in under 30 seconds, without an account |
| Bad | "The system is easy to use." |

::: trap
**Watch out.** Thinking that a fast AI build means the work is done. Judgment, empathy, and shipping stay with you. Only implementation is delegated freely.
:::

::: example
**Example.** The Good test has a user, a device, a time limit, and a pass or fail point. The Bad test has none of these, so a stranger cannot check it.
:::

::: check
**Checkpoint.** Which toolkit step is AI strong at?

**Answer.** Implementation.

**Why.** The source says AI genuinely excels at implementation and to delegate freely there. The wrong option, Judgment, is AI weak.
:::

::: check
**Checkpoint.** Which toolkit step should you keep in your own hands?

**Answer.** Judgment.

**Why.** The source says delegating judgment is usually not safe. AI can list options, but it cannot own the call. Implementation is the wrong answer because AI is strong there.
:::

## Description

Section map. The Description Chain links a user need to an AI instruction.

```mermaid
flowchart LR
  A[User voice] --> B[Requirement] --> C[Technical spec] --> D[AI instruction] --> E[Tests]
```

### L5 · Description & building great things

::: doll
**Layer 1. The idea.** The Description Chain is the path from a human need to a precise AI instruction.

**Layer 2. Why.** Prompting is only one link. The source says code can work while the product fails. That is a description failure.

**Layer 3. How.** The chain has five links: user voice, requirement, technical spec, AI instruction, and tests. The builder translates at every step. Tests are the most precise form of description.

**Layer 4. Exam edge.** When the code works but the product does not, find the link that broke upstream. A passing test with an unhappy user means you described the wrong intent.
:::

::: key
**Remember.** Key takeaways from the source:

- The Description Chain connects user voice to requirement to technical spec to AI instruction. Prompt engineering is only one link.
- The builder is the translator at every step. AI cannot hear what the user did not say.
- Code that works but the product does not is a description failure. Find which link broke upstream.
- Tests are the most precise form of description. A passing test with an unhappy user means you described the wrong intent.
- Every step involves judgment calls the previous phase did not make for you.
:::

**Exercise: The Clinic Wait Time Project, Part 2.** Start from your problem brief, delegation plan, and acceptance tests.

| Step | What you do |
|---|---|
| 1. Product requirement | Write one measurable paragraph. Every adjective is a decision you can defend. |
| 2. Technical spec | Write half a page. Name the pieces and how they talk. Use AI in augmentation mode. Push back on what does not fit your constraints. |
| 3. Tighten tests | Rewrite each test so code can pass or fail it. Add at least two edge cases. |
| 4. Prompts and build | Write instructions with your constraints, stack choices, and tests. Build the first version. |
| 5. Demo | A partner plays a clinic patient. Hand them the build. Explain nothing. Do not help. |

Edge cases from the source: the clinic is closed, there is no data, and the wait time is zero.

::: trap
**Watch out.** Blaming the AI for a bad build. The source says to find which link of the chain broke. The break is often a description or intent problem.
:::

::: example
**Example.** Step 1 example from the source: "Fast" becomes a number. "Simple" becomes what simple means for a patient checking from a phone in a parking lot.
:::

::: check
**Checkpoint.** In step 5, what do you check against the tests?

**Answer.** Whether the tests passed and whether the patient is satisfied.

**Why.** The source asks whether the tests passed and whether the patient is satisfied. If those answers do not match, go back to the broken link. The wrong idea is that passing tests alone prove the build is right.
:::

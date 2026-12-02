## Discernment

Section map. Five lenses check AI output, from easy to test to judgment calls.

```mermaid
flowchart LR
  A[Lens 1 Functional Integrity] --> B[Lens 2 Production Readiness] --> C[Lens 3 Problem Fit] --> D[Lens 4 Experience Quality] --> E[Lens 5 Responsible Impact]
```

### L6 · Discernment for code

::: doll
**Layer 1. The idea.** Evaluate AI code through five lenses. Working code is not the only bar.

**Layer 2. Why.** AI can build a working product in minutes. The source says working stops being the bar. Some failures only show up in production.

**Layer 3. How.** Lens 1 is easy to test: run it. Lens 5 needs judgment calls that AI cannot make for you. AI has predictable blind spots in concurrency, security, and anything that only breaks at scale.

**Layer 4. Exam edge.** Lens 3 asks "Is it the right thing?" Lens 1 asks "Does it work?" Do not confuse them.
:::

| Lens | Question | Check | Common AI failure |
|---|---|---|---|
| 1. Functional Integrity | Does it work? | Produces correct output for real inputs, not just test data | Code that passes unit tests but breaks on real data the prompt never covered |
| 2. Production Readiness | Does it work well? | Handles concurrent users without race conditions | Smooth in dev, broken under load or behind a real infrastructure stack |
| 3. Problem Fit | Is it the right thing? | Solves the user's actual need, not just the literal spec | Technically complete feature that addresses the prompt but misses the underlying need |
| 4. Experience Quality | Is it good? | Users can complete the core task without help or instruction | Generic UI patterns that technically work but feel uninvested, leaving users confused or frustrated |
| 5. Responsible Impact | Is it responsible? | Transparent about AI's role. Does not present generated content as verified fact | AI-generated content presented as authoritative, or a demographic left out by default |

::: key
**Remember.** Key takeaways from the source:

- Code that runs can still fail. The default AI output is technically complete but often misses the point.
- AI has predictable blind spots in concurrency, security, and anything that only breaks at scale.
- Taste is a builder skill. AI delivers functional. Making it worth using is on you.
:::

**Exercise: User testing the Clinic project.** Put your build in front of a partner. Play a patient or clinic admin. Do not explain and do not help. Watch where they get confused, what they ignore, and what they wanted that you never built. Write three things you would change. Tag each one with a lens.

::: trap
**Watch out.** Stopping at Lens 1 or Lens 2. The source says the gaps in Lens 3 are where your judgment matters most.
:::

::: example
**Example.** The Lens 2 failure: a feature runs well in dev and breaks under load. The lens question is "Does it work well?"
:::

::: check
**Checkpoint.** Which lens asks "Is it the right thing?"

**Answer.** Lens 3, Problem Fit.

**Why.** Problem Fit checks the user's actual need, not only the literal spec. The wrong option, Lens 1 Functional Integrity, asks "Does it work?"
:::

::: check
**Checkpoint.** Which lens asks "Is it responsible?"

**Answer.** Lens 5, Responsible Impact.

**Why.** It checks whether the product is transparent about AI's role. The wrong option, Lens 4 Experience Quality, asks "Is it good?"
:::

### L7 · Discernment for user experience

::: doll
**Layer 1. The idea.** Four UX principles: clarity, hierarchy, accessibility, and feedback.

**Layer 2. Why.** AI speeds up implementation, so design becomes the differentiator. "Make it look good" gives AI nothing it can act on.

**Layer 3. How.** Describe the experience with the same precision as a function. Critique AI output with feedback specific enough to act on. Then specify accessibility and audit what you get back.

**Layer 4. Exam edge.** AI generates for the median user. It does not get accessibility right by default. Small text, color-only signals, and jargon exclude people.
:::

The UX Lab in the source shows a food delivery screen. Each principle has a problem and a fix.

| Principle | Problem shown in the source | Fix shown in the source |
|---|---|---|
| Clarity | "Back" has no destination label. The title is generic. An icon is unexplained. Prices have no currency symbol. The action "Submit" is vague. | Labels "Back to menu", "Order review", and "Help". Prices like $12.00. Action "Place Order" with $16.50 |
| Hierarchy | The most critical info, the order total, sits in a flat list. Arrival time is the same size as the order number. | Order total $16.50 is large. "Arriving by 1:10 PM" stands out. Order #1284 and the address are smaller. |
| Accessibility | Color-only status with no text label. Header text at 9px. "qty" is an abbreviation. "ETA" and "T&C" are jargon. | "Order confirmed" is written as text. Header reads Item, Quantity, Price. "Arrives in approximately 35 minutes" and "Free cancellation, see details". |
| Feedback | No explanation of whether the order went through. A raw "Error 503" server code is shown. | A message says the payment system had a problem. The cart is saved. Try again. "Still having trouble? Chat with support." |

The source says about 1 in 5 people has a disability. AI generates for the median user.

::: key
**Remember.** Key takeaways from the source:

- When implementation is fast, experience is the differentiator. Design literacy is a core builder skill.
- "Make it look good" is a wish, not a spec. Describe experience with the same precision as a function.
- AI does not get accessibility right by default. Specify it, then audit what you get back.
- A good critique and an actionable AI description are different artifacts. Learn to translate between them.
:::

**Exercise: The Clinic Wait Time Project, Part 3.** Write a design spec. Include user flows, information hierarchy, and interaction patterns. Rebuild with AI against the spec. Critique the result. Run a quick accessibility audit and write down what AI missed.

Four checks from the source:

- Clarity and mental model. Does the output use language a clinic admin would recognize?
- Information hierarchy. Is the most important information the first thing users see?
- Accessibility. Does it pass color contrast, screen reader, and keyboard navigation checks?
- Feedback and error handling. Does the interface acknowledge actions and explain what to do when something goes wrong?

::: trap
**Watch out.** Thinking a good-looking critique is an AI instruction. The source says a critique and a description are different artifacts. Translate one into the other.
:::

::: example
**Example.** Accessibility fix in the source: the status is no longer color only. "Order confirmed" appears as text.
:::

::: check
**Checkpoint.** Which principle covers jargon like "ETA" and "T&C"?

**Answer.** Accessibility.

**Why.** The source says small text, color-only signals, and jargon exclude people. The wrong option, Clarity, is about whether each element shows its purpose.
:::

::: check
**Checkpoint.** Which principle covers a raw "Error 503" message?

**Answer.** Feedback.

**Why.** The source says users need to know what happened, what to do next, and how to get help. A raw error code answers none of those. The wrong option, Hierarchy, is about visual weight.
:::

## Shipping and next steps

Section map. Shipping runs from a checklist to a next build.

```mermaid
flowchart LR
  A[Check the five questions] --> B[Deploy or host prototype] --> C[Share with three real users] --> D[One iteration with tests] --> E[Ship fix or stop]
```

### L8 · Stand behind what you build

::: doll
**Layer 1. The idea.** Diligence means full ownership of what you ship, including after launch.

**Layer 2. Why.** "AI wrote it" explains nothing and excuses nothing. Shipping brings technical issues that AI will not surface unless you ask.

**Layer 3. How.** Check five questions before you deploy. Then deploy or host a prototype. Share it with three real users. Make one iteration, with tests that verify the change. Tests make later changes safe.

**Layer 4. Exam edge.** You own the outcome, not the output. Access is a design decision. Check who your assumptions exclude.
:::

::: key
**Remember.** Key takeaways from the source:

- You own the outcome, not the output. "AI wrote it" explains nothing and excuses nothing.
- Shipping has its own technical vocabulary (migrations, versioning, rate limits, feature flags) that AI will not surface unless you ask.
- Tests make post-launch iteration safe. The test-first habit is why you can keep changing things confidently.
- Prototype freely, ship selectively. Cheap code creates value only when paired with honest evaluation.
- Access is a design decision. Check who your assumptions exclude before you call something shipped.
:::

**Exercise: Ship the Clinic app.** Answer each question honestly before you deploy.

| Check | Question from the source |
|---|---|
| Understanding | Can you explain what your code does, not just what it should do? |
| Testing | Do your acceptance tests still pass? Did you test a closed clinic, missing data, and zero wait time? |
| Access | Who does your build not serve well? |
| Responsibility | Could this output be misread or misused? Were you transparent about AI's role? |
| Feedback loop | How will you know if it is working after it ships? |

Then deploy or host the app as a prototype. Share it with three real users. Make one iteration based on what you learn, with tests that verify the change.

::: trap
**Watch out.** Thinking that tests are only for before launch. The source says tests are your safety net once something is live.
:::

::: example
**Example.** Shipping vocabulary from the source: migrations, versioning, rate limits, feature flags. AI will not raise these unless you ask.
:::

::: check
**Checkpoint.** Which check asks "How will you know if it is working after it ships?"

**Answer.** Feedback loop.

**Why.** The feedback loop check covers life after launch. The wrong option, Testing, asks whether the acceptance tests still pass.
:::

### L9 · Closure & looking forward

::: doll
**Layer 1. The idea.** Use all four competencies on one real task this week.

**Layer 2. Why.** The course says AI is strongest in the middle of the toolkit. Empathy, judgment, and shipping stay with you.

**Layer 3. How.** Pick one concrete task that is already waiting. Write the full chain: user need, requirement, spec, AI instruction, and tests. Evaluate the output through all five lenses. Then check the shipping questions.

**Layer 4. Exam edge.** The 4Ds move in any order as you build. Be willing to veto something you built when the evidence says it is not working.
:::

Good candidates from the source:

- A feature request you have been putting off.
- User research or feedback that has not been synthesized.
- A technical spec that must be written before work can begin.
- A part of your codebase with no tests that makes you nervous to touch.

| Competency | Question from the source |
|---|---|
| Delegation | Which stages are safe to delegate? Which require your judgment? |
| Description | Write the full chain: user need, requirement, spec, AI instruction, tests. |
| Discernment | Evaluate output through all five lenses. |
| Diligence | Do I understand what this does? Is there a feedback loop? Would I stand behind it? |

::: key
**Remember.** Key takeaways from the source:

- AI is strongest in the middle of the toolkit. Delegate implementation freely. Keep empathy, judgment, and shipping in your hands.
- The full description chain runs from user voice to requirement to spec to AI instruction to tests. A failure at any link cascades downstream.
- Prototype freely, ship selectively. Be willing to veto something you built when the evidence says it is not working.
- Apply discernment before shipping. AI output often passes "Does it work?" but stumbles on "Is it the right thing?"
- The 4Ds are dynamic, not a sequence. Moving fluidly between them as you build is what fluency looks like in practice.
:::

::: trap
**Watch out.** Reading the 4Ds as a checklist you finish once. The source treats them as a flexible set you use again and again.
:::

::: check
**Checkpoint.** Which competency asks "Is there a feedback loop?"

**Answer.** Diligence.

**Why.** The Diligence question asks three things. Do you understand the build? Is there a feedback loop? Would you stand behind it? The wrong option, Discernment, is about evaluating AI output.
:::

### L10 · Course quiz

::: doll
**Layer 1. The idea.** The final assessment. It is the course quiz that earns the certificate.

**Layer 2. Why.** L9 says to take the short assessment to earn your certificate of completion.

**Layer 3. How.** The quiz asks one question at a time. You pick an answer. The next question loads. You can go to the previous question. Buttons are off while a request runs.

**Layer 4. Exam edge.** Quiz questions: Not in source (they load live). Study the four 4Ds, the five lenses, and the four UX principles.
:::

Quiz questions: Not in source (they load live).

What the quiz code in the source does:

- Starts the quiz when the page loads.
- Sends each answer to the next question step. Text answers can submit with the Enter key.
- Has a Previous question button.
- Has show answers and hide answers toggles.
- Can make the next lesson available, and runs a course completion callback.

```mermaid
flowchart TB
  A[Start quiz] --> B[Show question]
  B --> C[Pick answer]
  C --> D[Next question]
  D --> B
  C --> E[Previous question]
  E --> B
```

::: trap
**Watch out.** Expecting the exam questions to be in the course text. They load live, so this file cannot list them.
:::

::: check
**Checkpoint.** Quiz questions for L10.

**Answer.** Not in source.

**Why.** The quiz questions load live. They are not in the source file. The notes give the quiz behavior from the code instead.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Delegating judgment because AI is fast | Delegating judgment is usually not safe. Delegate implementation freely. | L4 |
| Treating the 4Ds as a fixed order | The 4Ds are dynamic, not a sequence | L2, L9 |
| Thinking the builder brief is a one-time prompt | It is a reusable context document for future sessions | L1 |
| Thinking passing tests prove the build is right | A passing test with an unhappy user means the wrong intent was described | L5 |
| Assuming AI is strong at every toolkit step | Implementation is AI strong. Empathy and Judgment are AI weak. | L4 |
| Thinking working code means done | Check all five lenses, especially Problem Fit and Responsible Impact | L6 |
| Trusting a confident answer | Spot-check libraries, APIs, and versions. AI can have knowledge cutoffs. | L3 |
| Expecting accessibility by default | AI does not get it right by default. Specify it and audit. | L7 |
| Showing status with color alone | Add a text label. Color-only signals exclude users. | L7 |
| Showing a raw error code | Say what happened, what to do next, and how to get help | L7 |
| Blaming "AI wrote it" for a bug | You own the outcome, not the output | L8 |
| Thinking tests matter only before launch | Tests are the safety net after launch | L8 |
| Expecting quiz questions in the course text | Quiz questions: Not in source (they load live) | L10 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Lessons in the course | 10 | L1 |
| Competencies in the 4D Framework | 4 (Delegation, Description, Discernment, Diligence) | L2 |
| Loops of the 4Ds | 2 (inner: Description and Discernment. Outer: Delegation and Diligence) | L2 |
| Estimated time, L2 | 20 minutes | L2 |
| Estimated time, L3 | 25 minutes | L3 |
| Video length, L3 | 12 minutes | L3 |
| Developments that made modern LLMs possible | 3 (transformer architecture, vast training data, massive compute) | L3 |
| Training stages | 2 (pre-training, fine-tuning) | L3 |
| Video length, L2 | 7 minutes | L2 |
| Toolkit capabilities | 6 (Empathy, Design, Architecture, Implementation, Judgment, Shipping) | L4 |
| Collaboration modes | 3 (Automation, Augmentation, Agency) | L4 |
| Acceptance tests for the Clinic project | 5 to 7 | L4 |
| Time limit in the Good test example | Under 30 seconds | L4 |
| Estimated time, L4 | 45 minutes | L4 |
| Links in the Description Chain | 5 (user voice, requirement, technical spec, AI instruction, tests) | L5 |
| Edge cases to add in Step 3 | At least 2 | L5 |
| Estimated time, L5 | 45 minutes | L5 |
| Lenses of discernment | 5 | L6 |
| Estimated time, L6 | 30 minutes | L6 |
| UX principles | 4 (Clarity, Hierarchy, Accessibility, Feedback) | L7 |
| People with a disability | About 1 in 5 | L7 |
| Small header text in the example | 9px | L7 |
| Error code in the example | 503 | L7 |
| Burger price | $12.00 | L7 |
| Fries price | $4.50 | L7 |
| Subtotal | $14.00 | L7 |
| Delivery | $2.50 | L7 |
| Order total | $16.50 | L7 |
| Order number | #1284 | L7 |
| Arrival time | 1:10 PM | L7 |
| Estimated arrival in the fix | Approximately 35 minutes | L7 |
| Estimated time, L7 | 45 minutes | L7 |
| Checks before shipping | 5 (Understanding, Testing, Access, Responsibility, Feedback loop) | L8 |
| Real users to share the prototype with | 3 | L8 |
| Iterations to make after learning | 1 | L8 |
| Estimated time, L8 | 45 minutes | L8 |
| Estimated time, L9 | 15 minutes | L9 |
| Quiz questions | Not in source (they load live) | L10 |

## Self-test

1. What does AI Fluency mean in this course?
2. Name the four competencies of the 4D Framework.
3. Which two Ds make up the inner loop?
4. Which two Ds make up the outer loop?
5. What does generative AI do, rather than analyze existing data?
6. Name two current strengths of AI from the source.
7. Name two current limits of AI from the source.
8. Which toolkit capability is AI strong at?
9. Which toolkit capability is AI weak at, and is about knowing who you build for?
10. Name the three AI collaboration modes.
11. How many acceptance tests does the Clinic project need?
12. Name the five links of the Description Chain.
13. Name the five lenses of discernment.
14. Which lens asks "Is it responsible?"
15. Name the four UX principles.
16. How many checks does the source list before shipping?
17. Which lesson is the course quiz?
18. Are the quiz questions in the source file?

### Answers

1. Working with AI effectively, efficiently, ethically, and safely.
2. Delegation, Description, Discernment, and Diligence.
3. Description and Discernment.
4. Delegation and Diligence.
5. It creates new content.
6. Versatility across tasks, conversational fluency, and tool use.
7. Knowledge cutoffs, hallucinations, and unreliable complex reasoning.
8. Implementation.
9. Empathy. Judgment is also AI weak.
10. Automation, Augmentation, and Agency.
11. Five to seven.
12. User voice, requirement, technical spec, AI instruction, and tests.
13. Functional Integrity, Production Readiness, Problem Fit, Experience Quality, and Responsible Impact.
14. Lens 5, Responsible Impact.
15. Clarity, Hierarchy, Accessibility, and Feedback.
16. Five. Understanding, Testing, Access, Responsibility, and Feedback loop.
17. L10, Course quiz.
18. No. Quiz questions: Not in source (they load live).

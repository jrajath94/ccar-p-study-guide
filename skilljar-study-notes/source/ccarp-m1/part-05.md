## Decomposition

### S07 · Decomposition

::: doll
**Layer 1. The idea.** Every solution has three owners: Claude, existing systems, and humans.

**Layer 2. Why.** Architects often put everything under "Claude." That makes cost, speed, and control worse.

**Layer 3. How.** Split each request into the three owners. Then test each Claude part with three questions: reversibility, stakes, accountability.

**Layer 4. Exam edge.** Ask "where do the four properties argue for Claude over the system that already does this right?" Do not ask "where can Claude help?"
:::

| Owner | What belongs here |
|---|---|
| What Claude does | Work that uses language understanding, summarizing, planning, drafting, or tool-based action. |
| What existing systems do | Anything the partner has already made reliable. Examples: order-status service, policy engine, rules table, database of record. |
| What humans do | Judgment calls, exception paths, approvals, and moments where being right matters more than being fast. |

**Delegation test.** Decide whether Claude should own each part, not only whether it can. Use three questions:
- Reversibility: Can a wrong call be undone?
- Stakes: What does a wrong call cost?
- Accountability: Who must answer for it?

The screen calls delegation the first of the four AI Fluency competencies.

**Worked example. Claims triage assistant.** The partner asks for a tool that reads a claim, decides priority, looks up policy coverage, and emails the adjuster.

```mermaid
flowchart TB
  A[Claims triage request] --> B[Read the claim]
  A --> C[Decide priority]
  A --> D[Look up policy coverage]
  A --> E[Email the adjuster]
  B --> F[Claude]
  C --> G[Existing rule engine]
  D --> H[Existing system through tool or MCP]
  E --> I[Claude drafts then email system sends after human approval]
```

| Step | Owner | Reason |
|---|---|---|
| Read the claim | Claude | Pattern-rich language work. A fixed output schema helps. |
| Decide priority | Existing rule engine | Priority is a fixed rule the partner maintains. Claude would add a knowledge limit. |
| Look up policy coverage | Existing system, through tool use or MCP | Policies change. The model cannot know when its training data went stale. |
| Email the adjuster | Split: Claude drafts, email system sends | Drafting is language work. Sending is a system action. A human approves anything above a value threshold. |

::: trap
**Watch out.** Sending every step to Claude because it "can do it." Right idea: give each step to the owner that does it right.
:::

::: key
**Remember.** Decomposition comes first. Architecture comes after.
:::

**Cost, complexity, risk (from the screen).**
- Cost: A database query could do a lookup for much less than a model call. Thousands of requests add up fast.
- Complexity: Logic inside the model is hard to trace. Table rules fail in a predictable way. Model output varies.
- Risk: The model does not know when its facts are old. It will not flag the gap.

---

### S08 · Deterministic Drift

Watch out. This screen shows a real scoping call where a rule moved into the model.

::: doll
**Layer 1. The idea.** A rule that must be right every time was given to a model that is right most of the time.

**Layer 2. Why.** Moving a rule into a prompt looks simpler and works in demos. The gap shows up later.

**Layer 3. How.** The partner had a rule: claims over £5,000 need a senior adjuster. It was an SQL check. The architect moved it into the prompt.

**Layer 4. Exam edge.** A rule the business counts on must be tested, watched, and owned by a human.
:::

**Scoping call (summary).**
- Partner: any claim over £5,000 needs a senior adjuster. Today it is an SQL check. Can Claude do it?
- Architect: Claude can extract the amount and route it. It is one step, so it is simpler.
- Partner agrees.

**Result three months later.** 41 of 14,000 claims were routed wrong.

**Cause.** The amount was not a clean number. It sat inside a sentence: "damages estimated around five thousand pounds." The model read it as a loose estimate. The claims went to standard handling.

```mermaid
flowchart LR
  A[Claim text] --> B[Model reads amount]
  B --> C[Around five thousand read as estimate]
  C --> D[Standard handling]
```

| What broke | Why it matters |
|---|---|
| A deterministic rule was handed to a probabilistic system. | "Most of the time" is not enough for a rule the business counts on. |
| No test cases for the routing. | Routing was assumed, not checked. |
| Logs did not record the model's choices inside one request. | Nothing flagged the drift. An audit found the 41 misroutes. |

::: trap
**Watch out.** Assuming the model "will just handle it." Right idea: test it, watch it, and give it a human owner.
:::

::: key
**Remember.** The 41 misroutes were caught by an audit, not by the system's own monitoring.
:::

---

### S09 · Sort the Field-Service Capabilities

Checkpoint. A field-service partner gave a request list. Sort 8 capabilities into Claude, Existing Systems, or Human. All 8 must be placed. The pass rule is all 8 correct.

::: check
**Checkpoint.** Sort 8 field-service capabilities into three owners.

**Answer.**

| Capability (short form) | Correct owner | Why |
|---|---|---|
| Summarize case notes into a one-page handover | Claude | Summarizing is language work. |
| Current stock level of part SKU 78-A at the closest warehouse | Existing System | Live stock data. The system of record owns it. |
| Approve a refund above £2,000 if the engineer requests one | Human | Consequential approval. Money and accountability. |
| Extract the part number from a photo of the unit label | Claude | Reading text from an image is pattern work. |
| Total billable time across three job tickets | Existing System | Exact sums belong to deterministic computation. |
| Draft a follow-up email explaining the delay | Claude | Drafting is language work. |
| Whether the warranty applies to this serial number | Existing System | Authoritative data. Not a language task. |
| Decide whether to escalate a safety incident | Human | Consequential judgment call. |

**Why (summary).** Items that look like language tasks can be authoritative data. Stock, billing, and warranty belong to systems. Big approvals and safety calls belong to humans.
:::

Feedback on a near miss: "The misses are usually items that look like language tasks but are authoritative data."

---

### S10 · Decompose the Request

Checkpoint. A regional logistics partner wants an assistant for each inbound shipping exception. Choose the owner for 5 steps. The pass rule is all 5 correct.

::: check
**Checkpoint.** Choose the owner for each of the 5 steps.

**Answer.**

| Step (short form) | Correct owner | Why |
|---|---|---|
| Read the carrier's free-text exception note | Claude | Reading free text is language work. |
| Decide if the shipment qualifies for an automatic refund under the published policy | Existing System | A fixed rule the partner already owns. Not a language task. |
| Look up the customer's contract tier | Existing System | Live state in a system of record. |
| Draft the customer notification | Claude | Drafting is language work. |
| Issue the refund | Human | Money moves. It is hard to reverse. Source says put high-stakes actions behind a human gate. |

**Why (summary).** Claude reads and drafts. Systems hold rules and live data. Humans own the high-stakes, hard-to-reverse action.
:::

The feedback on a miss says the errors cluster on eligibility and the tier lookup. Both look like language tasks but are not.

```mermaid
flowchart LR
  A[Exception note] --> B[Claude reads]
  B --> C[Existing system checks rule and tier]
  C --> D[Claude drafts notice]
  D --> E[Human issues refund]
```

**Summary.**
- Pass rule: all five owners must match.
- Pattern: language steps go to Claude. Rule and data steps go to systems. High-stakes steps go to humans.

## Wrap-up

### S07 · Module quiz

::: doll
**Layer 1. The idea.** The module quiz tests five scenarios across the three topics.

**Layer 2. Why.** It checks whether you can pick the principle behind each case, not just recall a term.

**Layer 3. How.** You need 4 of 5 correct to pass. On a fail, only your own wrong picks are marked. The correct answers stay hidden until you pass.

**Layer 4. Exam edge.** Find the principle first. Then pick the option that follows it. The feedback names the principle.
:::

Five checkpoint questions. Each answer gives the question in short form, the correct answer, and why.

::: check
**Question 1. Team setup.** Adoption is uneven across four departments. Best next move?

**Answer.** B. Enable a champion in each department first. Prove the workflow. Then seed adoption in batches.

**Why.** The champion-and-batch rollout turns access into adoption. The top wrong option is D, giving the strongest model to everyone. It also ignores the spend posture that team setup should bound.
:::

::: check
**Question 2. Skills distribution.** A procedure must run identically in every department. It must be revocable from one place. How should it be distributed?

**Answer.** B. Bundle it in an organization-managed plugin distributed to all departments, with group or org targeting, version-controlled updates, and rollback.

**Why.** Two factors govern: identical use and central control. A plugin gives targeting, versioned updates, and rollback. The top wrong option is an org-provisioned Skill. It reaches everyone but has no versioning or rollback path.
:::

::: check
**Question 3. Developer workflows.** A team ships AI code faster. A security issue slips through. What was most likely missing?

**Answer.** C. A verification checklist that AI code must pass before production, including a security dimension.

**Why.** Diligence turns trust by default into a repeatable gate. The top wrong option is B, a linter. A linter catches known patterns. It does not require the author to understand and account for the code. The human-understanding check was missing.
:::

::: check
**Question 4. Judgment.** In review, the developer cannot explain why the AI change handles an input a certain way. The tests pass. What should happen?

**Answer.** B. Hold it until the author can explain the behavior and its rationale.

**Why.** Green tests are not understanding. The human-understanding gate stops judgment erosion from reaching production. The top wrong option is A, merge it because the tests are green.
:::

::: check
**Question 5. Operational support.** Output quality on a live deployment degraded over two months. No code changed. Where does the Architect look first?

**Answer.** B. A model or prompt change, or retrieval drift as the corpus grew.

**Why.** Gradual drift with no code change points to a model or prompt change, or to retrieval drift. The top wrong option is A, a bigger model tier. A stronger model does not fix a retrieval index that drifted. Options C and D also miss the cause, per the source feedback.
:::

::: trap
**Watch out.** The strongest option sounds best. The right idea: match the option to the principle, such as spend posture, governance, or the human-understanding check.
:::

### GLOSSARY · Glossary

::: doll
**Layer 1. The idea.** Seven key terms used in this module.

**Layer 2. Why.** These terms repeat across the screens. Each one names an idea you must recall in the exam.

**Layer 3. How.** Read the table. Each term has one plain meaning.

**Layer 4. Exam edge.** Not in source.
:::

| Term | Plain meaning |
|---|---|
| Champion-per-department rollout | One champion per team proves the workflow first. Then adoption spreads in batches. |
| Escalation path | Who handles what, and when an issue leaves the team. |
| Runbook | Captured symptom-to-cause-to-action paths. The team resolves recurring issues with them. |
| Shared configuration | One team baseline, such as a project CLAUDE.md, agreed tools, and permission posture. |
| Skills distribution | Four mechanisms for getting a Skill to the right people. Each has its own access, versioning, and rollback. |
| Spend posture | Model defaults, allowlists, effort guidance, and spend, rate, and per-user caps. |
| Verification checklist | Correctness, security, maintainability, and human-understanding checks before production. |

### S08 · Recap: four things that hold

::: doll
**Layer 1. The idea.** Four ideas hold across the whole module.

**Layer 2. Why.** They tie setup, adoption, diligence, and support together.

**Layer 3. How.** Each idea has one short rule:

1. Setup: a shared baseline, a distribution approach, and guardrails.
2. Adoption: champions prove the workflow. Batches spread it.
3. Diligence: the author must explain what shipped.
4. Support: link symptoms to causes. Leave runbooks and escalation paths.

**Layer 4. Exam edge.** Each idea maps to one topic. Match the scenario to the idea first.
:::

```mermaid
mindmap
  Recap
    Setup is shared configuration
    Adoption through champions and batches
    Diligence through verification
    Support is translation and self-sufficiency
```

::: key
**Remember.** Setup, adoption, diligence, support. Each one is a topic in this module.
:::

**Sources listed on this screen.**

- Anthropic Skilljar, Building with the Claude API.
- Claude Code configuration docs (code.claude.com).
- Claude Code Skills and organization Skills provisioning docs.
- Organization plugin management (support.code.com).

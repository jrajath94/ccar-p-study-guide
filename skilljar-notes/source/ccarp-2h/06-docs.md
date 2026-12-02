## Docs facts the practice exams test most

::: meta
Source: the CCAR-P gap closer, built from official Anthropic pages read December 1, 2026. The evals page is cited by 185 of the 678 uploaded practice items. That is the most of any page.
:::

### Workflow or agent

| Term | Meaning |
|---|---|
| Workflow | LLMs and tools run through code paths you define before the run. |
| Agent | The LLM directs its own process and tool use. |
| Start point | The simplest solution. One LLM call with retrieval and in-context examples is often enough. |

```mermaid
flowchart TD
  Q[New task] --> S{One call with retrieval enough}
  S -->|Yes| ONE[Single call]
  S -->|No| P{Subtasks known before the run}
  P -->|Yes| WF[Workflow such as chain or parallel]
  P -->|No| OW[Orchestrator workers]
  WF --> E{Clear criteria and refining helps}
  E -->|Yes| EO[Evaluator optimizer]
```

- If subtasks are not known before the run, then pick orchestrator-workers, not parallelization.
- Parallelization has two variants: sectioning and voting.
- Screen the query in one call and answer in another. This tends to perform better than one call that does both.
- Three agent principles: keep it simple, show the planning steps, invest in tool docs and tests.
- Make tools hard to misuse. Anthropic required absolute file paths, and tool errors stopped.

::: trap
**Watch out.** A framework or multi-agent design for a task one call can solve. Also: more autonomy for a customer-facing flow with irreversible actions.
:::

### Evals

- Success criteria are Specific, Measurable, Achievable, Relevant. Docs example: F1 of at least 0.85 on a held-out set of 10,000 posts, a 5% gain over baseline.
- Three design rules: be task-specific, automate when possible, prefer volume over quality.

| Grader | Strength | Limit |
|---|---|---|
| Code | Fastest, most reliable, scales | No nuance |
| LLM | Fast, flexible, complex judgment | Test reliability first, calibrate with humans |
| Human | Most flexible, high quality | Slow and expensive. Avoid if possible |

- LLM grader tips: detailed rubric, empirical output (correct or incorrect, or 1 to 5), thinking on, an "Unknown" way out, one isolated grader per dimension.
- Agent evals: grade the outcome, not only the transcript. Start with 20 to 50 tasks from real failures. Isolate each trial in a clean environment.
- 0% pass@100 on a frontier model usually means a broken task or grader.
- Capability eval starts at a low pass rate. Regression eval sits near 100%. A saturated capability eval moves to the regression suite.

### pass@k and pass^k

| Metric | Meaning | Use when | At 75% per trial, k = 3 |
|---|---|---|---|
| pass@k | At least one of k trials succeeds | One success is enough | Rises with k |
| pass^k | All k trials succeed | Customer-facing, must be the same every time | 0.75 x 0.75 x 0.75 = about 42% |

### Eval statistics

- Report the standard error of the mean (SEM). 95% interval = mean plus or minus 1.96 x SEM.
- Cluster standard errors when questions come in groups. Clustered errors can be more than 3x the naive errors.
- Compare two models with a paired-difference test on the same questions.
- A format change such as (A) to (1) can shift multiple-choice accuracy by about 5%.

### Retrieval and injection

- Add BM25 next to embeddings when queries hold exact IDs, such as an error code.
- Contextual retrieval cut failed retrievals by 35%, 49%, and 67% in its three setups. Below about 200K tokens of knowledge, skip RAG and put it all in the prompt.
- A chunk that lost its context is a retrieval problem. A bigger model does not fix it.
- Claude treats tool_result text as untrusted. Put your own instructions in the user turn after the tool_result.
- Third-party text never goes in the system prompt.
- A screen model that returns stop_reason "refusal" counts as a harmful or injection verdict.
- Use the manual tool loop, not the SDK tool runner, when a person must approve a tool call first.

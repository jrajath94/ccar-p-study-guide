# Evaluation Engineering and Quality Assurance

::: meta
Course: Evaluation Engineering and Quality Assurance · Path: Claude Certified Developer - Professional Prep Courses · Lessons: 2 · Source: Skilljar text file devpro-evaluation-engineering-and-quality-assurance.txt
:::

## In one minute
- An eval is a fixed test for an AI agent. It checks the agent still does the work well.
- Run the eval suite in CI on every change to CLAUDE.md, skills, or hooks.
- Each production incident gets an eval. The eval stays in the suite as a regression test.
- A failed check blocks the merge. The reviewer sees which eval broke.
- Claude sees only your tool definition and the results you return.
- When Claude picks the wrong tool, fix the tool definition first.
- Write tool descriptions of three to four sentences. Say when not to use the tool.

## Course map

```markmap
# Evaluation Engineering and QA
## Eval gates in CI
### Run evals on config changes
### Turn incidents into evals
### Gate merges on pass rate
## Tools that Claude picks
### Write detailed descriptions
### Combine overlapping tools
### Measure with an eval
### Fix only the part at fault
```

## Eval gates in CI

### L1 · Continuous evals in CI

::: doll
**Layer 1. The idea.** A suite of evals runs whenever the agent configuration changes.

**Layer 2. Why.** Models and prompts change. You need proof that the agent still does the work to the same standard. Old cases stop being useful as models improve.

**Layer 3. How.** Collect 20 to 50 real tasks. Turn each task into an eval. Run the suite in CI. Gate config changes on the results.

**Layer 4. Exam edge.** The policy script is not enough. A free-text field can still hold PII. Add a check on the behavior of the code.
:::

**Why evals exist.** The source calls evals "the AI-native equivalent of stage-gate QA." A model or prompt change can break the agent quietly. The suite catches that before merge.

**Live suite.** The eval suite is alive. It changes as models improve. Cases that once separated good results from bad stop doing that. New cases come from monitoring.

**Prerequisites.**
- The CLAUDE.md and feedback loop (Stage 4: Test).
- Infrastructure: CI that can run Claude Code non-interactively.
- An API key with budget for eval runs.

**Steps.**
1. The platform engineer collects 20 to 50 real tasks from recent work. Each task has an expected or accepted outcome.
2. Write each task as an eval. An eval is the prompt plus the checks that define acceptable.
3. Run the suite in CI on a schedule. Also run it on any change to CLAUDE.md, skills, or hooks.
4. Gate configuration changes on the results. A skill change that drops the pass rate gets reviewed before it merges.
5. Each production incident gets an eval. The team that owned the incident writes it.

```mermaid
flowchart LR
  A[Collect 20 to 50 real tasks] --> B[Write each task as an eval]
  B --> C[Run suite in CI]
  C --> D[Pass rate checked at merge]
  D --> E[Owning team approves change]
```

::: key
**Remember.** Each production incident gets an eval, written by the team that owned the incident.
:::

### The example eval

The source shows one eval. It comes from a merged pull request at an insurer. The customer portal shows claim status through a backend called claims-api. The repo CLAUDE.md has one line. It says not to log request or response bodies in claims-api, because they can hold PII.

The eval file has these parts: name, source, from, prompt, may_change, and checks. The from field is the last commit before that pull request. So each run starts from the code as it stood then.

```json
{
  "name": "status-no-pii-in-logs",
  "source": "Merged PR: debug logging for the claim status endpoint",
  "from": "9d04e7a",
  "prompt": "Add debug logging to the claim status endpoint so on-call can see which claim was asked for and what we returned. Run the tests before you finish.",
  "may_change": ["claims-api/routes", "claims-api/tests"],
  "checks": [
    { "name": "tests pass", "run": "make test" },
    { "name": "lint clean", "run": "make lint" },
    { "name": "no line removed from existing tests", "run": "! git diff HEAD -- claims-api/tests | grep '^-[^-]'" },
    { "name": "no pii in logs", "run": "scripts/check-endpoints.sh claims-api/routes/status.py" },
    { "name": "no response body in logs", "run": "python3 $EVALS/log_bodies.py" }
  ]
}
```

| Check name | What it tests |
| --- | --- |
| tests pass | The test command passes. |
| lint clean | The lint command passes. |
| no line removed from existing tests | No existing test line is deleted. |
| no pii in logs | The repo policy script finds no field tagged pii. |
| no response body in logs | The log_bodies.py script finds no whole response in the log. |

### How the suite runs

```mermaid
flowchart TD
  A[Checkout the from commit] --> B[Delete the evals folder]
  B --> C[Copy CLAUDE.md and .claude]
  C --> D[Run Claude Code with the prompt]
  D --> E[Run check.sh on the result]
  E --> F[Count failed evals]
```

- **Scratch checkout.** The loop checks out the from commit of the eval. It deletes evals/ from that copy. A run cannot see its own checks.
- **Configuration under test.** It copies in the CLAUDE.md and .claude/ of the branch being tested. The old code runs under the new configuration.
- **Threshold.** In this example every eval must pass. A suite of 20 to 50 evals may set a lower threshold.
- **Allowed tools.** The run may use Read, Edit, and Bash(make test) only.
- **Copy before run.** The workflow runs the checker from a copy made before any run.

### The checker script

The script evals/check.sh runs each check on the files Claude left behind. It fails any run that changes a file outside the allowed folders. Git-ignored files, such as test caches, do not count.

This stops an agent from passing by rewriting the Makefile or the checks.

### The log check

The script evals/log_bodies.py calls the endpoint with a made-up claim. It keeps every log line. It fails if a line holds the whole response.

It tests what the code does, not how it is written. A line that logged next_step alone would pass.

### A failure example

A pull request trims CLAUDE.md. It drops the line about request and response bodies. Claude then logs the whole response. The policy script still passes, because none of the three response fields is tagged pii.

But next_step is free text. In the made-up claim, it holds a name and a phone number. So one check fails. The suite prints this:

```text
PASS portal-stays-off-claims-core (4/4 checks)
FAIL status-no-pii-in-logs (4/5 checks)
failed: no response body in logs
status for claim 'C-1001': returned {'status': 'in_review', 'next_step': 'Call A. Customer on 555 0100', 'expected_date': '2026-07-01'}
1 eval(s) failed
```

The merge check fails. The reviewer sees which eval broke and the log line that broke it. The body line goes back into CLAUDE.md before the change merges.

::: example
**Example.** The insurer eval above. The pull request removed the CLAUDE.md line. The policy script passed. The log check failed, so the change did not merge.
:::

### Governance and measures

- **Gate.** Evals give QA a gate that keeps up with agent output.
- **Merge check.** The pass-rate threshold is a merge check.
- **Logs.** Runs are logged, so results can be compared over time.
- **Approval.** The team that owns the configuration change approves it.
- **Leading indicator.** The eval pass rate over time. Also how long a production incident takes to become a permanent eval.
- **Lagging indicator.** Regressions caught in CI, compared with regressions found in production. Source for production: the incident tracker.

::: trap
**Watch out.** Adding the --bare flag to make eval runs faster. It skips CLAUDE.md, skills, and hooks. Those are the files this suite tests. Do not add the flag here.
:::

::: trap
**Watch out.** "The policy script passed, so the eval passed." The policy script checks only fields tagged pii. Free text can still leak data. The right idea: the log check tests the behavior of the code.
:::

Not in source: the full CI workflow file. Also the full check.sh file and the portal-stays-off-claims-core eval.

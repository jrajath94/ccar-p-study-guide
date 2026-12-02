# Evaluation Engineering and Quality Assurance cheatsheet

```markmap
# Evaluation Engineering and QA
## Eval gates in CI
### Run suite on config changes
### Each incident becomes an eval
### Gate merges on pass rate
## Tools that Claude picks
### Check the tool definition first
### Write detailed descriptions
### Combine overlapping tools
### Measure with an eval
```

## Eval gates in CI (L1)

| Concept | What to pick or do | Trap |
| --- | --- | --- |
| Eval suite | 20 to 50 real tasks. Each has a prompt and checks. | Keeping the suite fixed as models improve |
| When to run | On a schedule, and on any change to CLAUDE.md, skills, or hooks | Running only on code changes |
| Production incident | The owning team writes an eval. It stays as a regression test. | Fixing the bug with no eval |
| Config change | Gate it on the results. Review a drop in pass rate. | Merging a skill that drops the pass rate |
| Log check | log_bodies.py tests what the code logs | Checking how a variable is named |
| Policy check | scripts/check-endpoints.sh looks for fields tagged pii | Trusting it for free text |
| Runner flag | Do not add --bare | Adding it for speed |
| Threshold | Every eval passes in the example | Assuming a lower threshold is always fine |
| Checker | check.sh fails any change outside the allowed files | Letting the agent rewrite the Makefile |

## Tools that Claude picks (L2)

| Concept | What to pick or do | Trap |
| --- | --- | --- |
| First check | Look at the tool definition | Blaming your tool code |
| Description | At least three to four sentences. Say when not to use it. | A one-line description |
| Overlap | Combine into one tool with parameters | Six thin tools |
| Distinct jobs | Keep them as separate tools | Merging tools that do different jobs |
| Input examples | Each must be valid against input_schema | Loose examples, which cause a 400 error |
| Fix | Change only the part at fault, then rerun the eval | Changing several parts at once |
| Wrong format | Change the schema and the examples | Fixing it only in the description |

## Decision rules

1. If CLAUDE.md changes, then run the eval suite before the change merges.
2. If a skill change drops the pass rate, then review it before it merges.
3. If a production incident happens, then the owning team writes an eval for it.
4. If you build the eval runner, then do not add the --bare flag.
5. If a free-text field may hold PII, then add a check on the logs.
6. If a check fails, then the reviewer sees the eval name and the failing line.
7. If the suite has 20 to 50 evals, then a lower threshold may apply.
8. If Claude calls the wrong tool, then check the tool description first.
9. If Claude passes the wrong format, then fix the schema and add input_examples.
10. If two tools do nearly the same job, then combine them into one tool.
11. If two tools do different jobs, then keep them separate.
12. If a description is one line, then rewrite it with at least three to four sentences.
13. If a description has no when not to use, then add that line.
14. If the user gives a partial job number, then normalize it to MEG-YYYY-NNNN first.
15. If a question needs only some facts, then pass the fields parameter.
16. If you fix one failure, then change only the part at fault.
17. If you change a tool, then rerun the eval and compare the score.
18. If an input example is invalid, then the API returns a 400 error. Fix the example.
19. If you need results over time, then log every eval run.
20. If a config change is proposed, then the team that owns it approves it.
21. If the model is newer than the demo, then results may differ.

## Checkpoint answers

| Screen | Question in 10 words | Answer |
| --- | --- | --- |
| All | No checkpoint or quiz items in source | Not in source |

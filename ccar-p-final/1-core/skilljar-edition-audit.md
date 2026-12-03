# CCAR-P Skilljar edition: coverage audit

Reader: Rajju. Use: confirm that the curriculum and the cheatsheet each stand alone for the CCAR-P exam. Built December 2, 2026.

## Result

| Check | Curriculum | Cheatsheet |
|---|---|---|
| Docs units (42) and components (110) | 42 and 110, unchanged | All units, unchanged |
| Exam guide v1.1 objectives (38) | Topic index | Coverage check 1, page numbers updated |
| Skilljar facts added (635, from 5 prep modules) | 635 of 635, part 11 of each unit | 635 of 635, pages 38 to 51 |
| Numbered module screens with an added fact | M1 32, M2 19, M3 20, M4 18, M5 8. All screens | Same |
| Corrections applied | 11 units have a red correction box, plus a fix table | Fix page (page 2) and 12 cited line changes |
| Decision flows changed | D2.1 (start on Sonnet), D5.3 (AND rule) | Review grid and model ladder |
| Em dash, en dash, semicolon in PDF text | 0 | 0 |
| Banned words in new text | 0 | 0 |
| PDF metadata | Author = "Author", other fields blank | Same |

## Corrections (Skilljar wins for the exam)

| Topic | Older text | Skilljar | Screen |
|---|---|---|---|
| Human review | Low confidence OR irreversible OR costly | Low confidence AND (irreversible or high cost) | M3 S15 |
| Post-action audit | Reversible, high cost: review after | Only reversible, lower-cost decisions | M3 S13 |
| Start model | Most workloads start on Opus | Default start is Sonnet. Opus only on an eval gap | M1 S21, S32 |
| Circuit breaker | Not in source | Trips on an error-rate threshold, fails fast in a cooldown | M2 S05 |
| Skills paths | .claude/skills/ or managed files | Server-managed settings are not a Skills path | M5 S02 |
| Foundry processor | Anthropic | Depends on the hosting form | M1 S28, M4 S14 |
| Pattern names | Not in source | Augmented LLM, workflow, agent | M1 S11 |
| budget_tokens | 400 on Haiku 5.5 | Deprecated on 4.6, removed on Sonnet 5 (400) | M1 S21 |
| Model labels | Sonnet 5.5, Fable 5.1 | Course text: Sonnet 5, Fable 5. Pick by tier | M1 S21 |
| Cache read rate | 0.05x on one model | 10% is only an example | M2 S05 |
| Injection | Claude resists injection | Screen retrieved content, gate tools in code | M3 S07 |

The docs facts in the units stay as written, with their citations. Each correction box says which line to use on the exam.

## Method

1. Read every screen of the 5 Skilljar prep modules (December 2, 2026).
2. Compare each screen with the older sheet. Keep only facts that the older sheet does not state (635 facts).
3. Map each fact to one unit with a keyword score and a module-to-domain rule. Check each screen group by hand.
4. Render the curriculum from the 42 unit files with the new part 11 and the correction boxes.
5. Patch the cheatsheet HTML. Add the fix page and the Skilljar pages. Renumber coverage check 1.
6. Check that each of the 635 facts and each correction is in the HTML of both files.

## Limits

- The Skilljar quiz questions load live, so the quiz items are not in the source. Answer keys that show on a screen are in the facts.
- About 4 lessons are video only. Their content is Not in source.
- Haiku drafted the fact lines. Numbers were checked against the source text. Prose was spot-checked.
- The unit-to-fact map is a best fit. The coverage index at the end of the curriculum lists each screen and its unit.
- The Mac upload at skilljar-notes/final/ccar-p/ is a separate edition. It states exam guide v1.0, July 2026. This edition uses guide v1.1.
- Clear file metadata locally before you share a file.

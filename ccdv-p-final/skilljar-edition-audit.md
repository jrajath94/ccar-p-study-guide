# CCDV-P Skilljar edition: coverage audit

Reader: Rajju. Use: confirm that the full cheatsheet and the 2-hour revision each hold every Skilljar CCDV-P fact. Built December 3, 2026.

## Result

| Check | Full cheatsheet | 2-hour revision |
|---|---|---|
| Pages | 54 half-letter (27 sheets 2-up) | 57 Letter |
| Skilljar facts (3,174, from 46 lessons and 8 course tables) | 3,174 of 3,174 | 3,174 of 3,174 |
| Facts stated in the units | 2,358 | 2,545 |
| Facts added on the Skilljar pages | 816 (pages "Skilljar facts" per domain) | 629 (block "Skilljar lesson facts" per domain) |
| Fix page (sources differ) | 9 rows, page 2 | 9 rows, page 2 |
| Skilljar numbers and names | Every row of the 8 course tables | Same |
| Skilljar decision rules | All rules, by domain | All rules, in each domain |
| Skilljar self-test | 137 items, by domain | Same |
| Mermaid diagrams | 13 in the domains, 2 on the fix page | 15 in the text, 2 on the fix page |
| Exam guide objectives (25) | Coverage check 1 | Coverage check 1 |
| Em dash, en dash, semicolon, contractions | 0 | 0 |
| PDF metadata | Author = "Author", other fields blank | Same |

## Fix page rows

| Topic | Skilljar says | Lesson |
|---|---|---|
| Model names | claude-fable-5-1, claude-opus-5-5, claude-sonnet-5, claude-haiku-4-5. Pick by tier | C8 L1 |
| Top tier | Fable sits above Opus and costs more | C8 L1 |
| Start model | Start with Haiku on a 20 or 30 example eval. Step up when quality fails | C8 L1 |
| Default effort | High is the default in the Opus 5 thinking table. Start at the default, one level at a time | C8 L2, L3 |
| Cache read price | A tenth of the input price on Sonnet 5 | C8 L4 |
| Minimum cache prefix | 1,024 tokens on Sonnet 5, no error when shorter | C8 L4 |
| Thinking budget | Opus 5: adaptive, no budget, effort inside output_config | C8 L3 |
| Built-in subagents | Several. The course lists General purpose, Explore, Plan | C2 L1 |
| Hook exit code 1 | Only exit 2 blocks. Exit 1 is non-blocking | C5 L1, L2 |

## Method

1. Split the Skilljar lesson notes (`skilljar-study-notes/source/devpro-*/part-*.md`) into single statements: each sentence, bullet, and table row. Skip widgets, questions, and "Not in source" lines (`src/atomic/atoms.py`).
2. Mark a fact as stated when 80% of its key words, and all its numbers, names, and code tokens, are in the document text.
3. Put each fact that is not stated on the Skilljar pages, by course and lesson, in the words of the notes (`src/skfacts.py`).
4. Run the check again on the final HTML. Result: 3,174 of 3,174 in both files.

## Limits

- No official CCDV-P practice bank is in the source. The rules pages use the Skilljar decision rules and self-tests. The 33 practice items are self-written.
- The word match is a best fit. A fact can count as stated when the words are present in another place.
- Skilljar quiz items that load live and video-only content are Not in source.
- Clear file metadata locally before you share a file.

# CCDV-P final package

Study material for the Claude Certified Developer, Professional exam. Sources: exam guide v1.0, the 8 Skilljar developer courses (46 lessons), and the Claude docs read December 2, 2026.

## Start here

| Need | Open |
|---|---|
| One 2-hour revision, Skilljar edition: fix page, time plan, diagrams, every unit, all 3,174 Skilljar facts, decision rules, self-test, traps, recall | `ccdvp-2hour-revision.pdf` (57 Letter pages) |
| Learn every topic from first principles, 10 parts per topic | `ccdvp-curriculum-2up.pdf` (A4, 57 sheets) or `ccdvp-curriculum.pdf` (114 A5 pages) |
| Full cheatsheet, Skilljar edition: fix page, Skilljar numbers, diagrams, rules and self-test per domain, all 3,174 Skilljar facts | `ccdvp-full-cheatsheet-2up-letter.pdf` (27 sheets) or `-2up-a4.pdf` |
| Proof that every Skilljar fact is in both files | `skilljar-edition-audit.md` |
| Deep study with layered explanations and 33 practice items | `ccdvp-deep-guide.pdf` (79 pages) |
| Last pass before the exam | `ccdvp-cheatsheet.pdf` (2 pages, Letter) or `ccdvp-cheatsheet-a4.pdf` |
| Older 2-hour set plus exam guide addendum (replaced by `ccdvp-2hour-revision.pdf`) | `devpro-2hour-v2.pdf` (47 + 13 pages) |
| Same content in a browser | the `.html` files |

## Source tags

| Tag | Meaning |
|---|---|
| Skilljar | Skilljar course text |
| Docs | Claude docs |
| Guide | Exam guide |
| General | Standard engineering knowledge, not in the Anthropic sources |
| Not in source | No source holds this value |

## Audit, December 2, 2026

- 25 of 25 exam guide objectives map to a unit in each of the curriculum, the full cheatsheet, and the deep guide.
- 229 numbers-and-names items from the 8 course notes were checked. 26 were flagged as thin. The real gaps among them are now in the deep guide and the full cheatsheet, in a "Lesson details" block per domain.
- The 2-hour set covered only the Skilljar courses. The addendum adds exam guide topics: failure classes, SDK retries, refusals, rate limits, batch, RAG, SLOs, cohorts, judge calibration, online quality, OWASP, NIST, WIF, cascades, tool search, and context editing.

## Rebuild

1. Install `pypdf` and `pypdfium2` for Python and `playwright` for Node.
2. Go to `src/`.
3. Run `python3 build.py OUTDIR ../fonts`, `python3 fullbuild.py OUTDIR ../fonts`, and `python3 curbuild.py OUTDIR ../fonts`.
4. For the 2-hour addendum, run `python3 twohour_add.py OUTDIR ../fonts PATH/TO/devpro-2hour.pdf`.
5. For the Skilljar edition cheatsheet, run `python3 fullbuild2.py OUTDIR ../fonts PATH/TO/devpro-2hour.html twodiag-svg.json`. Set `SKILLJAR_SRC` to `skilljar-study-notes/source`.
6. For the 2-hour revision, render the diagrams with `node mmrender.js in.json out.json PATH/TO/mermaid.min.js fonts.css` (input from `twodiag.py`), or use the stored `twodiag-svg.json`. Then run `python3 twohour_build.py OUTDIR ../fonts PATH/TO/devpro-2hour.html twodiag-svg.json`.

The fonts are Plus Jakarta Sans and JetBrains Mono (SIL Open Font License), from the Fontsource packages.

## Limits

- Practice items and stem patterns are self-written. They are not exam items.
- Model names and prices change. Check the docs before the exam.
- Clear file metadata locally before you share a file.

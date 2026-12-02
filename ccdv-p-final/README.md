# CCDV-P final package

Study material for the Claude Certified Developer, Professional exam. The source is the exam guide v1.0, the Skilljar developer path notes, and the Claude docs.

## Start here

| Need | Open |
|---|---|
| Deep study, first principles, all 25 objectives | `ccdvp-deep-guide.pdf` (77 pages) |
| Last pass before the exam, US Letter | `ccdvp-cheatsheet.pdf` (2 pages, landscape) |
| Last pass before the exam, A4 | `ccdvp-cheatsheet-a4.pdf` (2 pages, landscape) |
| Same content in a browser | `ccdvp-deep-guide.html`, `ccdvp-cheatsheet.html` |

## Source tags in the guide

| Tag | Meaning |
|---|---|
| S | Skilljar course notes |
| D | Claude docs |
| X | Exam guide |
| G | General engineering knowledge, not in the Anthropic sources |
| N | Not in source |

## Rebuild

1. Install `pypdf` for Python and `playwright` for Node.
2. Go to `src/`.
3. Run `python3 build.py OUTDIR ../fonts`.

The fonts are Plus Jakarta Sans and JetBrains Mono (SIL Open Font License), from the Fontsource packages.

## Limits

- The 33 practice items are self-written. They are not real exam items.
- Model names and prices change. Check the docs before the exam.
- Clear file metadata locally before you share a file.

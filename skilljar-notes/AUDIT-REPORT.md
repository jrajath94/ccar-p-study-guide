# Audit Report. Phase 3 and 4, 2026-12-02

## Completeness audit

- Course home check: 29 of 29 Academy courses in coverage_manifest.json have a notes page or a combined page home. Result: PASS.
- Method: script read notes_file per course and test file existence on disk.
- Combined homes: AI Fluency family page holds courses 13 and 16 to 24, plus a part for course 14. Cloud platforms page holds courses 28 and 29. Course 14 also has a standalone page built in Phase 3.

## Link and structure audit

- HTML files checked: 60 (source tree plus final bundle copies).
- Broken local refs (href and src): 0. Result: PASS.
- Pre tag balance: PASS on all files. Files with a Mermaid CSS rule but no Mermaid block: cheat sheets and the index. Those pages hold no diagram by design. No fault.
- Mermaid blocks per course page: 4 to 10 blocks on each course page. FDE full course: 1 block plus SVG and table visuals from Phase 2.

## STE prose audit

- Method: strip style blocks, Mermaid blocks, and tags. Lint prose text only with ste_check.py. Raw HTML lint flags CSS semicolons on all pages, Phase 2 pages too, so raw lint is not a prose measure.
- Result: 0 hard fails on all 27 source pages (19 course pages plus index, 3 revision pages, 3 cheat sheets, FDE full course). One hard fail found in the run (a verb form in deploying-claude-enterprise.html) was fixed and re-run at 0.
- Warnings stand (noun cluster and review class). No hard fail stands.

## Print audit

- Render route: Playwright with Chromium 1148 on disk, Letter, 0.5 in margins, print background on.
- ccar-p-2hour-revision.pdf: 12 pages. ccdv-p-2hour-revision.pdf: 10 pages. fde-2hour-revision.pdf: 5 pages. fde-full-course.pdf: 14 pages.
- Cheat sheets: each HTML renders to 1 portrait page. 2-up PDFs place that page twice side by side on one landscape Letter sheet, built with pypdf. One sheet per track.
- Meta Chromium at /opt/meta-chromium/chrome did not launch for direct print (WebGL domain policy error). The Playwright Chromium route was used. No PDF is a fake: each PDF came from a real render in this run.
- Visual page by page render check of PDFs: NOT RUN in this run. Page counts and file existence are verified. Diagram clip check at print size stays open.

## Honesty audit

- No page claims lesson body text. PENDING-EXTRACTION, DEPTH-PENDING, and PARTNER-TEXT-PENDING marks stand on pages and in the manifest.
- No quiz was taken or built in Phase 3 and 4.

# Skilljar course notes

Notes, cheatsheets, and 2-hour revision sets built from the Skilljar courses on December 2, 2026.

| Folder | Content |
|---|---|
| `2-hour/` | CCAR-P, Developer Professional, and FDE 2-hour revision sets |
| `ccarp-courses/` | CCAR-P prep modules M1 to M5: notes and cheatsheet each, plus the list of Skilljar facts missing from the old CCAR-P sheet |
| `devpro-courses/` | Developer Professional prep path: 8 courses, 46 lessons |
| `fde-courses/` | Forward Deployed Engineer path: 10 courses |
| `source/` | Markdown sources |
| `build/` | Build kit: pandoc, Playwright, mermaid, markmap |

Fonts: Plus Jakarta Sans and JetBrains Mono (SIL Open Font License). Clear file metadata locally before you share a file.

Rebuild one course: `cd build && npm i && ./buildset.sh <source-folder> "<Title>"` with the notes in `notes/`.

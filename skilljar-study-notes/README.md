# Skilljar course notes

Notes, cheatsheets, and 2-hour revision sets built from the Skilljar courses on December 2, 2026.

| Folder | Content |
|---|---|
| `2-hour/` | CCAR-P, Developer Professional, and FDE 2-hour revision sets. CCAR-P rebuilt December 3, 2026 to match the Skilljar edition, with a numbers page and the top practice rules |
| `practice-lessons/` | CCAR-P revision notes from 1,349 practice questions: 1,954 lessons merged into 980 atomic rules. `source/` holds the rules and the renderer |
| `archive/` | Earlier versions, kept for reference |
| `ccarp-courses/` | CCAR-P prep modules M1 to M5: notes and cheatsheet each, plus the list of Skilljar facts missing from the old CCAR-P sheet |
| `devpro-courses/` | Developer Professional prep path: 8 courses, 46 lessons |
| `fde-courses/` | Forward Deployed Engineer path: 10 courses |
| `source/` | Markdown sources |
| `build/` | Build kit: pandoc, Playwright, mermaid, markmap |

Fonts: Plus Jakarta Sans and JetBrains Mono (SIL Open Font License). Clear file metadata locally before you share a file.

Rebuild one course: `cd build && npm i && ./buildset.sh <source-folder> "<Title>"` with the notes in `notes/`.

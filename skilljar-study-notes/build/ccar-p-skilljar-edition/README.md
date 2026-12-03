# Build kit: CCAR-P Skilljar edition

1. Copy archive/package-v3/source to a work folder and set CCAR_WORK to it.
2. Replace build/render.py and build/build_all.py with the copies here. Add skilljar_ed.py.
3. Replace units/D2.1.json and units/D5.3.json with the copies here.
4. Run parse.py, then mapf.py, to make facts.json from the gap notes.
5. Run build_all.py OUTDIR curriculum.
6. Run patch.py next to the December 1 cheatsheet.html (archive/ccar-p-cheatsheet-2026-12-01). Then run twoup.py cheatsheet.pdf cheatsheet.
7. Run audit.py.

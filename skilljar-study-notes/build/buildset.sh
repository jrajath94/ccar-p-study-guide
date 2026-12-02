#!/bin/bash
# buildset.sh dir "Title"
d=$1; t=$2
python3 build.py out/$d-notes "$t: course notes" notes/$d/part-*.md 
python3 build.py out/$d-cheatsheet "$t: cheatsheet" notes/$d/cheatsheet.md 

# Addendum for lesson-based courses (not SCORM)

- The source is one text file per course. Lessons start at "======== LESSON <path> | <title>".
- Replace "screen id" with "lesson". Every lesson must appear as a heading "### L<n> · <Lesson title>" in source order (L1, L2, ...).
- Video lessons: the text under the video is the transcript or summary. Treat it as the lesson content.
- Exercises: "[SCRIPT]" blocks and "{data-...}" markers hold the exercise data and answers. Give each exercise item with its answer and why.
- "Key takeaways" lists in the source must appear in a ::: key block for that lesson.
- Code samples: keep short code in ``` fences with the language (python, json, bash). Keep field names, tool type strings, model ids, and flags exactly.
- In the meta line, write "Lessons: <n>" in place of "Screens".

## Limits to state (do not guess)
- Course quiz lessons load their questions live. The questions are not in the source. Write the lesson heading and "Quiz questions: Not in source (they load live)."
- A lesson with only a video link and no text: write the heading and "Video only. Content: Not in source." plus any text that is present.

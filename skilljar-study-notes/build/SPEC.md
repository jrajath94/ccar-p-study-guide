# Writing spec for Skilljar course notes

## Reader
Rajju. Takes the exam tomorrow. Elementary English level. ADHD. Needs short blocks, clear labels, pictures.

## Hard rules (a file that breaks one is rejected)
1. Use ONLY facts in the source files. Do not add facts from memory. If a detail is missing, write "Not in source."
2. Keep every number, name, product label, setting path, and percentage exactly as the source writes it.
3. Cover EVERY screen. Each screen id (S01, S02, ...) must appear in a heading like `### S07 · Title`.
4. For every checkpoint, quiz, sort, drag, or scenario item: give the question in short form, the correct answer, and why. Find answers in the HTML data attributes (data-correct, data-answer, data-feedback) and in the `.js` file (arrays like S30_DATA, feedback strings). If you can not find the answer, write "Answer: Not in source."
5. Plain English. Short sentences (max 20 words). One idea per sentence. Common words.
6. Never write: an em dash, an en dash, a semicolon, a contraction (don't, it's, can't). Use a period or a comma.
7. Never use these words: delve, leverage, unlock, robust, seamless, nuanced, pivotal, landscape, realm, tapestry, underscore, harness, foster, groundbreaking, cutting-edge, game-changing, holistic, multifaceted, crucial, vital, comprehensive.
8. Do not write praise, filler, or closing summaries. No emoji.
9. Do not copy long paragraphs. Rewrite in simple words. A short quote of a defined term is fine.

## Teaching method: "Russian doll" (layers)
For each section, explain from the outside in:
- Layer 1, the one-line idea (what it is, in 15 words or less).
- Layer 2, why it exists (the problem it solves, from first principles).
- Layer 3, how it works (steps, parts, rules, numbers).
- Layer 4, the exam edge (traps, wrong-but-tempting choices, how to tell options apart).

## Markdown format (pandoc). Use exactly these blocks.

```
# <Course title>

::: meta
Course: <name> · Path: <path name> · Screens: <n> · Source: Skilljar SCORM file <file name>
:::

## In one minute
- 5 to 7 bullets. The core ideas.

## Course map
```markmap
# <Course short title>
## Section 1
### idea
### idea
## Section 2
...
```
(One markmap. Max 3 levels under the root. Max 6 words per node.)

## <Section name>

### S02 · <Screen title>

::: doll
**Layer 1. The idea.** ...

**Layer 2. Why.** ...

**Layer 3. How.** ...

**Layer 4. Exam edge.** ...
:::

Then normal text, bullet lists, and tables for any list of options, mechanisms, steps, numbers.

```mermaid
flowchart LR
  A[Short label] --> B[Short label]
```
(Use mermaid flowchart, sequenceDiagram, mindmap, quadrantChart, or stateDiagram-v2. Keep labels short. No special characters in labels except letters, numbers, spaces, and the period. Wrap a label with spaces in [ ] brackets. Do not use parentheses inside labels. Do not use quotes inside labels.)

::: trap
**Watch out.** The tempting wrong idea, and the right idea.
:::

::: key
**Remember.** One fact to memorize.
:::

::: example
**Example.** The worked example from the source, in short form.
:::

::: check
**Checkpoint.** Question in short form.

**Answer.** The correct option.

**Why.** One to three sentences. Also say why the top wrong option is wrong.
:::
```

Rules for visuals:
- At least one mermaid diagram per section (not per screen). A flowchart for each process. A mindmap or table for each list of 4 or more items.
- Every 2 by 2, matrix, or spectrum in the source becomes a mermaid quadrantChart or a table.

## End of each notes file
- `## Exam traps` . A table: Trap | Right idea | Screen.
- `## Numbers and names to memorize` . A table: Item | Value | Screen.
- `## Self-test` . 10 to 20 short recall questions. Put answers in a separate list below titled `### Answers`.

## Cheatsheet file
A second file. Title `# <Course> cheatsheet`. Max about 2 printed pages.
- One markmap of the whole course.
- One table per section: Concept | What to pick or do | Trap.
- A "Decision rules" list: "If <situation>, then <choice>." 10 to 25 rules.
- The checkpoint answers in a table: Screen | Question in 10 words | Answer.
Same hard rules apply.

## Tool definitions

### L2 · Creating tools that Claude picks

::: doll
**Layer 1. The idea.** When Claude picks the wrong tool, check the tool definition first.

**Layer 2. Why.** Claude never receives the function that runs your tool. It sees only the definition you send and the results you return.

**Layer 3. How.** A tool definition has four parts. Write a full description. Combine overlapping tools. Measure each change with an eval. Fix only the part at fault.

**Layer 4. Exam edge.** Each input example must be valid against input_schema. If not, the API returns a 400 error.
:::

**The video case.** The video follows Meridian, a fictional engineering consultancy. Meridian rewrote its tool definitions. It ran the same 30 test questions before and after. The demo was recorded in September 2026. It ran on Sonnet 5 (claude-sonnet-5). Results may differ on newer models.

**Three symptoms.** Say your tool loop works. Then one of these happens:
- Claude calls the wrong tool.
- It makes three tool calls for one fact.
- It passes 0142 where your code wants MEG-2026-0142.

**Where to look.** Claude decides whether to call a tool. It reads the user request and each tool description. So the definition is the first place to look.

### What Claude sees

| Part | What it is |
| --- | --- |
| name | The name Claude calls the tool by. |
| description | Plain text you write. Claude reads it. |
| input_schema | The parameters in JSON Schema. Each has a name, a type, and a description. The required list says which ones must be given. |
| input_examples | Optional. Shows a good input, such as a full job number. Each example must be valid against input_schema. |

The rewritten Meridian project tool used all four parts:

```json
{
  "name": "lookup_project_status",
  "description": "Returns current facts about a single Meridian …",
  "input_schema": {
    "type": "object",
    "properties": {
      "project_id": {
        "type": "string",
        "description": "Full Meridian job number in the format MEG-YYYY-NNNN, e.g. MEG-2026-0142."
      },
      "fields": {
        "type": "array",
        "items": {
          "type": "string",
          "enum": ["phase", "status", "lead", "hours", "deadline", "site", "client"]
        },
        "description": "Which fields to return. Omit to return everything."
      }
    },
    "required": ["project_id"]
  },
  "input_examples": [
    {"project_id": "MEG-2026-0142", "fields": ["phase", "status"]},
    {"project_id": "MEG-2025-0417", "fields": ["lead", "hours"]},
    {"project_id": "MEG-2024-0233"}
  ]
}
```

The description in the source is cut short after its first line. The full text is in the next part of this lesson.

### Write a detailed description

The description does the most work of the four parts. Aim for at least three to four sentences. Use more for a complex tool.

```mermaid
mindmap
  Good description
    What the tool does
    When to use it and when not
    What each parameter means
    What it does not return
```

The Meridian description covers all four:
- **What it does.** Returns facts about one project. The facts are phase, schedule status, lead, hours, deadline, site city, and client.
- **When to use it.** Only when the user asks about one project by name or job number.
- **Partial numbers.** For a partial number, such as the 0142 job, normalize it to MEG-YYYY-NNNN first.
- **Parameter.** Pass the fields parameter to fetch only what the question needs.
- **Not returned.** Permit or invoicing information. Use get_permit_status or get_billing_summary for those.

### Combine overlapping tools

The first Meridian set had six thin tools. Each had a one-line description. Four of them returned one project fact each. They overlapped, so Claude had to guess which one a question needed.

The fix: combine the four into one tool, lookup_project_status. Its fields parameter says which facts to return. The permit tool and the billing tool do different jobs, so they stay. Six tools become three.

### Measure the change with an eval

An eval is a fixed set of test questions with known right answers. The Meridian eval checks whether Claude calls the right tools. It has 30 questions, each labeled with the right tool calls. Meridian ran the 30 questions on claude-sonnet-5 with each set of tools.

| Set of tools | Number of tools | Score |
| --- | --- | --- |
| Thin | 6 | 14/30 (47%) |
| Consolidated | 3 | 26/30 (87%) |

```mermaid
flowchart LR
  A [Claude misuses a tool] --> B [Find the part at fault]
  B --> C [Change only that part]
  C --> D [Rerun the eval]
  D --> E [Compare the score]
```

### Fix only the part at fault

To fix one failure, find the part at fault. Change only that part. Then rerun the eval.

| What Claude does wrong | Part to change | What to do |
| --- | --- | --- |
| Calls the wrong tool, or more tools than the question needs | The description | Say what each tool does and when to use it. Combine tools that overlap. |
| Passes a value of the wrong type or format | The schema and the examples | Give the format in the description of that parameter. Add input_examples. |

Troubleshooting tool use lists more symptoms and fixes. Not in source: the contents of that page.

::: example
**Example.** Meridian changed six thin tools to three consolidated tools. The same model scored 14/30 (47%) with the thin set and 26/30 (87%) with the consolidated set.
:::

::: key
**Remember.** Write descriptions of at least three to four sentences. Say when not to use the tool.

**Key takeaways (from the source).**
- Write descriptions of at least three to four sentences, and say when not to use the tool.
- Combine overlapping tools into one tool with parameters.
- Measure changes with an eval.
- To fix one failure, change only the part at fault.
:::

::: trap
**Watch out.** "Claude runs my tool code, so it knows what the tool does." Wrong. Claude sees only the definition and the results. The right idea: improve the definition.
:::

::: trap
**Watch out.** "A one-line description is enough." Wrong. The thin Meridian tools had one-line descriptions. The right idea: write three to four sentences and say when not to use the tool.
:::

::: trap
**Watch out.** "Keep every overlapping tool and let Claude pick." Wrong. The right idea: combine overlapping tools into one tool with a parameter.
:::

::: trap
**Watch out.** "Change everything at once to fix a failure." Wrong. The right idea: change only the part at fault, then rerun the eval.
:::

::: trap
**Watch out.** "An input example can be loose." Wrong. Each example must be valid against input_schema, or the API returns a 400 error.
:::


Not in source: the Meridian permit and billing tool definitions. Also the 30 test questions and their labels. Also the other symptoms in the troubleshooting page. The source has no checkpoint or quiz items for this course.

## Exam traps

| Trap | Right idea | Screen |
| --- | --- | --- |
| Adding --bare to speed up eval runs | Do not add it. It skips CLAUDE.md, skills, and hooks, which the suite tests. | L1 |
| The policy script passed, so the eval passed | Free text can still hold PII. Use the log check on the code behavior. | L1 |
| Checking how Claude names a variable in logs | The log check tests what the code logs, not the variable name. | L1 |
| Running evals only on code changes | Also run on any change to CLAUDE.md, skills, or hooks. | L1 |
| A lower threshold is always fine | Every eval passes in the example. A suite of 20 to 50 may set a lower threshold. | L1 |
| Production incidents need no eval | Each production incident gets an eval that stays as a regression test. | L1 |
| Claude sees the code of your tool | Claude sees only the definition and the results. | L2 |
| A one-line description is enough | Write at least three to four sentences. Say when not to use the tool. | L2 |
| Keep overlapping tools separate | Combine overlapping tools into one tool with parameters. | L2 |
| Change several parts to fix one failure | Change only the part at fault. Then rerun the eval. | L2 |
| Input examples can be loose | Each example must be valid against input_schema, or a 400 error. | L2 |

## Numbers and names to memorize

| Item | Value | Screen |
| --- | --- | --- |
| Real tasks collected for the suite | 20 to 50 | L1 |
| Schedule in the workflow | cron '0 2 * * *' | L1 |
| Commit the example eval starts from | 9d04e7a | L1 |
| Checks in the example eval | 5 | L1 |
| Allowed tools in the run | Read, Edit, Bash(make test) | L1 |
| Example pass line | PASS status-no-pii-in-logs (5/5 checks) | L1 |
| Tool definition parts | 4: name, description, input_schema, input_examples | L2 |
| Meridian eval questions | 30 | L2 |
| Thin tool count and score | 6 tools, 14/30 (47%) | L2 |
| Consolidated tool count and score | 3 tools, 26/30 (87%) | L2 |
| Job number format | MEG-YYYY-NNNN, for example MEG-2026-0142 | L2 |
| Fields enum values | phase, status, lead, hours, deadline, site, client | L2 |
| Description length | At least three to four sentences | L2 |
| Model in the demo | claude-sonnet-5 (Sonnet 5) | L2 |
| Demo recorded | September 2026 | L2 |
| Error for a bad input example | 400 | L2 |

## Self-test

1. When should the continuous eval suite run?
2. How many real tasks does the platform engineer collect?
3. Who writes the eval for a production incident?
4. Why must you not add the --bare flag to these runs?
5. Which check caught the whole response in the logs?
6. Why did the policy script pass in the failure example?
7. What does Claude see of your tool?
8. What are the four parts of a tool definition?
9. What four things should a good description cover?
10. How many tools did Meridian end with?
11. What were the two Meridian scores?
12. What must each input example be valid against?
13. Which part do you change when Claude calls the wrong tool?
14. Which parts do you change when a value has the wrong format?
15. What must you do after you change the part at fault?

### Answers

1. On a schedule, and on any change to CLAUDE.md, skills, or hooks.
2. 20 to 50 real tasks.
3. The team that owned the incident.
4. It skips CLAUDE.md, skills, and hooks, which are the files the suite tests.
5. The no response body in logs check, which runs log_bodies.py.
6. None of the three response fields is tagged pii. The check looks only at tagged fields.
7. The definition you send and the results you return.
8. name, description, input_schema, and input_examples.
9. What the tool does. When to use it and when not. What each parameter means. What it does not return.
10. Three tools, down from six.
11. 14/30 (47%) with the thin set and 26/30 (87%) with the consolidated set.
12. input_schema. If not, the API returns a 400 error.
13. The description.
14. The schema and the examples. Give the format in the description of that parameter and add input_examples.
15. Rerun the eval and compare the score.

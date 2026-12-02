# Introduction to agent skills

::: meta
Course: Introduction to agent skills · Path: Claude Forward Deployed Engineer · Lessons: 6 · Source: Skilljar text file fde-introduction-to-agent-skills.txt
:::

## In one minute
- A skill is a folder with a SKILL.md file.
- The description matters most. Claude uses it to match requests.
- Claude loads a skill only when a request matches its description.
- Personal skills go in ~/.claude/skills. Project skills go in .claude/skills.
- Name conflicts: Enterprise wins, then Personal, then Project.
- allowed-tools pre-approves tools. It does not limit Claude to them.
- Keep SKILL.md under 500 lines. Move detail into supporting files.
- Subagents do not see skills you already invoked.
- Troubleshoot with the validator first. Then check the description and the paths.

## Course map

```markmap
# Introduction to agent skills
## Skill basics
### Skills are folders with SKILL.md
### Description decides matching
### Personal, project, enterprise locations
## Skill settings
### Metadata fields
### Pre-approve tools carefully
### Progressive disclosure
## Skills and other features
### CLAUDE.md always loads
### Subagents work in isolation
### Hooks fire on events
## Sharing skills
### Share through Git
### Share through plugins
### Enterprise managed settings
## Troubleshooting skills
### Run the validator first
### Fix the description
### Check path and file name
```

## Skill basics

Lessons 1 and 2. What a skill is, and how to make one.

```mermaid
flowchart LR
  A[You send a request] --> B[Claude compares descriptions]
  B --> C[Match found]
  C --> D[Full SKILL.md is read]
  D --> E[Claude follows the instructions]
```

### L1 · What are skills?

::: doll
**Layer 1. The idea.** A skill is a folder of instructions that Claude uses for a task.

**Layer 2. Why.** You repeat the same instructions in many chats. A skill lets you write them once.

**Layer 3. How.** Each skill has a SKILL.md file. Its frontmatter holds a name and a description. Claude matches your request against the descriptions. Then it uses the matching skill.

**Layer 4. Exam edge.** Skills load on demand. CLAUDE.md loads into every conversation. Slash commands need you to type them.
:::

Where skills live:

| Location | Path | Who gets it |
|---|---|---|
| Personal | ~/.claude/skills | You, across all your projects |
| Project | .claude/skills, in the repository root | Anyone who clones the repository |
| Windows personal | C:/Users/<your-user>/.claude/skills | You, on Windows |

How the three options compare:

| Option | When it runs |
|---|---|
| CLAUDE.md | Loads into every conversation |
| Skill | Loads on demand, when the request matches |
| Slash command | You type it explicitly |

Good skill uses, from the source:

```mermaid
mindmap
  Good skill uses
    Code review standards
    Commit message formats
    Brand guidelines
    Documentation templates
    Debugging checklists
```

Rule of thumb from the source: if you explain the same thing repeatedly, write a skill.

::: key
**Remember.** Key takeaways from the source:
- Skills are folders. Each has a SKILL.md file with name and description in frontmatter.
- Claude uses the description to match requests to skills.
- Personal skills go in ~/.claude/skills. Project skills go in .claude/skills and are shared on clone.
- Skills load on demand. CLAUDE.md loads into every conversation. Slash commands must be typed.
- If you explain the same thing repeatedly, that is a skill waiting to be written.
:::

::: trap
**Watch out.** Tempting idea: a skill is always in context. Right idea: CLAUDE.md is always in context. A skill loads only when its description matches.
:::

### L2 · Creating your first skill

::: doll
**Layer 1. The idea.** Make one folder and one SKILL.md file. Claude uses the skill when a request matches.

**Layer 2. Why.** Claude must know when to use a skill. The description tells it. At start, Claude loads only names and descriptions, which keeps context small.

**Layer 3. How.** Steps:
1. Make a folder. Its name matches the skill name.
2. Write SKILL.md with frontmatter.
3. Write the instructions below the second set of dashes.
4. Test with a real request.

**Layer 4. Exam edge.** At start, Claude loads only name and description. After a match, it reads the whole SKILL.md.
:::

Create the folder:

```bash
mkdir -p ~/.claude/skills/pr-description
```

Example SKILL.md, in short form:

```yaml
---
name: pr-description
description: Writes pull request descriptions. Use when creating a PR, writing a PR, or when the user asks to summarize changes for a pull request.
---
```

The instructions below the frontmatter tell Claude to run `git diff main...HEAD`. Then they give a What, Why, and Changes format.

How matching works:
- Claude reads only each skill's name and description at start.
- It compares your request with those descriptions using semantic matching.
- A skill with only name, description, and instructions loads without asking.
- If a skill pre-approves tools or adds hooks, Claude Code may ask first.
- Exact approval rules by permission mode: Not in source.

Testing:
- Claude Code watches skills directories. A new skill works without a restart.
- If ~/.claude/skills was new this session, run /reload-skills after each change.
- Check the available skills list to confirm the skill shows.
- Test with a prompt such as "write a PR description for my changes."

Updating and removing:
- To update a skill, edit its SKILL.md.
- To remove a skill, delete its directory.
- The change applies in the current session. No restart needed.

Priority for name conflicts:

| Rank | Level | Where it lives |
|---|---|---|
| 1 | Enterprise | Managed settings, highest priority |
| 2 | Personal | ~/.claude/skills |
| 3 | Project | .claude/skills inside a repository |

Plugin skills sit outside this order. They are namespaced as /plugin-name:skill-name, so they load alongside a same-name skill.

::: example
**Example.** An enterprise code-review skill and your personal code-review skill share a name. The enterprise version takes precedence. Use descriptive names, such as frontend-review or backend-review, instead of review.
:::

::: trap
**Watch out.** Tempting idea: your personal skill beats an enterprise skill with the same name. Right idea: the enterprise skill wins.
:::

::: trap
**Watch out.** Tempting idea: Claude reads the full SKILL.md at start. Right idea: only the name and description load at start.
:::

::: key
**Remember.** Key takeaways from the source:
- Claude loads only names and descriptions at startup, then matches requests with semantic matching.
- A skill with only name, description, and instructions loads without asking.
- Priority for name conflicts: Enterprise, Personal, Project. Plugin skills are namespaced and load alongside.
- To update a skill, edit SKILL.md. To remove one, delete its directory.
- Changes apply in the current session. If ~/.claude/skills was new, run /reload-skills after each change.
:::

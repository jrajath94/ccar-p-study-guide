## Sharing skills

Lesson 5. Three ways to share skills, and how subagents use them.

```mermaid
flowchart LR
  A[Share skills] --> B[Git repository]
  A --> C[Plugin marketplace]
  A --> D[Enterprise managed settings]
  B --> E[Team standards]
  C --> F[Community use]
  D --> G[Mandatory standards]
```

### L5 · Sharing skills

::: doll
**Layer 1. The idea.** Share skills through Git, plugins, or enterprise managed settings.

**Layer 2. Why.** A skill used by one person helps one person. Shared skills keep a team's reviews and workflows consistent.

**Layer 3. How.** Pick the method that fits the skill. The table below shows each one. Subagents need extra setup to use skills.

**Layer 4. Exam edge.** Enterprise deployment is for "must" standards. Subagents do not see skills you already invoked.
:::

| Method | Where it lives | Who gets it | Best for |
|---|---|---|---|
| Git repository | .claude/skills in the repository | Anyone who clones the repository | Team coding standards, project workflows, codebase-specific skills |
| Plugin and marketplace | A skills directory at the plugin project root | Users who install the plugin | Skills useful beyond your team |
| Enterprise managed settings | .claude/skills inside the managed settings directory | Everyone in the organization, on each machine | Mandatory standards, security, compliance |

Git repository:
- Commit skills to .claude/skills. Anyone who clones gets them.
- Push updates. Everyone gets them on the next pull.
- The .claude directory holds agents, hooks, skills, and settings.

Plugins:
- Each skill gets its own folder with a SKILL.md file inside.
- Distribute the plugin to a marketplace. Other users can install it.
- Best when skills are not too project-specific.

Enterprise managed settings:
- Each skill goes in .claude/skills/ inside the managed settings directory.
- Example path from the source: /etc/claude-code/.claude/skills/ on Linux.
- Enterprise skills override personal and project skills with the same name.
- strictKnownMarketplaces limits which marketplaces people can install plugins from.

```json
"strictKnownMarketplaces": [
{
"source": "github",
"repo": "acme-corp/approved-plugins"
},
{
"source": "url",
"url": "https://plugins.example.com/marketplace.json"
}
]
```

Subagents and skills:
- A subagent starts with a fresh context. A fork starts with a copy of your conversation.
- It does not see skills you already invoked.
- It can still find and invoke skills through the Skill tool, if it has that tool.
- Built-in agents, such as Explore and Plan, do not preload skills.
- Custom subagents list skills in their skills field. Those skills load in full at start.
- If you give a subagent a tools list, keep Skill in it.

Create a custom subagent:
- Add an agent markdown file in .claude/agents.
- If .claude/agents did not exist at session start, restart Claude Code.
- The /agents wizard was removed in Claude Code v2.1.198.

Example agent frontmatter:

```yaml
---
name: frontend-security-accessibility-reviewer
description: "Use this agent when you need to review frontend code for accessibility..."
tools: Bash, Glob, Grep, Read, WebFetch, WebSearch, Skill...
model: sonnet
color: blue
skills: accessibility-audit, performance-check
---
```

```mermaid
flowchart LR
  A[Main conversation] --> B[Delegates a task]
  B --> C[Custom subagent starts]
  C --> D[Skills from skills field load in full]
  D --> E[Subagent applies them to the work]
```

::: example
**Example.** A frontend reviewer subagent lists accessibility-audit and performance-check in its skills field. Those skills apply to every review it does.
:::

::: key
**Remember.** Key takeaways from the source:
- Project skills in .claude/skills are shared automatically through Git.
- Plugins distribute skills across repositories through marketplaces.
- Enterprise managed settings deploy skills organization-wide with the highest priority.
- Subagents do not see invoked skills. With the Skill tool, they can still find and invoke skills.
- Built-in agents, such as Explore and Plan, do not preload skills. Only custom subagents use the skills field.
:::

::: trap
**Watch out.** Tempting idea: a subagent sees the skills I already used. Right idea: it starts fresh. It needs the skills field or the Skill tool.
:::

::: trap
**Watch out.** Tempting idea: Explore and Plan load your skills. Right idea: built-in agents do not preload skills. Only custom subagents do.
:::

::: trap
**Watch out.** Tempting idea: any team standard fits enterprise deployment. Right idea: enterprise deployment fits mandatory standards, security, and compliance.
:::

## Troubleshooting skills

Lesson 6. Find the problem type first. Then apply the matching fix.

```mermaid
flowchart TD
  A[Skill problem] --> B[Run the validator first]
  B --> C[Skill does not trigger]
  B --> D[Skill does not load]
  B --> E[Wrong skill is used]
  B --> F[Personal skill is ignored]
  B --> G[Runtime error]
```

### L6 · Troubleshooting skills

::: doll
**Layer 1. The idea.** Most skill problems fall into a few types. Each type has a known fix.

**Layer 2. Why.** Guessing wastes time. The validator catches structure problems first.

**Layer 3. How.** Run the validator. Then match the symptom to the fix in the table below.

**Layer 4. Exam edge.** Most trigger problems come from the description. Most load problems come from the path or file name.
:::

Skills validator:
- Personal skills: `claude plugin validate ~/.claude/skills`
- Project skills: `claude plugin validate .claude/skills`
- Requires Claude Code v2.1.233 or later.
- Finds SKILL.md files whose frontmatter does not parse.
- A separate verifier, installed with uv, appears in the video. Its name: Not in source.

| Symptom | Likely cause | Fix |
|---|---|---|
| Skill does not trigger | Description | Add trigger phrases that users say. Test variations, such as "why is this slow?" |
| Skill does not load | Path or file name | SKILL.md must be inside a named directory. The name must be exactly SKILL.md. Run claude --debug. |
| Wrong skill is used | Similar descriptions | Make the descriptions more distinct. |
| Personal skill is ignored | Enterprise skill with the same name | Rename your skill, or talk to your admin. |
| Plugin skills missing | Plugin structure or errors | Check /plugin, Installed list, and the Errors tab. Run /reload-plugins. |
| Runtime error | Dependencies, permissions, or paths | Add dependency info to the description. Run chmod +x on scripts. Use forward slashes. |

Plugin details:
- Skills load from a skills/ directory at the plugin root.
- They do not load from inside .claude-plugin/.
- Check the plugin manifest and each skill with claude plugin validate on the plugin directory.

Runtime errors, in detail:
- Missing dependencies. Install them. Add dependency info to the description.
- Permission issues. Scripts need execute permission. Run chmod +x.
- Path separators. Use forward slashes everywhere, even on Windows.

::: example
**Example.** Test a skill with several requests. For example, "help me profile this" or "make this faster." If one fails, add its keywords to the description.
:::

::: key
**Remember.** Key takeaways from the source:
- Start with the skills validator. It catches structure problems first.
- If a skill does not trigger, the description is almost always the cause.
- If a skill does not load, check that SKILL.md is in a named directory and named exactly.
- If the wrong skill is used, make the descriptions more distinct.
- For runtime errors, check dependencies, permissions with chmod +x, and forward slashes.
:::

::: trap
**Watch out.** Tempting idea: put SKILL.md at the skills root. Right idea: put it inside a named directory.
:::

::: trap
**Watch out.** Tempting idea: plugin skills live inside .claude-plugin. Right idea: they load from a skills directory at the plugin root.
:::

::: trap
**Watch out.** Tempting idea: use backslashes in paths on Windows. Right idea: use forward slashes everywhere, even on Windows.
:::

Course wrap-up from the source: the best skills come from real pain points. Start with the instructions you repeat most.

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Skills are always in context | Skills load on demand when the description matches. | L1 |
| CLAUDE.md loads only on request | CLAUDE.md loads into every conversation. | L1 |
| Claude reads the full SKILL.md at start | At start, only name and description load. | L2 |
| Personal beats enterprise | Enterprise wins, then Personal, then Project. | L2 |
| Plugin skills override same-name skills | Plugin skills are namespaced and load alongside them. | L2 |
| allowed-tools limits Claude | It pre-approves listed tools. Other tools keep normal permissions. | L3 |
| disallowed-tools equals allowed-tools | disallowed-tools removes tools from the set Claude can use. | L3 |
| Script contents fill the context | The script runs. Only its output uses tokens. | L3 |
| A skill runs on every file save | Hooks fire on events. Skills are request-driven. | L4 |
| A subagent is a skill | A subagent runs in a separate context. | L4 |
| Subagents see invoked skills | Subagents start fresh. Use the skills field or the Skill tool. | L5 |
| Explore and Plan preload skills | Built-in agents do not preload skills. | L5 |
| Plugin skills sit in .claude-plugin | Skills load from a skills directory at the plugin root. | L6 |
| SKILL.md at the skills root | Put SKILL.md inside a named directory. | L6 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Lessons in this course | 6 | All |
| Estimated time, lesson 1 | 9 minutes | L1 |
| Estimated time, lesson 2 | 11 minutes | L2 |
| Estimated time, lesson 3 | 11 minutes | L3 |
| Estimated time, lesson 4 | 6 minutes | L4 |
| Estimated time, lesson 5 | 13 minutes | L5 |
| Estimated time, lesson 6 | 8 minutes | L6 |
| Max SKILL.md length | Under 500 lines | L3 |
| Name upload limit | Up to 64 characters, lowercase letters, numbers, hyphens | L3 |
| Description upload limit | 1,024 characters | L3 |
| Personal skills path | ~/.claude/skills | L1 |
| Project skills path | .claude/skills | L1 |
| Windows personal path | C:/Users/<your-user>/.claude/skills | L1 |
| Linux enterprise path | /etc/claude-code/.claude/skills/ | L5 |
| Custom subagent folder | .claude/agents | L5 |
| Validator version | Claude Code v2.1.233 or later | L6 |
| /agents wizard removed | Claude Code v2.1.198 | L5 |
| Approval step removed for pr-description | Claude Code v2.1.19 | L2 |
| Test prompt example | "write a PR description for my changes." | L2 |
| Skill folders | scripts/, references/, assets/ | L3 |

## Self-test

1. Where do personal skills live?
2. Which file holds a skill's name and description?
3. What does Claude load at start, before a match?
4. Which location wins a name conflict first?
5. What does allowed-tools do?
6. What does disallowed-tools do?
7. What is the source's line limit for SKILL.md?
8. Which folder holds executable code?
9. Which feature loads into every conversation?
10. Which feature fires on file saves?
11. Where do project skills live?
12. Which folder holds custom subagent files?
13. Which subagent field lists the skills to load?
14. Which Claude Code version first has the skills validator command?
15. Where must SKILL.md sit in a skill folder?
16. What tool must a subagent have to invoke skills outside its skills field?

### Answers

1. ~/.claude/skills.
2. The SKILL.md file, in its frontmatter.
3. Only the name and description.
4. Enterprise.
5. It pre-approves the listed tools while the skill is active. It does not limit Claude to them.
6. It removes the listed tools from the set Claude can use.
7. Under 500 lines.
8. scripts/.
9. CLAUDE.md.
10. Hooks.
11. .claude/skills, inside a repository.
12. .claude/agents.
13. The skills field.
14. Claude Code v2.1.233. It is the version the source gives for the validator.
15. Inside a named directory. The file name must be exactly SKILL.md.
16. The Skill tool. The source says a subagent can find and invoke skills if it has that tool.

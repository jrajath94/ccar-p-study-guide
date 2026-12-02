## 8 Introduction to Agent Skills


```markmap
# Introduction to agent skills
## Skill basics
### SKILL.md in a named folder
### Description decides matching
### Enterprise, Personal, Project priority
## Skill settings
### Pre-approve tools with allowed-tools
### Keep SKILL.md under 500 lines
### Scripts run without loading
## Other features
### CLAUDE.md always loads
### Subagents use a separate context
### Hooks fire on events
## Sharing
### Git repository
### Plugin marketplace
### Enterprise managed settings
## Troubleshooting
### Run the validator first
### Fix the description
### Check path and file name
```

### Skill basics (L1, L2)

| Concept | What to pick or do | Trap |
|---|---|---|
| Skill file | Folder with SKILL.md, name and description in frontmatter | Skill is not always in context |
| Personal skill | ~/.claude/skills | Not shared through Git |
| Project skill | .claude/skills in the repository | Shared with anyone who clones |
| Windows personal | C:/Users/<your-user>/.claude/skills | Forward slashes |
| Matching | Description decides the match | Full file is read only after a match |
| Priority | Enterprise, then Personal, then Project | Personal does not beat enterprise |
| Plugin skills | Namespaced as /plugin-name:skill-name | They load alongside same-name skills |
| Edit or remove | Edit SKILL.md. Delete the directory to remove. | Restart is not needed |

### Skill settings (L3)

| Concept | What to pick or do | Trap |
|---|---|---|
| description | Say what it does and when to use it | Only description is recommended |
| name | Defaults to the directory name | Upload limit: 64 characters |
| allowed-tools | Pre-approve tools for the active skill | Does not limit Claude |
| disallowed-tools | Remove tools from Claude's set | Not the same as allowed-tools |
| Bash in allowed-tools | Narrow it, such as Bash(git status *) | Bash alone is broad |
| model | Choose the model for the skill | Not in source for other models |
| Progressive disclosure | Keep SKILL.md short. Link reference files. | Under 500 lines |
| Folders | scripts/, references/, assets/ | Scripts are run, not read |

### Other features (L4)

| Concept | What to pick or do | Trap |
|---|---|---|
| CLAUDE.md | Always-on project standards | Not on demand |
| Skills | Task-specific expertise on demand | Not for every file save |
| Subagents | Delegated work in a separate context | Not the same as a skill |
| Hooks | Actions on events, such as file saves | Not request-driven |
| MCP servers | External tools and integrations | Different from skills |

### Sharing (L5)

| Concept | What to pick or do | Trap |
|---|---|---|
| Git repository | Team standards in .claude/skills | Everyone gets them on pull |
| Plugin | Skills folder at plugin root, sent to a marketplace | Useful beyond your team |
| Enterprise managed settings | Mandatory standards and compliance | Highest priority |
| Custom subagent | Agent file in .claude/agents, skills field | Restart if the folder was new |
| Preloaded skills | Load in full at subagent start | Built-in agents do not preload |
| Subagent and invoked skills | Use the skills field or the Skill tool | Subagents do not see invoked skills |

### Troubleshooting (L6)

| Concept | What to pick or do | Trap |
|---|---|---|
| Validator | claude plugin validate on the skills folder | Needs v2.1.233 or later |
| Not triggering | Add trigger phrases to the description | Not the file name |
| Not loading | SKILL.md in a named directory, exact name | Not at the skills root |
| Debugging | Run claude --debug | Look for your skill name |
| Wrong skill | Make descriptions more distinct | Similar descriptions clash |
| Plugin skills missing | Check /plugin Errors, run /reload-plugins | Skills folder at plugin root |
| Runtime error | Dependencies, chmod +x, forward slashes | Backslashes break paths |

### Decision rules

1. If the rule applies to every chat, then put it in CLAUDE.md.
2. If the expertise applies only to some tasks, then make a skill.
3. If you repeat the same explanation, then write a skill.
4. If you want a skill in one project only, then use .claude/skills.
5. If you want a skill in all your projects, then use ~/.claude/skills.
6. If the skill is for the whole team, then commit it to .claude/skills in Git.
7. If the skill is useful beyond your team, then distribute it as a plugin.
8. If the standard is mandatory, then use enterprise managed settings.
9. If a name conflicts with an enterprise skill, then rename your skill.
10. If a skill must run without a permission prompt, then add it to allowed-tools.
11. If a tool must be removed while a skill is active, then add it to disallowed-tools.
12. If you list Bash, then narrow it to a pattern such as Bash(git status *).
13. If SKILL.md is over 500 lines, then move detail into reference files.
14. If a script is in the skill, then tell Claude to run it, not read it.
15. If an action must happen on every file save, then use a hook.
16. If work needs a separate context, then delegate it to a subagent.
17. If a subagent needs a skill, then list it in the skills field.
18. If a subagent has a tools list, then keep Skill in it.
19. If a skill does not trigger, then add trigger phrases to the description.
20. If a skill does not load, then check the folder name and that the file is SKILL.md.
21. If the wrong skill runs, then make the two descriptions more distinct.
22. If a plugin skill is missing, then run /reload-plugins after checking /plugin.
23. If a script fails, then check dependencies, chmod +x, and forward slashes.
24. If a problem starts, then run the validator first.

### Checkpoint answers

| Screen | Question in 10 words | Answer |
|---|---|---|
| None | No checkpoint questions in source. | Not in source |

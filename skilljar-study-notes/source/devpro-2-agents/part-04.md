# Advanced Agent Architecture and Orchestration (part 04)

::: meta
Course: Advanced Agent Architecture and Orchestration · Path: Claude Certified Developer Professional Prep Courses · Lessons: 12 · Source: Skilljar text file devpro-advanced-agent-architecture-and-orchestration.txt
:::

## Skills at team scale



### L9 · Sharing skills

::: doll
**Layer 1. The idea.** Share skills by Git commit, by plugin, or by enterprise managed settings.

**Layer 2. Why.** A skill used by one person helps one person. The same skill across a team standardizes work for everyone.

**Layer 3. How.** Commit skills to .claude/skills. Distribute through plugins and marketplaces. Deploy to every machine with enterprise managed settings. Set subagents to load skills with the skills field.

**Layer 4. Exam edge.** Subagents do not inherit skills you already invoked. Built-in agents do not preload skills.
:::

```mermaid
flowchart LR
  A[Skill to share] --> B[Commit to .claude skills in repo]
  A --> C[Publish as plugin in marketplace]
  A --> D[Deploy with enterprise managed settings]
```

| Method | Reach | Notes |
|---|---|---|
| Repository commit | Anyone who clones the repo | Place in .claude/skills. Updates arrive on pull. Good for team standards. |
| Plugin | Across repositories and community | Best when skills are not too project specific. |
| Enterprise managed settings | Whole organization | Highest priority. Overrides personal and project skills with the same name. |

Enterprise location on Linux: /etc/claude-code/.claude/skills/. Enterprise deployment is for mandatory standards. The source says the keyword is "must."

Managed settings also control plugins. This example limits marketplaces with strictKnownMarketplaces:

```json
"strictKnownMarketplaces": [
  { "source": "github", "repo": "acme-corp/approved-plugins" },
  { "source": "url", "url": "https://plugins.example.com/marketplace.json" }
]
```

**Subagents and skills.** A subagent starts with a fresh context. It does not see skills you already invoked. It can still find and invoke skills with the Skill tool. Built-in agents, such as Explore and Plan, do not preload skills. Custom subagents can list skills in their skills field. Preloaded skills load in full at start.

Create a custom subagent as a markdown file in .claude/agents. If .claude/agents did not exist at session start, restart Claude Code. The source says the /agents wizard was removed in Claude Code v2.1.198.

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

If you give the subagent a tools list, keep Skill in it.

::: trap
**Watch out.** Thinking a subagent sees skills already invoked. The right idea: it starts fresh. It must list skills in its skills field or use the Skill tool.
:::

::: trap
**Watch out.** Picking a plugin for a mandatory company rule. The right idea: mandatory standards go in enterprise managed settings. Plugins suit broader community use.
:::

::: key
**Remember.** Project skills in .claude/skills are shared through Git. Enterprise settings have the highest priority.
:::

Learning goals in the source: share skills through Git, plugins, and enterprise settings. Configure custom subagents to use skills.

Reflection questions in the source: Which sharing method fits the skills you want to build? Which workflows would gain from subagents with specific skills?

### L10 · Validating skills for plugins

::: doll
**Layer 1. The idea.** An eval is a short try-out of a skill with realistic requests.

**Layer 2. Why.** Teammates phrase requests differently and hit edge cases. Evals find the stumbles before a teammate does.

**Layer 3. How.** Skill-creator makes two or more prompts. For each prompt it makes a pair: one with the skill and one without. You give feedback on each pair. Claude revises the skill. You run the prompts again.

**Layer 4. Exam edge.** The bar is not perfect evals. The bar is that your cases pass better than the baseline. Name the cases you do not handle. Change one thing at a time.
:::

```mermaid
flowchart LR
  A[Realistic prompt] --> B[Output with skill and without skill]
  B --> C[Review the pair and give feedback]
  C --> D[Claude revises the skill]
  D --> A
```

**Review questions.** For each pair, answer two questions:

- Is the skill version the one I would use? If yes, note what made it better.
- If not, what is missing or off? Be specific.

Specific feedback example from the source: "The tone is too formal." Vague feedback example: "this is not quite right."

**Timing.** Most skills are ready after one or two rounds. If the first outputs look great, you are done.

::: trap
**Watch out.** Changing many things in one round. The right idea: change one thing at a time. Then you can tell what moved the result.
:::

::: trap
**Watch out.** Waiting for perfect evals before sharing. The right idea: the cases you care about must pass better than the baseline. Name the gaps.
:::

::: check
**Checkpoint.** Mock eval review: three prompts, each with a with-skill and without-skill output. What do you pick?

**Answer.** Not in source.

**Why.** The source asks you to pick the version you would send, and write one line of feedback. It gives no answer key.
:::

::: key
**Remember.** Evals are a loop, not a one-time gate. Feedback is the fix, and Claude revises the skill from it.
:::

Learning goals in the source: explain what an eval is and why it matters. Run a lightweight eval through skill-creator.

### L11 · Skills as institutional knowledge

::: doll
**Layer 1. The idea.** Write a skill for knowledge that must be applied the same way every time.

**Layer 2. Why.** Policies are enforced in different ways today. A skill keeps the instructions explicit, version controlled, and updated in one place.

**Layer 3. How.** Pick one rule that is enforced inconsistently today. Write it as a SKILL.md in .claude/skills/<name>/. Test that it triggers. When the policy changes, change the skill and get sign off from the policy owner.

**Layer 4. Exam edge.** A skill is advisory. Only a hook or a PR check is deterministic. Do not write a skill for things that belong in CLAUDE.md or a prompt.
:::

```mermaid
flowchart LR
  A[Policy with a named owner] --> B[Skill in .claude skills]
  B --> C[Claude applies the policy while coding]
  C --> D[Hook blocks a violation at the edit]
  D --> E[PR check catches what reached the branch]
```

**Example skill.** The source skill is secure-api-review. Its four rules:

| Rule | Check |
|---|---|
| 1. Authentication | Every endpoint requires the gateway JWT. No anonymous routes outside /health. |
| 2. Input validation | Validate request bodies against the OpenAPI schema. Reject unknown fields. |
| 3. Audit | Every state-changing endpoint emits an audit event with actor, action, entity and timestamp. |
| 4. Data classification | Fields tagged pii must never appear in logs or error messages. Run scripts/check-endpoints.sh. |

**Hooks.** Build-phase hooks can do four things:

| Hook job | Example from the source |
|---|---|
| Block edits to protected paths | Generated classes or a frozen package |
| Run the formatter and linter | After file edits, so drift never builds up |
| Keep credentials out of the diff | Not described further in the source |
| Back a skill policy | Rule 4 of secure-api-review |

The hook in the source runs after an Edit or Write on files in claims-api/routes/. It runs scripts/check-endpoints.sh. The hook is registered in .claude/settings.json under PostToolUse with matcher Edit|Write. If the script fails, the hook exits with code 2. Exit code 2 shows the message to Claude, so it can fix the line.

A hook that runs after an edit cannot undo the edit. An Edit or Write hook does not fire when a shell command rewrites the file. The same script also runs as a required check on every pull request.

::: trap
**Watch out.** A skill alone guarantees the policy holds. The right idea: a skill is advisory. Add a hook for the edit and a PR check for the branch.
:::

::: trap
**Watch out.** Putting an approval prompt in a build hook. The right idea: approval prompts belong with the gates in Stage 5: Deploy. Build prompts pull a person into every parallel session.
:::

**Measure it.**

- Leading indicator: time from policy approval to the skill update merging.
- Lagging indicator: PR review findings that cite the policy. They should fall toward zero.

::: key
**Remember.** A skill makes violations rare. A hook makes them close to impossible.
:::

## Plugins

### L12 · Plugins

::: doll
**Layer 1. The idea.** A plugin packages a setup so a team can install it as one unit.

**Layer 2. Why.** Copying .claude files between machines drifts out of sync. A plugin moves the whole setup from person to person.

**Layer 3. How.** A plugin bundles skills, subagents, hooks, and MCP server configs. It can also hold LSP servers, background monitors, themes, and a slice of settings.json. Install with /plugin install. Add a private marketplace for your team.

**Layer 4. Exam edge.** A plugin runs code with your privileges. Hooks fire on every matching tool call. Read the details before you install.
:::

```mermaid
flowchart LR
  A[Working .claude directory] --> B[Add manifest and version]
  B --> C[Publish to a marketplace]
  C --> D[Team installs the plugin]
```

**Installing.** Example from the source:

```
/plugin install github@claude-plugins-official
```

Claude Code opens the details first. You review them and choose a scope. Then it installs the plugin. If the reload warns about re-reading the conversation, run /reload-plugins --force.

**Team marketplace.** Add it once, with this command from the source: /plugin marketplace add your-org/claude-plugins. Browse plugins in the Discover tab.

**Read before you install.** The source gives two facts:

- A plugin gets onto the community marketplace because its author sent it to Anthropic.
- The official marketplace is curated on its own track. Listed is not the same as trusted.

**Components run alongside yours.**

| Rule | What it means |
|---|---|
| Hooks stack | A plugin PreToolUse hook and your own both fire on every tool call |
| Namespaces | Skills, agents, and commands use the plugin name |
| Limited settings | Only the agent and subagent status line keys are honored |
| Agent key | Promotes one plugin subagent to the main thread, with its prompt, tools, and model |

**Packaging your own.** A plugin uses the same shape as .claude:

- One folder per skill, each with a SKILL.md.
- One markdown file per subagent under agents.
- hooks/hooks.json and .mcp.json at the plugin root.

The manifest lives at .claude-plugin/plugin.json and is optional. Name is the only required field. Example from the source:

```json
{
  "name": "svg-splitter-review",
  "version": "0.1.0",
  "description": "Reviews the SVG Splitter repo",
  "author": { "name": "Lewis Menelaws" }
}
```

Skills run as /plugin-name:skill-name. In the example, a skill runs as /svg-splitter-review:<skill-name>.

::: trap
**Watch out.** Thinking a plugin only adds skills. The right idea: its hooks, agents, and MCP servers run too. Read them first.
:::

::: trap
**Watch out.** Thinking a plugin settings.json can change any setting. The right idea: Claude Code honors only the agent and subagent status line keys.
:::

::: key
**Remember.** Read before you install. When you build one, package your .claude as soon as it works.
:::

## Exam traps

| Trap | Right idea | Screen |
|---|---|---|
| Subagents see skills already invoked | They start fresh. They need the skills field or the Skill tool. | L9 |
| Plugin for a mandatory company rule | Use enterprise managed settings for rules that must hold. | L9 |
| Skills must be perfect before sharing | Pass the cases you care about. Name the gaps. | L10 |
| Changing many things in one round | Change one thing at a time. | L10 |
| Skill alone guarantees the policy | Skills are advisory. Add a hook and a PR check. | L11 |
| Approval prompt in a build hook | Approval belongs with the gates in Stage 5: Deploy. | L11 |
| Plugin only adds skills | Its hooks, agents, and MCP servers run too. Read them first. | L12 |
| Plugin settings.json sets any setting | Only the agent and subagent status line keys are honored. | L12 |

## Numbers and names to memorize

| Item | Value | Screen |
|---|---|---|
| Sharing methods | 3: repository, plugin, enterprise managed settings | L9 |
| Enterprise path on Linux | /etc/claude-code/.claude/skills/ | L9 |
| Claude Code version | v2.1.198 removed the /agents wizard | L9 |
| Repository skills path | .claude/skills | L9 |
| Estimated time, sharing | 13 minutes | L9 |
| Estimated time, validating | 8 minutes | L10 |
| Secure API review rules | 4 | L11 |
| Hook matcher | Edit or Write | L11 |
| Hook exit code | 2 | L11 |
| Hook settings file | .claude/settings.json | L11 |
| Plugin manifest path | .claude-plugin/plugin.json | L12 |
| Required manifest field | name | L12 |
| Plugin install example | /plugin install github@claude-plugins-official | L12 |
| Reload command | /reload-plugins --force | L12 |

## Self-test

1. Name the three ways to share skills.
2. Where do enterprise skills live on Linux?
3. Do subagents see skills you already invoked?
4. What word does the source use for mandatory enterprise deployment?
5. What is an eval in plain words?
6. Name the two questions to answer for each eval pair.
7. What is the bar for shipping a skill?
8. Why is a skill alone not a full control?
9. Where does the PostToolUse hook in the example live?
10. What exit code shows a message to Claude after a hook?
11. Why run the same check on every pull request?
12. Which plugin manifest field is required?
13. Which keys does a plugin settings.json honor?
14. What does a plugin agent key do?

### Answers

1. Repository commit, plugin, and enterprise managed settings.
2. /etc/claude-code/.claude/skills/.
3. No. They start fresh.
4. Must.
5. A short try-out. A realistic request goes in, and you judge the output.
6. Is the skill version the one I would use? If not, what is missing or off?
7. The cases you care about pass better than the baseline. Name the cases you do not handle.
8. It is advisory. A hook or PR check is deterministic.
9. In .claude/settings.json.
10. Exit code 2.
11. An Edit or Write hook does not fire when a shell command rewrites the file.
12. name.
13. The agent and subagent status line keys.
14. It promotes one plugin subagent to the main thread, with its prompt, tools, and model.

## Team Setup

### S02 · Configuring Claude tooling for teams

::: doll
**Layer 1. The idea.** Team setup gives everyone one shared baseline, controlled assets, and bounded spend.

**Layer 2. Why.** One person can set up Claude in minutes. A team needs the same starting point. Updates must be central. Spend must stay bounded as usage grows.

**Layer 3. How.** The Architect owns four team-setup decisions:

1. Environment: a shared configuration.
2. Rollout: champions first, then batches.
3. Skills distribution: how the asset reaches people.
4. Spend: guardrails set before the first bill.

**Layer 4. Exam edge.** For any shared asset, ask two questions. Who must reach it? Who must update or revoke it?
:::

#### Deploy the environment as a shared configuration

A team environment is a shared baseline. Nobody builds a personal setup from scratch. For Claude Code, the team agrees on a project-level baseline with three parts:

- A shared CLAUDE.md.
- An agreed set of tools and MCP servers.
- A permission posture.

Everyone starts from the same place. The team can review, version, and improve the baseline once for everyone.

#### Roll out through champions, then batches

A switch-on for the whole company at once rarely works. The pattern that works:

```mermaid
flowchart LR
  A[One champion per department] --> B[Champion proves the workflow]
  B --> C[Champion runs first batch]
  C --> D[Seed more batches]
```

- The champion absorbs early friction and builds local examples.
- The champion becomes first line of support. The Architect is not the only person who can answer questions.

::: example
**Example.** A 200-person engineering org wants Claude Code in four departments. Each department gets one champion. Each champion has two weeks to convert a real workflow, such as a code-review assist. Each champion runs a 45-minute session with five peers. A single mass email would cause confused prompts and a return to old habits.
:::

#### Skills distribution: four mechanisms

Each mechanism differs in who can access it and how much control you keep.

| Mechanism | Best when | Governance and rollback |
|---|---|---|
| Org-provisioned Skill (Organization settings > Skills) | A capability should reach everyone in the organization. | Owner manages availability and removal across the org. Users can toggle skills off but cannot remove them. No version pinning or native rollback. Updates need manual re-upload. |
| Plugin assigned to a group or org | A procedure or tool set should reach specific teams, or needs governed rollout. | Group targeting. Install preferences: required, installed-by-default, available, or not available. Version-controlled updates from a connected repo. |
| Claude Code project Skill | A tool or convention one team shares across its own projects. | Lives in the repo at .claude/skills/. Versions with the repo. Scoped to the projects that carry it. |
| API Skill (Messages API container) | A capability is called programmatically by the partner products. | Governed in the calling system. Supports explicit version pinning. Machine-to-machine, not human-facing. |

Source note: exact install labels follow the current admin UI, support article 13837433.

```mermaid
flowchart TD
  A[Who must reach the asset] --> B[Everyone in the org]
  A --> C[Selected groups]
  A --> D[One team and its projects]
  A --> E[Partner products by code]
  B --> F[Org provisioned Skill]
  C --> G[Plugin to the group]
  D --> H[Project Skill in repo]
  E --> I[API Skill]
```

- A plugin bundles one or more Skills. Only the group members can access them.
- Plugins are where governed distribution lives.
- Server-managed Claude Code settings are a separate channel. They are not a Skills distribution path. They come from Anthropic servers when users authenticate, and refresh on an hourly polling cycle.

::: trap
**Watch out.** The Org-provisioned Skill is the simplest path, so it can look right for a procedure that needs rollback. The right idea: it has no version pinning or native rollback. Use a plugin with version-controlled updates, or an API Skill with explicit version pinning.
:::

::: key
**Remember.** Server-managed settings are a settings channel, not a Skills path.
:::

#### Set the spend posture before the first bill

Admins should set these guardrails on purpose. Do not inherit the defaults.

```mermaid
mindmap
  Spend posture
    Model defaults
    Model allowlists and restrictions
    Effort guidance
    Spend caps
    Rate caps
    Per user caps
```

Module 2 showed that unmanaged model choice can send work to a more expensive tier than needed. At team scale, that choice repeats for every member and every request.

**Watch out.**

- **Cost.** Setup takes time up front. It is far cheaper than reconciling forty configurations that drifted apart.
- **Complexity.** The hard part is distribution governance. Decide who can reach, update, and revoke each asset.
- **Risk.** The biggest failure is a shared asset with no versioning or rollback. One bad change reaches the whole team.

::: trap
**Watch out.** Keeping the default model settings feels easy. The right idea: set model defaults, allowlists, effort guidance, and caps on purpose.
:::

### S03 · Design the team distribution strategy

::: doll
**Layer 1. The idea.** Pick the Skills mechanism by who must reach the asset and who governs it.

**Layer 2. Why.** A correct mechanism with the wrong reason does not pass. The reason is the factor that forces the choice.

**Layer 3. How.** Ask two questions. Who must reach the asset? Who must be able to update or revoke it? Then match the answers to the table on S02.

**Layer 4. Exam edge.** The wrong option often gives the right reach but the wrong control. Check both questions before you pick.
:::

Checkpoint. Four scenarios. Each answer below gives the question in short form, the correct answer, and why.

::: check
**Checkpoint A.** A compliance-review procedure. Every department runs it the same way. It must be centrally updatable and rollback-able. Which mechanism?

**Answer.** Plugin distributed org-wide (or to all relevant groups).

**Why.** Plugins give governed rollout, version-controlled updates, and rollback. The top wrong option is the Org-provisioned Skill. It has no version pinning or native rollback.
:::

::: check
**Checkpoint B.** A capability every member should have. No versioning or rollback is needed. Which mechanism?

**Answer.** Org-provisioned Skill (Organization settings > Skills).

**Why.** It reaches everyone in the organization at once. It is the simplest path. The top wrong option is the Plugin distributed org-wide. Plugins are for governed rollout, and this case needs no extra governance.
:::

::: check
**Checkpoint C.** A coding convention and tool set the engineering team shares on every project. Which mechanism?

**Answer.** Claude Code project Skill.

**Why.** One team shares it across its own projects. It versions with the repo. The top wrong option is the Plugin distributed to the engineering group. A project Skill matches a convention that travels with each project.
:::

::: check
**Checkpoint D.** A reusable capability that several partner products must call in code. Which mechanism?

**Answer.** API Skill (Messages API container).

**Why.** Products call it programmatically. Reuse is machine-to-machine. The top wrong option is the Org-provisioned Skill. It reaches human members, not products.
:::

::: trap
**Watch out.** A right mechanism with the wrong reason still fails. The right idea: name the factor that governs the choice, such as reach, or update and revoke control.
:::

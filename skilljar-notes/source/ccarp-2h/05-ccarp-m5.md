## M5 Team Enablement and Operational Productivity


```markmap
# Team Enablement
## Module Introduction
### Three topics run in order
## Team Setup
### Shared configuration first
### Champions, then batches
### Four Skills mechanisms
### Spend posture before first bill
## Dev Workflows
### Integrate into existing workflow
### Lumpy adoption and stalling
### Verification checklist
### Judgment erosion is the risk
## Ops Support
### Symptom to architecture cause
### Runbooks and escalation paths
## Wrap-up
### Quiz with five scenarios
### Glossary of seven terms
### Four recap ideas
## Module Complete
### Module 5 of M1 to M5
```

### Module Introduction

| Concept | What to pick or do | Trap |
|---|---|---|
| Module order | Set up, then workflow, then support. | Skipping setup. |
| Learning objectives | Configure, improve workflows, support debugging. | Mixing up the three objectives. |

### Team Setup

| Concept | What to pick or do | Trap |
|---|---|---|
| Shared configuration | One project CLAUDE.md, agreed tools and MCP servers, one permission posture. | Personal setups that drift apart. |
| Champion rollout | One champion per department, then batches. | Mass email to everyone. |
| Org-provisioned Skill | Reaches everyone in the org. Organization settings > Skills. | No version pinning or native rollback. |
| Plugin | Group or org targeting. Install preferences. Version-controlled updates. | Choosing it when every member needs the same reach only. |
| Claude Code project Skill | Lives in .claude/skills/. Scoped to projects that carry it. | Using it for org-wide reach. |
| API Skill | Partner products call it in code. Version pinning. | Using it for human-facing reach. |
| Server-managed settings | Separate settings channel. Hourly polling. | Counting it as a Skills path. |
| Spend posture | Model defaults, allowlists, effort guidance, spend, rate, per-user caps. | Keeping defaults. |

### Dev Workflows

| Concept | What to pick or do | Trap |
|---|---|---|
| Workflow fit | Put Claude inside the editor, review, and test loop. | A separate chat window. |
| Lumpy adoption | Spread usage on purpose with champions. | Early adopters only. |
| Stalling at basic chat | Enable tool use, repo-aware help, and Skills. | Access is not adoption. |
| Diligence | Verify and vouch for outputs you use or share. | Trusting output because it looks right. |
| Verification checklist | Correctness, security, maintainability, human understanding. | Tests alone. |
| AI flags | Input to the reviewer. | A final verdict. |

### Ops Support

| Concept | What to pick or do | Trap |
|---|---|---|
| Support role | Translate symptoms into architecture causes. | Firefighting one incident. |
| Quality drift, no code change | Compare against an eval set. Check model, prompt, or corpus. | Buying a bigger model. |
| Latency spike | Telemetry and request traces. Find the slowest span. | Guessing. |
| Intermittent tool failure | Check auth and limits. Trace one failed call. | Retrying blindly. |
| Cost rise, no usage change | Check model tier and cache hit rate. | Assuming more usage. |
| Runbook | Captured symptom-to-cause-to-action paths. | Knowledge kept by one person only. |
| Escalation path | Who handles what, and when to escalate. | No clear boundary. |

### Wrap-up

| Concept | What to pick or do | Trap |
|---|---|---|
| Quiz pass | 4 of 5 correct. | Picking the strongest option. |
| Glossary | Seven terms. Know each plain meaning. | Mixing up runbook and escalation path. |
| Recap | Setup, adoption, diligence, support. | Treating them as separate topics. |

### Module Complete

| Concept | What to pick or do | Trap |
|---|---|---|
| Path | M1 to M5. Module 5 is Team Enablement and Operational Productivity. | Treating Module 5 as the first module. |
| Checkpoints | S03, S05, S07. | Reading the static 0 of 0 as the final count. |

### Decision rules

1. If the procedure must reach everyone in the org, then use an Org-provisioned Skill.
2. If the procedure needs group targeting or rollback, then bundle it in a plugin.
3. If one team shares a convention across its own projects, then use a Claude Code project Skill.
4. If partner products must call a capability in code, then use an API Skill.
5. If you need version pinning, then use a plugin or an API Skill, not an Org-provisioned Skill.
6. If you think server-managed settings are a Skills path, then correct it. They are a settings channel.
7. If a rollout spans many departments, then enable one champion per department first.
8. If adoption is uneven, then seed adoption in batches after the champion proves the workflow.
9. If the team has access but uses only basic chat, then configure for real enablement inside current workflows.
10. If AI code is ready for review, then check correctness, security, maintainability, and understanding.
11. If tests pass but the author cannot explain the change, then hold it until the author explains it.
12. If an AI flag appears in review, then treat it as input, not a verdict.
13. If a shared asset has no versioning or rollback, then add versioning or rollback before wider use.
14. If model choice is not managed, then set model defaults and allowlists on purpose.
15. If output quality drops with no code change, then compare against an eval set.
16. If latency spikes, then use telemetry and request traces to find the slowest span.
17. If a tool fails now and then, then inspect its auth and limits, and trace one failed call.
18. If cost rises without a usage change, then check model tier and cache hit rate.
19. If an operational issue appears, then teach the symptom-to-cause path, not only fix it.
20. If a recurring issue happens, then add a runbook entry.
21. If an issue leaves the team, then follow the escalation path.
22. If a question asks who may reach an asset, then check the audience first, then the control.

### Checkpoint answers

| Screen | Question in 10 words | Answer |
|---|---|---|
| S03 A | Compliance procedure needs central updates and rollback. | Plugin distributed org-wide (or to all relevant groups) |
| S03 B | Capability for every member, no versioning needed. | Org-provisioned Skill (Organization settings > Skills) |
| S03 C | Coding convention shared on every project. | Claude Code project Skill |
| S03 D | Capability that partner products call programmatically. | API Skill (Messages API container) |
| S05 | Write one check for each verification dimension. | Correctness, security, maintainability, human understanding (model checks in S05) |
| S07 Q1 | Four departments, uneven adoption: best next move? | B. Champion per department, then batches |
| S07 Q2 | Identical procedure, revocable from one place: how distribute? | B. Org-managed plugin with targeting and rollback |
| S07 Q3 | AI code security issue slipped through: what was missing? | C. Verification checklist with a security dimension |
| S07 Q4 | Tests pass, author cannot explain the change: what now? | B. Hold until the author can explain it |
| S07 Q5 | Quality degraded for two months, no code change: look where? | B. Model or prompt change, or retrieval drift |

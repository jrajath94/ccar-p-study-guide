## Managing spend

### L3 · Managing spend

::: doll
**Layer 1. The idea.** Make every cap increase a prompt to look, not an automatic yes.

**Layer 2. Why.** The token pool is shared across the whole organization. A heavy month for one group draws from the pool that all groups share. Caps are not mandatory. An uncapped level is unlimited.

**Layer 3. How.** Billing has two parts: a per-member platform fee and pooled consumption. Four kinds of settings move spend. Three review habits keep spend managed.

**Layer 4. Exam edge.** A repeated raise can mean growing usage, or a cap set too low. Ask which one. Adjust settings for usage. Re-base the cap when the cap is the problem.
:::

#### How you are billed

Under a typical Enterprise agreement, you pay two things:

- A per-member platform fee.
- Pooled consumption, measured in tokens.

Tokens are small chunks of text. Claude counts them when it reads input and writes a response. Check your contract for the source of truth.

```mermaid
flowchart LR
  A[Platform fee per member] --> C[Enterprise bill]
  B[Pooled token consumption] --> C
```

| Billing path | How consumption is paid |
|---|---|
| Sales-assisted | Billed monthly in arrears |
| Self-serve Enterprise | You prepay credits. Usage pauses when the credits run out. |

- Longer prompts and longer conversations tend to cost more.
- Agentic surfaces, Cowork and Claude Code, take many steps on their own. They tend to use more per task.

::: trap
**Watch out.** Headcount does not drive the bill. Consumption drives it.
:::

::: trap
**Watch out.** Uncapped does not mean no spend. Any uncapped level is unlimited.
:::

#### Settings that move spend

```mermaid
mindmap
  Settings that move spend
    Model default and effort
    Organization instructions
    Customizations as reuse
    Member agentic habits
```

- **Model default and effort level.** Most members never touch the picker. A most capable model at a high effort level is the most expensive setup. Set a mid-range default. Choose a moderate default effort. Cap effort for the whole organization, or for routine work in a role.
- **Organization instructions.** They reach members inside the conversation, at the point of cost. Examples: keep answers short unless asked. Work from the files the task needs. Reserve the highest effort for work that needs it. This is soft steering, not a hard limit.
- **Customizations.** A skill loads only when a task calls for it. That is less token-intensive than sharing the prompt every time.
- **Projects.** Their instructions and files persist for everyone the project is shared with. That context is present in each project conversation, not loaded on demand.
- **Member agentic habits.** A task left running keeps drawing from the pool. Its owner may no longer manage it. Scheduled Cowork tasks keep consuming on their cadence. Scope each task. Point it at the files that matter. Delete scheduled tasks you no longer need.

#### Admin levers

- "Run Cowork in the cloud" is off by default on Enterprise plans. It decides whether Cowork sessions run on Anthropic infrastructure.
- A spend cap on a member pauses the usage of that member once the cap is reached.
- Members on the unified Claude experience run agentic work on Anthropic infrastructure, even with that setting off.

::: trap
**Watch out.** Projects are not loaded on demand like skills. Project context is present in each project conversation.
:::

::: trap
**Watch out.** The most capable model as default is not the safe choice. It is the most expensive configuration, and most usage runs on it.
:::

#### Reviewing before you raise

Three habits keep spend managed, not just capped.

1. **Question every increase.** Check that the extra spend is justified. It may be a symptom.
2. **Question every repeat.** Usage may be growing. Or the cap may sit below what members need.
3. **Review caps on a cadence, both ways.** Look for groups at their caps. Look for groups that underuse. Then you can act before the requests arrive.

```mermaid
flowchart TD
  A[Increase request] --> B[Question every increase]
  B --> C[Repeat raise on same group]
  C --> D[Usage is the symptom]
  C --> E[Cap is the symptom]
  D --> F[Adjust the settings]
  E --> G[Reset the cap base]
```

::: trap
**Watch out.** A repeated raise is not always growth. The cap may be set below real need, and that blocks real work.
:::

::: example
**Example.** Pluto set a mid-range model as the organization default. In month two, Platform hit its cap. The review showed most spend came from the most capable model running routine pull-request summaries. Pluto lowered the default model on the Engineering role. The cap stayed where it was. The next month, Platform ran under its cap with the same volume of work.
:::

#### Reading your spend

| Surface | What it answers | Use it for |
|---|---|---|
| Analytics dashboard | Adoption and spend trends: spend by model, top consumers, where usage is climbing | Your regular review |
| Analytics chat | Plain-language questions, such as who spent the most this month | A one-off question that needs no report |
| Analytics API | The same usage and cost data, pulled into your own finance tooling | Reconciliation and chargeback. A Primary Owner generates the key. |

- The Analytics API breaks usage and cost down by group.
- The analytics dashboard has a Groups view.
- The spend CSV is per member. Join it to your group mapping for a group view.
- The Analytics API reads usage. The Spend Limits API, from Lesson 9 in source, sets per-member caps.

::: trap
**Watch out.** The Analytics API does not set member caps. The Spend Limits API sets per-member caps.
:::

::: trap
**Watch out.** The spend CSV does not show groups. Join it to your group mapping first.
:::

#### Your decision and the review cadence

Your decision: What is your spend-governance posture? Where do the defaults sit, how often do you review, and what happens before a cap moves?

Answer key: Not in source. The source calls this a judgment call.

- Start monthly. Spend moves slowly once defaults are set.
- Tighten to weekly or biweekly while the picture forms. Examples: the first months of a rollout, a new surface or group coming online, or a budget with no headroom.
- Stretch back out when the need plateaus.
- A regulated group with spend that needs oversight gets its own review and owners. This sits on top of the organization cadence.
- The default model, effort caps, and review cadence can change as data comes in. Each change applies from that point.

::: key
**Remember.** Start the review monthly. Question every increase. Question every repeat.
:::

#### Lesson activity

Write these down:

| Item | What to write |
|---|---|
| Defaults | Organization default model, default effort level, and per-model effort caps |
| Custom roles | Default model and effort cap for any role that needs a different one |
| Cadence | Organization review cadence, and the first review on the calendar |
| Checks | The first three checks when an increase request comes in |
| Instructions | Three lines for your organization instructions |
| Member note | Guidance for members, in your own voice, as the rollout note |

Bring these to your budget owner: the defaults you propose, the review cadence and who runs it, and the rule before approving any increase. Record it in the work-along companion, section Lesson 10.

#### Set up resources

| Resource in source | What it covers |
|---|---|
| Claude Enterprise consumption guide | How usage is metered, plus Analytics chat, the Analytics API, and organization instructions |
| How am I billed for my Enterprise plan? | How the bill is calculated |
| Manage model access for your organization | Organization-wide and per-role model access and effort caps |
| Manage usage credits for Team and seat-based Enterprise plans | Buying, tracking, and topping up the credit pool |

The source ends this lesson by pointing to the next module, Visibility.

---

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Audit logs show what was said | Audit logs hold metadata only. For content, use the Compliance API. | L1 |
| Telemetry is the content record | The Compliance API is the record to rely on. Telemetry is optional. | L1 |
| Scope of an access key is fixed by role | Scope is chosen per key when the key is created. | L1 |
| Recording can start late with no gap | Gaps from a late start cannot be filled later. | L1 |
| Shorter retention brings back deleted content | Deleted content does not come back. | L1 |
| There is a zero-retention option | There is no zero-retention option. The shortest custom window is 30 days. | L1 |
| Compliance API returns content that retention removed | It cannot return chats, files, or local session transcripts that retention removed. | L1 |
| Separate data needs a shorter retention window | Full separation is an organization question, not a retention setting. | L1 |
| Metadata in telemetry is harmless | It includes members' email addresses and folder paths. Filter them if required. | L1 |
| A 1σ reading is an incident | The 1σ tier only logs. | L2 |
| 3σ lets Claude act freely | At 3σ, Claude may only open a PR or run a pre-approved runbook. | L2 |
| Detection uses a model to decide | Detection is deterministic. No model is involved. | L2 |
| A drift rule is a 3σ event | A drift rule counts as 2σ. | L2 |
| Claude Tag runs in Teams | Claude Tag is in public beta in Slack, per the source. | L2 |
| Agent fixes merge straight to the codebase | Fixes go through the normal PR review gate. | L2 |
| Most capable default model is the safe choice | It is the most expensive. Use a mid-range default. | L3 |
| Uncapped means no spend | Uncapped means unlimited. | L3 |
| Projects load like skills, on demand | Project context is present in each project conversation. | L3 |
| Analytics API sets member caps | The Analytics API reads usage. The Spend Limits API sets caps. | L3 |
| A repeated raise always means growth | It may mean the cap is set too low. Ask which. | L3 |
| Scheduled Cowork tasks stop when the owner leaves | They keep consuming on their cadence. | L3 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Lesson count in this course | 3 | L1 to L3 |
| Estimated time, Visibility | 11 minutes | L1 |
| Estimated time, Managing spend | 11 minutes | L3 |
| Visibility position | Fifth of five decisions | L1 |
| Spend position | Fourth of five decisions | L3 |
| Shortest custom retention window | 30 days | L1 |
| Default retention | Kept indefinitely until deleted | L1 |
| Activity feed retention | Six years, whatever the window | L1 |
| Remote session transcripts retention | Six years, unless a member deletes sooner | L1 |
| Local session transcripts, HIPAA readiness on | 30 days from capture | L1 |
| Cowork export content, default | Off | L1 |
| Device policy for Cowork content | otlpContentCapture | L1 |
| Primary Owner key scope | Every organization under the parent | L1 |
| Owner key scope | The organization of that Owner only | L1 |
| Stage name | Stage 6: Maintain | L2 |
| Baseline window for the mean | Last 30 days of hourly readings | L2 |
| Hourly readings per month | 720 | L2 |
| Bell-curve share above 1σ | About one in six | L2 |
| Bell-curve share above 2σ | About one in 44 | L2 |
| Bell-curve share above 3σ | About one in 740 | L2 |
| Western Electric rule A | Four of the last five readings above 1σ | L2 |
| Western Electric rule B | Eight readings in a row above the mean | L2 |
| Western Electric source | A 1956 quality control handbook | L2 |
| Claude Tag availability | Public beta, currently in Slack | L2 |
| Portal cache | 60 seconds | L2 |
| claims-core limit | 50 requests a second | L2 |
| Release that changed the cache | 4f2c9e1 at 13:52, CACHE_SECONDS from 60 to 0 | L2 |
| Rollback | Runbook run at 14:02, version 8c41d07 live at 14:04 | L2 |
| Billing for self-serve Enterprise | Prepaid credits | L3 |
| Billing for sales-assisted | Monthly in arrears | L3 |
| Run Cowork in the cloud, default on Enterprise | Off | L3 |
| Starting review cadence | Monthly | L3 |
| Tighter review cadence | Weekly or biweekly | L3 |
| Analytics API role | Reads usage | L3 |
| Spend Limits API role | Sets per-member caps | L3 |

## Self-test

1. What are the three pieces of visibility?
2. Which record holds conversation content: audit logs or the Compliance API?
3. What is the shortest custom retention window?
4. Is there a zero-retention option?
5. How long are activity feed events kept?
6. What is the default retention setting?
7. What does the otlpContentCapture policy turn on?
8. Who enables the Compliance API?
9. What is the Stage 6 confidence gate?
10. What does the 1σ tier do?
11. What may Claude do at 3σ?
12. How many hourly readings are in a 30-day month?
13. Name the two Western Electric drift rules.
14. Which tier does a drift rule count as?
15. Where is Claude Tag in public beta?
16. What drives the bill: headcount or consumption?
17. Which setting is off by default on Enterprise plans?
18. Which API sets per-member caps?
19. What is the starting review cadence?
20. A cap keeps getting raised. What must you check?

### Answers

1. The Compliance API, OpenTelemetry, and retention.
2. The Compliance API. Audit logs hold metadata only.
3. 30 days.
4. No.
5. Six years, whatever window you set.
6. Kept indefinitely until you or members delete it.
7. Prompt text, responses from Claude, and tool inputs in the Cowork export.
8. The Primary Owner.
9. A deterministic check or an adversarial reviewing agent. It decides whether output continues or goes to a human.
10. It only logs.
11. Open a PR into the review gate, or trigger a pre-approved runbook.
12. 720.
13. Four of the last five readings above 1σ. Eight readings in a row above the mean.
14. 2σ.
15. Slack.
16. Consumption.
17. Run Cowork in the cloud.
18. The Spend Limits API.
19. Monthly.
20. Whether usage is growing or the cap is set too low.

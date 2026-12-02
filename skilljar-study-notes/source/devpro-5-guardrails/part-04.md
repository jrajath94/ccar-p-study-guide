## Claude Tag

Claude Tag is the largest lesson in the source. It is split across two notes parts. This part covers the setup.

### L8 · Claude Tag admin guide

::: doll
**Layer 1. The idea.** Claude Tag is Claude working in your team's Slack channels. It has its own accounts in your tools.

**Layer 2. Why.** Teams want Claude where they already talk. The admin must control who uses it, what it can reach, and what it costs.

**Layer 3. How.** Pair one Slack workspace with one Claude organization. Set access in scopes. Fund the usage balance. Launch. Then give Claude Tag its own accounts in your tools.

**Layer 4. Exam edge.** Plan, Owner role, and data rules can rule out a setup. Check them first. The narrowest scope supplies the credential, with no fallback.
:::

The source says Claude Tag is in public beta.

#### Before you start

| Requirement | What the source says |
|---|---|
| Plan | A Team or Enterprise plan. Individual plans and third-party deployments do not qualify. |
| Owner | An Owner or Primary Owner in the Claude organization that holds the pairing. Pairing is Owner-only. |
| Slack workspace admin | Installs the app and generates the pairing code. On Enterprise Grid, a Grid org admin also qualifies. |
| Funded usage balance | On a Team plan, Claude Tag does not answer in channels until the balance is funded. |
| IP allowlist | If a connected service restricts by source IP, add Anthropic's published egress range now. Enterprise changes can take days. |
| Data settings | A Claude organization with ZDR, CMEK, or Anthropic's HIPAA configuration for Claude Code and Cowork in local mode does not permit Claude Tag. |
| Scheduled tasks | Enabled in Organization settings › Capabilities › Remote sessions. Until then, every mention and DM gets an "unavailable" reply. |
| One organization | A Slack workspace, or Enterprise Grid, pairs with one Claude organization at a time. |

The pairing code is single-use. It expires 15 minutes after it is generated. Coordinate so both people are online at the same time.

```mermaid
flowchart LR
  A[Plan Team or Enterprise] --> B[Owner holds pairing]
  B --> C[Slack admin makes code]
  C --> D[Code expires in 15 minutes]
  D --> E[Pairing done]
```

::: trap
**Watch out.** An Owner in a different Claude organization does not help. The Owner must hold the pairing organization.
:::

::: trap
**Watch out.** A Claude organization with ZDR, CMEK, or the HIPAA configuration cannot run Claude Tag. Ask your account team about a separate organization.
:::

#### The six decisions you own

The source lists six decisions. Use this list to work out which one a question touches.

| # | Decision | What it covers |
|---|---|---|
| 1 | Where Claude Tag lives | The paired workspace and the channels it works in |
| 2 | Who steers it | Owners hold admin controls. Channel members shape their own channel. |
| 3 | What it can touch | Repositories, credentials, connections, and plugins, in access bundles |
| 4 | How it behaves | Ambient or mention-only, set by a switch, plus written instructions |
| 5 | What it remembers | Channel and workspace memory you can open, edit, and delete |
| 6 | What it costs | A monthly ceiling for the organization and a limit per channel |

```mermaid
mindmap
  root[Claude Tag decisions]
    Where it lives
    Who steers it
    What it can touch
    How it behaves
    What it remembers
    What it costs
```

#### The settings map

Claude Tag settings sit on five surfaces. Each one controls a different type of setting.

| Surface | Who changes it | What it controls |
|---|---|---|
| Claude Tag admin page, Organization settings › Products | An Owner. On Enterprise, a Claude Tag admin can manage most of it. | Access, custom instructions, default model, where Claude Tag may operate, each channel's Respond automatically switch |
| Usage page, Organization settings › Usage | An Owner or Admin | Organization spend limit, per-channel limits, per-channel spend |
| Configure link in the footer of Claude's Slack replies | Channel members in your Claude organization | That channel's Respond automatically switch, instructions, and plugins |
| Personal connectors, Customize › Connectors | Each user | Which of their own tools apply in their one-to-one DMs |
| Analytics page, Analytics › Claude Tag | Anyone who can view the Analytics dashboard | Read-only spend to date, projected spend, spend by channel and kind of work |

::: trap
**Watch out.** The built-in Admin role cannot pair a workspace, manage access bundles, or open the Activity page. Those need an Owner.
:::

#### Scopes and inheritance

Access is packaged into access bundles. Bundles attach to scopes. There are three scopes.
1. The Slack page. This is the organization-wide root.
2. A workspace. Everything Claude Tag does in that paired workspace.
3. A single channel. Just that one room.

```mermaid
flowchart TD
  A[Slack page root scope] --> B[Workspace scope]
  B --> C[Channel scope]
  C --> D[Channel sees the union of all three]
```

Rules for scopes, from the source:
- Scopes stack downward. A channel sees everything above it, plus its own.
- Narrower scopes only add. Detaching a channel's bundle removes only that channel's additions.
- Same host, two credentials: the narrowest scope supplies the credential. Channel beats workspace beats the Slack page.
- There is no fallback. If the winning credential returns 401 or 403, Claude Tag does not retry with the next one.
- Custom instructions concatenate top-down: Slack first, then workspace, then channel.
- A running thread keeps the skills, plugins, and instructions it began with.
- Connections and domain rules apply on every request. A connection added mid-thread works if you name the service.
- After any configuration change, test from a new top-level thread.

::: trap
**Watch out.** "Claude Tag will retry with the workspace credential if the channel one fails." No. There is no fallback. A 401 or 403 stops there.
:::

::: trap
**Watch out.** A bundle on a public channel is open to everyone who joins. The join policy becomes the real access control.
:::

::: key
**Remember.** Scopes stack downward. The narrowest scope wins the credential. Instructions add up from Slack to workspace to channel.
:::

#### Get live: the setup steps

Most steps run on one page. That page is Organization settings › Products › Claude Tag. Two steps happen in Slack: installing the app and sending the connect message.

```mermaid
flowchart TD
  A[Step 1 Pair Slack workspace] --> B[Step 2 Connect GitHub and choose repositories]
  B --> C[Step 3 Buy usage credits]
  C --> D[Step 4 Launch Claude Tag]
  D --> E[After launch give access to tools]
```

#### Step 1. Pair your Slack workspace

- A Slack workspace admin adds the Claude app from the Slack Marketplace.
- In a channel with no guests that belongs only to this workspace, run /invite @Claude.
- Send @Claude connect as a new message with no other text.
- Claude replies with a one-time pairing code. Only you can see it.
- Paste the code into the Paste the pairing code field. Click Pair workspace.

Pairing takes no one's existing access. It creates a new participant in Slack. That participant has no access to external systems until an Owner adds connections.

On Slack Enterprise Grid, the reply carries two codes. A workspace_ code pairs one workspace. An enterprise_ code pairs the whole grid. One-to-one DMs work only for people whose home workspace is paired.

Where Claude Tag can reply:
- Pairing covers the whole workspace.
- It joins the public channels you select at launch.
- After that, members bring it into one channel at a time.
- It joins on its own only where an admin set an auto-join channel-name rule.

#### Step 2. Connect GitHub, then choose repositories

- If your GitHub organization lacks the Claude GitHub App, this step appears.
- An owner of the GitHub organization installs the app here.
- The repository picker lists one row per GitHub organization. You can connect all, or pick specific ones.
- Treat the picker's grants as a floor. Bundles on a workspace or channel add more.
- The real ceiling sits in the Claude GitHub App installation's repository selection on github.com.
- You can skip this step and grant repositories later from the admin page.

#### After launch: give Claude Tag its own tool accounts

Claude Tag needs its own account in each tool. It acts as itself, not as you. A member's own connector is separate.

The four sub-steps:
1. Create an email address for Claude Tag.
2. Invite it to each tool, scoped to only what it needs.
3. Create an API key as Claude Tag in each tool.
4. On the Claude Tag page, open Claude's access, select the Connectors tab, and add each key.

::: trap
**Watch out.** A service's first key is on in every channel once you save it. Read where a new connector applies before you save.
:::

#### Step 3. Buy usage credits

- Claude Tag draws on your organization's usage balance. Channel messages and tool actions both draw from it.
- Type an amount of $5 or more. Confirm the total.
- Buy now charges your saved card.
- You can skip and fund later from the Usage page. Claude Tag stays silent in channels until the balance is funded.

Some organizations do not see this step. Examples are invoiced organizations. Others bill in a currency other than US dollars. Others already have credits loaded. They see a monthly spend-limit picker at launch. "Unlimited" is a choice you have to make on purpose.

#### Step 4. Launch Claude Tag

- If the step lists public channels, select at least one. Launch stays unavailable until you do.
- The toggle "Let members know they can now tag Claude" is on by default. It makes Claude Tag DM each member. Those messages do not count toward billing.
- Turn the toggle off until your pilot channel runs well.
- Press Launch Claude Tag.

::: example
**Example.** Pilot setup. Pair the workspace. Fund the balance. Launch with one public channel. Turn off the member DM toggle until the pilot works.
:::

::: check
**Checkpoint.** A Team plan workspace is paired. Why does Claude Tag stay silent in channels?

**Answer.** The usage balance is not funded.

**Why.** The source says Claude Tag does not answer in channels on a Team plan until the balance is funded. Funding the balance fixes it.
:::

::: check
**Checkpoint.** How long is a pairing code valid?

**Answer.** 15 minutes after it is generated. It is single-use.

**Why.** The source says the code is single-use and expires 15 minutes after generation. Coordinate so the Slack admin and the Owner are both online.
:::

## Claude Tag (continued)

This part covers access, identity, data safety, members, cost, review, and rollout for Claude Tag.

#### Who can use Claude Tag

One toggle decides who may use Claude Tag. It sits on the Slack page's Advanced tab, under Access.
- Team plan: Restrict to your organization.
- Enterprise plan: Restrict to roles with Claude Tag access.
- The toggle applies to channels and direct messages alike.

| Toggle state | Who can use Claude Tag |
|---|---|
| Off (the default) | Anyone in the workspace, with or without a Claude account, in channels |
| On | Only Slack users with a Claude account in your organization |

With the toggle off, a person without a Claude account can DM Claude Tag for a limited time. That time is paid by your organization. Section 6 of the source gives the limits. After that, Claude Tag asks them to connect an account.

On Enterprise, every built-in role grants the Claude Tag in Slack capability. To narrow it, create a custom role.

::: trap
**Watch out.** Three settings sound alike. The toggle controls who can invoke Claude Tag. Scope switches control where it answers. Bundles control credentials.
:::

| # | Setting | What it controls | Where you set it |
|---|---|---|---|
| 1 | Who can invoke it | Which people can address Claude Tag at all | The member-access toggle |
| 2 | Where it answers | Which channels and workspaces respond | Each scope's enable switch, Claude Tag version under Advanced, and the guest setting |
| 3 | What it can touch | Credentials and repositories | Access bundles bound to scopes. Only this one controls credentials. |

#### Scope switches and Inherit

- Turning a scope's switch off stops Claude Tag there.
- A workspace or channel with its own On setting stays on, even when the scope above is off.
- To follow the scope above again, set Claude Tag version to Inherit. Or use the Use inherited setting link.
- On a Team plan, you usually see one Respond in channels switch on the Slack page. It turns Claude Tag on or off across every connected workspace.

#### Guests and Slack Connect

Claude Tag is off in any channel that has a Slack guest. The exception is when the guest setting is Channel only or Full access.

| Guest setting | Result |
|---|---|
| Restrict (the default) | No reply where a guest is present. Silent in Slack Connect channels. |
| Channel only | Answers using only what is set directly on the channel. No memory, skills, or inherited items. |
| Full access | Uses everything the scope gives it. Workspace search is unavailable while a guest is present. |

- Under both Channel only and Full access, guests can read what Claude Tag posts.
- Channel only takes effect only on scopes set to New.
- Treat the channel's instructions as visible to guests.

::: trap
**Watch out.** Full access does not mean full search. Workspace search is off while a guest is present.
:::

#### Grid-shared channels

Claude Tag answers in a channel shared across Enterprise Grid workspaces. That happens only when every one of those workspaces is paired. Even then, only the Slack page's settings apply. Workspace and channel bundles, instructions, and memory do not reach it. The source says there is no per-channel override there.

#### The Legacy version

- Legacy is the earlier Claude in Slack.
- Legacy no longer answers in channels of a paired workspace.
- You cannot switch a scope to Legacy.
- Direct messages are not affected.
- A channel still on Legacy answers a mention only with a notice that the legacy bot is retired.
- To fix it, set Claude Tag version to New on the channel, or on the scope it inherits from.

#### Claude's access: the Channels tab

- The Slack page sits at the top. It is the organization-wide root.
- Each paired workspace sits under it. Its channels sit under the workspace.
- A channel appears automatically once Claude Tag is added to it.
- To set up a public channel early, find it under Channels Claude is not in in the search results.

#### A scope's page

- General tab: the enable switch and the instructions.
- A workspace or channel General tab also holds Model.
- A channel's General tab also holds Respond automatically.
- Respond automatically is on by default. Turn it off, and Claude Tag replies only when mentioned.
- Channel members can flip it by asking, unless Channel member edits is set to Block.

#### Reading the access table

A channel's Claude's access table shows the final answer. It unions the channel's bundles, the workspace's, and the root's. Each item is labeled with its source.

The source gives an example question. Can Claude reach Datadog from this channel? Open the channel's page and read the table. Do not reason from inheritance.

#### The Advanced tab

- Claude Tag version: New, or Inherit on workspaces and channels.
- Auto mode allow rules: plain-sentence rules that pre-approve some actions. Keep each rule narrow.
- Environment: sets the network access level for the scope's sessions.
- Channel name rules: blocked channel patterns keep Claude Tag out. Auto-join channel patterns add it to new public channels.
- How should Claude work in channels with guests: Restrict, Channel only, or Full access.
- Channel member edits: whether members can change the channel's settings from the Configure link.

::: trap
**Watch out.** Environment can show Organization default, even when a workspace or the Slack page sets an environment. Check those too.
:::

#### Who can do what

| Who | What they can do |
|---|---|
| Built-in Admin role | Cannot pair a workspace, manage access bundles, or open the Activity page or memory files |
| Claude Tag admin, Enterprise | Most of the Claude Tag admin page. Access bundles, workspace and channel settings, on and off switches, channel managers, and the guest setting Restrict or Channel only |
| Channel manager, Enterprise | Creates a bundle for an assigned channel. Edits its connections and plugins. Edits the channel's instructions and default model. Cannot pair a workspace. |
| Channel members | Work inside the channel. Memory, routines, and the Configure page. |

Even on Enterprise, these stay Owner-only:
- The switch that turns Claude Tag on or off for the whole organization.
- Allow direct messages.
- The member-access restriction.
- Pairing or disconnecting a workspace.
- Channel name rules and the bundles on them.
- Full access or Inherit for guests.

#### The identity model

In a channel, Claude Tag acts with its own service accounts.

| Where | Claude Tag's account |
|---|---|
| In Slack | The Claude app |
| On code | The Claude GitHub App |
| In every other tool | The service account you provisioned |

Points from the source:
- Every action through a channel's connections is attributable to Claude Tag. That makes the audit clean.
- Grant read broadly. Grant write narrowly, per team's bundle.
- Pull requests are authored by the Claude GitHub App. Required-review branch protection still asks for a human approval.
- GitHub blocks only the PR's author from approving. Under Legacy, the asker was the author.
- To make sure a second person reviews, require two approving reviews. Dismiss stale approvals on new commits.

Direct messages are the exception.

```mermaid
flowchart TD
  A[Request arrives] --> B[Channel]
  A --> C[Group DM]
  A --> D[One to one DM]
  B --> E[Claude Tag service accounts]
  C --> E
  D --> F[Connected account personal]
  D --> G[Not connected limited time as Claude Tag]
```

- A DM from someone with a connected Claude account runs on that account. It uses their personal connectors. It bills to their seat. It is attributed to them.
- A DM from someone without a connected account runs as Claude Tag. It gets the access bundles of a channel they created. It gets no personal connectors.
- A group DM works like a channel. It uses service accounts and the workspace and organization access.

#### Credentials never reach the sandbox

- Each channel task runs in an isolated sandbox. There is one sandbox per thread.
- The sandbox holds no keys.
- When work needs an outside system, the request crosses Agent Proxy. Agent Proxy checks it against your rules and attaches the matching credential.
- A request that matches no connection rule, no domain entry, and no environment setting is blocked.
- Only HTTP and HTTPS cross.

```mermaid
flowchart LR
  A[Sandbox holds no keys] --> B[Agent Proxy checks rules]
  B --> C[Credential attached at the proxy]
  C --> D[Outside system]
  B --> E[No matching rule is blocked]
```

Environment levels from the source:
- The default starts at the Trusted access network level. It covers a documented set of package registries and developer hosts.
- For broader access, create an organization-shared environment. Use the Cloud environments page in Organization settings.
- Full access allows any domain. Pin the environment on the scope.
- Do not create it at claude.ai/code. Those environments belong to one account and never appear in the picker.
- Allow-all egress is a * domain entry with its ports listed. It lets any host through on those ports, with no credential.
- Web search runs on Anthropic's servers, outside these layers.

#### Companies that handle PHI

PHI means protected health information.

- Claude Tag is public beta.
- The source says it is not a HIPAA-eligible service under Anthropic's Business Associate Agreement (BAA).
- Do not submit PHI to Claude Tag.
- If your Claude organization has the HIPAA configuration, Claude Tag is not available there.
- The source says whether your deployment meets HIPAA is a decision for your compliance team.

The recommended configuration in the source:
1. Run Claude Tag as an allowlist. Turn off Respond in all channels at the top of the Slack page's General tab.
2. Set any workspace or channel with its own On setting back to Inherit.
3. Turn on Enable Claude Tag in this channel only for channels you approve.
4. A mention anywhere else gets a disabled notice, not a reply.
5. Turn off Allow direct messages. Every interaction then happens in channels.
6. Never invite Claude Tag to a PHI-bearing channel.
7. Never connect PHI-bearing systems, such as the EHR and clinical tools.
8. Read each approved channel's Claude's access table to confirm the set.
9. Review memory files, the Activity page, and published artifacts.

Other points:
- Per-scope switches are an Enterprise capability.
- On a Team plan, use blocked channel patterns. Team plans cannot enable HIPAA.
- If PHI may be present and you are on a Team plan, do not deploy Claude Tag in that workspace.
- Turning off DMs does not keep members' own connectors out of channels.
- A connector you block under Organization settings › Connectors stays blocked in channels too.
- On Enterprise, an Owner can require human review of every message. That setting is in the Personal connectors settings on the Claude Tag admin page.
- If PHI reaches a channel, follow Anthropic's steps. Leave the PHI itself out of any email to Anthropic.

::: trap
**Watch out.** "Turning off DMs keeps everything out of channels." No. Members' own connectors can still serve requests in channels once they allow it.
:::

::: key
**Remember.** For PHI, use an allowlist of approved channels. Never connect PHI systems. Never submit PHI to Claude Tag.
:::

#### Retention and deletion

Deleting a memory file does not delete transcripts. No control deletes a single thread's transcript.

| Control | What it deletes |
|---|---|
| Disconnect under Connected workspaces, on the Slack page's General tab | The workspace's Claude Tag data. That includes sessions and transcripts, memory, channel routines, published artifacts, scopes, and members' account links. |
| Remove this scope, in the ⋯ menu on the channel's page | That channel's transcripts, memory, routines, and published artifacts |

Neither control reaches these items:
- Pages, tickets, and pull requests created in your connected tools. Those are yours to clean up.
- Notes saved to shared workspace memory from a channel's sessions. Disconnecting the workspace does delete those.

::: check
**Checkpoint.** A channel's scope is removed. Does that delete notes saved to shared workspace memory?

**Answer.** No.

**Why.** The source says removing a channel's scope does not reach notes saved to shared workspace memory. Disconnecting the whole workspace does delete them.
:::

#### What members do, and what you control

Claude Tag is one Claude per channel, shared by everyone in it. A mention guarantees a reply. A mention is not required for one.

It reads the channels it was added to. It can keyword-search public channels across the workspace. It cannot read private channels it is not in.

| Where the message is | Reply without a mention? |
|---|---|
| A one-to-one direct message | Yes, where DMs are enabled |
| A thread it is already in | Yes, until someone quiets the thread |
| A channel, top level | Sometimes, when it judges it can answer or take the task |
| A group DM with Claude, top level | Sometimes, as in a channel |

A one-to-one DM works only when all four settings allow it:
- Allow direct messages is on.
- The person has a connected Claude account. Or they are a full workspace member, not a guest, within the limited time.
- The member-access restriction includes them.
- Their home workspace is paired. This applies to Enterprise Grid only.

Group DMs stop in three cases. The first is a Slack Connect group with another company. The second is a workspace still on Legacy. The third is Enterprise Grid members who share no workspace.

#### Quieting a channel

- Anyone in the channel can ask Claude Tag to quiet down.
- A channel member in your Claude organization can flip Respond automatically on the Configure page.
- An Owner or Claude Tag admin can switch it on the channel's page in Organization settings.
- With Channel member edits set to Block, Claude Tag declines the change when asked in Slack.
- To quiet one thread, say so in that thread.
- To remove Claude Tag from a channel, use /remove @Claude.

Commands. Send @Claude followed by the exact command word.

| Command | Effect |
|---|---|
| !mute | Quiets a thread. Muting is per thread. |
| !unmute | Undoes a mute |
| !restart | Resets a stuck or wrong-context session |
| !configure | Returns the link to this channel's Configure page |
| !status | Asks whether Claude Tag is still working. Only you see the answer. |

The source also lists !fork, !help, !feedback, and !scheduled.

Two surprises from the source:
- A 👎 on one of Claude Tag's replies mutes that thread. A mention with a request brings it back.
- If many messages pile up since Claude Tag last posted, it stops reading the channel. Unprompted replies stop with it. It does not announce this. A mention restarts the reading.

#### Hard boundaries

Respond automatically and the mute commands are guidance. There is no organization-wide mention-only switch. For an enforced boundary, use these controls.

| Enforced control | What it stops |
|---|---|
| The spend limit | New work in a channel once either limit is reached |
| The member-access toggle | Who can use Claude Tag at all |
| A connector blocked under Organization settings › Connectors | That connector, when a member's own connectors serve a channel request |
| Enable Claude Tag in Slack, turned off | Everything, DMs included |
| A scope's enable switch, turned off | That workspace or channel. A scope beneath it with its own On stays on until it is set to Inherit. |

#### Memory

- Claude Tag records memories as it works.
- Public channels add to the shared workspace memory. A note saved from one public channel is available in another.
- A private channel reads the shared workspace memory. It writes only to its own store.
- Nothing learned in a private channel goes to the shared pool.
- Direct messages and other workspaces stay separate.
- An Owner opens View memory files from the ⋯ menu on a workspace's or channel's page. Owners can read, edit, or delete them.
- Anyone in the channel can ask Claude Tag what it remembers.

#### Cost

- Channel work and group DM work bill to the organization's usage balance.
- The spend limit caps how much of that balance Claude Tag can draw each month.
- One-to-one DMs from someone with a connected account bill to that user's seat.
- Someone without a connected account can DM for a limited time. It ends at the first limit reached: 7 days, $50 of usage, or 50 sessions. The usage limit is your default channel limit, if that is lower.

Where the limits live: the Usage page, not the Claude Tag settings page.
- The organization-wide limit for the month.
- The default limit for channels without their own limit.
- One row per channel, with its spend against its limit or the default.
- A channel with its limit set to none shows No spend limit.

Claude Tag declines new work when either limit is reached. The organization-wide limit and the channel's own limit both count.

Other cost facts from the source:
- Limits are enforced at list price. They reset each month.
- Promotional-credit usage shows as $0.00 on the Usage page. Read the List price column on the Analytics page instead.
- At a limit, Claude Tag tells the requester in the thread.
- A throughput limit can also pause work. Raising the spend limit does not clear it.
- Spend is shown per channel, not per user. On Enterprise, the Analytics API cost report can show per-user rows, grouped by claude_tag_user_id.
- In a high-volume channel, turn off Respond automatically first. Then adjust the limit.

#### Review what Claude Tag has done

The Activity page is under Claude Tag in Organization settings. It opens for Owners, not the built-in Admin role. It shows:
- Scheduled work.
- Memory files.
- An hourly export of network calls Claude Tag made through Agent Proxy.

The source says the Activity page does not log every task. Records live in four places:
1. The Slack thread. The plan, progress, and result are visible to the channel.
2. The work itself. Commits and pull requests show the Claude GitHub App and link back to the thread.
3. Each system's own log. Actions through a connection appear there under the service account.
4. The Claude organization's audit log, read through the Compliance API. It records admin changes, not tasks.

#### Rollout in rings

The source says to widen in rings. Each ring earns the next.

```mermaid
flowchart LR
  A[Ring one pilot channel] --> B[Ring two one team with instructions]
  B --> C[Ring three everyone who asks]
```

- Ring one: a single pilot channel that your admin team uses.
- Ring two: one team with real work and its own instructions.
- Ring three: everyone who asks. By then, budgets and habits are routine.

Day one checklist, in order, from the source:
1. Pair the workspace. Then limit Claude Tag to the pilot channel.
2. Connect GitHub and the other tools. Create Claude Tag's own account in each.
3. Fund usage and set limits. Set a limit on the pilot channel from the Usage page.
4. Decide who may use Claude Tag. Use the restriction toggle.
5. Bind the pilot channel's access. Keep elevated credentials on private-channel scopes.
6. Write the pilot channel's instructions. Turn off Respond automatically if it should stay quiet.
7. Run one test task. Confirm the action appears in that tool's audit log under Claude Tag's account.

Watch the first week. Then stop watching. Widen only after the checklist is routine.

::: check
**Checkpoint.** A channel's spend reaches its own limit. Does Claude Tag stop work in that channel?

**Answer.** Yes. It declines new work there.

**Why.** The source says Claude Tag declines new work when either the organization-wide limit or the channel's own limit is reached. The channel limit applies on its own.
:::

#### FAQ from the source

| Question | Answer in the source |
|---|---|
| Where do I see every channel Claude Tag works in? | The Channels tab under Claude's access. Spend is on the Usage page. |
| Can I make it mention-only for the whole organization? | No. The switch is per channel. |
| Whose permissions does Claude Tag use? | Its own service accounts in channels and group DMs. In one-to-one DMs, the asker's own account. |
| Can I block it from a channel before someone invites it? | Yes. Use a blocked channel pattern, or the channel's own enable switch. |
| Can I read or delete what it remembers? | Yes. An Owner uses the ⋯ menu. Anyone in the channel can ask. |
| Can I cap spend per user? | No. Limits are per organization and per channel. |
| Can I bill back by user? | Yes, on Enterprise, through the Analytics API cost report. |

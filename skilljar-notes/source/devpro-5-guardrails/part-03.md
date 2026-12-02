## MCP and Connectors

This section covers third-party services. It covers how to connect them and how to limit their access.

### L6 · MCP

::: doll
**Layer 1. The idea.** MCP connects Claude to third-party services. The service provider keeps the integration current.

**Layer 2. Why.** Custom wrappers break when an API changes. Maintaining them is slow. MCP moves that work to the provider.

**Layer 3. How.** Declare the server in mcp_servers. Add an mcp_toolset entry in tools. Claude finds the tools and their schemas.

**Layer 4. Exam edge.** Default access is all tools. Disable by default, then enable each tool you want. MCP is beta, so send the beta header.
:::

#### Maintenance decides it

The example in the source: an agent that pulls tasks from Asana, checks Google Calendar, and searches Slack. With custom tools, you write and maintain three wrappers. Asana, Slack, and Google each publish their own MCP server. When their API changes, they update their server. You change nothing.

#### Tools, skills, or MCP

| Feature | Job | Who maintains it |
|---|---|---|
| Tools | Connect to your internal systems, such as your database, tracker, or proprietary APIs | You |
| Skills | Teach a procedure, such as a report template or review checklist | You, as instructions |
| MCP | Connect to third-party services | The service provider |

Short version from the source: tools are for your stuff. Skills are for your processes. MCP is for everyone else's stuff.

#### Connect to a server

The source uses the Linear MCP server as the example. The token sits in a .env file.

```python
import os
import anthropic

client = anthropic.Anthropic()

response = client.beta.messages.create(
    model="claude-opus-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "What tools do you have available?"}
    ],
    mcp_servers=[
        {
            "type": "url",
            "url": "https://mcp.linear.app/mcp",
            "name": "linear",
            "authorization_token": os.environ["LINEAR_MCP_TOKEN"],
        }
    ],
    tools=[
        {
            "type": "mcp_toolset",
            "mcp_server_name": "linear",
        }
    ],
    betas=["mcp-client-2025-11-20"],
)

print(response)
```

- The mcp_servers key declares the connection. It has a type, a URL, a name, and an optional auth token.
- The mcp_toolset entry sets which tools Claude can use. The default is all of them.
- No tool schema is written by hand. Claude introspects the server.
- The MCP connector is in beta. Keep the beta header in the request.

```mermaid
flowchart LR
  A[Declare server entry] --> B[Add toolset entry in tools]
  B --> C[Claude introspects server]
  C --> D[Claude picks a tool and calls it]
```

#### Filter which tools Claude can use

Reasons to filter: no write permission, and fewer tool definitions in context. Pattern from the source: disable everything by default, then enable the tools you want.

```python
tools=[
    {
        "type": "mcp_toolset",
        "mcp_server_name": "slack",
        "default_config": {
            "enabled": False,
        },
        "configs": {
            "search_messages": {"enabled": True},
            "list_channels": {"enabled": True},
        },
    }
]
```

Result: Claude can search messages and list channels. It cannot post or delete. Use this to keep a service read-only.

::: trap
**Watch out.** "I write a wrapper for each service." Not with MCP. The provider publishes and maintains the server.
:::

::: trap
**Watch out.** "Leaving the toolset open is fine." The default enables all tools. Use default_config with enabled False to limit it.
:::

::: key
**Remember.** Tools for your data. Skills for your process. MCP for third-party services. Turn off by default to keep a server read-only.
:::

::: check
**Checkpoint.** How do you make a Slack MCP server read-only for Claude?

**Answer.** Set default_config to enabled False. Then enable only search_messages and list_channels in configs.

**Why.** The default enables all tools. The disabled default plus two enabled configs leaves read tools only. Enabling every tool would let Claude post or delete.
:::

### L7 · Connectors

::: doll
**Layer 1. The idea.** A connector gives Claude access to another app, such as a drive, wiki, or ticket tracker.

**Layer 2. Why.** Live work context saves copy and paste. That reach is also the risk. So access goes through three gates.

**Layer 3. How.** All three gates must be open. Organization, role, and member. You set the first two. The member sets the third. Choose read-only or read-write per group.

**Layer 4. Exam edge.** Write access needs a different sign-off than read access. Narrowing access breaks workflows built on it.
:::

The source calls this the second of five decisions, Access.

#### The three gates

All three gates must be open. Claude cannot reach the connector's data if any gate is closed.

| Gate | What it controls | Set by | If it is closed |
|---|---|---|---|
| Organization gate | Whether the connector is available in your organization at all | An Owner or Primary Owner | Nobody sees the connector, regardless of role |
| Role gate | Whether a group's role includes the connector | An Owner or Primary Owner | Some groups have the connector. This member's group does not. |
| Member gate | Whether this member connected their own account | The member | The connector is granted, but not usable until this member connects |

```mermaid
flowchart LR
  A[Organization gate] --> B[Role gate]
  B --> C[Member gate]
  C --> D[Claude uses the connector]
```

#### Custom roles and default settings

- Custom roles that existed before were set to "Always allow" on every connector.
- Those roles keep that access until you narrow them.
- A new role starts at "Needs approval" on every connector. Members confirm each call.
- Check each role's Connectors tab.

#### Your three controls

Within the organization and role gates, you hold three controls:
1. The connectors you add to your organization.
2. Per-group scoping. Which groups get each connector.
3. Access depth, where offered. Read-only or read-write.

Each connector's write and delete tools can be set to "Always allow", "Needs approval", or "Blocked". Blocking them holds the connector to read-only.

Claude inherits the member's own permissions in the source system. If a member cannot access a file, channel, or record, Claude cannot either.

#### Enterprise-managed authorization (EMA)

By default, the member gate belongs to the member. EMA moves it to the organization.
- You provision access through your identity provider.
- Once enabled, everyone in scope gets the connector on first login.
- Permissions come from existing IdP groups and roles.
- Offboarding runs through the IdP.
- EMA works only for connectors whose provider built support for it.

#### Read access and write access

| Level | What Claude can do | Risk |
|---|---|---|
| Read | See the system. Fetch a doc, search the tracker, read a dashboard. | Lower |
| Write | Change the system. File a ticket, edit a page, create an entry. | Higher. Needs a different sign-off. |

In Cowork and the unified Claude experience, a member still confirms each write. This happens unless "Always allow" for connector tools is on.

The source suggests the data-risk owner approves write grants. That owner is named in the source's Lesson 2.

| The choice | When you choose it | What it means |
|---|---|---|
| Read-only, scoped to groups whose work lives in that system | Most organizations start here | Read access is useful alone. Write comes later, after sign-off. |
| Write, phased in with sign-off | A group's workflow clearly needs Claude to write, and the risk owner agrees | The group starts read-only. It gets write after the need shows and the owner signs off. |

#### Pluto example from the source

- Drive and wiki: read-only for every group.
- Ticket tracker: read-write for Engineering, with the risk owner's sign-off on the write grant.
- Payments-eng: stays read-only.
- A connector whose data sits outside a group's remit is left off that group entirely.

#### Changing settings later

- Connector settings are reversible. Adding, scoping, and read-only versus read-write all move in organization settings.
- Widening costs members nothing.
- Narrowing breaks the workflows members built on it. Announce access changes.

::: trap
**Watch out.** "The connector is granted, so members can use it." No. The member gate must also be open. The member must connect their account.
:::

::: trap
**Watch out.** "Our old custom roles are narrow." Older custom roles were set to "Always allow" on every connector. Check each role's Connectors tab.
:::

::: trap
**Watch out.** The source mentions "Lesson 2," "Lesson 5," and "Lesson 6." Those numbers belong to the source course. They are not the L numbers in these notes.
:::

::: key
**Remember.** Read-only first. Write only with the risk owner's sign-off. Narrowing a connector breaks the workflows that use it.
:::

::: check
**Checkpoint.** A group has a connector granted in its role. A member cannot use it. Which gate is closed?

**Answer.** The member gate.

**Why.** The role gate is open, because the group has the connector. The member has not connected their own account. Only the member can open this gate.
:::

::: check
**Checkpoint.** A connector is read-only for a group. What must change before Claude can write?

**Answer.** The group gets write access through a phased step with the risk owner's sign-off.

**Why.** The source says write comes later, once the need shows and the risk owner signs off. Read-only is the default start.
:::

#### Exercises in this lesson

- Exercise: fill the connector table with connector, who gets it, and depth (read-only or read-write).
  **Answer.** Not in source. Each row depends on your organization.
  **Why.** The source asks you to fill the table in your own companion file. It gives no sample answers.
- Activity: prepare what to bring your risk owner for every write row.
  **Answer.** Not in source for the specific rows.
  **Why.** The source says to bring the workflow, the group, and the read-versus-write risk framing for each write row.

## Part 3. Built-in features

### L7 · Built-in tools

::: doll
**Layer 1. The idea.** Anthropic runs some common tools for you. You only declare them.

**Layer 2. Why.** Custom tools need your code, a host, and a sandbox. Some capabilities are common enough that Anthropic ships them pre-built.

**Layer 3. How.** Server tools run on Anthropic. The result comes back in the same response. Client tools have a built-in schema, but your code runs them.

**Layer 4. Exam edge.** Server tools need no agent loop. Check the block types in the response.
:::

Server tools in the source:

| Server tool | What it does | Type string in source |
|---|---|---|
| Web search | Searches the internet and returns results with citations | web_search_20260209 |
| Code execution | Writes and runs Python in a sandbox | code_execution_20260120 |
| Web fetch | Retrieves full content from URLs | Not in source |

Client tools in the source:

| Client tool | What it does | Who runs it |
|---|---|---|
| Memory | Claude reads and writes memory across sessions | Your code. Four SDKs ship a helper. |
| Bash | A persistent bash shell | Your application runs the shell. |

```mermaid
flowchart LR
  A[Your request declares a server tool] --> B[Anthropic runs the tool]
  B --> C[Result comes back in the same response]
```

::: example
**Example.** Two messages.create calls. One uses web search. One uses code execution. The web search call is:

```python
search_response = client.messages.create(
    model="claude-opus-5",
    max_tokens=1024,
    tools=[{"type": "web_search_20260209", "name": "web_search"}],
    messages=[
        {"role": "user", "content": "What is Anthropic's latest model release? Answer in one sentence."}
    ],
)
```

The loop prints server_tool_use blocks, the sandbox output, and text blocks. No stop reason switch is needed.
:::

Block types to look for in the response:
- server_tool_use for the tool call.
- A code execution tool result block for the output.
- Regular text blocks.

::: trap
**Watch out.** Wrong idea: server tools need your agent loop. Right idea: there is no loop. Do not switch on stop_reason. Read the blocks in the same response.
:::

::: key
**Remember.** Server tools run on Anthropic. Client tools run in your code.

Key takeaways from the source:
- Web search, code execution, and web fetch are server tools.
- Memory and bash are client tools.
- Always double-check Claude's work, even when a fact came from the web.
:::

::: check
**Checkpoint.** Do server tools need a stop reason switch?

**Answer.** No.

**Why.** Anthropic runs the tool, and the result comes back in the same response. The wrong idea is that every tool needs a loop like custom tools.
:::

### L8 · Skills

::: doll
**Layer 1. The idea.** A Skill is a folder of instructions that teaches Claude how to do a task.

**Layer 2. Why.** A team wants one report shape every time. Skills keep the procedure in one place. Nobody has to paste a template into each prompt.

**Layer 3. How.** Upload the Skill once with client.skills.create. Attach it with container.skills. Add the code execution tool.

**Layer 4. Exam edge.** Only the name and description load at startup. The full Skill loads when the agent decides it is relevant.
:::

Tools and Skills, from the source:

| Feature | Question it answers |
|---|---|
| Tools | What can Claude do? Tools connect Claude to data and actions. |
| Skills | How do you want it done? Skills teach a procedure. |

```mermaid
flowchart TB
  A[Upload the Skill once] --> B[Get the skill ID]
  B --> C[Attach it in container skills]
  C --> D[Add the code execution tool]
  D --> E[Claude follows the procedure]
```

Upload code from the source:

```python
skill = client.skills.create(
    display_name="Status Report Generator",
    files=files_from_dir("status-report-skill"),  # folder containing SKILL.md
)

print(skill.id)  # reference this ID in future requests
```

Attach fields from the source:
- container.skills is a list. You can layer several Skills.
- Each entry names a skill_id and a version. The example uses "latest".
- The example type is "custom".
- Code execution is required. Skills run inside the code execution tool's container.

::: example
**Example.** A daily status report generator. The rules for sections, tone, and blockers live in the Skill. The user prompt is one line with the activity log.
:::

::: trap
**Watch out.** Wrong idea: Skills and tools are the same. Right idea: tools are about what Claude can do. Skills are about how you want it done.

**Watch out.** Wrong idea: Skills need the skills-2025-10-02 beta header. Right idea: Skills are generally available. The header is no longer required, and requests that send it still work.
:::

::: key
**Remember.** Skills attach with container.skills and need code execution.

Key takeaways from the source:
- A SKILL.md file holds the instructions, plus any scripts and resources.
- Skills load in stages to keep context lean.
- Reach for a Skill when the how matters as much as the what.
:::

::: check
**Checkpoint.** Does a Skill request still need the skills-2025-10-02 beta header?

**Answer.** No.

**Why.** Skills are generally available on the Claude API. Requests that still send the header keep working. The wrong idea is that the header is required.
:::

### L9 · MCP

::: doll
**Layer 1. The idea.** MCP connects Claude to outside services. The provider keeps the integration up to date.

**Layer 2. Why.** Writing and maintaining API wrappers is slow. Every API change can break your code. MCP moves that work to the service provider.

**Layer 3. How.** Declare the server in mcp_servers. Then add an mcp_toolset entry in tools. Claude reads the server's tool list and picks tools.

**Layer 4. Exam edge.** The default gives Claude all tools on the server. Disable by default, then enable the tools you want.
:::

Tools, Skills, and MCP in the source:

| Feature | Connects Claude to | Who maintains it | Example |
|---|---|---|---|
| Tools | Your internal systems | You | Your database, proprietary APIs |
| Skills | Your processes | You | Report template, review checklist |
| MCP | Third party services | The service provider | Asana, Slack, Google, Linear |

```mermaid
flowchart LR
  A[Declare server in mcp servers] --> B[Add mcp toolset in tools]
  B --> C[Claude reads the server tool list]
  C --> D[Claude picks a tool]
```

Connection code from the source:

```python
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
```

Limit tools with default_config and configs:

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

In that Slack example, Claude can search messages and list channels. It cannot post or delete.

::: example
**Example.** A Linear MCP server. Claude lists Linear's tools, then calls one. The code never defines a tool schema.
:::

::: trap
**Watch out.** Wrong idea: MCP is for your own internal data. Right idea: tools are for your data, skills are for your processes, and MCP is for everyone else's data.

**Watch out.** Wrong idea: the mcp_toolset default is a short list. Right idea: the default is all tools on the server.
:::

::: key
**Remember.** MCP is in beta. Include the beta header. Scope tools with default_config and configs.

Key takeaways from the source:
- You change nothing when the service API changes.
- Use "enabled": False by default to keep a server read only.
- Browse modelcontextprotocol.io for available servers.
:::

::: check
**Checkpoint.** What does an mcp_toolset use by default?

**Answer.** All the tools on the server.

**Why.** The source says the default is all of them. To narrow access, disable by default and enable specific tools in configs.
:::

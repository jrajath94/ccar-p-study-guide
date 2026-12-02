# Introduction to Model Context Protocol

::: meta
Course: Introduction to Model Context Protocol · Path: Claude Forward Deployed Engineer · Lessons: 14 · Source: Skilljar text file fde-introduction-to-model-context-protocol.txt
:::

## In one minute
- MCP is a communication layer. It gives Claude context and tools.
- MCP moves tool definitions and tool code to MCP servers.
- Your app talks to MCP servers through an MCP client.
- MCP servers offer three primitives: tools, resources, and prompts.
- Tools are controlled by Claude. Resources are controlled by your app. Prompts are controlled by the user.
- You build a document server with the Python SDK. Then you test it in the MCP Inspector.
- MCP is not tool use. Tool use is how Claude calls the tools.

## Course map

```markmap
# Intro to MCP
## What MCP is
### MCP shifts tool work to servers
### Client bridges app and servers
### MCP is not tool use
## Build an MCP server
### Define tools with decorators
### Test with the inspector
## Build an MCP client
### List tools and call tools
### Client class wraps the session
## Resources
### Direct and templated resources
### Resources serve the app
### Read resources in the client
## Prompts
### Prompts serve the user
### Format command example
## Review
### Tools resources prompts compared
```

## What MCP is

```mermaid
flowchart LR
  A[Your server] --> B[MCP client]
  B --> C[MCP servers]
  C --> D[Outside service]
```

### L1 · Welcome to the course

::: doll
**Layer 1. The idea.** The welcome lesson lists two links for later use.

**Layer 2. Why.** Not in source. The summary gives only the links.

**Layer 3. How.** Two links appear. The first is the UV install guide at https://docs.astral.sh/uv/. The second is the Model Context Protocol introduction at https://modelcontextprotocol.io/introduction.

**Layer 4. Exam edge.** No exam content here. Later lessons run commands with `uv run`.
:::

### L2 · Introducing MCP

::: doll
**Layer 1. The idea.** MCP gives Claude context and tools without much integration code.

**Layer 2. Why.** Without MCP, you write every tool schema and function yourself. A GitHub app has many features. That means a lot of code to write and maintain.

**Layer 3. How.** Your app connects to an MCP server. The server exposes tools, prompts, and resources in one standard way. The GitHub MCP server holds tools such as get_repos. It calls the GitHub API for you.

**Layer 4. Exam edge.** MCP is not the same as tool use. MCP servers give you tools that are already defined. Tool use is how Claude calls them.
:::

Example question from the source: "What open pull requests are there across all my repositories?"

| Common question | Answer in source |
|---|---|
| Who writes MCP servers? | Anyone can. Service providers often make official ones. Example: AWS. |
| How is this different from calling APIs directly? | MCP servers give tool schemas and functions already defined. Direct calls need you to define them. |
| Is MCP just the same as tool use? | No. They are complementary but different. With MCP, someone else already built the tools. |

::: example
**Example.** A user asks about open pull requests across all repositories. Claude needs GitHub tools to answer.
:::

::: trap
**Watch out.** MCP and tool use are the same thing. The right idea: MCP supplies the tools. Tool use is how Claude calls them.
:::

### L3 · MCP clients

::: doll
**Layer 1. The idea.** The MCP client is the bridge between your server and MCP servers.

**Layer 2. Why.** The client handles message exchange and protocol details. Your app does not have to handle them.

**Layer 3. How.** The client sends requests and gets results. Standard input/output is the most common setup. HTTP and WebSockets also work.

**Layer 4. Exam edge.** The most common setup runs client and server on one machine. Other transports exist. Know the four message names.
:::

| Transport | What the source says |
|---|---|
| Standard input/output | Most common setup. Client and server run on the same machine. |
| HTTP | Another way to connect. |
| WebSockets | Another way to connect. |
| Various other network protocols | Another way to connect. |

| Message pair | What it does |
|---|---|
| ListToolsRequest and ListToolsResult | Client asks what tools the server provides. Server returns the list. |
| CallToolRequest and CallToolResult | Client asks the server to run a tool with arguments. Server returns the results. |

The source walks through a question, "What repositories do I have?", in 12 steps.

```mermaid
flowchart TD
  A[User query to your server] --> B[Your server needs tool list]
  B --> C[Client sends ListToolsRequest]
  C --> D[Server returns ListToolsResult]
  D --> E[Query and tools sent to Claude]
  E --> F[Claude decides to use a tool]
  F --> G[Client sends CallToolRequest]
  G --> H[Server calls the outside API]
  H --> I[Results return as CallToolResult]
  I --> J[Tool result sent to Claude]
  J --> K[Claude writes final response]
  K --> L[User gets the answer]
```

::: trap
**Watch out.** The client and server must always share one machine. The right idea: that is the most common setup. HTTP and WebSockets also work.
:::

::: key
**Remember.** ListToolsRequest asks for the tool list. CallToolRequest runs one tool.
:::

## Build an MCP server

```mermaid
flowchart LR
  A[SDK decorators] --> B[read doc contents tool]
  A --> C[edit document tool]
  B --> D[Docs dictionary]
  C --> D
```

### L4 · Project setup

::: doll
**Layer 1. The idea.** Project setup gives two zip files to download.

**Layer 2. Why.** Not in source. The summary lists only the file names.

**Layer 3. How.** The two downloads are cli_project.zip and cli_project_COMPLETE.zip. Each opens in a new tab. Setup steps: Not in source.

**Layer 4. Exam edge.** The video is still being processed in the source. Know the two file names only.
:::

### L5 · Defining tools with MCP

::: doll
**Layer 1. The idea.** The Python SDK defines tools with decorators, not hand-written JSON.

**Layer 2. Why.** Hand-written JSON schemas are complex. Type hints and field descriptions let the SDK build the schema for Claude.

**Layer 3. How.** The example is a document server with two tools. Documents sit in a dictionary. Keys are document IDs. Values are the content.

**Layer 4. Exam edge.** The decorator sets the tool name and description. The function name can be different. Know this trap in the table below.
:::

Server setup:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")
```

| Tool name | Inputs | What it does |
|---|---|---|
| read_doc_contents | doc_id: Id of the document to read | Returns the document text. Raises ValueError if the id is not found. |
| edit_document | doc_id, old_str, new_str | Replaces old_str with new_str. The old text must match exactly, including whitespace. Raises ValueError if the id is not found. |

Read tool, in short form:

```python
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]
```

```mermaid
mindmap
  root[SDK approach]
    No manual JSON schema
    Type hints validate input
    Clear parameter descriptions
    Python exceptions for errors
    Automatic tool registration
```

::: trap
**Watch out.** Claude uses the name from the decorator. The right idea: the tool is read_doc_contents. The function is named read_document.
:::

::: key
**Remember.** The name= value in @mcp.tool sets the tool name. Field gives each argument a description.
:::

### L6 · The server inspector

::: doll
**Layer 1. The idea.** The MCP Inspector is a browser tool for testing your server.

**Layer 2. Why.** You can test without a full app or extra test scripts. You see results in real time.

**Layer 3. How.** Run the inspector command. Open the local URL in your browser. Click Connect. Open Tools, then List Tools. Select a tool, enter input, and click Run Tool.

**Layer 4. Exam edge.** The inspector keeps server state between calls. Test a read after an edit to confirm the change.
:::

```mermaid
flowchart TD
  A[Activate Python environment] --> B[Run the mcp dev command]
  B --> C[Open inspector in browser]
  C --> D[Click Connect]
  D --> E[Status shows Connected]
  E --> F[Tools section then List Tools]
  F --> G[Select read doc contents and enter deposition.md]
  G --> H[Click Run Tool and check output]
```

```
mcp dev mcp_server.py
```

The source gives the local URL as typically http://127.0.0.1:6274.

| Inspector element | What it does |
|---|---|
| Connect button | Starts the server. Status changes from Disconnected to Connected. |
| Navigation tabs | Resources, Tools, Prompts, and other features. |
| Tools panel | Lists tools. Shows details and input fields for the selected tool. |

::: trap
**Watch out.** The run command differs between lessons. The right idea: lesson 6 shows mcp dev mcp_server.py. Lesson 9 shows uv run mcp dev mcp_server.py. Check your project README.
:::

::: key
**Remember.** Click Connect first. Then List Tools. Edits persist between tool calls.
:::

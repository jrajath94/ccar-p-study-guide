## Build an MCP client

```mermaid
flowchart LR
  A[Your app] --> B[MCP client class]
  B --> C[Client session]
  C --> D[MCP server]
```

### L7 · Course satisfaction survey

::: doll
**Layer 1. The idea.** This lesson is a course satisfaction survey.

**Layer 2. Why.** Not in source. The survey has no stated purpose.

**Layer 3. How.** The source holds only page script code. It has no questions.

**Layer 4. Exam edge.** No exam content here. Do not study this lesson for the exam.
:::

Quiz questions: Not in source (they load live).

### L8 · Implementing a client

::: doll
**Layer 1. The idea.** You write a client class that wraps the SDK client session.

**Layer 2. Why.** The client session must clean up its connection when you finish. The custom class does that cleanup for you.

**Layer 3. How.** Two functions are required. list_tools gets the tools from the server. call_tool runs one tool with its input. Both use the session.

**Layer 4. Exam edge.** In most real projects you build a client or a server, not both. This course builds both so you can see how they work together.
:::

Two parts of the client:

| Part | What it is |
|---|---|
| MCP Client | A custom class you create to make the session easier to use. |
| Client Session | The real connection to the server. It is part of the MCP Python SDK. |

List tools function:

```python
async def list_tools(self) -> list[types.Tool]:
    result = await self.session().list_tools()
    return result.tools
```

Call tool function:

```python
async def call_tool(
    self, tool_name: str, tool_input: dict
) -> types.CallToolResult | None:
    return await self.session().call_tool(tool_name, tool_input)
```

Test commands from the source:

```
uv run mcp_client.py
uv run main.py
```

```mermaid
flowchart TD
  A[App uses client to get tools] --> B[Tools sent to Claude with question]
  B --> C[Claude picks read doc contents]
  C --> D[App uses client to run the tool]
  D --> E[Result returns to Claude]
  E --> F[Claude answers the user]
```

::: example
**Example.** The test question is: What is the contents of the report.pdf document? Claude picks the read tool. The client runs it. The result goes back to Claude.
:::

::: trap
**Watch out.** You may think the client needs many functions. The right idea: the source shows two required functions, list_tools and call_tool.
:::

::: key
**Remember.** The client file has a test section at the bottom. Run it with uv run mcp_client.py.
:::

## Resources

```mermaid
flowchart LR
  A[Type at sign and a name] --> B[App sends ReadResourceRequest]
  B --> C[Server runs the function]
  C --> D[ReadResourceResult returns]
  D --> E[Parse by MIME type]
  E --> F[Content added to prompt]
```

### L9 · Defining resources

::: doll
**Layer 1. The idea.** A resource exposes data to clients. It works like a GET request handler in HTTP.

**Layer 2. Why.** Resources fetch information. They do not perform actions. Example: a document mention feature with autocomplete. The app needs a list of documents and the content of one document.

**Layer 3. How.** A direct resource has a static URI. A templated resource puts a parameter in its URI. The SDK passes that parameter to your function as a keyword argument.

**Layer 4. Exam edge.** Direct means fixed URI. Templated means a parameter in braces. The SDK converts return values for you. You do not write JSON strings by hand.
:::

| Resource type | URI in source | Function in source |
|---|---|---|
| Direct | docs://documents | list_docs returns the list of document keys |
| Templated | docs://documents/{doc_id} | fetch_doc returns one document |

Direct resource:

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())
```

Templated resource:

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]
```

MIME type hints from the source:

| MIME type | Use for |
|---|---|
| application/json | Structured data |
| text/plain | Plain text |
| application/pdf | Binary files |

::: trap
**Watch out.** Resources and tools are the same. The right idea: resources only expose data. They are read-only. Tools can act.
:::

::: key
**Remember.** Direct resources have a fixed URI. Templated resources have a parameter in the URI. Test both in the inspector with uv run mcp dev mcp_server.py.
:::

### L10 · Accessing resources

::: doll
**Layer 1. The idea.** Your client reads a resource. It returns parsed JSON or raw text.

**Layer 2. Why.** Resource content goes straight into the prompt. The model gets the data at the start. It does not need a tool call to fetch the data.

**Layer 3. How.** The client sends a ReadResourceRequest with a URI. The server returns a ReadResourceResult. The client takes the first item in contents. It checks the MIME type to decide how to parse it.

**Layer 4. Exam edge.** A resource is app-controlled. The app decides when to fetch it. The user types a name with the at sign to trigger it.
:::

Imports and function, in short form:

```python
import json
from pydantic import AnyUrl

async def read_resource(self, uri: str) -> Any:
    result = await self.session().read_resource(AnyUrl(uri))
    resource = result.contents[0]

    if isinstance(resource, types.TextResourceContents):
        if resource.mimeType == "application/json":
            return json.loads(resource.text)

    return resource.text
```

| Check | Result |
|---|---|
| MIME type is application/json | Parse the text as JSON and return the object. |
| Any other type | Return the raw text. |

Testing flow from the source:

- Type the at sign followed by a resource name.
- Pick a resource from the autocomplete list with arrow keys and space.
- The content goes into the prompt.
- The model answers without extra tool calls.

::: trap
**Watch out.** The model fetches resource content with a tool call. The right idea: the app adds resource content to the prompt. No tool call is needed.
:::

::: key
**Remember.** Use the first item in result.contents. Parse by MIME type.
:::

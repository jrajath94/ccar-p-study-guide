## 7 Introduction to Model Context Protocol


```markmap
# Intro to MCP
## What MCP is
### Shifts tool work to servers
### Client bridges app and servers
### MCP is not tool use
## Build an MCP server
### Decorators define tools
### Inspector tests the server
## Build an MCP client
### list_tools and call_tool
### Client wraps the session
## Resources
### Direct and templated URIs
### App-controlled data
## Prompts
### User-controlled workflows
### list_prompts and get_prompt
## Review
### Three primitives compared
```

### What MCP is

| Concept | What to pick or do | Trap |
|---|---|---|
| MCP | Use MCP servers for ready tool schemas and functions. | Thinking MCP is tool use. |
| MCP client | Bridge between your app and MCP servers. | Thinking it is required to run on the same machine. |
| Transports | Standard input/output is most common. HTTP and WebSockets also work. | Naming only one transport. |
| Tool use | How Claude calls the tools. | Confusing it with MCP. |

### Build an MCP server

| Concept | What to pick or do | Trap |
|---|---|---|
| FastMCP | Create the server with FastMCP("DocumentMCP", log_level="ERROR"). | Changing the server name in the example. |
| @mcp.tool | Set name, description, and Field descriptions. | Using the function name as the tool name. |
| Inspector | Run mcp dev mcp_server.py. Click Connect. Then List Tools. | Forgetting to click Connect first. |
| Run command | Check the project README for the exact command. | Assuming one form works in every lesson. |

### Build an MCP client

| Concept | What to pick or do | Trap |
|---|---|---|
| Client class | Wrap the SDK client session in your own class. | Skipping cleanup of the session. |
| list_tools | Returns result.tools from the session. | Forgetting the tools list is needed for Claude. |
| call_tool | Passes tool name and input to the session. | Expecting it to return a string. |
| Test section | Run uv run mcp_client.py to list tools. | Running main.py first. |

### Resources

| Concept | What to pick or do | Trap |
|---|---|---|
| Direct resource | Static URI such as docs://documents. | Adding a parameter to a static URI. |
| Templated resource | URI with a parameter such as docs://documents/{doc_id}. | Writing the parameter without braces. |
| MIME type | application/json, text/plain, or application/pdf. | Converting return values to JSON strings yourself. |
| read_resource | Parse JSON when MIME type is application/json. Else return text. | Using a tool call to get the content. |

### Prompts

| Concept | What to pick or do | Trap |
|---|---|---|
| @mcp.prompt | Set name and description. Return a list of messages. | Returning one plain string. |
| Arguments | Client arguments become keyword arguments. | Expecting Claude to choose the prompt. |
| list_prompts | Returns result.prompts. | Confusing it with get_prompt. |
| get_prompt | Takes prompt name and args. Returns result.messages. | Expecting one string back. |

### Review

| Concept | What to pick or do | Trap |
|---|---|---|
| Tools | Claude controls them. Give Claude new capabilities. | Using them for UI data. |
| Resources | Your app controls them. Get data for UI or context. | Calling them tools. |
| Prompts | The user controls them. Predefined workflows. | Letting Claude trigger them. |

### Decision rules

1. If Claude needs a new capability, then use a tool.
2. If your app needs data for UI or context, then use a resource.
3. If users need a predefined workflow, then use a prompt.
4. If you want to know what tools exist, then call list_tools or list the tools in the inspector.
5. If a resource has no parameter, then use a direct resource with a static URI.
6. If a resource needs an ID, then use a templated resource with the ID in braces.
7. If the MIME type is application/json, then parse the text as JSON.
8. If the MIME type is not application/json, then return the raw text.
9. If you need to see a server without a full app, then use the MCP Inspector.
10. If you test an edit, then read the document again to confirm it.
11. If a tool name is needed, then use the name in the decorator.
12. If a prompt needs input, then add a parameter with a Field description.
13. If a user wants a format command, then use a prompt named format.
14. If the prompt needs a document, then pass the document ID as an argument.
15. If you need the prompt list, then call list_prompts.
16. If you need a filled prompt, then call get_prompt with the args dictionary.
17. If you build a real product, then build one side, client or server.
18. If you are unsure of a run command, then check the project README.

### Checkpoint answers

| Lesson | Question | Answer |
|---|---|---|
| L7 | Survey questions | Not in source (they load live). |
| L13 | Quiz questions | Not in source (they load live). |

## Prompts

```mermaid
flowchart LR
  A[Server prompt function] --> B[Client gets prompt]
  B --> C[Messages with arguments filled in]
  C --> D[Sent to Claude]
```

### L11 · Defining prompts

::: doll
**Layer 1. The idea.** A prompt is a tested instruction template that users trigger on demand.

**Layer 2. Why.** Users can ask Claude for most tasks directly. Results vary. A tested prompt handles edge cases and gives more consistent results.

**Layer 3. How.** The example is a format command. The user types a slash and picks format. Then they give a document ID. The prompt reads and reformats the document into markdown.

**Layer 4. Exam edge.** Users trigger prompts. Claude does not choose them. The prompt function returns a list of messages.
:::

```mermaid
flowchart TD
  A[Type slash to see commands] --> B[Select format]
  B --> C[Specify document ID]
  C --> D[Claude reads and reformats the document]
  D --> E[Clean markdown result]
```

Prompt definition, in short form:

```python
@mcp.prompt(
    name="format",
    description="Rewrites the contents of the document in Markdown format."
)
def format_document(
    doc_id: str = Field(description="Id of the document to format")
) -> list[base.Message]:
    prompt = f"""
Your goal is to reformat a document to be written with markdown syntax.

The id of the document you need to reformat is:
<document_id>
{doc_id}
</document_id>

Add in headers, bullet points, tables, etc as necessary. Feel free to add in structure.
Use the 'edit_document' tool to edit the document. After the document has been reformatted...
"""

    return [
        base.UserMessage(prompt)
    ]
```

| Benefit | Meaning in source |
|---|---|
| Consistency | Users get reliable results every time. |
| Expertise | You put domain knowledge into prompts. |
| Reusability | Many client apps can use the same prompts. |
| Maintenance | Update a prompt in one place to improve all clients. |

::: trap
**Watch out.** Claude picks which prompt runs. The right idea: the user triggers a prompt. Prompts are user-controlled.
:::

::: key
**Remember.** The prompt function returns messages. Client arguments become keyword arguments of that function.
:::

### L12 · Prompts in the client

::: doll
**Layer 1. The idea.** The client lists prompts. It also gets one prompt with its arguments filled in.

**Layer 2. Why.** The server holds the prompt. The client must ask for the list and for the prompt itself. The user then picks it with a slash.

**Layer 3. How.** list_prompts returns the prompts from the session. get_prompt takes a prompt name and an arguments dictionary. The arguments fill in the template.

**Layer 4. Exam edge.** get_prompt returns result.messages, a list of messages. It does not return one string.
:::

List prompts function:

```python
async def list_prompts(self) -> list[types.Prompt]:
    result = await self.session().list_prompts()
    return result.prompts
```

Get prompt function:

```python
async def get_prompt(self, prompt_name, args: dict[str, str]):
    result = await self.session().get_prompt(prompt_name, args)
    return result.messages
```

Example: the format prompt needs doc_id. The arguments dictionary is {"doc_id": "plan.md"}. The value is placed into the template.

Testing flow from the source:

- Type a slash to see prompts as commands.
- Select format.
- Choose a document.
- The full prompt goes to Claude with the document ID.
- Claude uses available tools to fetch and process the content.

::: trap
**Watch out.** The prompt is a single string. The right idea: get_prompt returns a list of messages from result.messages.
:::

::: key
**Remember.** list_prompts lists. get_prompt fills in the arguments.
:::

## Review

```mermaid
flowchart TD
  A[Need new capabilities for Claude] --> B[Use tools]
  C[Need data for UI or context] --> D[Use resources]
  E[Need predefined workflows for users] --> F[Use prompts]
```

### L13 · Final assessment on MCP

::: doll
**Layer 1. The idea.** The final assessment is a course quiz.

**Layer 2. Why.** Not in source.

**Layer 3. How.** The questions load live. The source holds only page script code.

**Layer 4. Exam edge.** The quiz questions are not in the source. Study lessons 1 to 14 instead.
:::

Quiz questions: Not in source (they load live).

### L14 · MCP review

::: doll
**Layer 1. The idea.** Three primitives: tools serve the model, resources serve your app, prompts serve users.

**Layer 2. Why.** Each primitive is controlled by a different part of the application stack. Choosing the right one puts the logic in the right place.

**Layer 3. How.** Tools are controlled by Claude. Resources are controlled by your app. Prompts are controlled by the user. Use the decision guide below.

**Layer 4. Exam edge.** A resource is not a tool. Resources expose read-only data for your app. Tools give Claude new capabilities.
:::

| Primitive | Controlled by | Use it to | Source example |
|---|---|---|---|
| Tools | Claude (model-controlled) | Give Claude new capabilities | Claude runs JavaScript to calculate a square root. |
| Resources | Your application (app-controlled) | Get data into your app for UI or context | Autocomplete options and adding content to the prompt. |
| Prompts | The user (user-controlled) | Create predefined workflows for users | The format command and the workflow buttons below the chat input. |

```mermaid
mindmap
  root[Three primitives]
    Tools
      Controlled by Claude
    Resources
      Controlled by your app
    Prompts
      Controlled by the user
```

Decision guide from the source:

- Need to give Claude new capabilities? Use tools.
- Need to get data into your app for UI or context? Use resources.
- Want predefined workflows for users? Use prompts.

::: trap
**Watch out.** Resources can seem like user features. The right idea: resources serve your app. Prompts serve users.
:::

::: key
**Remember.** Tools serve the model. Resources serve your app. Prompts serve your users.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| MCP is the same as tool use | MCP supplies the tools. Tool use is how Claude calls them. | L2 |
| Real projects build both client and server | Most real projects build one. This course builds both. | L8 |
| Client and server must share one machine | That is the most common setup. HTTP and WebSockets also work. | L3 |
| Tool name is the function name | The decorator name= sets the tool name. read_doc_contents differs from read_document. | L5 |
| Inspector edits reset between calls | Edits persist between tool calls. | L6 |
| Inspector run command is the same in every lesson | Lesson 6 and lesson 9 show different forms. Check the project README. | L6 |
| Direct and templated resources are the same | Direct has a static URI. Templated has a parameter in the URI. | L9 |
| Convert resource return values to JSON strings | The SDK serializes return values for you. | L9 |
| Resource content needs a tool call | Resource content goes into the prompt directly. | L10 |
| Resources are tools | Resources expose read-only data for your app. Tools give Claude capabilities. | L14 |
| Claude picks the prompt | The user triggers prompts. | L11 |
| get_prompt returns one string | It returns result.messages, a list. | L12 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Lessons in course | 14 | Meta |
| Server name | DocumentMCP | L5 |
| FastMCP log level in example | ERROR | L5 |
| Documents in sample dictionary | 6 (deposition.md, report.pdf, financials.docx, outlook.pdf, plan.md, spec.txt) | L5 |
| Tools in example server | 2 (read_doc_contents, edit_document) | L5 |
| Inspector URL in source | http://127.0.0.1:6274 | L6 |
| Inspector run command | mcp dev mcp_server.py | L6 |
| Downloads in project setup | 2 zip files | L4 |
| Message pairs | 2 (ListToolsRequest and ListToolsResult, CallToolRequest and CallToolResult) | L3 |
| Steps in the example flow | 12 | L3 |
| Transports named in source | Standard input/output, HTTP, WebSockets, other network protocols | L3 |
| Client functions for tools | list_tools and call_tool | L8 |
| Client functions for prompts | list_prompts and get_prompt | L12 |
| Resource URI for list | docs://documents | L9 |
| Resource URI for one document | docs://documents/{doc_id} | L9 |
| MIME types named | 3 (application/json, text/plain, application/pdf) | L9 |
| Prompt name in example | format | L11 |
| Prompt benefits | 4 (consistency, expertise, reusability, maintenance) | L11 |
| Primitives | 3 (tools, resources, prompts) | L14 |

## Self-test

1. What does MCP move away from your server?
2. Who controls tools?
3. Who controls resources?
4. Who controls prompts?
5. Which message asks the server for its tools?
6. Which message runs a tool?
7. What log level does the example server use?
8. What is the tool name for the document reader?
9. Which command starts the inspector in lesson 6?
10. What URL does the source give for the inspector?
11. Which MIME type is for structured data?
12. Which MIME type is for binary files?
13. What does read_resource return for application/json?
14. Which URI lists all documents?
15. Which URI form takes a document ID?
16. What does the prompt function return?
17. What does get_prompt return?
18. Do you build both client and server in most real projects?

### Answers

1. Tool definitions and tool execution. They move to MCP servers.
2. Claude.
3. Your application.
4. The user.
5. ListToolsRequest.
6. CallToolRequest.
7. ERROR.
8. read_doc_contents.
9. mcp dev mcp_server.py.
10. http://127.0.0.1:6274, typically.
11. application/json.
12. application/pdf.
13. The parsed object from json.loads.
14. docs://documents.
15. docs://documents/{doc_id}.
16. A list of messages.
17. result.messages, a list of messages.
18. No. Most real projects build one. This course builds both.

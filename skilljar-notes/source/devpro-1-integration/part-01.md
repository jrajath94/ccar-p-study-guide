# Production Integration, Reliability, and Knowledge Grounding

::: meta
Course: Production Integration, Reliability, and Knowledge Grounding · Path: Claude Certified Developer - Professional Prep Courses · Lessons: 2 · Source: Skilljar text file devpro-production-integration-reliability-and-knowledge-grounding.txt
:::

## In one minute
- Web search lets Claude look up facts while it works on a request.
- Add one `web_search` entry to tools. Anthropic runs the search. You write no handler.
- `allowed_domains` limits the search to the sites you name. Use bare domains.
- Join every text block to get the whole answer.
- Start pipeline agents with read-only judgment steps, run with `claude -p`.
- Agents write through pull requests. They never push to main.
- The agent may act up to the production gate. A release manager passes that gate.

## Course map

```markmap
# Production Integration and Grounding
## Web search
### Answers from sites you trust
### Name allowed domains
### Join every text block
## CI/CD and deployment
### Claude runs in the pipeline
### Deployment as MCP tools
### Tiered autonomy by environment
### Rehearsed rollback
```

## Web search

### L1 · Web search: Answers from the sites you trust

::: doll
**Layer 1. The idea.** Web search lets Claude search the web while it answers. You turn it on with one tool entry.

**Layer 2. Why.** Claude answers from what it learned in training. It does not know about newer facts. Someone must look those facts up. The web search tool does that lookup for Claude.

Meridian is a fictional engineering consultancy. Its proposals cite engineering standards. Meridian carries professional liability if any reference is wrong. So each reference needs a check against official sources.

**Layer 3. How.** Add a `web_search` entry to the tools list. Claude searches during the request. Your code reads the finished answer and its sources.

**Layer 4. Exam edge.** Know the tool type, the tool name, and the `allowed_domains` field. Know that no handler is needed. Know where the sources are.
:::

#### The tool entry

| Field | Value | Note |
|---|---|---|
| Type | `web_search_20260209` | Meridian sets this version. Copy the current type from the tool reference. |
| Name | `web_search` | Always this name. |
| Handler | Not needed | Server tool. It runs on Anthropic's infrastructure. |
| `allowed_domains` | List of bare domains | No `https://`. Subdomains are included. |

Not in source: the full request code, model settings, and max token values for the Meridian call.

#### How a request flows

```mermaid
flowchart LR
  A[Add web search entry] --> B[Name allowed domains]
  B --> C[Claude searches in one request]
  C --> D[Long turn paused]
  D --> E[Send content back to continue]
  C --> F[Join all text blocks]
  F --> G[Check each reference]
```

- Claude usually does all its searching during one request.
- The API can pause a long turn. The `stop_reason` is `pause_turn`.
- On `pause_turn`, send the response content back as an assistant message. Use the same tools.
- Claude's answer can arrive in several text blocks. Join every text block.
- Each search adds a `web_search_tool_result` block. Each result has a `title` and a `url`.
- Each search is billed on top of what you pay for tokens. The price is Not in source.
- Not every cloud platform offers web search.

#### Dynamic filtering

- On Claude 4.6 and later models, `web_search_20260209` and later versions use dynamic filtering by default.
- Claude runs code that filters the search results.
- Only relevant content reaches the context window.

::: key
**Remember.** Key takeaways from the source.

- Web search is a server tool. Add one entry to tools. Do not write a handler.
- Claude usually does all its searching during one request.
- `allowed_domains` limits search results to the sites you name.
- On Claude 4.6 and later models, dynamic filtering is on by default in `web_search_20260209` and later versions. Only relevant content reaches the context window.
:::

#### Meridian's four sites

| Domain | Who it belongs to (per source) |
|---|---|
| `csagroup.org` | A body that publishes these standards and certifies to them |
| `cwbgroup.org` | A body that publishes these standards and certifies to them |
| `ontario.ca` | A government |
| `canada.ca` | A government |

Meridian can stand behind only official sources. So it names these four sites in `allowed_domains`.

#### Meridian's check result

Meridian's proposal cites four Canadian engineering standards by clause.

| Reference | Result |
|---|---|
| Two references | Check out |
| One reference | Checks out, except for its subclause number |
| One reference | Wrong |

::: example
**Example.** Meridian's proposal cites four Canadian engineering standards by clause. Claude checks each one against the four official sites. Two check out. One checks out except for its subclause number. One is wrong.
:::

Program code: Not in source. The source names two items only. `excerpt` holds the passage from the proposal. `QUESTION` holds Meridian's question.

::: trap
**Watch out.** Thinking web search needs a handler. The right idea: it is a server tool. You add one entry and send no `tool_result` back.
:::

::: trap
**Watch out.** Reading only the first text block. The right idea: join every text block to get the whole answer.
:::

::: trap
**Watch out.** Writing `https://` in `allowed_domains`. The right idea: write a bare domain like `csagroup.org`. Its subdomains are included.
:::

::: trap
**Watch out.** Treating `pause_turn` as the final answer. The right idea: send the content back as an assistant message, with the same tools, and Claude continues.
:::

#### Model and version facts

- The demo ran on Claude Sonnet 5 (`claude-sonnet-5`).
- The demo was recorded in September 2026.
- Results may differ on newer models.
- The source says Claude has no facts from after its training. Newer facts need a lookup.

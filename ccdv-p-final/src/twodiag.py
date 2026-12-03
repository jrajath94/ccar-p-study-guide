"""Mermaid sources for the CCDV-P 2-hour revision. Facts come from the full cheatsheet units."""

CLS = """
classDef claude fill:#e8f0fa,stroke:#1f4e79,color:#0b1f33
classDef code fill:#f3f4f6,stroke:#374151,color:#111827
classDef gate fill:#e9f5ec,stroke:#2f6b2f,color:#0f2e12
classDef bad fill:#fbeaea,stroke:#a12d33,color:#450a0a
classDef human fill:#fff4e0,stroke:#92400e,color:#451a03
classDef data fill:#f1ecf8,stroke:#5b3f7a,color:#2e1065
"""

D = {}

D["loop"] = """flowchart LR
A["Your code sends<br/>system, messages, tools"]:::code --> B["Claude returns<br/>text or tool_use"]:::claude
B -->|stop_reason tool_use| C{"PreToolUse hook<br/>and permissions"}:::gate
C -->|allow| E["Your code runs<br/>every tool"]:::code
C -->|deny| F["Blocked call<br/>reason goes back"]:::bad
E --> G["One user message<br/>all tool_result blocks<br/>matching tool_use_id"]:::code
G --> B
F --> B
B -->|end_turn| H["Answer to user"]:::code
""" + CLS

D["origin"] = """flowchart TD
S["Symptom in a trace"]:::code --> Q{"Which layer changed<br/>the outcome?"}:::gate
Q --> M["Model output<br/>wrong answer, refusal, length stop"]:::claude
Q --> L["Loop code<br/>dropped result, late stream, wrong retry class"]:::code
Q --> T["Tool<br/>wrong tool, wrong format, error ends loop"]:::code
Q --> R["Data<br/>wrong chunk, stale fact, poisoned doc"]:::data
M --> M2["Prompt, effort, model,<br/>branch on stop reason"]:::gate
L --> L2["Fix the loop<br/>or context policy"]:::gate
T --> T2["Description first,<br/>then schema, examples"]:::gate
R --> R2["Fix the first stage<br/>that dropped the fact"]:::gate
""" + CLS

D["D1"] = """flowchart LR
A{"Task shape?"}:::gate
A -->|Known stable steps| W["Workflow in code"]:::code
A -->|Steps vary by input| AG["Agent loop"]:::claude
AG -->|Each step needs the last| ONE["One thread"]:::claude
AG -->|Middle work does not matter| SUB["Subagent<br/>only its summary returns"]:::claude
AG -->|Independent tasks| PAR["Parallel dispatch"]:::claude
AG -->|Long run, hosted sandbox| MA["Managed Agents"]:::claude
AG -->|Risky action| GATE["Approval gate in code<br/>permission policy or hook"]:::gate
""" + CLS

D["D1ma"] = """flowchart TB
subgraph R1[" "]
direction LR
A["Create agent once"]:::code --> B["Environment<br/>allowed_hosts"]:::code --> C["Session"]:::code --> D["Open stream first"]:::code --> E["Send user.message"]:::code
end
subgraph R2[" "]
direction LR
F{"session.status_idle"}:::gate -->|stop_reason.type<br/>end_turn| G["Done"]:::code
F -->|requires_action| H["Answer the tool call"]:::human
end
R1 --> R2
""" + CLS

D["D1ctx"] = """flowchart TB
P["Context pressure"]:::code
P --> C1["Window near limit<br/>compaction"]:::claude
P --> C2["Old tool results<br/>context editing"]:::claude
P --> C3["Stable prefix cost<br/>prompt caching"]:::claude
P --> C4["Facts across sessions<br/>memory tool"]:::data
P --> C5["Large tool catalog<br/>tool search, defer_loading"]:::claude
P --> C6["New instruction mid-run<br/>system message event"]:::code
""" + CLS

D["D2"] = """flowchart LR
R["API response"]:::code --> S{"HTTP status"}:::gate
S -->|429, 529, 500| B["Back off with jitter<br/>honor retry-after"]:::code
S -->|400, 401, 403, 413| X["Fix the request<br/>no retry unchanged"]:::bad
S -->|200| SR{"stop_reason"}:::gate
SR -->|end_turn| U["Use the answer"]:::code
SR -->|tool_use| T["Run every tool<br/>return every result"]:::code
SR -->|max_tokens| MT["Raise budget or continue"]:::code
SR -->|pause_turn| PT["Send content back, same tools"]:::code
SR -->|refusal| RF["Read stop_details.category<br/>fallback, discard partial"]:::bad
SR -->|model_context_window_exceeded| CW["Treat as truncated<br/>compact or trim"]:::code
""" + CLS

D["D2rag"] = """flowchart TB
subgraph R1[" "]
direction LR
I["Ingest"]:::data --> C["Chunk"]:::data --> E["Embed"]:::data --> RT["Retrieve"]:::data --> RR["Rerank"]:::data --> G["Generate<br/>with citations"]:::claude
end
subgraph R2[" "]
direction LR
K{"Grounded?"}:::gate -->|no source found| N["Say I do not know"]:::code
K -->|wrong answer| O["Find the first stage<br/>that dropped the fact"]:::bad
end
R1 --> R2
""" + CLS

D["D2mcp"] = """flowchart TB
subgraph R1[" "]
direction LR
A["Read-only steps<br/>claude -p"]:::code --> B["Gated writes<br/>arrive as PRs"]:::gate --> C["Sandboxed jobs"]:::code --> D["MCP deploy tools<br/>release, status, rollback"]:::claude
end
subgraph R2[" "]
direction LR
E1["dev<br/>hook allows release"]:::gate
E2["staging<br/>hook asks, or allows<br/>from pipeline on main"]:::human
E3["production<br/>release manager via change ticket<br/>hook fails: deny"]:::bad
E1 ~~~ E2 ~~~ E3
end
R1 -->|environment tier| R2
""" + CLS

D["D3"] = """flowchart LR
subgraph SRC["Three telemetry sources"]
A1["Compliance API<br/>what was said"]:::data
A2["Audit logs<br/>who did what"]:::data
A3["OpenTelemetry<br/>how it runs"]:::data
end
SRC --> B["Control band<br/>on a metric"]:::code
B -->|1 sigma, about 1 in 6| L["Log only"]:::code
B -->|2 sigma or drift rule, about 1 in 44| D["Claude diagnoses<br/>read-only"]:::claude
B -->|3 sigma, about 1 in 740| P["PR or pre-approved<br/>runbook"]:::gate
""" + CLS

D["D3trace"] = """flowchart LR
A["Keep all errors"]:::code --> B["Sample successes"]:::code --> C["Tag traces"]:::code --> D["Group failures"]:::claude --> E["Compare to baseline"]:::gate
""" + CLS

D["D4"] = """flowchart TB
subgraph R1["Mitigate"]
direction LR
A["Alert<br/>deterministic detection"]:::code --> B["Claude diagnoses<br/>in the thread"]:::claude --> C["Human approves<br/>rollback"]:::human --> D["Mitigate"]:::gate
end
subgraph R2["Learn"]
direction LR
E["Root cause<br/>replay, freeze, swap one part"]:::claude --> F["Permanent eval"]:::gate --> G["Monitor"]:::code --> H["Postmortem draft<br/>in Cowork"]:::human
end
R1 --> R2
""" + CLS

D["D5"] = """flowchart TB
subgraph R1["Eval gate in CI"]
direction LR
I["Incident"]:::bad --> A["20 to 50 real tasks"]:::data --> B["Checks define<br/>acceptable"]:::code --> C["Run on each change to<br/>CLAUDE.md, skills, hooks"]:::code --> D["Pass rate drop:<br/>review before merge"]:::human
end
subgraph R2["Judge calibration"]
direction LR
J["Human labels"]:::human --> K["Run judge"]:::claude --> L["Measure agreement"]:::gate --> M["Fix bias"]:::code --> N["Judge gets<br/>gate authority"]:::gate
end
R1 ~~~ R2
""" + CLS

D["D6"] = """flowchart TB
subgraph R1["Model ladder: climb only on eval failure"]
direction LR
A["Eval set<br/>20 to 30 examples"]:::data --> H["Haiku"]:::claude --> S["Sonnet"]:::claude --> O["Opus"]:::claude --> FB["Fable"]:::claude
end
subgraph R2["Then cut cost and wait time"]
direction LR
C1["Cache the stable prefix"]:::code
C2["Batch what can wait 24 h<br/>50 percent off"]:::code
C3["Stream, show tool name<br/>for perceived latency"]:::code
C1 ~~~ C2 ~~~ C3
end
R1 -->|keep the smallest model that passes| R2
""" + CLS

D["D7"] = """flowchart TB
subgraph R1["Lethal trifecta"]
direction LR
P1["Private data"]:::data
P2["Untrusted input"]:::bad
P3["Outbound channel"]:::code
P1 ~~~ P2 ~~~ P3
end
BR["Break one leg in code<br/>outbound allowlist or approval"]:::gate
R1 --> BR
subgraph R2["Control strength"]
direction LR
AD["Advisory<br/>prompt, CLAUDE.md, skill"]:::claude
GT["Gated<br/>permission ask, human review"]:::human
EN["Enforced<br/>hook exit 2, deny rule, sandbox,<br/>managed setting, branch protection"]:::gate
AD ~~~ GT ~~~ EN
end
BR ~~~ R2
""" + CLS

D["D7id"] = """flowchart LR
A["Workload signs<br/>OIDC JWT"]:::code --> B["Trust rules match<br/>issuer and claims"]:::gate --> C["Short-lived token"]:::gate --> D["Agent acts as<br/>service account"]:::claude
""" + CLS

D["D8"] = """flowchart TB
subgraph R1["Build in parallel"]
direction LR
A["Plan mode plan"]:::claude --> B["Split by file ownership"]:::code --> C["One worktree per task<br/>2 or 3 sessions"]:::code --> D["Pull request"]:::code
S["Cloud scheduled task<br/>or headless -p"]:::code --> D
end
subgraph R2["Review and merge"]
direction LR
E["AI review<br/>shadow mode first"]:::claude --> F["Calibrate vs humans"]:::gate --> G["Human code owner<br/>approves intent"]:::human --> H["Merge"]:::gate
end
R1 --> R2
""" + CLS

D["fixhook"] = """flowchart LR
H["Hook command ends"]:::code --> X{"Exit code"}:::gate
X -->|0| P["Proceed<br/>stdout JSON is parsed"]:::gate
X -->|2| B["Block<br/>stderr goes to Claude"]:::bad
X -->|1 or any other| N["Non-blocking error<br/>the call still runs"]:::human
""" + CLS

D["fixmodel"] = """flowchart LR
E["Eval set<br/>20 or 30 examples"]:::data --> H["Haiku"]:::claude
H -->|quality fails| S["Sonnet"]:::claude
S -->|quality fails| O["Opus"]:::claude
O -->|worth the extra cost| F["Fable"]:::claude
H -->|quality holds| K["Stay on that model<br/>effort at default,<br/>one level at a time"]:::gate
S -->|quality holds| K
O -->|quality holds| K
""" + CLS

## All exam traps in one place

### 1 AI Capabilities and Limitations

| Trap | Right idea | Lesson |
|---|---|---|
| Spam filters write new text | Spam filters sort existing content. Generative AI makes new content. | L2 |
| Pretraining makes the AI helpful | Pretraining makes a document completer. Fine-tuning adds the assistant layer. | L3 |
| Fluent text means true facts | The same process causes fluency and fabrication. Check specifics. | L4 |
| A Markov chain is an LLM | Both sample from probabilities. An LLM uses a neural network, not a table. | L5 |
| The model knows recent news | Knowledge stops at the cutoff. Use search or supply the document. | L6 |
| Embedding axes have names | The axes are emergent and unlabeled. | L7 |
| Corrections teach the model | Corrections change the context only. | L8 |
| More context is always better | Extra context pushes key facts into the middle. | L9 |
| Repeat the instruction louder | State the goal. Repetition does not close the gap. | L10 |
| "Make it shorter" means shorter | The real need may be structure or audience. State the goal. | L11 |
| One property causes most failures | Most failures are two properties meeting. | L12 |
| Trust a task all or nothing | Calibrated trust places each task on each continuum. | L13 |

### 2 AI Fluency for Builders

| Trap | Right idea | Lesson |
|---|---|---|
| Delegating judgment because AI is fast | Delegating judgment is usually not safe. Delegate implementation freely. | L4 |
| Treating the 4Ds as a fixed order | The 4Ds are dynamic, not a sequence | L2, L9 |
| Thinking the builder brief is a one-time prompt | It is a reusable context document for future sessions | L1 |
| Thinking passing tests prove the build is right | A passing test with an unhappy user means the wrong intent was described | L5 |
| Assuming AI is strong at every toolkit step | Implementation is AI strong. Empathy and Judgment are AI weak. | L4 |
| Thinking working code means done | Check all five lenses, especially Problem Fit and Responsible Impact | L6 |
| Trusting a confident answer | Spot-check libraries, APIs, and versions. AI can have knowledge cutoffs. | L3 |
| Expecting accessibility by default | AI does not get it right by default. Specify it and audit. | L7 |
| Showing status with color alone | Add a text label. Color-only signals exclude users. | L7 |
| Showing a raw error code | Say what happened, what to do next, and how to get help | L7 |
| Blaming "AI wrote it" for a bug | You own the outcome, not the output | L8 |
| Thinking tests matter only before launch | Tests are the safety net after launch | L8 |
| Expecting quiz questions in the course text | Quiz questions: Not in source (they load live) | L10 |

### 3 Claude Platform and Model Foundations

| Trap | Right idea | Screen |
|---|---|---|
| Pasting the same background into new Chats | Use a Project for recurring work | S03, S04 |
| Artifacts for a quick answer | Use inline replies for answers you act on | S03 |
| Web search is Research | Quick lookups use web search in Chat. Deep synthesis uses Research. | S03 |
| Confident tone means correct | Verify facts. Fluency is not accuracy. | S02 |
| A Skill gives the same output | Skills reduce variance. Review stays. | S02, S05 |
| Skill lives in one Project | Skills live at the account level | S05 |
| Project gives better quality | The quality is the same. The Project saves setup time. | S04 |
| Incognito separates clients | Project-scoped Memory separates Projects. Incognito does not. | S06, S12 |
| Incognito overrides retention | It does not override organization data retention | S06 |
| Standing instructions and knowledge base are the same | Instructions say what to do. Knowledge base says what to know. | S08 |
| Opus is always best | Opus is slower and uses more usage. Sonnet covers most work. | S09 |
| Legal review needs Opus | A clear rubric at volume is Haiku | S09, S12 |
| Repeat instructions in the same chat | Start a new conversation from a summary | S10, S12 |
| A better model fixes drift | Model tier does not fix context exhaustion | S10, S12 |
| Faster means skip checks | The verification step still runs | S07 |
| Review is optional with a good setup | Review is structural | S13 |

### 4 Claude Platform 101

| Trap | Right idea | Lesson |
|---|---|---|
| Use the smartest model for everything | Start with Haiku. Step up only if quality fails. | L3 |
| Hardcode the API key in source | Store it in a .env.local file. | L2 |
| Claude runs the tool | Your code runs the tool. Claude only asks. | L5 |
| A tool_use stop reason ends the loop | Only end_turn ends the loop. | L4 |
| Short or generic tool descriptions are fine | Be specific. Vague descriptions cause most misfires. | L5 |
| Thinking text always shows on Opus 5 | It stays hidden unless display is summarized. | L6 |
| Effort goes next to the thinking block | Effort goes inside output_config. | L6 |
| Server tools need your agent loop | No loop. Read the blocks in the same response. | L7 |
| Skills are the same as tools | Tools are what. Skills are how. | L8 |
| Skills need the skills-2025-10-02 header | Skills are generally available. The header is not required. | L8 |
| MCP is for your own internal data | Tools are for your data. MCP is for outside services. | L9 |
| The mcp_toolset default is a short list | The default is all tools on the server. | L9 |
| Just-in-time context is an API feature | It is a design pattern only. | L10 |
| Compaction runs only when you ask | The API summarizes when input crosses the trigger threshold. | L10 |
| Managed agents need no setup | Define the agent, environment, and session. | L11 |
| Send the kickoff, then open the stream | Open the stream first. | L12 |

### 5 Claude Code 101

| Trap | Right idea | Lesson |
|---|---|---|
| Claude Code is only a chat window | It is an agentic coding tool. It reads files, runs commands, and searches the web. | L1 |
| Auto-accept asks for everything | It edits files and runs mkdir, mv, and rm without asking. Other commands still need approval. | L2 |
| Auto mode has no safety check | A background classifier checks most actions. | L2 |
| Plan mode edits source files | Plan mode does not edit source files. It makes a plan. | L2 |
| A new session always starts in one mode | The start mode depends on the version and settings. | L2 |
| Skipping permissions is a safe default | Be cautious. Free rein makes mistakes harder to catch. | L2 |
| Web works with any folder | Web is restricted to GitHub repositories. | L3 |
| Homebrew and winget update by themselves | They do not auto-update by default. | L3 |
| /clear keeps feature memory | /compact keeps memory. /clear removes everything. | L6 |
| /clear stores memory for later sessions | Put rules in CLAUDE.md for later sessions. | L6 |
| /diff works in any folder | /diff needs a git repository. | L7 |
| /code-review edits your files | It edits nothing unless you ask. | L7 |
| /code-review is the team GitHub product | Claude Code Review is a separate product. | L7 |
| CLAUDE.md rules always run | Hooks always run. CLAUDE.md rules are guidance. | L8, L12 |
| Local scope shares servers with the team | Project scope uses a .mcp.json file in version control. | L11 |
| Exit code 1 blocks the tool call | Only exit code 2 blocks the action. | L12 |

### 6 Claude Code in Action

| Trap | Right idea | Lesson |
|---|---|---|
| --- | --- | --- |
| Running /compact with no instructions | Add what the summary must keep, after the command | L1 |
| Goal ends when Claude says it is finished | The evaluator confirms the condition. Claude keeps going | L1 |
| A fixed loop runs forever | It stops when you cancel, or after seven days | L1 |
| Parallel agents in one folder are fine | Use worktrees. Each agent gets its own file tree | L1 |
| Hard rules in CLAUDE.md are enforced | CLAUDE.md is guidance. Use a hook to block | L2 |
| Imports reduce what Claude reads | Imports expand at launch. They organize only | L2 |
| Shouting IMPORTANT on every rule | Emphasis is a budget. Spend it on two or three rules | L2 |
| A green test run is enough | Also read the diff and check no test was weakened | L3 |
| A long SKILL.md is best | Keep SKILL.md lean. Push depth into side files | L3 |
| Auto mode proves the code works | Auto checks intent. A stop hook checks correctness | L4 |
| Bypass permissions is fine at work | Use it only in isolated containers or VMs | L4 |
| Exit code 1 blocks a tool call | Only exit code 2 blocks | L5 |
| PostToolUse stops the call before it runs | It fires after the tool ran | L5 |
| CLAUDE.md rules are always enforced | A hook enforces. A CLAUDE.md line requests | L5 |
| Scheduled tasks run every minute | A recurring schedule runs at most hourly | L6 |
| Scheduled runs push to the default branch | They push to a claude/ branch by default | L6 |
| --bare keeps hooks and CLAUDE.md | It skips auto-discovery of both | L6 |
| Code Review blocks bad PRs | It never approves or blocks | L7 |
| A scheduled run posts a comment | It does not post a comment on its own | L7 |
| Giving an unattended job every tool | Allow exactly what it needs and nothing more | L7 |
| Trusting the summary of an unsupervised run | Read the diff first | L8 |
| Asking Claude if the tests passed | Gate the tests with a hook that exits 2 on failure | L8 |
| The classifier checks correctness | It checks intent. Correctness needs tests and review | L8 |
| A plugin hook replaces yours | Hooks stack. Both fire | L9 |
| A listed plugin is trusted | Listed is not trusted. Read it first | L9 |
| Every plugin settings key applies | Only the agent key and subagent status line key | L9 |
| The quiz questions are in the source | They load live. Not in source | L10 |

### 7 Introduction to Model Context Protocol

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

### 8 Introduction to Agent Skills

| Trap | Right idea | Lesson |
|---|---|---|
| Skills are always in context | Skills load on demand when the description matches. | L1 |
| CLAUDE.md loads only on request | CLAUDE.md loads into every conversation. | L1 |
| Claude reads the full SKILL.md at start | At start, only name and description load. | L2 |
| Personal beats enterprise | Enterprise wins, then Personal, then Project. | L2 |
| Plugin skills override same-name skills | Plugin skills are namespaced and load alongside them. | L2 |
| allowed-tools limits Claude | It pre-approves listed tools. Other tools keep normal permissions. | L3 |
| disallowed-tools equals allowed-tools | disallowed-tools removes tools from the set Claude can use. | L3 |
| Script contents fill the context | The script runs. Only its output uses tokens. | L3 |
| A skill runs on every file save | Hooks fire on events. Skills are request-driven. | L4 |
| A subagent is a skill | A subagent runs in a separate context. | L4 |
| Subagents see invoked skills | Subagents start fresh. Use the skills field or the Skill tool. | L5 |
| Explore and Plan preload skills | Built-in agents do not preload skills. | L5 |
| Plugin skills sit in .claude-plugin | Skills load from a skills directory at the plugin root. | L6 |
| SKILL.md at the skills root | Put SKILL.md inside a named directory. | L6 |

### 9 Delivery Methodology

| Trap | Right idea | Lesson |
|---|---|---|
| Pick a use case because it is easy or high in complexity | Pick a structural gain that passes all four criteria, especially measurability | L1 |
| Choose the cohort with the most enthusiasm | Choose use case owners. Ownership beats availability | L2 |
| Mix two use cases in one pilot | Keep one scoped use case so the ROI signal stays clear | L1, L2 |
| Lead the readout with lines of code | Lead with PR cycle time, an objective, auditable metric | L2, L3 |
| Estimate the baseline after the pilot starts | Capture the baseline before Day 1. Estimates are contested | L3 |
| Claim "34% more productive" | Scope the claim: PR cycle time dropped 34% for the use case | L3 |
| Roll out to everyone at once | Run a controlled expansion with a new use case baseline | L3 |
| Read flat PR cycle time as adoption failure | Flat metrics plus steady usage is a plateau. Run a Code 201 session | L4 |
| Add more check-ins to fix a plateau | Change the delegation pattern. Monitoring does not change behavior | L4 |
| Treat plateau as adoption | Plateau is not adoption. A developer who stopped experimenting is not a success | L4 |
| The most technical developer should be champion | Influence and motivation matter more than technical skill | L5 |
| CLAUDE.md is finished at handoff | CLAUDE.md is living. It needs a clear owner | L5 |
| Custom commands are optional for small teams | Commands are required at handoff. Three to five is a low bar | L5 |
| Name the champion late | Name the champion by Day 15. Source gives week three in Lesson 7 | L6, L7 |
| Schedule the touchpoints after kickoff | Book both before kickoff. Treat them as immovable | L7 |
| Demo the most active or Stage 1 developers | Demo Stage 3 or 4 developers | L7 |

### 10 Driving Enterprise Adoption of Claude

| Trap | Right idea | Lesson |
|---|---|---|
| Setup is the whole rollout | Rollouts need ongoing learning and adjustment | L1 |
| Activation and Acceleration are the same | Activation sets up. Acceleration scales after launch. | L2 |
| Premium seats for everyone | Premium seats are for power users | L3 |
| One IT person holds all admin access | Many teams use a service account | L3 |
| Manual provisioning first | SCIM or JIT first, because they do not notify users | L4 |
| SSO before domain check | Domain verification is required to use SSO | L4 |
| Lagging indicators come from usage data | Lagging indicators come from surveys. Leading indicators come from usage. | L5 |
| Growth mindset means no productivity dip | Expect a J-curve dip before gains | L5 |
| Trainers and Champions do the same job | Trainers teach. Champions encourage. | L6 |
| Small organizations need separate people | Roles often overlap in smaller organizations | L6 |
| Launch with a technical email only | Root the launch in the Why Claude narrative | L7 |
| Wins can wait until later | Share early wins immediately | L7 |
| Acceleration is the same as Activation | Activation sets up and launches. Acceleration scales after launch. | L8 |
| A new team must run the COE | Start with monthly sessions using the Launch Project Team | L9 |
| COE is about surveys only | COE covers six discussion topics and three principles | L9 |
| Connectors are the first step | Consider Connectors when adoption hits friction points | L9 |
| Train trainers once | Hold regular Trainer Office Hours | L10 |
| Expansion comes before Activation | Expansion comes after Activation and Acceleration | L11 |
| Measure only usage | Correlate usage with business outcomes for ROI | L12 |
| Claude Code needs coding skills | Source says no coding expertise is required | L13 |
| API is for every staff member | The API builds custom tools and workflows | L13 |
| Wrap up means the work is done | Next step is a pilot team, then share wins | L14 |


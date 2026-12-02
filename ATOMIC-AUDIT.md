# Atomic Audit. Skilljar Study System, 2026-12-02

## Test rule

One atomic unit per lesson topic from the verified lesson lists (all 29 Academy courses), per CCAR-P objective (38, from EXAM-BLUEPRINT.md), per CCDV-P domain topic (32, facts UNVERIFIED), and per FDE path course (11). A unit counts as COVERED-DEEP only if a shipped page gives it Layer 1 atom, Layer 2 visual or analogy, Layer 3 mechanism steps, and Layer 4 trap, in one section. COVERED-BASIC means the unit is named with a plain explanation in real prose. MISSING means absent or name-only. A title in an index or a row in a lesson list does not count as treatment. Scan method: anchor token match per section plus layer marker check, script atomic_scan.py. Scan is a strict floor check on named treatment, not a read of every word.

## Before and after counts, all units

| State | Before repair | After repair |
|---|---|---|
| COVERED-DEEP | 190 | 505 |
| COVERED-BASIC | 46 | 11 |
| MISSING | 282 | 2 |
| Total | 518 | 518 |

## Counts per track, after repair

| Track | Units | DEEP | BASIC | MISSING |
|---|---|---|---|---|
| Academy | 437 | 424 | 11 | 2 |
| CCAR-P | 38 | 38 | 0 | 0 |
| CCDV-P | 32 | 32 | 0 | 0 |
| Claude FDE | 11 | 11 | 0 | 0 |

Exam priority set: 225 units (API course, Tool Use, Evals, Platform 101, Claude Code 101, Claude Code in Action, MCP intro, MCP Advanced, Subagents, Agent Skills, all CCAR-P objectives, all CCDV-P topics, all 11 FDE courses). After repair: 225 of 225 COVERED-DEEP.

## Counts per course, before and after

| Course or group | Units | Before DEEP/BASIC/MISS | After DEEP/BASIC/MISS |
|---|---|---|---|
| Claude 101 | 13 | 2/0/11 | 13/0/0 |
| Claude Code 101 | 12 | 8/2/2 | 12/0/0 |
| Introduction to Claude Cowork | 14 | 5/0/9 | 14/0/0 |
| Introduction to Claude Tag | 11 | 3/1/7 | 11/0/0 |
| Claude Platform 101 | 13 | 11/0/2 | 13/0/0 |
| Claude Code in action | 9 | 5/0/4 | 9/0/0 |
| Introduction to Model Context Protocol | 9 | 3/1/5 | 9/0/0 |
| Model Context Protocol: Advanced topics | 11 | 6/0/5 | 11/0/0 |
| Introduction to subagents | 4 | 1/0/3 | 4/0/0 |
| Introduction to agent skills | 6 | 3/0/3 | 6/0/0 |
| The AI-native SDLC playbook | 14 | 1/1/12 | 13/1/0 |
| Deploying Claude Enterprise with confidence | 14 | 1/1/12 | 13/1/0 |
| AI Fluency: Framework and foundations | 14 | 5/3/6 | 13/1/0 |
| AI capabilities and limitations | 13 | 8/1/4 | 12/1/0 |
| Building effective human-agent teams (beta) | 5 | 0/2/3 | 4/1/0 |
| AI Fluency for builders | 9 | 4/3/2 | 8/1/0 |
| AI Fluency for creative work | 8 | 1/4/3 | 7/1/0 |
| AI Fluency for educators | 4 | 1/2/1 | 3/1/0 |
| AI Fluency for pK-12 educators | 10 | 1/2/7 | 7/1/2 |
| AI Fluency for pK-12 Train the Trainer | 4 | 1/1/2 | 4/0/0 |
| Teaching AI Fluency | 7 | 1/0/6 | 7/0/0 |
| AI Fluency for nonprofits | 9 | 1/2/6 | 9/0/0 |
| AI Fluency for small businesses | 8 | 1/3/4 | 7/1/0 |
| AI Fluency for students | 5 | 1/2/2 | 5/0/0 |
| Building with the Claude API | 67 | 20/9/38 | 67/0/0 |
| Tool use with the Messages API | 9 | 4/2/3 | 9/0/0 |
| Introduction to evals | 4 | 3/0/1 | 4/0/0 |
| Claude with Amazon Bedrock | 65 | 19/1/45 | 65/0/0 |
| Claude on Google Cloud | 66 | 18/1/47 | 65/1/0 |
| CCAR-P D1 | 6 | 0/1/5 | 6/0/0 |
| CCAR-P D2 | 5 | 2/1/2 | 5/0/0 |
| CCAR-P D3 | 8 | 1/0/7 | 8/0/0 |
| CCAR-P D4 | 6 | 1/0/5 | 6/0/0 |
| CCAR-P D5 | 5 | 2/0/3 | 5/0/0 |
| CCAR-P D6 | 5 | 1/0/4 | 5/0/0 |
| CCAR-P D7 | 3 | 2/0/1 | 3/0/0 |
| CCDV-P P1 | 4 | 4/0/0 | 4/0/0 |
| CCDV-P P2 | 4 | 4/0/0 | 4/0/0 |
| CCDV-P P3 | 4 | 4/0/0 | 4/0/0 |
| CCDV-P P4 | 4 | 4/0/0 | 4/0/0 |
| CCDV-P P5 | 4 | 4/0/0 | 4/0/0 |
| CCDV-P P6 | 4 | 4/0/0 | 4/0/0 |
| CCDV-P P7 | 4 | 4/0/0 | 4/0/0 |
| CCDV-P P8 | 4 | 4/0/0 | 4/0/0 |
| FDE path | 11 | 11/0/0 | 11/0/0 |

## SOURCE-PENDING units

Two units stay MISSING. No verified source on disk or in the extraction report holds their lesson content, so no depth was invented for them.

| Unit | Course | Missing source |
|---|---|---|
| How this course was made | AI Fluency for pK-12 educators | Lesson body text of that lesson on academy.claude.com (course production story). The extraction holds the title only. Needs a signed in or public full text read of the lesson page body. |
| Explore! | AI Fluency for pK-12 educators | Lesson body text of that lesson on academy.claude.com (interactive activity steps). The extraction holds the title only. Needs a full text read of the lesson page body. |

Eleven non-priority units stand at COVERED-BASIC. The repair target for non-priority units was BASIC or better, so they pass. The list: Hooks as approval gates (SDLC playbook). Visibility: what you can measure (Deploying Claude Enterprise). Capabilities and limitations (AI Fluency Framework). Intro to AI Capabilities and Limitations, and Setting up human-agent teams (their own pages). AI capabilities and limitations as a unit inside AI Fluency for builders, for creative work, for educators, for pK-12 educators, and for small businesses (family page). Implementing multiple turns (Claude on Google Cloud, cloud page).

## Full unit table, after repair

Unit titles in this table are source data. They are the lesson and objective names as facts, not new prose.

| Unit ID | Track | Course or group | Unit | Status | Page |
|---|---|---|---|---|---|
| AC-claude-101-01 | Academy | Claude 101 | What is Claude? | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-02 | Academy | Claude 101 | Your first conversation with Claude | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-03 | Academy | Claude 101 | Getting better results | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-04 | Academy | Claude 101 | How you'll work with Claude on your desktop | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-05 | Academy | Claude 101 | Introduction to projects | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-06 | Academy | Claude 101 | Creating with artifacts | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-07 | Academy | Claude 101 | Working with skills | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-08 | Academy | Claude 101 | Connecting your tools | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-09 | Academy | Claude 101 | Enterprise search | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-10 | Academy | Claude 101 | Research for deep dives | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-11 | Academy | Claude 101 | Claude in action: use-cases by role | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-12 | Academy | Claude 101 | Other ways to work with Claude | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-101-13 | Academy | Claude 101 | What's next? | COVERED-DEEP | skilljar-courses/claude-101.html |
| AC-claude-code-101-01 | Academy | Claude Code 101 | What is Claude Code? | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-02 | Academy | Claude Code 101 | How Claude Code works | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-03 | Academy | Claude Code 101 | Installing Claude Code | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-04 | Academy | Claude Code 101 | Your first prompt | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-05 | Academy | Claude Code 101 | The explore plan code commit workflow | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-06 | Academy | Claude Code 101 | Context management | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-07 | Academy | Claude Code 101 | Code review | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-08 | Academy | Claude Code 101 | The CLAUDE.md file | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-09 | Academy | Claude Code 101 | Subagents | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-10 | Academy | Claude Code 101 | Skills | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-11 | Academy | Claude Code 101 | MCP | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-code-101-12 | Academy | Claude Code 101 | Hooks | COVERED-DEEP | skilljar-courses/claude-code-101.html |
| AC-claude-cowork-01 | Academy | Introduction to Claude Cowork | What is Claude Cowork? | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-02 | Academy | Introduction to Claude Cowork | Setting up Claude Cowork | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-03 | Academy | Introduction to Claude Cowork | Setting up Cowork permissions | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-04 | Academy | Introduction to Claude Cowork | Delegating work to Cowork | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-05 | Academy | Introduction to Claude Cowork | Customizing Cowork with CLAUDE.md | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-06 | Academy | Introduction to Claude Cowork | Working with skills | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-07 | Academy | Introduction to Claude Cowork | Cowork in your browser | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-08 | Academy | Introduction to Claude Cowork | Adding tools and connectors | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-09 | Academy | Introduction to Claude Cowork | Cowork on the desktop | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-10 | Academy | Introduction to Claude Cowork | Cowork on the web | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-11 | Academy | Introduction to Claude Cowork | Cowork files | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-12 | Academy | Introduction to Claude Cowork | Sharing work with others | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-13 | Academy | Introduction to Claude Cowork | Reviewing what Cowork does | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-cowork-14 | Academy | Introduction to Claude Cowork | Safety guidelines | COVERED-DEEP | skilljar-courses/claude-cowork.html |
| AC-claude-tag-01 | Academy | Introduction to Claude Tag | Welcome to Claude Tag | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-02 | Academy | Introduction to Claude Tag | Where Tag is today | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-03 | Academy | Introduction to Claude Tag | Inviting Tag to Slack | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-04 | Academy | Introduction to Claude Tag | Creating an action | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-05 | Academy | Introduction to Claude Tag | Your first task | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-06 | Academy | Introduction to Claude Tag | How Tag works | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-07 | Academy | Introduction to Claude Tag | Delegating effectively to Tag | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-08 | Academy | Introduction to Claude Tag | Providing context | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-09 | Academy | Introduction to Claude Tag | Tag's output in Slack | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-10 | Academy | Introduction to Claude Tag | Sharing Tag with your team | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-tag-11 | Academy | Introduction to Claude Tag | Expanding Tag's usage | COVERED-DEEP | skilljar-courses/claude-tag.html |
| AC-claude-platform-101-01 | Academy | Claude Platform 101 | What is Claude Platform? | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-02 | Academy | Claude Platform 101 | Your first API call | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-03 | Academy | Claude Platform 101 | Choosing the right Claude model | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-04 | Academy | Claude Platform 101 | The agent loop | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-05 | Academy | Claude Platform 101 | What is tool use? | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-06 | Academy | Claude Platform 101 | What is thinking? | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-07 | Academy | Claude Platform 101 | Built-in tools | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-08 | Academy | Claude Platform 101 | Skills | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-09 | Academy | Claude Platform 101 | Model Context Protocol | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-10 | Academy | Claude Platform 101 | Context management | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-11 | Academy | Claude Platform 101 | What are managed agents? | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-12 | Academy | Claude Platform 101 | Building your first managed agent | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-platform-101-13 | Academy | Claude Platform 101 | Building with Claude Code | COVERED-DEEP | skilljar-courses/claude-platform-101.html |
| AC-claude-code-in-action-01 | Academy | Claude Code in action | Steering long sessions | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-claude-code-in-action-02 | Academy | Claude Code in action | Writing a CLAUDE.md that stays accurate | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-claude-code-in-action-03 | Academy | Claude Code in action | Verification skills | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-claude-code-in-action-04 | Academy | Claude Code in action | Permission modes | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-claude-code-in-action-05 | Academy | Claude Code in action | Hooks | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-claude-code-in-action-06 | Academy | Claude Code in action | Scheduled tasks and headless | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-claude-code-in-action-07 | Academy | Claude Code in action | GitHub Actions and Code Review | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-claude-code-in-action-08 | Academy | Claude Code in action | Trust it: Verifying unsupervised runs | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-claude-code-in-action-09 | Academy | Claude Code in action | Plugins | COVERED-DEEP | skilljar-courses/claude-code-in-action.html |
| AC-mcp-intro-01 | Academy | Introduction to Model Context Protocol | Introducing MCP | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-intro-02 | Academy | Introduction to Model Context Protocol | MCP clients | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-intro-03 | Academy | Introduction to Model Context Protocol | Defining tools with MCP | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-intro-04 | Academy | Introduction to Model Context Protocol | The server inspector | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-intro-05 | Academy | Introduction to Model Context Protocol | Implementing a client | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-intro-06 | Academy | Introduction to Model Context Protocol | Defining resources | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-intro-07 | Academy | Introduction to Model Context Protocol | Accessing resources | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-intro-08 | Academy | Introduction to Model Context Protocol | Defining prompts | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-intro-09 | Academy | Introduction to Model Context Protocol | Prompts in the client | COVERED-DEEP | skilljar-courses/mcp-intro.html |
| AC-mcp-advanced-01 | Academy | Model Context Protocol: Advanced topics | Sampling | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-02 | Academy | Model Context Protocol: Advanced topics | Sampling walkthrough | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-03 | Academy | Model Context Protocol: Advanced topics | Log and progress notifications | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-04 | Academy | Model Context Protocol: Advanced topics | Notifications walkthrough | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-05 | Academy | Model Context Protocol: Advanced topics | Roots | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-06 | Academy | Model Context Protocol: Advanced topics | Roots walkthrough | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-07 | Academy | Model Context Protocol: Advanced topics | JSON message types | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-08 | Academy | Model Context Protocol: Advanced topics | STDIO transport | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-09 | Academy | Model Context Protocol: Advanced topics | StreamableHTTP transport | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-10 | Academy | Model Context Protocol: Advanced topics | StreamableHTTP in depth | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-mcp-advanced-11 | Academy | Model Context Protocol: Advanced topics | State and StreamableHTTP transport | COVERED-DEEP | skilljar-courses/mcp-advanced-topics.html |
| AC-subagents-01 | Academy | Introduction to subagents | What is a subagent? | COVERED-DEEP | skilljar-courses/introduction-to-subagents.html |
| AC-subagents-02 | Academy | Introduction to subagents | Designing subagents: the seven rules | COVERED-DEEP | skilljar-courses/introduction-to-subagents.html |
| AC-subagents-03 | Academy | Introduction to subagents | The most important rule: a narrowly-scoped task | COVERED-DEEP | skilljar-courses/introduction-to-subagents.html |
| AC-subagents-04 | Academy | Introduction to subagents | Advanced subagents | COVERED-DEEP | skilljar-courses/introduction-to-subagents.html |
| AC-agent-skills-01 | Academy | Introduction to agent skills | What are agent skills? | COVERED-DEEP | skilljar-courses/introduction-to-agent-skills.html |
| AC-agent-skills-02 | Academy | Introduction to agent skills | The anatomy of an agent skill: SKILL.md | COVERED-DEEP | skilljar-courses/introduction-to-agent-skills.html |
| AC-agent-skills-03 | Academy | Introduction to agent skills | Progressive disclosure | COVERED-DEEP | skilljar-courses/introduction-to-agent-skills.html |
| AC-agent-skills-04 | Academy | Introduction to agent skills | Writing and packaging skills for reuse | COVERED-DEEP | skilljar-courses/introduction-to-agent-skills.html |
| AC-agent-skills-05 | Academy | Introduction to agent skills | Deploying skills across your organization | COVERED-DEEP | skilljar-courses/introduction-to-agent-skills.html |
| AC-agent-skills-06 | Academy | Introduction to agent skills | Conclusion | COVERED-DEEP | skilljar-courses/introduction-to-agent-skills.html |
| AC-sdlc-playbook-01 | Academy | The AI-native SDLC playbook | What changes and where to start | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-02 | Academy | The AI-native SDLC playbook | Capture as intent.md | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-03 | Academy | The AI-native SDLC playbook | Requirements and design | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-04 | Academy | The AI-native SDLC playbook | Claude Code plan mode as the default starting point | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-05 | Academy | The AI-native SDLC playbook | The CLAUDE.md | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-06 | Academy | The AI-native SDLC playbook | Skills as institutional knowledge | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-07 | Academy | The AI-native SDLC playbook | Parallel sessions and subagents | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-08 | Academy | The AI-native SDLC playbook | Give Claude a feedback loop | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-09 | Academy | The AI-native SDLC playbook | Continuous evals in CI | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-10 | Academy | The AI-native SDLC playbook | AI in the PR review loop | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-11 | Academy | The AI-native SDLC playbook | Hooks as approval gates | COVERED-BASIC | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-12 | Academy | The AI-native SDLC playbook | CI/CD integration and deployment | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-13 | Academy | The AI-native SDLC playbook | Closing the loop on metrics | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-sdlc-playbook-14 | Academy | The AI-native SDLC playbook | Closing thoughts and resources | COVERED-DEEP | skilljar-courses/ai-native-sdlc-playbook.html |
| AC-deploying-enterprise-01 | Academy | Deploying Claude Enterprise with confidence | Five decisions and the frame | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-02 | Academy | Deploying Claude Enterprise with confidence | Owners and intake | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-03 | Academy | Deploying Claude Enterprise with confidence | Prerequisites | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-04 | Academy | Deploying Claude Enterprise with confidence | One organization or many | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-05 | Academy | Deploying Claude Enterprise with confidence | Your groups | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-06 | Academy | Deploying Claude Enterprise with confidence | Surfaces each group gets | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-07 | Academy | Deploying Claude Enterprise with confidence | Connectors | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-08 | Academy | Deploying Claude Enterprise with confidence | Governing customizations | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-09 | Academy | Deploying Claude Enterprise with confidence | Spend caps | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-10 | Academy | Deploying Claude Enterprise with confidence | Managing spend | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-11 | Academy | Deploying Claude Enterprise with confidence | Visibility: what you can measure | COVERED-BASIC | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-12 | Academy | Deploying Claude Enterprise with confidence | Adoption signals | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-13 | Academy | Deploying Claude Enterprise with confidence | How the decisions connect | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-deploying-enterprise-14 | Academy | Deploying Claude Enterprise with confidence | When a new product arrives | COVERED-DEEP | skilljar-courses/deploying-claude-enterprise.html |
| AC-fluency-framework-01 | Academy | AI Fluency: Framework and foundations | Introduction to AI Fluency | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-02 | Academy | AI Fluency: Framework and foundations | Why do we need AI Fluency? | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-03 | Academy | AI Fluency: Framework and foundations | The 4D Framework | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-04 | Academy | AI Fluency: Framework and foundations | Generative AI fundamentals | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-05 | Academy | AI Fluency: Framework and foundations | Capabilities and limitations | COVERED-BASIC | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-06 | Academy | AI Fluency: Framework and foundations | A closer look at Delegation | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-07 | Academy | AI Fluency: Framework and foundations | Project planning and Delegation | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-08 | Academy | AI Fluency: Framework and foundations | A closer look at Description | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-09 | Academy | AI Fluency: Framework and foundations | Effective prompting techniques | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-10 | Academy | AI Fluency: Framework and foundations | A closer look at Discernment | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-11 | Academy | AI Fluency: Framework and foundations | The Description-Discernment loop | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-12 | Academy | AI Fluency: Framework and foundations | A closer look at Diligence | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-13 | Academy | AI Fluency: Framework and foundations | Conclusion | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-framework-14 | Academy | AI Fluency: Framework and foundations | Additional activities | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-ai-capabilities-01 | Academy | AI capabilities and limitations | Intro to AI Capabilities and Limitations | COVERED-BASIC | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-02 | Academy | AI capabilities and limitations | What We Mean by AI | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-03 | Academy | AI capabilities and limitations | How AI Gets Its Character | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-04 | Academy | AI capabilities and limitations | Next Token Prediction | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-05 | Academy | AI capabilities and limitations | Try It Out: Next Token Prediction | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-06 | Academy | AI capabilities and limitations | Knowledge | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-07 | Academy | AI capabilities and limitations | Try It Out: Knowledge | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-08 | Academy | AI capabilities and limitations | Working Memory | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-09 | Academy | AI capabilities and limitations | Try It Out: Working Memory | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-10 | Academy | AI capabilities and limitations | Steerability | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-11 | Academy | AI capabilities and limitations | Try It Out: Steerability | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-12 | Academy | AI capabilities and limitations | When Properties Collide | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-ai-capabilities-13 | Academy | AI capabilities and limitations | Next Steps | COVERED-DEEP | skilljar-courses/ai-capabilities-and-limitations.html |
| AC-human-agent-teams-01 | Academy | Building effective human-agent teams (beta) | Introduction to human-agent teams | COVERED-DEEP | skilljar-courses/human-agent-teams.html |
| AC-human-agent-teams-02 | Academy | Building effective human-agent teams (beta) | Setting up human-agent teams | COVERED-BASIC | skilljar-courses/human-agent-teams.html |
| AC-human-agent-teams-03 | Academy | Building effective human-agent teams (beta) | Assigning roles to humans and agents | COVERED-DEEP | skilljar-courses/human-agent-teams.html |
| AC-human-agent-teams-04 | Academy | Building effective human-agent teams (beta) | The Delegation-Diligence Loop | COVERED-DEEP | skilljar-courses/human-agent-teams.html |
| AC-human-agent-teams-05 | Academy | Building effective human-agent teams (beta) | The Description-Discernment Loop | COVERED-DEEP | skilljar-courses/human-agent-teams.html |
| AC-fluency-builders-01 | Academy | AI Fluency for builders | Welcome to AI Fluency for builders | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-builders-02 | Academy | AI Fluency for builders | The 4D Framework | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-builders-03 | Academy | AI Fluency for builders | AI capabilities and limitations | COVERED-BASIC | skilljar-courses/ai-fluency-family.html |
| AC-fluency-builders-04 | Academy | AI Fluency for builders | Delegation | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-builders-05 | Academy | AI Fluency for builders | Description | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-builders-06 | Academy | AI Fluency for builders | Diligence | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-builders-07 | Academy | AI Fluency for builders | Discernment in creative practice | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-builders-08 | Academy | AI Fluency for builders | Tying it all together | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-builders-09 | Academy | AI Fluency for builders | Conclusion | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-creative-01 | Academy | AI Fluency for creative work | Welcome to AI Fluency for creative work | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-creative-02 | Academy | AI Fluency for creative work | The 4D Framework | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-creative-03 | Academy | AI Fluency for creative work | AI capabilities and limitations | COVERED-BASIC | skilljar-courses/ai-fluency-family.html |
| AC-fluency-creative-04 | Academy | AI Fluency for creative work | The role of context in prompting | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-creative-05 | Academy | AI Fluency for creative work | What is creative output? | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-creative-06 | Academy | AI Fluency for creative work | Creative discernment | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-creative-07 | Academy | AI Fluency for creative work | Using AI as a creative sparring partner | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-creative-08 | Academy | AI Fluency for creative work | Conclusion | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-educators-01 | Academy | AI Fluency for educators | Welcome to AI Fluency for educators | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-educators-02 | Academy | AI Fluency for educators | AI capabilities and limitations | COVERED-BASIC | skilljar-courses/ai-fluency-family.html |
| AC-fluency-educators-03 | Academy | AI Fluency for educators | Getting started with good prompts | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-educators-04 | Academy | AI Fluency for educators | Diligence for educators | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-01 | Academy | AI Fluency for pK-12 educators | How this course was made | MISSING | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-02 | Academy | AI Fluency for pK-12 educators | Welcome to AI Fluency for educators | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-03 | Academy | AI Fluency for pK-12 educators | The 4D Framework | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-04 | Academy | AI Fluency for pK-12 educators | Explore! | MISSING | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-05 | Academy | AI Fluency for pK-12 educators | AI capabilities and limitations | COVERED-BASIC | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-06 | Academy | AI Fluency for pK-12 educators | Creating high quality AI outputs | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-07 | Academy | AI Fluency for pK-12 educators | Ethics and responsible AI use | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-08 | Academy | AI Fluency for pK-12 educators | AI's constitution, pedagogy, and you | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-09 | Academy | AI Fluency for pK-12 educators | Tying it all together | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-k12-10 | Academy | AI Fluency for pK-12 educators | Closure and enrichment | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-train-trainer-01 | Academy | AI Fluency for pK-12 Train the Trainer | Welcome to AI Fluency for pK-12 Train the Trainer | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-train-trainer-02 | Academy | AI Fluency for pK-12 Train the Trainer | Your role as a facilitator | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-train-trainer-03 | Academy | AI Fluency for pK-12 Train the Trainer | What we offer | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-train-trainer-04 | Academy | AI Fluency for pK-12 Train the Trainer | Next steps | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-teaching-fluency-01 | Academy | Teaching AI Fluency | Welcome and approaches to teaching AI Fluency | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-teaching-fluency-02 | Academy | Teaching AI Fluency | The Delegation-Diligence loop | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-teaching-fluency-03 | Academy | Teaching AI Fluency | The Description-Discernment loop | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-teaching-fluency-04 | Academy | Teaching AI Fluency | How do we assess the 4Ds? | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-teaching-fluency-05 | Academy | Teaching AI Fluency | Designing assignments for AI Fluency | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-teaching-fluency-06 | Academy | Teaching AI Fluency | AI's impact and your discipline | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-teaching-fluency-07 | Academy | Teaching AI Fluency | Applying discipline expertise to AI Fluency | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-01 | Academy | AI Fluency for nonprofits | Welcome to AI Fluency for nonprofits | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-02 | Academy | AI Fluency for nonprofits | The 4D Framework | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-03 | Academy | AI Fluency for nonprofits | Researching with AI | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-04 | Academy | AI Fluency for nonprofits | Writing with AI | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-05 | Academy | AI Fluency for nonprofits | Understanding privacy and data | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-06 | Academy | AI Fluency for nonprofits | Data analysis with AI | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-07 | Academy | AI Fluency for nonprofits | Workflow augmentation | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-08 | Academy | AI Fluency for nonprofits | Integration | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-nonprofits-09 | Academy | AI Fluency for nonprofits | Next steps | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-small-business-01 | Academy | AI Fluency for small businesses | AI Fluency for small businesses | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-small-business-02 | Academy | AI Fluency for small businesses | The 4D Framework | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-small-business-03 | Academy | AI Fluency for small businesses | AI capabilities and limitations | COVERED-BASIC | skilljar-courses/ai-fluency-family.html |
| AC-fluency-small-business-04 | Academy | AI Fluency for small businesses | Refining with AI | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-small-business-05 | Academy | AI Fluency for small businesses | Transparent AI use | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-small-business-06 | Academy | AI Fluency for small businesses | Tying it all together | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-small-business-07 | Academy | AI Fluency for small businesses | Human in the loop | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-small-business-08 | Academy | AI Fluency for small businesses | Closure and looking forward | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-students-01 | Academy | AI Fluency for students | Welcome to AI Fluency for students | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-students-02 | Academy | AI Fluency for students | AI Fluency Framework | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-students-03 | Academy | AI Fluency for students | AI as a learning partner | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-students-04 | Academy | AI Fluency for students | AI in career planning | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-fluency-students-05 | Academy | AI Fluency for students | Being the human in the loop | COVERED-DEEP | skilljar-courses/ai-fluency-family.html |
| AC-building-with-claude-api-01 | Academy | Building with the Claude API | Accessing the API | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-02 | Academy | Building with the Claude API | Getting an API key | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-03 | Academy | Building with the Claude API | Making a request | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-04 | Academy | Building with the Claude API | Multi-Turn conversations | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-05 | Academy | Building with the Claude API | System prompts | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-06 | Academy | Building with the Claude API | Temperature | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-07 | Academy | Building with the Claude API | Response streaming | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-08 | Academy | Building with the Claude API | Structured data | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-09 | Academy | Building with the Claude API | Prompt evaluation | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-10 | Academy | Building with the Claude API | A typical eval workflow | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-11 | Academy | Building with the Claude API | Generating test datasets | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-12 | Academy | Building with the Claude API | Running the eval | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-13 | Academy | Building with the Claude API | Model based grading | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-14 | Academy | Building with the Claude API | Code based grading | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-15 | Academy | Building with the Claude API | Prompt engineering | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-16 | Academy | Building with the Claude API | Being clear and direct | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-17 | Academy | Building with the Claude API | Being specific | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-18 | Academy | Building with the Claude API | Structure with XML tags | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-19 | Academy | Building with the Claude API | Providing examples | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-20 | Academy | Building with the Claude API | Introducing tool use | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-21 | Academy | Building with the Claude API | Project overview | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-22 | Academy | Building with the Claude API | Tool functions | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-23 | Academy | Building with the Claude API | Tool schemas | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-24 | Academy | Building with the Claude API | Handling message blocks | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-25 | Academy | Building with the Claude API | Sending tool results | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-26 | Academy | Building with the Claude API | Multi-turn conversations with tools | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-27 | Academy | Building with the Claude API | Implementing multiple turns | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-28 | Academy | Building with the Claude API | Using multiple tools | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-29 | Academy | Building with the Claude API | Fine grained tool calling | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-30 | Academy | Building with the Claude API | The text edit tool | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-31 | Academy | Building with the Claude API | The web search tool | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-32 | Academy | Building with the Claude API | Introducing RAG | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-33 | Academy | Building with the Claude API | Text chunking strategies | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-34 | Academy | Building with the Claude API | Text embeddings | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-35 | Academy | Building with the Claude API | The full RAG flow | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-36 | Academy | Building with the Claude API | Implementing the RAG flow | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-37 | Academy | Building with the Claude API | BM25 lexical search | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-38 | Academy | Building with the Claude API | A Multi-Index RAG pipeline | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-39 | Academy | Building with the Claude API | Extended thinking | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-40 | Academy | Building with the Claude API | Image support | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-41 | Academy | Building with the Claude API | PDF support | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-42 | Academy | Building with the Claude API | Citations | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-43 | Academy | Building with the Claude API | Prompt caching | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-44 | Academy | Building with the Claude API | Rules of prompt caching | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-45 | Academy | Building with the Claude API | Prompt caching in action | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-46 | Academy | Building with the Claude API | Code execution and the Files API | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-47 | Academy | Building with the Claude API | Introducing MCP | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-48 | Academy | Building with the Claude API | MCP clients | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-49 | Academy | Building with the Claude API | Project setup | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-50 | Academy | Building with the Claude API | Defining tools with MCP | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-51 | Academy | Building with the Claude API | The server inspector | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-52 | Academy | Building with the Claude API | Implementing a client | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-53 | Academy | Building with the Claude API | Defining resources | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-54 | Academy | Building with the Claude API | Accessing resources | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-55 | Academy | Building with the Claude API | Defining prompts | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-56 | Academy | Building with the Claude API | Prompts in the client | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-57 | Academy | Building with the Claude API | Anthropic apps: Claude Code and computer use | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-58 | Academy | Building with the Claude API | Claude Code setup | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-59 | Academy | Building with the Claude API | Claude Code in action | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-60 | Academy | Building with the Claude API | Adding MCP servers to Claude Code | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-61 | Academy | Building with the Claude API | Agents and workflows | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-62 | Academy | Building with the Claude API | Parallelization workflows | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-63 | Academy | Building with the Claude API | Chaining workflows | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-64 | Academy | Building with the Claude API | Routing workflows | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-65 | Academy | Building with the Claude API | Agents and tools | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-66 | Academy | Building with the Claude API | Environment inspection | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-building-with-claude-api-67 | Academy | Building with the Claude API | Workflows vs agents | COVERED-DEEP | skilljar-courses/building-with-claude-api.html |
| AC-tool-use-messages-api-01 | Academy | Tool use with the Messages API | Reliability is a system, not a parameter | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-tool-use-messages-api-02 | Academy | Tool use with the Messages API | Design for failure: how models behave when tool calls break | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-tool-use-messages-api-03 | Academy | Tool use with the Messages API | Parallel and streamed tool use | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-tool-use-messages-api-04 | Academy | Tool use with the Messages API | Use parallel tools to speed up multi-part tasks | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-tool-use-messages-api-05 | Academy | Tool use with the Messages API | The web search tool | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-tool-use-messages-api-06 | Academy | Tool use with the Messages API | The code execution tool | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-tool-use-messages-api-07 | Academy | Tool use with the Messages API | The text editor tool | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-tool-use-messages-api-08 | Academy | Tool use with the Messages API | Tool use costs money and latency: use it wisely | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-tool-use-messages-api-09 | Academy | Tool use with the Messages API | Start fixing your own tools | COVERED-DEEP | skilljar-courses/tool-use-messages-api.html |
| AC-introduction-to-evals-01 | Academy | Introduction to evals | When to use what model | COVERED-DEEP | skilljar-courses/introduction-to-evals.html |
| AC-introduction-to-evals-02 | Academy | Introduction to evals | Build a minimum viable eval | COVERED-DEEP | skilljar-courses/introduction-to-evals.html |
| AC-introduction-to-evals-03 | Academy | Introduction to evals | Iterate the prompt before you upgrade the model | COVERED-DEEP | skilljar-courses/introduction-to-evals.html |
| AC-introduction-to-evals-04 | Academy | Introduction to evals | Evals in production: CI, batch, and drift | COVERED-DEEP | skilljar-courses/introduction-to-evals.html |
| AC-claude-bedrock-01 | Academy | Claude with Amazon Bedrock | Overview of Claude Models | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-02 | Academy | Claude with Amazon Bedrock | Accessing the API | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-03 | Academy | Claude with Amazon Bedrock | Making a request | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-04 | Academy | Claude with Amazon Bedrock | Multi-Turn conversations | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-05 | Academy | Claude with Amazon Bedrock | System prompts | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-06 | Academy | Claude with Amazon Bedrock | Temperature | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-07 | Academy | Claude with Amazon Bedrock | Streaming | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-08 | Academy | Claude with Amazon Bedrock | Controlling model output | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-09 | Academy | Claude with Amazon Bedrock | Structured data | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-10 | Academy | Claude with Amazon Bedrock | Prompt evaluation | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-11 | Academy | Claude with Amazon Bedrock | A typical eval workflow | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-12 | Academy | Claude with Amazon Bedrock | Generating test datasets | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-13 | Academy | Claude with Amazon Bedrock | Running the eval | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-14 | Academy | Claude with Amazon Bedrock | Model based grading | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-15 | Academy | Claude with Amazon Bedrock | Code based grading | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-16 | Academy | Claude with Amazon Bedrock | Prompt engineering | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-17 | Academy | Claude with Amazon Bedrock | Being clear and direct | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-18 | Academy | Claude with Amazon Bedrock | Being specific | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-19 | Academy | Claude with Amazon Bedrock | Structure with XML tags | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-20 | Academy | Claude with Amazon Bedrock | Providing examples | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-21 | Academy | Claude with Amazon Bedrock | Introducing tool use | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-22 | Academy | Claude with Amazon Bedrock | Tool functions | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-23 | Academy | Claude with Amazon Bedrock | JSON Schema for tools | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-24 | Academy | Claude with Amazon Bedrock | Handling tool use responses | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-25 | Academy | Claude with Amazon Bedrock | Running tool functions | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-26 | Academy | Claude with Amazon Bedrock | Sending tool results | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-27 | Academy | Claude with Amazon Bedrock | Multi-Turn conversations with tools | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-28 | Academy | Claude with Amazon Bedrock | Adding multiple tools | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-29 | Academy | Claude with Amazon Bedrock | Batch tool use | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-30 | Academy | Claude with Amazon Bedrock | Structured data with tools | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-31 | Academy | Claude with Amazon Bedrock | Flexible tool extraction | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-32 | Academy | Claude with Amazon Bedrock | The text editor tool | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-33 | Academy | Claude with Amazon Bedrock | Introducing Retrieval Augmented Generation | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-34 | Academy | Claude with Amazon Bedrock | Text chunking strategies | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-35 | Academy | Claude with Amazon Bedrock | Text embeddings | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-36 | Academy | Claude with Amazon Bedrock | The full RAG flow | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-37 | Academy | Claude with Amazon Bedrock | Implementing the RAG flow | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-38 | Academy | Claude with Amazon Bedrock | BM25 lexical search | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-39 | Academy | Claude with Amazon Bedrock | A multi-search RAG pipeline | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-40 | Academy | Claude with Amazon Bedrock | Reranking results | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-41 | Academy | Claude with Amazon Bedrock | Contextual retrieval | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-42 | Academy | Claude with Amazon Bedrock | Extended thinking | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-43 | Academy | Claude with Amazon Bedrock | Image support | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-44 | Academy | Claude with Amazon Bedrock | PDF support | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-45 | Academy | Claude with Amazon Bedrock | Citations | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-46 | Academy | Claude with Amazon Bedrock | Prompt caching | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-47 | Academy | Claude with Amazon Bedrock | Rules of prompt caching | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-48 | Academy | Claude with Amazon Bedrock | Introducing MCP | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-49 | Academy | Claude with Amazon Bedrock | MCP clients | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-50 | Academy | Claude with Amazon Bedrock | Project setup | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-51 | Academy | Claude with Amazon Bedrock | Defining tools with MCP | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-52 | Academy | Claude with Amazon Bedrock | The server inspector | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-53 | Academy | Claude with Amazon Bedrock | Implementing a client | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-54 | Academy | Claude with Amazon Bedrock | Defining resources | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-55 | Academy | Claude with Amazon Bedrock | Accessing resources | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-56 | Academy | Claude with Amazon Bedrock | Defining prompts | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-57 | Academy | Claude with Amazon Bedrock | Prompts in the client | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-58 | Academy | Claude with Amazon Bedrock | MCP review | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-59 | Academy | Claude with Amazon Bedrock | Claude Code in action | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-60 | Academy | Claude with Amazon Bedrock | Adding MCP servers to Claude Code | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-61 | Academy | Claude with Amazon Bedrock | Parallelizing Claude Code | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-62 | Academy | Claude with Amazon Bedrock | Automated debugging | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-63 | Academy | Claude with Amazon Bedrock | Computer Use | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-64 | Academy | Claude with Amazon Bedrock | How Computer Use works | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-bedrock-65 | Academy | Claude with Amazon Bedrock | Qualities of agents | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-01 | Academy | Claude on Google Cloud | Accessing the API | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-02 | Academy | Claude on Google Cloud | Vertex AI Setup | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-03 | Academy | Claude on Google Cloud | Making a request | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-04 | Academy | Claude on Google Cloud | Multi-turn conversations | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-05 | Academy | Claude on Google Cloud | System prompts | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-06 | Academy | Claude on Google Cloud | Temperature | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-07 | Academy | Claude on Google Cloud | Response streaming | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-08 | Academy | Claude on Google Cloud | Controlling model output | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-09 | Academy | Claude on Google Cloud | Structured data | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-10 | Academy | Claude on Google Cloud | Prompt evaluation | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-11 | Academy | Claude on Google Cloud | A typical eval workflow | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-12 | Academy | Claude on Google Cloud | Generating test datasets | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-13 | Academy | Claude on Google Cloud | Running the eval | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-14 | Academy | Claude on Google Cloud | Model based grading | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-15 | Academy | Claude on Google Cloud | Code based grading | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-16 | Academy | Claude on Google Cloud | Prompt engineering | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-17 | Academy | Claude on Google Cloud | Being clear and direct | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-18 | Academy | Claude on Google Cloud | Being specific | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-19 | Academy | Claude on Google Cloud | Structure with XML tags | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-20 | Academy | Claude on Google Cloud | Providing examples | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-21 | Academy | Claude on Google Cloud | Introducing tool use | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-22 | Academy | Claude on Google Cloud | Project overview | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-23 | Academy | Claude on Google Cloud | Tool functions | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-24 | Academy | Claude on Google Cloud | Tool schemas | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-25 | Academy | Claude on Google Cloud | Handling message blocks | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-26 | Academy | Claude on Google Cloud | Sending tool results | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-27 | Academy | Claude on Google Cloud | Multi-turn conversations with tools | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-28 | Academy | Claude on Google Cloud | Implementing multiple turns | COVERED-BASIC | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-29 | Academy | Claude on Google Cloud | Using multiple tools | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-30 | Academy | Claude on Google Cloud | The batch tool | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-31 | Academy | Claude on Google Cloud | Tools for structured data | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-32 | Academy | Claude on Google Cloud | The text edit tool | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-33 | Academy | Claude on Google Cloud | The web search tool | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-34 | Academy | Claude on Google Cloud | Introducing Retrieval Augmented Generation | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-35 | Academy | Claude on Google Cloud | Text chunking strategies | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-36 | Academy | Claude on Google Cloud | Text embeddings | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-37 | Academy | Claude on Google Cloud | The full RAG flow | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-38 | Academy | Claude on Google Cloud | Implementing the RAG flow | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-39 | Academy | Claude on Google Cloud | BM25 lexical search | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-40 | Academy | Claude on Google Cloud | A multi-index RAG pipeline | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-41 | Academy | Claude on Google Cloud | Reranking results | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-42 | Academy | Claude on Google Cloud | Contextual retrieval | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-43 | Academy | Claude on Google Cloud | Extended thinking | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-44 | Academy | Claude on Google Cloud | Image support | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-45 | Academy | Claude on Google Cloud | Citations | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-46 | Academy | Claude on Google Cloud | Prompt caching | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-47 | Academy | Claude on Google Cloud | Rules of prompt caching | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-48 | Academy | Claude on Google Cloud | Prompt caching in action | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-49 | Academy | Claude on Google Cloud | Introducing MCP | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-50 | Academy | Claude on Google Cloud | MCP clients | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-51 | Academy | Claude on Google Cloud | Project setup | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-52 | Academy | Claude on Google Cloud | Defining tools with MCP | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-53 | Academy | Claude on Google Cloud | The server inspector | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-54 | Academy | Claude on Google Cloud | Implementing a client | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-55 | Academy | Claude on Google Cloud | Defining resources | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-56 | Academy | Claude on Google Cloud | Accessing resources | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-57 | Academy | Claude on Google Cloud | Defining prompts | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-58 | Academy | Claude on Google Cloud | Prompts in the client | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-59 | Academy | Claude on Google Cloud | MCP review | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-60 | Academy | Claude on Google Cloud | Agents and workflows | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-61 | Academy | Claude on Google Cloud | Parallelization workflows | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-62 | Academy | Claude on Google Cloud | Chaining workflows | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-63 | Academy | Claude on Google Cloud | Routing workflows | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-64 | Academy | Claude on Google Cloud | Agents and tools | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-65 | Academy | Claude on Google Cloud | Environment inspection | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| AC-claude-google-cloud-66 | Academy | Claude on Google Cloud | Workflows vs agents | COVERED-DEEP | skilljar-courses/cloud-platforms-bedrock-google.html |
| CCAR-D1-01 | CCAR-P | CCAR-P D1 | Translate business problems into Claude-based AI solutions | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D1-02 | CCAR-P | CCAR-P D1 | Design end-to-end architectures: input, processing, output, feedback loops | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D1-03 | CCAR-P | CCAR-P D1 | Select architectural patterns: workflow, agentic, augmented LLM | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D1-04 | CCAR-P | CCAR-P D1 | Design multi-agent systems and orchestration strategies | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D1-05 | CCAR-P | CCAR-P D1 | Apply decomposition techniques for complex problem solving | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D1-06 | CCAR-P | CCAR-P D1 | Align solutions to business value pillars: efficiency, transformation, productivity, cost, performance SLAs | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D2-07 | CCAR-P | CCAR-P D2 | Select Claude models based on trade-offs | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D2-08 | CCAR-P | CCAR-P D2 | Design system prompts, templates and guardrails | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D2-09 | CCAR-P | CCAR-P D2 | Apply prompt engineering techniques: zero-shot, few-shot, chain-of-thought | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D2-10 | CCAR-P | CCAR-P D2 | Optimize context windows and manage token usage | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D2-11 | CCAR-P | CCAR-P D2 | Implement prompt reuse strategies: caching, modular prompts, Skills | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D3-12 | CCAR-P | CCAR-P D3 | Evaluate tool and agent configuration for capability bloat | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D3-13 | CCAR-P | CCAR-P D3 | Analyze authentication and authorization requirements to identify security gaps | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D3-14 | CCAR-P | CCAR-P D3 | Evaluate accuracy-latency trade-offs and justify configuration decisions | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D3-15 | CCAR-P | CCAR-P D3 | Analyze observability challenges and select monitoring strategies at scale | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D3-16 | CCAR-P | CCAR-P D3 | Design a RAG pipeline with appropriate chunking and indexing strategies | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D3-17 | CCAR-P | CCAR-P D3 | Apply retrieval strategies matched to data shape and query pattern | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D3-18 | CCAR-P | CCAR-P D3 | Evaluate connection protocols and select an integration mechanism: MCP, API/CLI, agent-to-agent | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D3-19 | CCAR-P | CCAR-P D3 | Evaluate progressive discovery vs monolithic context strategy | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D4-20 | CCAR-P | CCAR-P D4 | Define evaluation metrics: accuracy, latency, cost, safety, security | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D4-21 | CCAR-P | CCAR-P D4 | Design evaluation datasets and test frameworks using mixed methodologies | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D4-22 | CCAR-P | CCAR-P D4 | Conduct A/B testing and iterative improvements | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D4-23 | CCAR-P | CCAR-P D4 | Diagnose system issues: prompt failure, hallucinations, model mismatch | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D4-24 | CCAR-P | CCAR-P D4 | Optimize token usage, latency and cost-performance trade-offs | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D4-25 | CCAR-P | CCAR-P D4 | Monitor system performance using logging and observability tools | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D5-26 | CCAR-P | CCAR-P D5 | Implement guardrails and safety controls | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D5-27 | CCAR-P | CCAR-P D5 | Identify risks, limitations and failure modes of LLM systems | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D5-28 | CCAR-P | CCAR-P D5 | Apply human-in-the-loop validation strategies | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D5-29 | CCAR-P | CCAR-P D5 | Ensure compliance with regulations: GDPR, HIPAA, FedRAMP | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D5-30 | CCAR-P | CCAR-P D5 | Address ethical AI considerations: bias, fairness, transparency | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D6-31 | CCAR-P | CCAR-P D6 | Conduct structured discovery and requirement gathering | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D6-32 | CCAR-P | CCAR-P D6 | Communicate architectural decisions and trade-offs | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D6-33 | CCAR-P | CCAR-P D6 | Manage stakeholder feedback loops and expectation alignment, including SLAs | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D6-34 | CCAR-P | CCAR-P D6 | Document architectures and provide implementation guidance | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D6-35 | CCAR-P | CCAR-P D6 | Support lifecycle phases: discovery, design, handoff, monitoring, iteration | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D7-36 | CCAR-P | CCAR-P D7 | Configure Claude tools and environments for teams: Claude Code | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D7-37 | CCAR-P | CCAR-P D7 | Improve developer workflows using AI-assisted tooling | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCAR-D7-38 | CCAR-P | CCAR-P D7 | Support debugging and operational issue resolution | COVERED-DEEP | ccar-p/ccar-p-2hour-revision.html |
| CCDV-P1-01 | CCDV-P | CCDV-P P1 | Messages API calls in live systems | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P1-02 | CCDV-P | CCDV-P P1 | Tool use loop in code | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P1-03 | CCDV-P | CCDV-P P1 | RAG ground truth for answers | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P1-04 | CCDV-P | CCDV-P P1 | Retry and error plans | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P2-01 | CCDV-P | CCDV-P P2 | Multi agent design | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P2-02 | CCDV-P | CCDV-P P2 | Subagents and context split | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P2-03 | CCDV-P | CCDV-P P2 | Agent skills as reuse | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P2-04 | CCDV-P | CCDV-P P2 | Orchestration control | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P3-01 | CCDV-P | CCDV-P P3 | Logs, traces, and metrics | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P3-02 | CCDV-P | CCDV-P P3 | Alert rules | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P3-03 | CCDV-P | CCDV-P P3 | Dashboards for live agents | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P3-04 | CCDV-P | CCDV-P P3 | User data kept out of logs | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P4-01 | CCDV-P | CCDV-P P4 | Eval data sets | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P4-02 | CCDV-P | CCDV-P P4 | Judge calibration | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P4-03 | CCDV-P | CCDV-P P4 | Eval gates in CI | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P4-04 | CCDV-P | CCDV-P P4 | Quality scores per segment | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P5-01 | CCDV-P | CCDV-P P5 | Input and output guards | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P5-02 | CCDV-P | CCDV-P P5 | Tool access control | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P5-03 | CCDV-P | CCDV-P P5 | Data rules in live runs | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P5-04 | CCDV-P | CCDV-P P5 | Enterprise rollout controls | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P6-01 | CCDV-P | CCDV-P P6 | Trace reads for fault finds | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P6-02 | CCDV-P | CCDV-P P6 | Fault layer split: prompt, data, model, tool | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P6-03 | CCDV-P | CCDV-P P6 | Incident steps and roles | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P6-04 | CCDV-P | CCDV-P P6 | Replay of a bad run | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P7-01 | CCDV-P | CCDV-P P7 | Claude Code for teams | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P7-02 | CCDV-P | CCDV-P P7 | SDLC with AI steps | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P7-03 | CCDV-P | CCDV-P P7 | Fleet config and updates | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P7-04 | CCDV-P | CCDV-P P7 | Human gates in delivery | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P8-01 | CCDV-P | CCDV-P P8 | Model tier choice | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P8-02 | CCDV-P | CCDV-P P8 | Prompt caching | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P8-03 | CCDV-P | CCDV-P P8 | Batch work | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| CCDV-P8-04 | CCDV-P | CCDV-P P8 | Cloud cost on Bedrock and Vertex AI | COVERED-DEEP | cc-developer-pro/ccdv-p-2hour-revision.html |
| FDE-01 | Claude FDE | FDE path | AI Capabilities and Limitations | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-02 | Claude FDE | FDE path | AI Fluency for Builders | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-03 | Claude FDE | FDE path | Claude Platform and Model Foundations | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-04 | Claude FDE | FDE path | Choosing the right Claude model | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-05 | Claude FDE | FDE path | Claude Platform 101 | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-06 | Claude FDE | FDE path | Claude Code 101 | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-07 | Claude FDE | FDE path | Claude Code in action | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-08 | Claude FDE | FDE path | Introduction to Model Context Protocol | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-09 | Claude FDE | FDE path | Introduction to agent skills | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-10 | Claude FDE | FDE path | Delivery Methodology | COVERED-DEEP | claude-fde/fde-2hour-revision.html |
| FDE-11 | Claude FDE | FDE path | Driving enterprise adoption of Claude | COVERED-DEEP | claude-fde/fde-2hour-revision.html |

## Repair and re-audit record

Repair added grouped atomic deepening sections to 20 course and track pages (56 new sections in three passes), each in the four layer form, original words only. Exam-readiness pages were added per track. STE prose lint after repair: 0 hard fails on all course pages, the CCAR-P revision page, and the three readiness pages. Local ref check: 0 broken refs. Section tag balance: pass on all pages. PDFs rebuilt: ccar-p-2hour-revision.pdf (24 pages), ccar-p-exam-readiness.pdf (9), ccdv-p-exam-readiness.pdf (5), fde-exam-readiness.pdf (3). No quiz was taken or built. No claim of a guaranteed exam pass is made anywhere in this set. Coverage evidence stands in atomic-units.json.

"""Lesson details found missing in the atomic audit of December 2, 2026. Source: Skilljar course text."""

AUDIT = {
    "D1": [
        "Install a plugin with <code>/plugin install github@claude-plugins-official</code>. Claude Code shows the details first. You review them and choose a scope.",
        "Add a team marketplace once with <code>/plugin marketplace add your-org/claude-plugins</code>.",
        "If the reload warns about re-reading the conversation, run <code>/reload-plugins --force</code>.",
        "Code review subagent output sections: Summary, Critical Issues, Major Issues, Minor Issues, Recommendations, Approval Status.",
    ],
    "D2": [
        "CI/CD example files: <code>out/build.log</code>, <code>triage.md</code>, <code>release-notes.md</code>, <code>.mcp.json</code>.",
        "Judgment steps in the pipeline: triage a failed build into <code>triage.md</code>, write <code>release-notes.md</code>. Read-only steps come first.",
        "The CI/CD lesson sits in Stage 6, Maintain. Model access options in the lesson: Amazon Bedrock, Microsoft Foundry, Vertex AI.",
        "Web search demo: Meridian checks four Canadian engineering standards by clause. Results come back in <code>web_search_tool_result</code> blocks with title and url.",
    ],
    "D3": [
        "Visibility is the fifth of five rollout decisions. Spend is the fourth.",
        "Default retention: content is kept indefinitely until you or members delete it.",
        "Bell-curve chance crossings at 720 readings a month: above 1&#963; about one in six (about four a day), above 2&#963; about one in 44 (about 16 a month), above 3&#963; about one in 740 (about one a month).",
        "The same bands file serves a production metric. Only the first line changes: <code>metric: status_5xx_rate</code>.",
    ],
    "D4": [
        "On-call handoff routine runs on Monday. Keep a time zone in the routine message.",
        "Escalation example ticket ESC-4472. Customer review example incident INC-4417. Channel example <code>#inc-2026-04-22-checkout-5xx</code>.",
        "Postmortem draft path <code>Incidents/&lt;incident-id&gt;/incident-response-draft.md</code>. Customer review path <code>Support/Incidents/&lt;incident-id&gt;/customer-review.md</code>.",
        "Connect tools for Cowork in Customize, then Connectors. Set one working folder. Cowork writes the draft, timeline, and action-item tracker back to it.",
        "Save your customer review prompt as the skill <code>/incident-review</code> and share it.",
    ],
    "D5": [
        "Tool eval example input: <code>{\"project_id\": \"MEG-2026-0142\"}</code>. The format goes in the parameter description and in input_examples.",
        "Read token use from <code>response.usage</code> on each call.",
    ],
    "D6": [
        "Streaming events for one tool call: <code>content_block_start</code> (type tool_use, id, name, empty input), <code>content_block_delta</code> (an input_json_delta with a partial_json piece), <code>content_block_stop</code> (closes the block).",
        "Meridian keeps a dict named STATUS that maps each tool name to words for the user. <code>lookup_project_status</code> becomes \"Looking up project...\".",
        "Eight-question cache test with 14 tools (3,305 tokens): input cost $0.0554 to $0.0154. Code execution tool version <code>code_execution_20260120</code>.",
    ],
    "D7": [
        "<code>permissionDecision</code> values: allow, deny, ask, and defer for <code>-p</code> runs.",
        "Production release ticket format: CHG plus digits. Version format: 7 to 40 lowercase hex characters. Example staging version 4f2c9e1.",
        "MCP connector example: model claude-opus-5, server url <code>https://mcp.linear.app/mcp</code>, name linear, token from <code>LINEAR_MCP_TOKEN</code>, beta header <code>mcp-client-2025-11-20</code>.",
        "Claude Tag DM for a member without a connected account ends at the first limit: 7 days, $50 of usage, or 50 sessions. The usage limit is the default channel limit if that is lower. Limits live on the Usage page.",
        "Claude Tag admin page: Organization settings, Products, Claude Tag. You own 6 decisions across 5 settings surfaces.",
    ],
    "D8": [
        "Healthy command output in the CLAUDE.md Commands section: <code>make build</code> ends with Build succeeded, <code>make test</code> all green, <code>make lint</code> zero warnings.",
        "The course shows a <code>verifier.md</code> subagent file: it runs the app and checks the change works before the session reports done.",
        "Wrap the check in one command, such as <code>make test</code> or <code>npm test</code>. It exits non-zero on failure.",
    ],
}

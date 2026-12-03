"""Lesson rows from the Skilljar 2-hour set that the full cheatsheet units state thinly. Found by the token audit, December 2, 2026."""
EXTRA = {
    "D1": [
        "Parametric memory is built-in knowledge from training. Do not confuse it with the context window.",
        "Written memory holds durable facts across conversations. Do not store live numbers in it.",
        "Repository skill: commit it to <code>.claude/skills</code>. Teammates get it on pull. Do not use it for mandatory organization rules.",
        "Skill eval: use a realistic prompt. Run it with and without the skill. Do not wait for perfect results.",
    ],
    "D2": [
        "Newer models include safety classifiers: Fable 5.x, Opus 5 and 5.5, Sonnet 5.5, Haiku 5.5.",
        "Allow Claude to say I do not know. That can sharply reduce false information.",
        "Write steps go behind the existing gates, as a pull request. Pushing to main is the wrong answer.",
    ],
    "D3": [
        "Cache diagnostics fingerprints hold only hashes and token estimates.",
        "Access keys: a Primary Owner key covers the parent. An Owner key covers one organization. Scope is per key, not by role.",
        "Stage 6, Maintain: the job runs headless with a confidence gate. The gate continues or escalates.",
        "Sales-assisted billing is monthly in arrears. It is not prepaid.",
        "Skills load only when a task calls for them. That uses fewer tokens than sharing the same context again.",
        "Cowork in the cloud is off by default on Enterprise plans. Unified Claude members still run on Anthropic infrastructure.",
    ],
    "D4": [
        "Queue summary: ask for a summary over any period. Claude does not send one without the ask.",
        "Uncertainty: ask Claude to flag what it is unsure of. Do not trust a draft that nobody read.",
        "Repeat a review: use <code>/schedule</code>, 6pm on weekdays in the example. Save the skill first.",
        "Customer review audience: name the audience first. CSMs forward this document. Do not write an engineering retro.",
        "Schedule example: every weekday at 9am, for channels resolved in the last 24 hours. Only channels marked resolved count.",
    ],
    "D5": [
        "First check when Claude picks the wrong tool: the tool definition. Do not blame your tool code first.",
    ],
    "D6": [
        "ZDR on the API is an arrangement with Anthropic. Batches (29-day retention) are not ZDR eligible.",
        "Use Fable only where its extra cost pays. Max effort to be safe wastes tokens.",
        "Measure cost: print <code>usage.input_tokens</code> for each response. Do not guess where cost comes from.",
        "Programmatic tool calling does not support <code>strict: true</code>, <code>disable_parallel_tool_use</code>, or Haiku 4.5.",
        "Streaming: use <code>client.messages.stream</code> to show status. Do not wait for the full response.",
    ],
    "D7": [
        "Second opinion: use a fresh session or a subagent. The first run rationalized its own problems.",
        "Quieting controls (Respond automatically, <code>!mute</code>, <code>!unmute</code>) are guidance, not enforced controls.",
        "Tool or teammate test: does it have its own name, memory, and shared spaces? If it uses your sign-in, it is a personal tool.",
    ],
    "D8": [
        "Starting with the Agent SDK adds the most hosting and upkeep. Start with a cloud scheduled task.",
        "<code>--bare</code> gives the same setup on every CI machine. Set <code>ANTHROPIC_API_KEY</code>. It does not use your subscription login.",
        "<code>/loop</code> polls a CI run or a deploy. A fixed loop does not stop early by itself.",
    ],
}

## Numbers to memorize

::: meta
Source: the CCAR-P curriculum and cheatsheet, Skilljar edition (official Anthropic pages, read December 1, 2026). Prices are US dollars per million tokens (MTok).
:::

::: tip
**How to use this page.** Cover the right column. Say the number. Check. Reread only the misses.
:::

### Prices and caching

| Item | Value |
|---|---|
| Haiku 5.5 | 0.10 / 0.50 up to 100k-token prompts. 0.50 / 2.50 above 100k |
| Sonnet 5.5 | 2 / 10 |
| Opus 5.5 | 4 / 20. Fast mode 8 / 40, up to 2.5x output tokens per second, no TTFT gain |
| Fable 5.1 | 10 / 50 |
| Batch | 50% off all tokens, cached tokens too |
| inference_geo us | 1.1x all categories (4.6 and later) |
| Bedrock and Google regional endpoints | +10%. CCU = 0.01 USD |
| Cache write | 1.25x (5-minute TTL, default). 2x (1-hour TTL) |
| Cache read | 0.1x Haiku 5.5. 0.05x Opus 5.5 and Sonnet 5.5. 0.025x Fable 5.1 |
| Cache payback | After 1 read (5-minute write) or 2 reads (1-hour write), at 0.1x read |
| Breakpoints | Max 4. Automatic caching uses 1 slot. Lookback 20 blocks |
| Min cacheable prompt | 512 tokens on current models |
| Cache reads and input TPM | Cache reads do not count toward input TPM for most models |

### Models, context, and effort

| Item | Value |
|---|---|
| Current models | 1M window, 128K max output. Older models such as Sonnet 4.5: 200k |
| 1M tokens | About 555k words. Up to 600 images or PDF pages per request |
| Haiku 5.5 tokenizer | About 30% more tokens than Haiku 4.5 |
| Effort default | Medium on Opus 5.5 and Haiku 5.5. High on other effort models |
| Low effort, re-run failures at high | About 40% cheaper, same pass rate |
| Retirement notice | At least 60 days. Sonnet 5.5 not before Sep 28, 2027. Haiku 5.5 not before Oct 7, 2027 |
| Skilljar default start | Sonnet. Opus only when an eval shows a gap (M1 S21) |

### Limits and timeouts

| Item | Value |
|---|---|
| Request size | Messages 32 MB. Batch 256 MB. 100,000 requests per batch |
| Batch timing | Most under 1 h. Expires at 24 h. Results kept 29 days. Expired requests not billed |
| Long request | Non-streaming request over 10 minutes: stream or batch |
| SDK retries | 2 by default (connection, 429, 5xx) |
| Compaction threshold | Min 50,000. Default 150,000 input tokens |
| Structured outputs | 20 strict tools, 24 optional params, 16 union params. Grammar cache 24 h |

### Tools, MCP, and Skills

| Item | Value |
|---|---|
| Tool search trigger | 10 or more tools, or over 10k definition tokens. Selection degrades past 30 to 50 tools |
| Tool search results | 5 tools by default. Up to 10,000 deferred tools. Regex 200, BM25 500 chars |
| Tool search savings | Over 85% of definition tokens. Keep 3 to 5 tools non-deferred |
| Agent SDK auto search | At 10% of window (auto:5 = 5%). alwaysLoad connect cap 5 s |
| Tool description | At least 3 to 4 sentences. Examples add 20 to 50 tokens |
| Skill size | Metadata about 100 tokens. Body under 5k tokens. SKILL.md under 500 lines. Name 64 chars. Description 1,024 chars |
| Claude Code MCP idle timeout | 5 min HTTP/SSE. 30 min stdio |

### Identity, spend, data, and telemetry

| Item | Value |
|---|---|
| Spend caps | Start $500, Build $1,000, Scale $200,000 per month |
| Workspaces | Up to 100 per org by default. Archived ones do not count |
| Key expiry presets | 3 h, 1 d, 7 d, 30 d, custom, Never. Warning email 7 days before |
| Federation token | Default 3,600 s, range 60 to 86,400 |
| Bedrock bearer token | Max 12 h. Entra ID token about 1 h |
| Activity logs | Keep at least 30 days. Activity Feed keeps events 6 years |
| Usage data | Appears within about 5 min. Poll at most once per minute |
| Claude Code telemetry | Metrics every 60,000 ms, logs every 5,000 ms. About $13 per developer per active day |

### Agents, Claude Code, and evals

| Item | Value |
|---|---|
| Subagents | 1 level deep. Max 25 child threads at a time |
| Hooks | Default timeout 600 s. PreToolUse exit code 2 blocks. Exit 0 with no JSON is normal flow |
| CLAUDE.md | Under 200 lines |
| Few-shot | 3 to 5 examples |
| Long prompt | Query at the end: up to 30% better. Quotes first above 20k tokens |
| Docs eval example | F1 at least 0.85 on a held-out set of 10,000 posts |
| pass^k at 75%, k = 3 | About 42% |

::: key
**Remember.** A number in a stem is a signal. Match it to its rule: 10+ tools means tool search, 24 hours means batch, 4 breakpoints is the cache limit.
:::

## Wrap-up

### S18 · Cumulative: Production readiness builder

::: doll
**Layer 1. The idea.** Apply all five skills to one firm's knowledge assistant.

**Layer 2. Why.** Real decisions link together. The sizing model feeds the cost ceiling. The boundary condition feeds observability.

**Layer 3. How.** Work five decisions in order. Eval strategy, POC to production, sizing, integration, and A/B testing.

**Layer 4. Exam edge.** Strong answers use specific numbers and tie each decision to the next.
:::

**The brief.** A 600-person management consulting firm wants an internal knowledge assistant. It retrieves excerpts from past engagement reports. It answers questions on firm methods. It drafts RFP responses from past work.

| Fact | Value |
|---|---|
| Corpus | 12,000 documents, 5 to 80 pages each |
| Peak usage | 800 requests per day |
| Cost ceiling | $3,000/month |
| Latency target | Under 8 seconds at p95 |
| Identity | Existing SSO system (e.g. Okta or others) |
| Document system | Existing document management system (e.g. SharePoint or others) |
| Confidentiality | Some documents are client-confidential under NDA |

::: check
**Checkpoint. Decision 1. Eval strategy.** What eval types and golden dataset fit?

**Answer.** Code-based eval for citation schema. Model-based eval for draft relevance. Golden dataset from past RFPs with redacted client names.

**Why.** Citations (document name, page number, section) are checkable in code. Draft relevance needs a judge. Confidential documents stay out of the eval set unless the client gives explicit approval.
:::

::: check
**Checkpoint. Decision 2. POC to production.** Is the cost inside the ceiling? What is the key failure mode?

**Answer.** Within range at the Sonnet tier with caching on the system prompt. Fallback chain from Sonnet to Haiku for latency spikes. Key failure mode: retrieval quality drift as documents are added.

**Why.** The volume is 800 times 30, or 24,000 requests per month. Input is about 5,200 tokens. Output is about 600 tokens. The source gives no dollar figure: Not in source. The flat average may understate the tail. Run sensitivity analysis before relying on it.
:::

::: check
**Checkpoint. Decision 3. Sizing and feasibility.** What is the verdict and the boundary condition?

**Answer.** Feasible with constraints. Load-bearing boundary condition: retrieval index coverage and freshness.

**Why.** An 80-page document is about 29,000 tokens. It fits a 1 million token window. The corpus is about 175 million tokens, so retrieval is required. Average document length is about 14,600 tokens. Methodologies are not in training data. Index them in the same RAG layer.
:::

::: check
**Checkpoint. Decision 4. Integration.** Where is the identity boundary? How is confidential data handled? What is logged?

**Answer.** Okta token verified on the server. Role and document sets injected by the server. Retrieval enforces confidentiality. Client names anonymized before the context window.

**Why.** Log model version, input token count with cache hit or miss, retrieval precision, and output token count. Log user role and session ID. Capture acceptance or revision as the outcome. Alert on p95 over 8 seconds and on low retrieval precision.
:::

::: check
**Checkpoint. Decision 5. A/B testing.** What is the hypothesis, the sample size, and the input control?

**Answer.** Raise consultant acceptance from 70% to at least 75%. Keep p95 at or under 8 seconds. Keep cost per request within 10% more. About 1,500 sessions per group. About 4 days at 800 per day, split evenly.

**Why.** The sample uses 80% power and 5% significance. Control input mix by document length and number of retrieved sources. Segment by RFP type if possible.
:::

```mermaid
flowchart LR
  A[Eval strategy] --> B[Cost ceiling]
  B --> C[Boundary condition]
  C --> D[Observability]
  D --> E[Eval feeds AB metric]
```

::: key
**Remember.** The sizing model feeds the cost ceiling. The boundary condition feeds observability. The eval feeds the A/B primary metric.
:::

::: trap
**Watch out.** The tempting idea: a flat average token count is the real cost. The right idea: retrieved context is likely bimodal. Test the tail with sensitivity analysis.
:::

### GLOSSARY · Glossary

Terms from the source glossary. Each row gives a plain meaning.

| Term | Plain meaning |
|---|---|
| 5xx errors | Server-side failures, codes 500 to 599. Often transient. Use retry and backoff. |
| BAA (Business Associate Agreement) | HIPAA contract with a vendor that handles PHI. BAA coverage depends on the exact configuration. |
| Caching | Stores reusable prompt content. Saves cost and latency. The response is the same as without caching. |
| Circuit breaker | Blocks calls to a failing dependency for a cooldown window. Sits at the service boundary. |
| Data-residency pinning | Model execution stays in a set region. Set at the integration layer and checked on every request. |
| DPA (Data Processing Agreement) | Contract that sets how personal data is handled for the controller. |
| Eval | A structured test set. Measures if a model does well enough on a task. |
| Exponential backoff | Retry wait times that grow after each failure, often doubling. |
| GDPR (General Data Protection Regulation) | EU rules for personal data of people in the EU and EEA. Fines up to 4% of global annual turnover. |
| Generator-verifier loop | A second check on model output before it is used. Can be code or a second model call. |
| Hallucination rate | Share of responses with info not supported by input, source data, or allowed logic. |
| Live state | Data that changes during a process, like an order status. Needs a direct lookup, not a stored snapshot. |
| Median latency | The middle request time. Half are faster, half are slower. Also called p50. |
| p95 (95th-percentile latency) | 95% of requests finish below this value. The slowest 5% are above it. |
| PHI (Protected Health Information) | Identifiable health information under HIPAA. Needs a BAA with any third party that handles it. |
| RAG (retrieval-augmented generation) | Index chunks ahead of time. Pull the relevant chunks at query time. Good for static knowledge. |
| Rate limit | A cap on requests in a time window. Over the cap returns HTTP 429. Clears with backoff. |
| Regex | A pattern rule that finds or checks text in a fixed format. |
| Schema | The required structure, format, and rules for output fields. |
| SSO (single sign-on) | Sign in once to a central identity provider. Access many apps without signing in again. |
| Structured fields | Discrete data elements in a defined format, such as invoice number or amount. |
| Timeout | No response in the wait period. Often caused by load. Usually transient. |
| Tool use | Lets Claude call outside functions or services during a response. |
| Transient error | A temporary failure. A retry after a short wait will likely succeed. |

::: key
**Remember.** Transient errors get retries. Permanent errors need a fix.
:::

### S19 · Recap: five takeaways

::: doll
**Layer 1. The idea.** Five rules that sum up the module.

**Layer 2. Why.** Each rule blocks one common production failure.

**Layer 3. How.** Each takeaway has a rule and a habit. Apply both at design time.

**Layer 4. Exam edge.** Each takeaway matches one section of this module.
:::

| No. | Takeaway | Core rule |
|---|---|---|
| 01 | Evals as acceptance criteria | Write the eval suite before production code. Use it as the gate. |
| 02 | POC to production | Estimate cost and latency at production volume. Build reliability in from the start. |
| 03 | Use-case sizing and feasibility | Run every use case through the four AI properties. Give one of three verdicts. |
| 04 | Enterprise integration patterns | Enforce identity on the server. Pass the minimum data. Build observability at design time. |
| 05 | A/B testing and observability | Set the primary metric and sample size first. Map technical metrics to business metrics. |

::: key
**Remember.** Name the primary metric and the sample size before any experiment.
:::

The source says Module 3 covers responsible AI, safety, and risk. It covers guardrails and human-in-the-loop checks.

The source lists these sources. Anthropic Skilljar courses: Building with the Claude API, Claude 101, Claude Code in Action, and AI Capabilities and Limitations. Also the platform docs for models, pricing, and prompt caching. Also Building Effective Agents and the Anthropic Cookbook.

### CERT · Module Complete

::: doll
**Layer 1. The idea.** This screen confirms Module 2 is complete.

**Layer 2. Why.** It shows where Module 2 sits in the path.

**Layer 3. How.** The path has five modules. M2 is the current module.

**Layer 4. Exam edge.** The screen shows 0 of 0 checkpoints passed. That count is a display value, not a score.
:::

| Module | Name | Status on screen |
|---|---|---|
| M1 | Claude Platform & Solution Design | Not in source |
| M2 | Enterprise Integration & Production | You Are Here |
| M3 | Responsible AI, Safety & Risk | Up Next |
| M4 | Stakeholder Engagement, Lifecycle & Go-to-Market | Not in source |
| M5 | Team Enablement and Operational Productivity | Not in source |

::: key
**Remember.** Production reliability is an architecture decision made at design time.
:::

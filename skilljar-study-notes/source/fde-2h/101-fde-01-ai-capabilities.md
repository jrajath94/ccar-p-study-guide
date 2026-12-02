## 1 AI Capabilities and Limitations


```markmap
# AI Capabilities and Limitations
## Start
### Generative AI makes new content
### Four properties form a mental model
## How AI gets its character
### Pretraining makes a document completer
### Fine-tuning makes an assistant
### Fingerprints show up in behavior
## Next Token Prediction
### Fluency from writing word by word
### Fabrication hides in specific claims
## Knowledge
### Knowledge stops at the cutoff
### Gaps follow training coverage
## Working Memory
### Context window is a fixed container
### Long context can bury key facts
## Steerability
### Instructions followed by pattern matching
### State the goal, not the format
## Putting it together
### Most failures mix two properties
### Name the pair, pick the fix
```

### Start

| Concept | What to pick or do | Trap |
|---|---|---|
| Generative AI | Treat as making new content, one token at a time | Calling spam filters generative |
| Four properties | Next Token Prediction, Knowledge, Working Memory, Steerability | Thinking one property explains everything |
| Spectrum | Locate each task on each property | All or nothing trust |

### How AI gets its character

| Concept | What to pick or do | Trap |
|---|---|---|
| Pretraining | Result is a document completer | Expecting helpfulness from it |
| Fine-tuning | Result is an assistant that treats input as a request | Thinking it is magic |
| Fingerprints | Sycophancy, verbosity, over-caution, loose calibration | Missing them in your own work |

### Next Token Prediction

| Concept | What to pick or do | Trap |
|---|---|---|
| Well-worn tasks | Summarize, reformat, explain common concepts | Assuming all tasks are equal |
| Specifics | Verify names, dates, citations, statistics, URLs, quotes | Trusting smooth prose |
| Sampling | Same prompt can give different outputs | Expecting the same answer twice |
| Edge fixes | Citations, uncertainty signaling, constrained generation | Relying on fluency alone |

### Knowledge

| Concept | What to pick or do | Trap |
|---|---|---|
| Capability zone | Mainstream, frequent, consistent topics | Assuming all topics are well covered |
| Limitation zone | Rare, post-cutoff, niche, local, contested topics | Expecting news from last week |
| Gap fixes | Web search, RAG and MCPs, tool use, cutoff disclosure | Thinking the model has live data |
| Source amnesia | "I read this somewhere" is not a citation | Accepting it as a source |

### Working Memory

| Concept | What to pick or do | Trap |
|---|---|---|
| Context window | Fixed space the model can attend to | Assuming unlimited memory |
| Cliff | Silent truncation, not a slow decline | Expecting a warning |
| Key facts | Put them first, and repeat them near the end | Burying them in the middle |
| Corrections | Changes the context only | Expecting the model to learn |
| Standing context | Memory, projects, skills, compaction | Re-explaining every session |

### Steerability

| Concept | What to pick or do | Trap |
|---|---|---|
| Tight control | Short, concrete, verifiable instructions | Expecting precise reasoning chains |
| Loose control | Long chains, abstract asks, precise math | Trusting the final answer alone |
| Drift | Add a checkpoint at step 2 | Letting long chains run |
| Letter vs. spirit | State the goal with the instruction | Repeating the instruction louder |
| Tools | System prompts, code execution, visible reasoning, structured output | Doing math in prose |

### Putting it together

| Concept | What to pick or do | Trap |
|---|---|---|
| Diagnosis | Name the two properties in the failure | Blaming one property |
| Hallucinated citations | Verify, or use source grounding | Trusting citations |
| Long-chat drift | Re-supply context or start fresh | Assuming early rules stick |
| Agreeable premises | Invite pushback | Assuming the model challenges you |
| Stale context | Say which source wins | Letting both blend |

### Decision rules

1. If a task is a well-worn path, then spot-check the output.
2. If a task needs a specific name, date, or citation, then verify it.
3. If the topic is post-cutoff, then use web search or supply the source.
4. If the topic is niche or local, then bring the knowledge yourself.
5. If a document is very long, then put key instructions at the start.
6. If a key fact is in the middle, then move it up and repeat it.
7. If a chat grows long, then re-supply the constraints or start fresh.
8. If you need a correction to stick, then add it to standing context.
9. If an instruction is short and checkable, then expect tight control.
10. If a chain has many steps, then add a checkpoint early.
11. If the output is literal but useless, then restate the goal.
12. If you need math, then use code execution, not prose.
13. If you suspect sycophancy, then ask for disagreement in writing.
14. If the answer sounds confident, then check the reasoning, not the tone.
15. If the output contradicts your source, then name which source wins.
16. If the failure is hallucinated citations, then use source grounding.
17. If the failure is drift in a long chat, then restart with essentials.
18. If the failure is agreeable premises, then invite pushback.
19. If the failure is confident wrong reasoning, then use visible reasoning.
20. If the failure is context poisoning, then clean the input.
21. If a topic is contested, then expect the limitation side.
22. If a task is mainstream and stable, then lean on the model.
23. If a task needs fresh facts, then bring the facts yourself.
24. If an instruction can be met literally, then state the goal too.
25. If a result looks wrong, then name the two properties at play.

### Checkpoint answers

| Lesson | Question in 10 words | Answer |
|---|---|---|
| L4 | Summarize a long report. Where on scale? | Not in source |
| L6 | Explain last week news. Where on scale? | Not in source |
| L7 | Are Velocicoaster and dinosaur book similar? | No, very different directions |
| L7 | Cosine similarity in the example pair? | 0.2894 |
| L8 | Review a 50-page contract. Where on scale? | Not in source |
| L5 | Which sampling rule gives best result? | Not in source |
| L9 | Which memory test words stick best? | Start and end of list |
| L9 | Accuracy drop when fact is in middle? | More than 30% |
| L10 | Write exactly 100 words. Where on scale? | Not in source |
| L11 | "Make it shorter" really means what? | Surface the ask for a skimmer |
| L11 | "Make it more professional" really means what? | Reframe for different audience and channel |
| L11 | "Add more detail" really means what? | Expand only what drives a decision |
| L12 | Next Token Prediction with Knowledge? | Hallucinated citations |
| L12 | Working Memory with Steerability? | Long-conversation drift |
| L12 | Next Token Prediction with Steerability? | Confidently wrong reasoning |
| L12 | Next Token Prediction with Working Memory? | Context-poisoned generation |
| L12 | Knowledge with Steerability? | Agreeable bad premises |
| L12 | Knowledge with Working Memory? | Stale context vs. trained knowledge |
| L14 | Course quiz questions? | Not in source (they load live) |

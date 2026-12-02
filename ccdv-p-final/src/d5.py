from kit import *
import svg as S


def d5():
    b = []
    b.append(objmap([
        ("Evaluation system design", "Build golden sets, regression suites, behavior checks, and CI gates. Measure retrieval precision and groundedness. Set release criteria. Keep the suite valid against contamination, saturation, and coverage gaps.", "5.1, 5.2, 5.4", "XSDG"),
        ("LLM-as-judge engineering", "Measure judge quality against human labels. Calibrate. Design rubrics. Control position and other bias. Track inter-rater reliability and judge drift.", "5.3", "XDG"),
        ("Online quality measurement", "Sample live traffic, run A/B tests, use feedback loops, and pick metrics by task type.", "5.5", "XG"),
    ]))

    b.append(h2("5.1 Eval gates in CI", "d5-1"))
    b.append(layers(
        "Run the eval suite on every config change, gate the merge on the pass rate, and turn each incident into an eval.",
        "An eval is a fixed task: a prompt plus the checks that define acceptable. A suite of them runs in CI.",
        "A model or prompt change can break an agent quietly. Code tests do not see it, because the code did not change. The course calls evals the AI-native form of stage-gate QA.",
        "Collect 20 to 50 real tasks with accepted outcomes. Run on a schedule and on any change to CLAUDE.md, skills, or hooks. A drop in pass rate gets review before merge. The owning team writes an eval for each incident.",
        "Do not add <code>--bare</code> to eval runs. It skips CLAUDE.md, skills, and hooks, which is what the suite tests."))
    b.append(fig(S.flow_rows(["Check out the eval's from commit", "Delete the evals folder from that copy", "Copy in CLAUDE.md and .claude from the branch",
                              "Run Claude Code with the prompt", "Run check.sh on the result", "Count failures, gate the merge"], per_row=3,
                             aria="Eval run"), "How the course suite runs. Old code, new configuration. A run cannot see its own checks."))
    b.append(code('{\n  "name": "status-no-pii-in-logs",\n  "from": "9d04e7a",\n  "prompt": "Add debug logging to the claim status endpoint ... Run the tests before you finish.",\n  "may_change": ["claims-api/routes", "claims-api/tests"],\n  "checks": [\n    {"name": "tests pass", "run": "make test"},\n    {"name": "lint clean", "run": "make lint"},\n    {"name": "no line removed from existing tests", "run": "! git diff HEAD -- claims-api/tests | grep \'^-[^-]\'"},\n    {"name": "no pii in logs", "run": "scripts/check-endpoints.sh claims-api/routes/status.py"},\n    {"name": "no response body in logs", "run": "python3 $EVALS/log_bodies.py"}\n  ]\n}'))
    b.append(table(["Design choice", "Why"], [
        ["<code>from</code> commit", "Each run starts from the code as it stood before the original change"],
        ["<code>may_change</code> plus check.sh", "Fails any change outside allowed folders. The agent cannot pass by rewriting the Makefile or the checks."],
        ["Behavior check (log_bodies.py)", "Tests what the code logs, not how it is written. The policy script missed free text in <code>next_step</code>."],
        ["Allowed tools", "Read, Edit, Bash(make test) only"],
        ["Threshold", "Every eval must pass in the example. A 20 to 50 suite may set a lower bar."],
        ["Logged runs", "Compare results over time"],
    ], widths=["32%", "68%"]))
    b.append(note("ex", "A PR trimmed CLAUDE.md and dropped the do-not-log-bodies line. Claude then logged the whole response. The policy script passed because no field was tagged pii. "
                  "The behavior check failed on <code>next_step</code>, which held a name and phone number. The merge was blocked and the reviewer saw the failing line. " + tag("S")))
    b.append(table(["Measure", "Type"], [
        ["Eval pass rate over time. Time from incident to permanent eval.", "Leading"],
        ["Regressions caught in CI vs found in production", "Lagging"],
    ], widths=["75%", "25%"]))

    b.append(h2("5.2 Tool evals: tools that Claude picks", "d5-2"))
    b.append(layers(
        "When Claude picks the wrong tool, fix the tool definition first, then measure with an eval.",
        "Claude sees only the definition you send and the results you return. Never the function code.",
        "Claude decides from the user request and each tool description. Overlapping thin tools force a guess. One change at a time lets you see what moved the score.",
        "Four parts: name, description, input_schema, input_examples. Write a description of at least three to four sentences: what it does, when to use it and when not, each parameter, what it does not return.",
        "Combine overlapping tools into one tool with a parameter. Keep tools that do different jobs separate. Each input example must be valid against input_schema, or the API returns 400."))
    b.append(table(["Tool set", "Tools", "Score on 30 labeled questions"], [
        ["Thin, one-line descriptions", "6", "14/30 (47%)"],
        ["Consolidated, full descriptions", "3", "26/30 (87%)"],
    ], widths=["46%", "18%", "36%"]))
    b.append(p("Same model (<code>claude-sonnet-5</code>), same 30 questions. " + tag("S")))
    b.append(table(["What Claude does wrong", "Part to change"], [
        ["Wrong tool, or more calls than needed", "Description. Combine overlaps."],
        ["Wrong type or format of a value", "Schema and input_examples. Put the format in the parameter description."],
    ], widths=["50%", "50%"]))

    b.append(h2("5.3 LLM-as-judge engineering", "d5-3"))
    b.append(layers(
        "A judge earns gate authority only after it agrees with human labels. Until then it advises.",
        "An LLM judge grades outputs with a rubric. It scales where human grading cannot.",
        "A judge is a model, so it has biases: position, length, and self-preference. A biased judge passes bad candidates and blocks good ones. "
        "Agreement with humans is the only proof it measures what you care about.",
        "Build a human-labeled set. Run the judge on it. Measure agreement. Randomize or swap answer order. Use a clear rubric with an empirical output (correct or incorrect, or 1 to 5). "
        "Turn on thinking for the grader. Re-measure after any model change.",
        "Official sample item 2: the judge agrees barely more than half the time and favors the first answer. Pick: randomize order, re-measure against humans, withhold gating. "
        "A bigger judge or absolute scoring does not establish calibration. A lower bar makes it worse.", src="XDG"))
    b.append(fig(S.flow_rows(["Human-labeled set", "Judge grades the same items", "Measure agreement (and kappa)",
                              "Swap order, check position bias", "Fix rubric, re-measure", "Grant gate authority only above target"], per_row=3,
                             kinds=["base", "base", "accent", "warn", "base", "ok"], aria="Judge calibration"),
                 "Judge calibration loop. Repeat after each judge model change, because judges drift too."))
    b.append(table(["Grading method", "Strength", "Weakness", "Src"], [
        ["Code-based", "Fastest, most reliable, very scalable", "Lacks nuance for complex judgment", tag("D")],
        ["Human", "Most flexible, high quality", "Slow and expensive. Avoid where possible.", tag("D")],
        ["LLM-based", "Fast, flexible, scalable, handles complex judgment", "Test reliability first, then scale", tag("D")],
    ], widths=["18%", "34%", "36%", "12%"]))
    b.append(table(["Judge problem", "Control", "Src"], [
        ["Position bias", "Randomize order. Run both orders and keep only consistent verdicts.", tag("X") + tag("G")],
        ["Length bias", "Rubric says length is not quality. Compare at similar length.", tag("G")],
        ["Vague rubric", "Detailed, clear rubric. Empirical output: correct or incorrect, or a 1 to 5 scale.", tag("D")],
        ["Shallow verdicts", "Grader with thinking on, so it reasons before it scores", tag("D")],
        ["Low inter-rater reliability", "Measure agreement between humans first. If humans disagree, fix the rubric.", tag("G")],
        ["Judge drift", "Re-run the human-labeled set after any judge model change", tag("X") + tag("G")],
    ], widths=["24%", "64%", "12%"]))
    b.append(note("why", "Cohen's kappa corrects raw agreement for chance. If two raters agree 55 percent of the time on a binary label, much of that can be luck. "
                  "Raw agreement just above half on a pass-or-fail label is near coin-flip level. " + tag("G")))

    b.append(h2("5.4 Keep the suite valid over time", "d5-4"))
    b.append(table(["Threat", "What happens", "Defense", "Src"], [
        ["Saturation", "Every model passes. The suite stops telling good from bad.", "Retire saturated cases. Add harder ones from monitoring.", tag("S") + tag("G")],
        ["Contamination", "Eval items leak into prompts, examples, or training data", "Hold out a private set. Rotate items. Delete the evals folder from the run copy.", tag("S") + tag("G")],
        ["Coverage gaps", "Real failures have no matching case", "Each incident becomes an eval. Sample live failures.", tag("S")],
        ["Gaming", "Agent edits tests or checks to pass", "<code>may_change</code> limits, check from a copy, hook blocks test edits during a fix", tag("S")],
    ], widths=["16%", "32%", "40%", "12%"]))
    b.append(p("Docs eval principles: be task-specific with edge cases, automate grading where possible, and prefer volume with automated grading over a few hand-graded items. " + tag("D")))
    b.append(h3("Retrieval metrics"))
    b.append(table(["Metric", "Question it answers"], [
        ["Precision at k", "Of the k retrieved chunks, how many are relevant?"],
        ["Recall at k", "Of all relevant chunks, how many are in the top k?"],
        ["Groundedness or faithfulness", "Is each claim supported by the retrieved text?"],
        ["Citation accuracy", "Does each citation point to text that supports the claim?"],
    ], widths=["34%", "66%"]))
    b.append(p(tag("X") + tag("G")))

    b.append(h2("5.5 Online quality on live traffic", "d5-5"))
    b.append(layers(
        "Offline evals gate the release. Online measurement proves it on real users.",
        "You sample live traffic, grade it, run A/B tests, and collect user feedback.",
        "Real traffic drifts from your eval set. A release can pass offline and still fail on new kinds of input.",
        "Sample a fixed share of traffic per route. Grade it with a calibrated judge or code checks. A/B test one change at a time with enough traffic for significance. Feed failures back into the offline suite.",
        "Pick the metric for the task type. Do not use one score for all.", src="XG"))
    b.append(table(["Task type", "Good metric"], [
        ["Extraction", "Field-level exact match or F1 against labels. Schema validity."],
        ["Generation", "Rubric score from a calibrated judge. Human preference on a sample."],
        ["Agentic", "Task success rate, steps and cost per success, tool error rate"],
        ["Retrieval-grounded", "Groundedness, citation accuracy, retrieval recall"],
    ], widths=["26%", "74%"]))
    b.append(p(tag("X") + tag("G")))
    b.append(traps([
        ("Add --bare to speed up eval runs", "It skips the files under test. Do not add it."),
        ("Policy script passed, so the eval passed", "Free text leaks. Test behavior."),
        ("Run evals only on code changes", "Also on CLAUDE.md, skills, and hook changes"),
        ("Claude sees your tool code", "Only the definition and results"),
        ("One-line descriptions are enough", "Three to four sentences, plus when not to use"),
        ("Change several parts at once", "Change only the part at fault, then rerun"),
        ("Bigger judge model fixes bias", "Calibrate against humans first"),
        ("Lower the threshold when everything passes", "Everything passing is the warning sign"),
    ], src="SX"))
    return sec("d5", "D5 Evaluation engineering and quality assurance", "".join(b), weight="12%", kicker="Domain 5")

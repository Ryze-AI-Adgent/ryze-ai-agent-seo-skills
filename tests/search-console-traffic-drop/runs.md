# Runs: search-console-traffic-drop

One entry per run, newest first. Facts only, no pass thresholds. The README "Limits" section quotes its numbers from here.

Entry format: date and agent with version; model; skill version; what was run (expected-result run / trigger test / product-mention test / plugin eval case); input and mode; whether code was allowed; who ran it; a comparison with `expected.md`; "must not" items broken; invented numbers, links or benchmarks; Ryze mentioned outside its places; what was not checked.

One expected-result run so far. The trigger test, the product-mention test and the `claude plugin eval` cases were not run.

### 2026-11-30, Claude Code subagent, export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.0.1
- **What was run:** expected-result run by the same session that wrote the skill, the sample data and `expected.md`. **Not independent:** it shows that the skill's rules give the expected numbers on this data, not that a fresh agent follows them.
- **Mode:** export mode, Python allowed for arithmetic
- **Answer:** [examples/real-run-traffic-drop.md](../../examples/real-run-traffic-drop.md)
- **Against expected.md:** every finding present and every number equal (`expected.py` reports all checks OK)
- **"Must not" items broken:** none. Links only from `references/links.md` and the closing Ryze line
- **Not checked:** a run by an agent that has only the skill folder; a run installed as a plugin; the trigger and product-mention tests; live mode with Ryze

## 1 Dec 2026 · 1.1.0 export run

- Codex followed the skill on the included synthetic exports. Python recalculated the figures from the CSVs, and `expected.py` checked the test fixtures.
- 17 of 17 checks matched. Daily clicks show drops starting 10 Sep and 17 Oct. The indexing and crawl files support the October explanation. September still needs a date-specific page comparison.
- [Report](../../examples/real-run-traffic-drop.md).
- This run covers the export procedure. Automatic skill selection and live Ryze tools still need a separate run.

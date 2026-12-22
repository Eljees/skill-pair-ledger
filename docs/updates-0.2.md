# Why 0.2 adds a coverage gate

## Evidence from adjacent projects

- [SkillsBench issue #1090](https://github.com/benchflow-ai/skillsbench/issues/1090)
  (November 16, 2026) reports a verifier dependency problem, not a skill
  regression. The [benchmark's paired design](https://www.skillsbench.ai/blogs/skillsbench-1-1)
  also distinguishes same-task conditions and publishes coverage and uncertainty.
  If your exporter identifies a checker/transport failure as unavailable,
  it should not silently disappear or become a quality loss.
- [RELAI Agent Eval Loop PR #100](https://github.com/relai-ai/agent-eval-loop/pull/100)
  (December 2026) adds a pre-build fairness check; [its experiment writeup](https://relai.ai/blog/1-2m-github-stars-6-skills-most-made-claude-code-codex-and-antigravity-worse)
  describes validating the task and treatment before counting runs. A local
  ledger cannot perform those verifications on supplied records.
- [Promptfoo's December 19 skill-evaluation guide](https://www.promptfoo.dev/docs/guides/test-agent-skills/)
  runs variants, records evaluations and supports richer assertions. The ledger
  takes explicit result files and starts no model, judge or agent.

## Observable improvement

0.1 reported low or missing coverage but exit 0 meant a report existed.
A CI script ignoring the JSON could miss that five of ten supplied cases
were comparable. In 0.2, no default behavior or report format changed;
an explicit gate yields a nonzero exit and still provides the evidence.

| Synthetic inputs | v0.1 | v0.2 |
| --- | --- | --- |
| Mixed, no gate | 0; 5/10 comparable | 0 and same JSON |
| Mixed at 50% | Gate unavailable | 0; exactly 5/10 |
| Mixed at 51% | Gate unavailable | 1; same report on stdout |
| Complete demo with 9 planned slots, at 89% | Gate unavailable | 1; exactly 8/9; no whole-% rounding |
| Declared case count below observed union | Gate unavailable | 2; invalid setup |

This is descriptive reliability on local dummy cases, not a new model
measurement. Numbers cannot prove a run actually used its skill, that outcomes
were independent, or that declared case IDs are the intended suite.
An expected **count** catches omissions in both arms only when the count is
known; it does not reject substituted case IDs or differences hidden by
matching renderer labels. We do not infer cost, validate verifiers, expose raw
prompts or import provider logs. A roster manifest and explicit, provenance
aware importers remain separate future capabilities.

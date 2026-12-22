# Independent check of the arithmetic

```sh
PYTHONPATH="$PWD/src" python3 scripts/compare.py
# Or test a separately installed copy:
python3 scripts/compare.py --cli /path/to/skill-pair-ledger
```

Run from the source root. The script starts the public CLI in an unrelated
temporary directory and checks both the bundled demo and explicit file input.
It compares each report with independent, hand-written case totals and verifies
that changing the suite revision prevents an otherwise valid comparison.
No application ranking or evaluator runs to calculate these reference totals.

| Synthetic matrix | Comparable / union | Candidate wins / ties / baseline wins | Both-arm token observations | Candidate − baseline |
| --- | ---: | ---: | ---: | ---: |
| Improves | 8 / 8 | 3 / 4 / 1 | 8 | +1,600 tokens |
| Mixed | 5 / 10 | 2 / 2 / 1 | 4 | −60 tokens |

In Mixed, the omitted IDs cover a case missing from each arm, changed criteria,
unavailable output, and changed test totals. The four complete token pairs use
385 baseline and 325 candidate tokens. The fifth comparable case's missing
counter is not zero. Improves is a fixture name, not a claim of a reliable or
statistically significant improvement. See [fixture details](fixtures.md).

## Scope relative to public evaluation tools

[RELAI’s Dec 17, 2026 write-up](https://relai.ai/blog/1-2m-github-stars-6-skills-most-made-claude-code-codex-and-antigravity-worse)
describes 15 selected bug-fix tasks and 24 skill/agent combinations; 18 scored
fewer merge-ready fixes than their own no-skill setup. The vendor describes
important sample and task limits. That study motivates using a paired baseline,
not a general claim about whether skills help. [RELAI Agent Eval Loop](https://github.com/relai-ai/agent-eval-loop)
runs evaluations from task evidence; [SkillsBench](https://github.com/benchflow-ai/skillsbench)
is an established benchmark that runs explicit with-skill/no-skill trials.
Skill Pair Ledger does not run their tasks, models, or graders. It compares
already-recorded local outcome metadata against a reproducible arithmetic
reference. It neither estimates dollar cost nor infers significance or causation.

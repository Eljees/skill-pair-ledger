# Paired calibration data

`improves` and `mixed` are original, hand-written evaluation records. They are included to verify that comparison and reporting behave correctly. Neither is evidence of a real model's or skill's effectiveness. No prompts, traces, private paths, network results, or costs are measured. The example settings ID is a label for a fixed synthetic runner configuration, not an independently verified seed.

## `improves`: better goal attainment, higher token use

The same eight cases are eligible in both arms. Three baseline misses become candidate goal successes, one baseline success becomes a candidate miss, and four case outcomes tie. That gives candidate **3 wins, 1 loss, 4 ties**, with recorded goals met **4 → 6**. Lower token use is not implied: baseline `5,600 in + 800 out = 6,400` tokens, candidate `6,800 in + 1,200 out = 8,000`, a **1,600-token increase**. No winning skill, cost in dollars, or statistical conclusion is assumed.

## `mixed`: partial coverage and less paired token use

Each side has nine rows. The union has **10 unique case IDs**; **5** pairs are comparable:

| Comparable case | Candidate decision | Why |
| --- | --- | --- |
| `grade-win` | win | Same completed goal and same test total; 2 → 4 passed tests. |
| `goal-loss` | loss | Goal changed from met to not met; test counts stay the same. |
| `stable-failure` | tie | Both completed, both missed the goal and passed 2/4 tests. Baseline usage is missing. |
| `completion-win` | win | The baseline execution failed, the candidate completed. Completion is distinct from goal success. |
| `missing-test-count` | tie | Both completed and met the goal; only one arm provides a test counter. |

Five IDs are excluded once each: baseline-only, candidate-only, changed criteria, unavailable, and changed test total. High synthetic token counts on some excluded rows check that they do not affect the paired usage totals. On the four eligible pairs with both usage values, baseline recorded **385** tokens and candidate **325** (delta **−60**); outputs are both 75 tokens. Missing usage is not treated as zero. The five comparable rows contain 3 baseline and 2 candidate goals explicitly met; the baseline execution failure has an unknown goal.

Tests derive changed-configuration and changed-runner samples from the included records to confirm that the tool refuses to combine unmatched experiment settings. Tagging two records with the same metadata is necessary for comparison here, not proof of equivalent external experiments.

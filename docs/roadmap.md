# Candidate issues

1. **Import one public benchmark export format.** Add an adapter for explicit
   saved outcome files that maps available fields to schema v1, reports missing
   fields without fabricating them, and has synthetic compatibility tests.
2. **Support paired repeated trials.** Design an opt-in schema that pins trial
   identity in addition to case identity, keeps missing trials visible, and
   reports repeat counts without implying causation or hiding variance.
3. **Compare goal and test coverage directly.** Add separately denominated
   counters showing whether both arms supplied each metric, with tests for
   no data, asymmetry, and observed zero.

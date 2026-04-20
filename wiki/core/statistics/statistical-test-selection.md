# Statistical Test Selection

## Purpose
Choose reasonable statistical procedures from data structure and question type before any domain-specific layer is applied.

## When to use
Use when the user asks for hypothesis testing, comparison between groups, association, prediction diagnostics, or survival-like analyses.

## Inputs required
Outcome type, predictor type, grouping structure, sample size, dependence structure, and whether the goal is descriptive or inferential.

## Assumptions
No test is appropriate without checking scale, independence, missingness, and model assumptions.

## Minimal workflow
Classify the task, identify unit of observation, inspect distributions and dependence, choose the simplest defensible method, then document assumptions and limitations.

## Validation checks
Check independence, repeated measures, variance imbalance, missingness, outliers, multiplicity, and whether effect sizes accompany p-values.

## Common failures
Using t-tests on counts, treating repeated observations as independent, ignoring multiple testing, or reporting significance without effect size.

## Interpretation notes
Prefer explicit reasoning over default cookbook choices. State why a test was chosen.

## Limitations
Test selection alone does not guarantee valid inference; data collection and measurement quality still dominate.

## Related pages
[General Dataset Analysis](../workflows/general-dataset-analysis.md)

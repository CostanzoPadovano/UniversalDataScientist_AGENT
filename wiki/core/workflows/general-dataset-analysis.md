# General Dataset Analysis

## Purpose
Provide a default workflow for analyzing an unfamiliar dataset without assuming a specific scientific or business domain.

## When to use
Use this first for CSV, TSV, Excel, Parquet, JSON, or database extracts unless a domain mode is clearly required.

## Inputs required
Dataset path, file format, row and column meaning if known, target question, and any constraints on outputs.

## Assumptions
The dataset can be profiled with generic statistical and structural checks before domain interpretation begins.

## Minimal workflow
Inspect file structure, profile columns, assess missingness and duplicates, summarize distributions, identify candidate targets or grouping variables, then run the smallest analysis that answers the question.

## Validation checks
Confirm row meaning, key columns, delimiter or schema correctness, missingness patterns, and whether the proposed analysis matches the data type.

## Common failures
Unknown row semantics, mixed types in one column, silent delimiter issues, IDs treated as numeric variables, or overinterpreting correlation as causation.

## Interpretation notes
Keep conclusions tied to observed structure and the stated question. If domain semantics are unclear, say so explicitly.

## Limitations
Generic analysis does not replace domain expertise when regulatory, causal, or scientific assumptions matter.

## Related pages
[Tabular Data QC](../data-quality/tabular-data-qc.md), [Statistical Test Selection](../statistics/statistical-test-selection.md)

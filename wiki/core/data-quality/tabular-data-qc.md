# Tabular Data QC

## Purpose
Standardize structural quality checks for tabular datasets across domains.

## When to use
Use before modeling, plotting, hypothesis testing, or feature engineering on any table-like dataset.

## Inputs required
One tabular file and a minimal description of row semantics if available.

## Assumptions
A table can be assessed for shape, types, missingness, duplicates, and key-field integrity without domain-specific knowledge.

## Minimal workflow
Read a sample, identify columns and inferred types, measure missingness, detect duplicates, inspect cardinality, and flag suspicious mixed or sparse fields.

## Validation checks
Check row count, column count, null fraction, duplicate rows, duplicate keys, constant columns, and columns with mixed numeric or text encodings.

## Common failures
IDs parsed as floats, dates parsed as strings, categorical levels hidden by whitespace, or file encodings causing corrupted text.

## Interpretation notes
QC findings should shape what analyses are safe to run next.

## Limitations
Structural QC cannot verify whether the recorded values are scientifically or operationally correct.

## Related pages
[General Dataset Analysis](../workflows/general-dataset-analysis.md)

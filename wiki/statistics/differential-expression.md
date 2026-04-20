# Differential expression

## Purpose
Standardize how differential expression questions are framed, executed, and interpreted.

## When to use
Use whenever the task compares expression across conditions, clusters, or time points.

## Inputs required
Expression or count matrix, metadata, clear contrast, replicate structure, and confounders.

## Assumptions
The statistical method matches the data scale and dependence structure.

## Minimal workflow
Define the biological question, choose the test family, encode the design, run the model, and save complete outputs.

## Validation checks
Check sample matching, factor encoding, replicate adequacy, multiple-testing correction, and result reproducibility.

## Common failures
Using the wrong test for count data, ignoring pairing or batch, or overinterpreting small cohorts.

## Interpretation notes
Separate statistical significance from biological relevance and report the exact model used.

## Limitations
No single DE method is correct for every data type; method choice must match design and measurement scale.

## Related pages
[DESeq2](../tools/deseq2.md), [edgeR](../tools/edger.md), [Pseudobulk vs cell-level DE](../decision-rules/pseudobulk-vs-cell-level.md)

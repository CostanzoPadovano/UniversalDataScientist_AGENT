# Bulk RNA-seq

## Purpose
Run reproducible differential expression analyses on bulk count matrices.

## When to use
Use for gene-level count matrices with sample-level metadata and a clear experimental design.

## Inputs required
Counts matrix, metadata table, genome annotation version, design formula, and contrast definition.

## Assumptions
Counts are raw integers, sample IDs match exactly, and batch or pairing variables are encoded in metadata.

## Minimal workflow
Check metadata integrity, align sample order, define `~ batch + condition` style design, fit DESeq2 or edgeR, then save result tables and QC plots.

## Validation checks
Verify sample matching, replicate counts, low-count filtering, factor reference levels, and output file creation.

## Common failures
Mismatched sample names, transformed counts used as input, missing batch column, or contrast defined on the wrong reference level.

## Interpretation notes
State the exact contrast, thresholds, and whether shrinkage was used for log fold-changes.

## Limitations
Does not cover transcript-level models or complex repeated-measures designs by itself.

## Related pages
[DESeq2](../tools/deseq2.md), [edgeR](../tools/edger.md), [Differential expression](../statistics/differential-expression.md)

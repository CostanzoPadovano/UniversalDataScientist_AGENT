# DESeq2

## Purpose
Use DESeq2 for count-based differential expression with explicit design formulas and contrasts.

## When to use
Choose when counts are raw integers and the design can be expressed with generalized linear models.

## Inputs required
Count matrix, sample metadata, design formula, and contrast or coefficient target.

## Assumptions
Samples are independent unless modeled otherwise, and metadata encodes all known major confounders.

## Minimal workflow
Build `DESeqDataSet`, filter low counts, fit `DESeq`, extract `results`, and save normalized counts and result tables.

## Validation checks
Confirm factor levels, sample alignment, count integrality, and the number of replicates per group.

## Common failures
Incorrect reference level, hidden batch effect, unsupported interaction interpretation, or mismatched sample IDs.

## Interpretation notes
Always state whether LFC shrinkage was applied and which significance threshold was used.

## Limitations
Very small cohorts and highly unbalanced designs may require conservative interpretation.

## Related pages
[Bulk RNA-seq](../workflows/bulk-rnaseq.md), [Differential expression](../statistics/differential-expression.md)

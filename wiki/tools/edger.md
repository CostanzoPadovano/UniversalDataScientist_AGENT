# edgeR

## Purpose
Use edgeR for count-based differential expression with flexible dispersion modeling.

## When to use
Choose for bulk RNA-seq or pseudobulk count data when you need explicit control over filtering and quasi-likelihood workflows.

## Inputs required
Count matrix, metadata, design matrix, and contrast matrix or coefficient.

## Assumptions
Counts are raw integers and groups have enough replication for stable dispersion estimates.

## Minimal workflow
Create `DGEList`, filter low counts, normalize library sizes, estimate dispersion, fit GLM, and test contrasts.

## Validation checks
Review design matrix rank, replicate counts, filtering thresholds, and coefficient naming.

## Common failures
Using transformed counts, rank-deficient design, hidden confounding, or wrong coefficient selection.

## Interpretation notes
Prefer quasi-likelihood pipelines for inference unless there is a reason to use likelihood-ratio tests.

## Limitations
Interpretation remains sensitive to design quality and sample size.

## Related pages
[Bulk RNA-seq](../workflows/bulk-rnaseq.md), [Pseudobulk vs cell-level DE](../decision-rules/pseudobulk-vs-cell-level.md)

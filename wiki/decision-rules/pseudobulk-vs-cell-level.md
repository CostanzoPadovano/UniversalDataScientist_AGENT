# Pseudobulk vs cell-level DE

## Purpose
Decide when differential expression should be modeled at donor or sample level instead of cell level.

## When to use
Use when comparing groups in single-cell datasets with biological replicates.

## Inputs required
Cell-level expression, sample or donor IDs, condition labels, and replicate counts per group.

## Assumptions
The biological unit of replication is the donor, patient, or sample, not the individual cell.

## Minimal workflow
Count biological replicates, check whether cells are nested within donors, aggregate if the question is sample-level, and then run bulk-like DE.

## Validation checks
Verify donor IDs exist, group sizes are adequate, and pseudobulk aggregation retains all needed covariates.

## Common failures
Treating cells as independent replicates, mixing technical and biological replicates, or aggregating across incompatible batches.

## Interpretation notes
Prefer pseudobulk for condition-level inference; reserve cell-level tests for exploratory within-sample questions.

## Limitations
Rare populations with very few cells per donor may need alternative strategies or descriptive reporting.

## Related pages
[scRNA-seq with Scanpy](../workflows/scrnaseq-scanpy.md), [edgeR](../tools/edger.md)

# scRNA-seq with Scanpy

## Purpose
Standardize single-cell QC, normalization, clustering, and marker discovery with Scanpy.

## When to use
Use for AnnData-based workflows where Python is the primary execution environment.

## Inputs required
`.h5ad` or count matrix input, cell metadata, feature metadata, batch labels, and expected organism or annotation.

## Assumptions
Cell barcodes are unique, raw counts are retained or clearly identified, and batch fields are present when integration is needed.

## Minimal workflow
Inspect `obs` and `var`, compute QC metrics, filter low-quality cells, normalize, select HVGs, embed, cluster, and compute markers.

## Validation checks
Check mitochondrial or ribosomal fraction columns, batch distribution per cluster, and whether normalized data overwrote raw counts.

## Common failures
Running markers before batch review, missing raw layer, duplicated barcodes, or unknown normalization status.

## Interpretation notes
Treat cluster markers as exploratory until validated against metadata and known biology.

## Limitations
Does not define one fixed integration method; choose based on batch severity and downstream goals.

## Related pages
[Scanpy](../tools/scanpy.md), [Pseudobulk vs cell-level DE](../decision-rules/pseudobulk-vs-cell-level.md)

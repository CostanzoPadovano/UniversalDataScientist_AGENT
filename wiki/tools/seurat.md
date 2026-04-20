# Seurat

## Purpose
Track common Seurat-based workflows for single-cell RNA or multimodal objects.

## When to use
Use when the project already depends on Seurat or Signac in R.

## Inputs required
Seurat object or count inputs, metadata, batch labels, and assay information.

## Assumptions
Assay names, normalization state, and integration status are clearly documented.

## Minimal workflow
Inspect metadata and assays, run QC, normalize or SCTransform as appropriate, reduce dimensions, cluster, and annotate.

## Validation checks
Confirm active assay, default reductions, and whether downstream steps use the intended layer or slot.

## Common failures
Wrong assay active, integrated assay used for differential expression, or metadata columns missing after merge.

## Interpretation notes
Report assay choices and whether marker testing was done on raw-like counts or integrated values.

## Limitations
Assay and slot semantics can drift across objects; inspect before acting.

## Related pages
[scATAC-seq with Signac](../workflows/scatac-signac.md), [Common failures](../troubleshooting/common-failures.md)

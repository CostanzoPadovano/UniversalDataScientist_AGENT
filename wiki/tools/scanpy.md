# Scanpy

## Purpose
Provide a standard Python toolkit for AnnData-based single-cell workflows.

## When to use
Use for QC, dimensionality reduction, clustering, integration support, and marker discovery on scRNA-seq data.

## Inputs required
AnnData object or count matrix plus metadata columns for batch and phenotype.

## Assumptions
Raw counts or an identified raw layer are available for methods that require them.

## Minimal workflow
Inspect object structure, compute QC metrics, filter, normalize, reduce dimensions, cluster, and annotate.

## Validation checks
Check `obs` columns, `var_names`, layer usage, and whether embeddings were generated from the intended representation.

## Common failures
Missing raw counts, overwritten `X`, inconsistent batch labels, or plotting from outdated embeddings.

## Interpretation notes
Cluster labels and marker lists should be checked against metadata and known biology before claiming cell identity.

## Limitations
Integration and differential testing choices vary by dataset and study design.

## Related pages
[scRNA-seq with Scanpy](../workflows/scrnaseq-scanpy.md), [Pseudobulk vs cell-level DE](../decision-rules/pseudobulk-vs-cell-level.md)

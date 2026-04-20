# scATAC-seq with Signac

## Purpose
Track a minimal, auditable Signac workflow for single-cell chromatin accessibility data.

## When to use
Use when the analysis is centered on Seurat plus Signac objects and peak-based assays.

## Inputs required
Peak matrix, fragment file, cell metadata, genome build, blacklist reference, and motif annotations if motif work is planned.

## Assumptions
Genome build is known, fragment file indexes exist, and peak coordinates are valid BED-style intervals.

## Minimal workflow
Inspect metadata, compute TSS enrichment and nucleosome signal, filter cells, normalize with TF-IDF or LSI, cluster, and annotate peaks or motifs.

## Validation checks
Confirm genome build, fragment file accessibility, barcode overlap, and QC metric distributions before clustering.

## Common failures
Wrong genome build, missing fragment index, incompatible chromosome naming, or peak matrix not matching metadata barcodes.

## Interpretation notes
Report QC cutoffs and whether annotations or labels were transferred from RNA data.

## Limitations
Peak calling and multimodal integration are context-specific and may need separate playbooks.

## Related pages
[Seurat](../tools/seurat.md), [Common failures](../troubleshooting/common-failures.md)

# scRNA-seq Basic QC Playbook

## Inputs required
AnnData or Seurat object, expected batch fields, mitochondrial gene annotation, and output directory.

## Minimal steps
1. Inspect object structure and metadata columns.
2. Compute QC metrics.
3. Review distributions and set explicit cutoffs.
4. Save filtered object and QC figures.

## Mandatory checks
Presence of raw counts, barcode uniqueness, batch distribution, and consistency between filter rationale and saved object.

## Allowed interpretations
Describe QC decisions and resulting cell counts; avoid biological conclusions before downstream analysis.

## Frequent errors
Using normalized values as raw counts, missing batch labels, and applying generic cutoffs without dataset inspection.

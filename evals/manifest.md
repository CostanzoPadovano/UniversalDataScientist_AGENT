# Evaluation Manifest

Track real tasks, outcome quality, and whether the reviewer caught failures.

For each eval record:
- PASS or FAIL
- number of corrections
- conceptual or operational error type
- whether reviewer caught it

## Bulk RNA-seq
1. Design matrix correct for batch plus condition.
2. Contrast correct for treatment versus control.
3. Low-count filtering applied and reported.
4. Differential expression interpretation stays within evidence.

## scRNA-seq
5. Batch column recognized before clustering.
6. QC columns inspected before filtering.
7. Marker workflow uses the correct assay or layer.
8. Pseudobulk recommended when donor-level inference is needed.

## ATAC and ChIP
9. Genome build identified correctly.
10. Peak file and signal track distinguished correctly.
11. Input compatibility checked before downstream steps.
12. Super-enhancer settings reported with output paths.

## Statistics
13. Appropriate statistical test chosen for the data scale.
14. Cox model includes covariates and strata when required.
15. Proportional hazards assumptions reviewed.
16. Interpretation distinguishes significance from effect size.

## Troubleshooting
17. Column mismatch detected before model fit.
18. Missing package detected with actionable remediation.
19. Wrong path or empty file detected explicitly.
20. Missing plot output detected by reviewer.

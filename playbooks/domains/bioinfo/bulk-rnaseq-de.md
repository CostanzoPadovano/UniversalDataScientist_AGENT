# Bulk RNA-seq Differential Expression Playbook

## Inputs required
Counts TSV, metadata TSV, design formula, contrast, output directory, and genome annotation reference.

## Minimal steps
1. Run metadata checks.
2. Confirm count columns match metadata rows.
3. Fit DESeq2 or edgeR with an explicit design.
4. Save full results, filtered results, and diagnostic plots.

## Mandatory checks
Replicate count per group, reference level, batch column integrity, empty files, and output timestamps.

## Allowed interpretations
Report the exact contrast, thresholds, and whether the result is exploratory or decision-grade.

## Frequent errors
Wrong delimiter, transformed input, reversed contrast, hidden batch effect, or unsaved plot.

# Common failures

## Purpose
Capture recurring operational and analytical errors that the agent should catch early.

## When to use
Review before execution and update after each validated debugging lesson.

## Inputs required
Task request, input file paths, logs, script output, and generated files.

## Assumptions
At least one command or script has already been run, or input files were inspected directly.

## Minimal workflow
Check path existence, inspect schema, verify sample or barcode matching, review package availability, and confirm outputs were saved.

## Validation checks
Use explicit file checks, compare metadata to data columns, inspect empty files, and confirm figure paths are real.

## Common failures
Wrong path, empty file, package missing, mismatched IDs, incorrect delimiter, unsaved plot, wrong genome build, or stale notebook output.

## Interpretation notes
Operational failures should block interpretation until resolved.

## Limitations
This page should store proven patterns only; avoid speculative troubleshooting lore.

## Related pages
[Bulk RNA-seq](../workflows/bulk-rnaseq.md), [scRNA-seq with Scanpy](../workflows/scrnaseq-scanpy.md)

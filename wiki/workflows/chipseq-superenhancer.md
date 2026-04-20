# ChIP-seq and Super-enhancers

## Purpose
Document a reproducible path from ChIP-seq peak or signal inputs to super-enhancer ranking.

## When to use
Use for enhancer-centric analyses based on stitched peaks and signal intensity, typically with ROSE-style workflows.

## Inputs required
Peak BED, signal track or aligned reads, genome build, gene annotation, and clear treatment or control context.

## Assumptions
Peak coordinates and signal files use the same genome build and chromosome naming convention.

## Minimal workflow
Confirm genome build, inspect peak format, define stitching parameters, run ranking, and save ranked enhancer tables and plots.

## Validation checks
Check input compatibility, promoter exclusion distance, sample naming, and whether control normalization was applied.

## Common failures
Mixing builds, malformed BED columns, missing score source, or using signal tracks generated from a different alignment.

## Interpretation notes
Super-enhancers are ranking-based constructs; report thresholds and algorithm settings explicitly.

## Limitations
Biological interpretation depends strongly on annotation quality and experimental context.

## Related pages
[ROSE](../tools/rose.md), [Common failures](../troubleshooting/common-failures.md)

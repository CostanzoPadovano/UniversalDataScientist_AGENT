# ROSE

## Purpose
Capture the core assumptions behind ROSE-style super-enhancer calling and ranking.

## When to use
Use when enhancer stitching and ranking are part of a ChIP-seq or enhancer-centric regulatory analysis.

## Inputs required
Peak BED, signal source, genome build, annotation file, and stitching or exclusion parameters.

## Assumptions
Enhancer peaks are high-confidence and aligned to the same genome build as the signal source.

## Minimal workflow
Prepare peaks, exclude promoter-proximal regions if needed, stitch nearby peaks, rank by signal, and export the ranked table.

## Validation checks
Inspect BED format, build consistency, score source, and excluded regions.

## Common failures
Malformed BED files, missing build metadata, or comparing outputs generated with different stitching settings.

## Interpretation notes
Thresholds are algorithmic cut points, not universal biological truths.

## Limitations
Results are sensitive to peak definition quality and annotation completeness.

## Related pages
[ChIP-seq and Super-enhancers](../workflows/chipseq-superenhancer.md)

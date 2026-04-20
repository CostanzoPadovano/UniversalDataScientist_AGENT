# ChIP-seq Super-enhancer Checklist

## Inputs required
Peak BED, signal source, genome build, annotation reference, and output directory.

## Minimal steps
1. Verify genome build and chromosome naming.
2. Inspect BED schema and signal provenance.
3. Run enhancer stitching and ranking.
4. Save ranked enhancer tables and plots.

## Mandatory checks
Input compatibility, promoter exclusion setting, sample naming, and existence of all output files.

## Allowed interpretations
Discuss ranked regions and settings used; avoid universal claims about threshold cut points.

## Frequent errors
Mixing genome builds, malformed BED inputs, wrong signal file, and missing annotation metadata.

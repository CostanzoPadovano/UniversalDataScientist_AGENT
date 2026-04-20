# General Dataset Analysis Playbook

## Inputs required
Dataset path, format, target question, desired outputs, and any known row semantics.

## Minimal steps
1. Inspect the file and schema.
2. Run QC on missingness, duplicates, and type consistency.
3. Summarize distributions and key variables.
4. Choose the smallest analysis that answers the stated question.
5. Save outputs and document assumptions.

## Mandatory checks
Row meaning, identifier columns, grouping variables, target variables, and whether the chosen method matches the data structure.

## Allowed interpretations
Descriptive findings, cautious comparisons, and hypothesis-generating patterns grounded in executed analyses.

## Frequent errors
Using domain assumptions that were never verified, treating identifiers as measurements, and overclaiming from exploratory patterns.

# Survival analysis

## Purpose
Provide a checklist for time-to-event analyses that avoids common modeling mistakes.

## When to use
Use for overall survival, progression-free survival, relapse time, or other censored outcomes.

## Inputs required
Time column, event indicator, covariates, strata if needed, and clear endpoint definitions.

## Assumptions
Censoring is encoded correctly and proportional hazards assumptions are checked when using Cox models.

## Minimal workflow
Verify endpoint coding, inspect event counts, define covariates and strata, fit Kaplan-Meier or Cox models, and save tables and plots.

## Validation checks
Check missingness, event coding, covariate balance, proportional hazards diagnostics, and plot labels.

## Common failures
Swapped event encoding, too few events per covariate, omitted strata, or interpreting hazard ratios causally.

## Interpretation notes
Report hazard ratios with confidence intervals and state whether assumptions were formally reviewed.

## Limitations
Small cohorts or few events can make multivariable models unstable.

## Related pages
[Common failures](../troubleshooting/common-failures.md)

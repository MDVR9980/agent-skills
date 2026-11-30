# Acceptance scenarios

## Normal task
Request: Apply `meta-analysis-assistant` to a small representative authorized input for quantitative evidence synthesis.
Expected deliverable: Effect table, forest plot and analysis code.
Evidence to inspect:
- Define effect measure.
- Extract uncertainty.
- Assess heterogeneity.
- Choose model and sensitivity analysis.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

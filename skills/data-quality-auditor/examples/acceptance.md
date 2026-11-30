# Acceptance scenarios

## Normal task
Request: Apply `data-quality-auditor` to a small representative authorized input for dataset quality assessment.
Expected deliverable: Quality report and reproducible cleaning plan.
Evidence to inspect:
- Validate schema, missingness, duplicates, ranges and cross-field rules.
- Quantify impact before cleaning.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

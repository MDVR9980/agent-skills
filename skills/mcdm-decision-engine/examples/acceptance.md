# Acceptance scenarios

## Normal task
Request: Apply `mcdm-decision-engine` to a small representative authorized input for multi-criteria decision analysis.
Expected deliverable: Editable calculations and ranking report.
Evidence to inspect:
- Define alternatives and criterion directions.
- Normalize and weight transparently.
- Compare rankings under sensitivity.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

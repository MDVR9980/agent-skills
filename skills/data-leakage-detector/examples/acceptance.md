# Acceptance scenarios

## Normal task
Request: Apply `data-leakage-detector` to a small representative authorized input for data leakage audit.
Expected deliverable: Leakage findings and corrected split pipeline.
Evidence to inspect:
- Trace feature availability, preprocessing fit, group overlap and temporal ordering.
- Test suspicious columns.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

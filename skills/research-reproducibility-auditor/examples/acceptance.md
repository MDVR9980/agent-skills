# Acceptance scenarios

## Normal task
Request: Apply `research-reproducibility-auditor` to a small representative authorized input for reproduction of computational research.
Expected deliverable: Reproduction log and discrepancy report.
Evidence to inspect:
- Inventory code, data and dependencies.
- Isolate environment.
- Rerun and compare tolerances.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

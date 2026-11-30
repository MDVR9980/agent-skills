# Acceptance scenarios

## Normal task
Request: Apply `synthetic-dataset-generator` to a small representative authorized input for controlled synthetic data generation.
Expected deliverable: Dataset, generator and validation report.
Evidence to inspect:
- Specify schema and distributions.
- Seed generation.
- Enforce invariants.
- Test duplicates and split leakage.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

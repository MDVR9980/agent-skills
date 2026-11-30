# Acceptance scenarios

## Normal task
Request: Apply `python-project-auditor` to a small representative authorized input for python project quality review.
Expected deliverable: Audit report, patches and test evidence.
Evidence to inspect:
- Inspect dependencies, entry points and tests.
- Reproduce errors.
- Prioritize concrete defects.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

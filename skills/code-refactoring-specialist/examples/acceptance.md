# Acceptance scenarios

## Normal task
Request: Apply `code-refactoring-specialist` to a small representative authorized input for behavior-preserving refactoring.
Expected deliverable: Patch and regression evidence.
Evidence to inspect:
- Capture baseline tests.
- Make small changes.
- Compare outputs and performance.
- Avoid unrelated edits.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

# Acceptance scenarios

## Normal task
Request: Apply `journal-matching-assistant` to a small representative authorized input for journal suitability assessment.
Expected deliverable: Ranked venue shortlist and dated evidence.
Evidence to inspect:
- Verify current scope, indexing, fees and submission rules from official sources.
- Avoid guaranteed acceptance.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

# Acceptance scenarios

## Normal task
Request: Apply `explainable-ai-analyst` to a small representative authorized input for model explanation.
Expected deliverable: Explanation plots and caveats.
Evidence to inspect:
- Choose explanation method for model and audience.
- Test stability.
- Distinguish association from causation.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

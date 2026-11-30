# Acceptance scenarios

## Normal task
Request: Apply `scientific-paper-reviewer` to a small representative authorized input for scientific manuscript peer review.
Expected deliverable: Structured review with actionable revisions.
Evidence to inspect:
- Assess novelty, methods, statistics and reproducibility.
- Locate major and minor issues.
- Distinguish evidence from opinion.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

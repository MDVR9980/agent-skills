# Acceptance scenarios

## Normal task
Request: Apply `deep-research-assistant` to a small representative authorized input for multi-stage evidence research.
Expected deliverable: Research report and evidence register.
Evidence to inspect:
- Define questions.
- Search diverse credible sources.
- Reconcile disagreements.
- Cite claim-level evidence.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

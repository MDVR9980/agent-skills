# Acceptance scenarios

## Normal task
Request: Apply `automatic-skill-router` to a small representative authorized input for skill selection and composition.
Expected deliverable: Routing policy and selection tests.
Evidence to inspect:
- Match task requirements to descriptions.
- Resolve prerequisites and conflicting instructions.
- Stop on missing capability.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

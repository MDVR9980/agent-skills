# Acceptance scenarios

## Normal task
Request: Apply `operations-research-solver` to a small representative authorized input for mathematical optimization.
Expected deliverable: Model, solution and optimality limitations.
Evidence to inspect:
- Define variables, objective and constraints with units.
- Verify feasibility and solver status.
- Test small instances.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

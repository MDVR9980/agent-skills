# Acceptance scenarios

## Normal task
Request: Apply `causal-inference-assistant` to a small representative authorized input for causal research design.
Expected deliverable: Causal analysis plan and assumption register.
Evidence to inspect:
- Define intervention and estimand.
- Draw DAG.
- Assess identification assumptions and sensitivity.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

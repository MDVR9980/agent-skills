# Acceptance scenarios

## Normal task
Request: Apply `xgboost-model-engineer` to a small representative authorized input for xgboost modeling.
Expected deliverable: Training code and held-out evaluation.
Evidence to inspect:
- Choose objective and split strategy.
- Tune on validation only.
- Compare baseline and inspect feature leakage.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

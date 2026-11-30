# Acceptance scenarios

## Normal task
Request: Apply `prompt-optimization-engineer` to a small representative authorized input for evidence-driven prompt optimization.
Expected deliverable: Versioned prompts and held-out comparison.
Evidence to inspect:
- Freeze evaluation split.
- Compare prompt variants.
- Record token budgets and failure categories.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

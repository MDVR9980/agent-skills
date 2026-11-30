# Acceptance scenarios

## Normal task
Request: Apply `agent-benchmark-designer` to a small representative authorized input for agent task benchmark design.
Expected deliverable: Benchmark fixtures and scoring protocol.
Evidence to inspect:
- Define realistic tasks, success predicates, budgets, isolation and holdouts.
- Track failures.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

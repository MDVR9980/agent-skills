# Acceptance scenarios

## Normal task
Request: Apply `llm-evaluation-framework` to a small representative authorized input for llm quality evaluation.
Expected deliverable: Dataset schema, scoring harness and results.
Evidence to inspect:
- Define tasks, rubrics and reference answers.
- Separate reliability, cost and latency.
- Calibrate judges.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

# Acceptance scenarios

## Normal task
Request: Apply `exam-preparation-engine` to a small representative authorized input for exam study material creation.
Expected deliverable: Study guide and practice exam.
Evidence to inspect:
- Map syllabus to learning objectives.
- Create balanced questions and verified solutions.
- Identify misconceptions.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

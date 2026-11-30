# Acceptance scenarios

## Normal task
Request: Apply `meeting-intelligence-assistant` to a small representative authorized input for meeting synthesis.
Expected deliverable: Minutes and action register.
Evidence to inspect:
- Extract decisions, owners and deadlines from authorized transcript.
- Flag ambiguity and avoid invented commitments.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

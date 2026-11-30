# Acceptance scenarios

## Normal task
Request: Apply `agent-security-auditor` to a small representative authorized input for defensive agent security review.
Expected deliverable: Threat model and remediation plan.
Evidence to inspect:
- Map trust boundaries.
- Test benign injection fixtures.
- Verify permissions and output handling in authorized environments.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

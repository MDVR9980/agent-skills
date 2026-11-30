# Acceptance scenarios

## Normal task
Request: Apply `application-security-auditor` to a small representative authorized input for authorized defensive application review.
Expected deliverable: Risk register and verified fixes.
Evidence to inspect:
- Inspect dependency risks, authentication and input handling.
- Use safe local tests.
- Prioritize remediation.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

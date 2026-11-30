# Acceptance scenarios

## Normal task
Request: Apply `citation-integrity-auditor` to a small representative authorized input for bibliographic verification.
Expected deliverable: Citation audit with correction evidence.
Evidence to inspect:
- Resolve DOI and publisher metadata.
- Match citations to claims.
- Distinguish missing evidence from false records.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

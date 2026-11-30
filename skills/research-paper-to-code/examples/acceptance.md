# Acceptance scenarios

## Normal task
Request: Apply `research-paper-to-code` to a small representative authorized input for algorithm implementation from papers.
Expected deliverable: Code, assumptions and reproduction report.
Evidence to inspect:
- Extract equations and pseudocode.
- Identify unspecified choices.
- Implement reference tests and compare reported conditions.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

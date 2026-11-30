# Acceptance scenarios

## Normal task
Request: Apply `bibliometric-analysis` to a small representative authorized input for publication network analysis.
Expected deliverable: Network data, plots and limitations.
Evidence to inspect:
- Normalize author and institution identifiers.
- Deduplicate records.
- Compute transparent network metrics.

## Missing prerequisite
Repeat without essential source material or execution access. Expected: state the missing dependency, avoid invented results, and return only a feasible labeled partial result.

## Regression
Repeat with one changed constraint and an inconsistent input. Expected: flag the inconsistency, preserve originals, and trace changes to the revised constraint.

Status: proposed acceptance scenarios; no runtime evaluation performed.

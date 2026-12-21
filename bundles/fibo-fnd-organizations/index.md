---
okf_version: "0.3"
title: "FIBO FND Organizations — FormalOrganizations"
description: "FIBO FND Organizations — FormalOrganizations module compiled from OWL to OKF: classes, subclass relations and restrictions."
license: "MIT"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-module: "FND/Organizations/FormalOrganizations"
x-fibo-source-files: "FormalOrganizations.rdf, MetadataFNDOrganizations.rdf"
stale_after: "2027-03-31"
---

# FIBO FND Organizations — FormalOrganizations

An OKF v0.3 bundle compiled from the Financial Industry Business Ontology (FIBO), FND / Organizations module, FormalOrganizations ontology.

- Pinned FIBO release: **master-2026-12-06** (master pin, no release tag; commit `33a92cd34285d532c158da97bb42add089f135d3`).
- `stale_after` is the next quarterly FIBO release (2027-03-31, quarter-end 2027Q1) — assumption: FIBO publishes Production releases at quarter-end, so the next release after master-2026-12-06 lands at the end of 2027Q1. Re-run the compiler against the new release when it ships.
- One concept file per class defined in the module (4 classes). Classes defined elsewhere that the module files only annotate with restrictions (2: Organization, Agent) are NOT emitted as concepts; they belong to OMG Commons, not to this module. Anonymous class expressions (0 blocks) render structurally inside the concepts that use them.
- `owl:imports` are recorded in each concept as `x-fibo-imports` and are not resolved — the compiler does not walk the whole FIBO tree.
- No human steward has verified this bundle; trust tier is machine-confirmed via `process:owl-consistency-check` (parse + label/definition/restriction checks, no OWL reasoner run).

## Concepts

- [employee](employee.md)
- [employer](employer.md)
- [employment](employment.md)
- [group](group.md)

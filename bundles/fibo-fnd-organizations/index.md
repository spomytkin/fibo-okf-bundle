---
okf_version: "0.3"
title: "FIBO FND Organizations (FormalOrganizations)"
description: "FIBO Foundations Organizations module (FormalOrganizations ontology) compiled from OWL to OKF: classes, subclass relations and restrictions for employment by formal organizations."
license: "MIT"
fibo_release: "2026Q3"
x-fibo-release-commit: "2d73435a4419b66b7c9f44cb9763e35fe8ac7890"
x-fibo-release-tag: "master_2026Q3"
x-fibo-module: "FND/Organizations/FormalOrganizations"
x-fibo-source-files: "FormalOrganizations.rdf, MetadataFNDOrganizations.rdf"
stale_after: "2026-12-31"
---

# FIBO FND Organizations — FormalOrganizations

An OKF v0.3 bundle compiled from the Financial Industry Business Ontology (FIBO), Foundations (FND) / Organizations module, FormalOrganizations ontology.

- Pinned FIBO release: **2026Q3** (tag `master_2026Q3`, commit `2d73435a4419b66b7c9f44cb9763e35fe8ac7890`).
- `stale_after` is the next quarterly FIBO release (2026-12-31, quarter-end 2026Q4) — assumption: FIBO publishes Production releases at quarter-end, so the next release after 2026Q3 lands at the end of 2026Q4. Re-run the compiler against the new release when it ships.
- One concept file per class defined in the module (4 classes). Classes defined elsewhere that the module files only annotate with restrictions (2: Organization, Agent) are NOT emitted as concepts; they belong to OMG Commons, not to this module.
- `owl:imports` are recorded in each concept as `x-fibo-imports` and are not resolved — the compiler does not walk the whole FIBO tree.
- No human steward has verified this bundle; trust tier is machine-confirmed via `process:owl-consistency-check` (parse + label/definition/restriction checks, no OWL reasoner run).

## Concepts

- [employee](employee.md)
- [employer](employer.md)
- [employment](employment.md)
- [group](group.md)

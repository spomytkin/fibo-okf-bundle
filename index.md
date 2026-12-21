---
okf_version: "0.3"
title: "FIBO in OKF v0.3 — bundle index"
description: "Pointer index for this repository. The OKF v0.3 bundles live under bundles/: fibo-all (all 3,037 FIBO classes, tiered trust), fibo-all-complete (4,245 concepts, classes + properties), and fibo-fnd-organizations (4-concept example). This root file is not itself a concept bundle."
license: "MIT"
stale_after: "2027-03-31"
---

# FIBO in OKF v0.3 — bundle index

This repository holds generated OKF v0.3 bundles compiled from the
Financial Industry Business Ontology (FIBO). This root `index.md` is a
pointer so registries and scanners can read the OKF version; the bundles
themselves live under `bundles/`:

- [bundles/fibo-all](bundles/fibo-all/index.md) — whole FIBO, tiered
  classes: 3,037 classes (2,711 machine-confirmed, 326 unverified,
  40 deprecated). The recommended default.
- [bundles/fibo-all-complete](bundles/fibo-all-complete/index.md) —
  whole FIBO, classes + properties: 4,245 concepts.
- [bundles/fibo-fnd-organizations](bundles/fibo-fnd-organizations/index.md)
  — 4-concept example module bundle.

"Full" here means all FIBO classes (and, in the complete variant, all
properties). Reference-data individuals (~12,031 named individuals such
as currency and country codes) are **not** included in these bundles;
they are planned as a separate reference-tier companion in
[spomytkin/fibo-okf](https://github.com/spomytkin/fibo-okf), alongside
the older OKF 0.2 full conversion kept there as a historical artifact.

See [README.md](README.md) for coverage, trust tiers, provenance, and
the refresh cadence (regenerated on quarterly FIBO Production releases).

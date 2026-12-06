# LOAN 0.2-vs-0.3 comparison — 2026-12-06

## What this is

A substantial OKF 0.3 bundle built from the FIBO LOAN domain, and a
three-way comparison of how agents answer the same 10 LOAN questions with
(a) the v0.2 runtime skill, (b) the v0.3 runtime skill, and (c) plain tools
with no skill.

- **Source:** `edmcouncil/fibo` master, commit
  `33a92cd34285d532c158da97bb42add089f135d3` (2026-10-27). The 0.2
  reference is the full-FIBO OKF 0.2 bundle from the `okf-converter`
  branch of `spomytkin/fibo-okf` (16,467 concepts).
- **The new 0.3 bundle:** `../bundles/fibo-loan/` — 78 concepts, validation
  PASS (validate.py 0/0/0, conformance true, 78 machine-confirmed,
  lint-links clean, okf-schema clean), with `provenance.json` and
  `validation.json`. The evaluation's self-import flaw did **not**
  reproduce here (0/78).
- **Gate:** 9 of 15 LOAN ontologies passed; 6 failed (30 classes blocked —
  genuine upstream gaps, classes without definitions); `Loans` (19 classes)
  is blocked by a compiler limitation (`owl:unionOf` subclass), not bad
  annotations. The 0.2.0 compiler emits one ontology per invocation, so the
  build staged one `.rdf` per directory and ran the compiler 15 times,
  merging the 9 passing outputs.
- **Comparison headlines (10 questions, gold from FIBO RDF):** A, v0.2 skill —
  9 correct / 1 partial, 18 calls, 66 s; B, v0.3 skill — 7 correct / 3
  partial, 11 calls, 22 s (fastest and cheapest); C, plain tools — 10
  correct, 13 calls, ~82 s (slowest). Both skill arms stop at the bundle
  boundary on the full superclass chain; B counted 78 for the "whole domain"
  vs gold 180 — the coverage gap is the story. The v0.2 linter reports 1,066
  false "broken" warnings on the LOAN slice; the true dangling count is 0 in
  both bundles.

## Files

- `LOAN-0.2-vs-0.3-comparison-2026-12-06.md` — full report
- `LOAN-0.2-vs-0.3-comparison-2026-12-06.json` — machine-readable results

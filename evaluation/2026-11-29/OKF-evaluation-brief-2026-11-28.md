# OKF evaluation brief — transcribed from Sergey's screenshots, 2026-11-28

Run this AFTER the fibo-okf-bundle restructure completes. Do not start while the
restructure is still changing the repos: step 1 requires repository contents
unchanged during baseline testing.

## Objective and inputs

Independently evaluate **correctness, agent usefulness, context cost, and
reproducibility** of:

- fibo-okf-bundle
- OKF-Runtime — codex/okf-v0.3-consumer
- fibo-okf-converter

Use the **official OKF v0.3 specification**, not the runtime's implementation,
as the normative reference. The previously reviewed specification snapshot is a
suitable pinned baseline.

## 1. Freeze the experiment

- Work in fresh, isolated checkouts. Record full Git SHAs, Python/dependency
  versions, OS, model/settings, and evaluation time.
- Keep repository contents unchanged. Put caches, generated bundles, fixtures,
  and evidence in scratch storage. Do not fix failures during baseline testing.
- Inventory the actual corpus and CLI capabilities. Do not assume the public
  runtime includes the earlier report's `search`, `stats`, direction filters,
  or token-budget options.
- Separate public-slice verification, synthetic regression tests, and
  full-FIBO replication. If the original large corpus/runtime snapshot is
  unavailable, mark full-scale replication **BLOCKED**; do not extrapolate
  from four concepts.

## 2. Establish a runnable baseline

- Test skill discovery and invocation in the intended agent host. Record any
  manual installation/configuration required.
- Run the runtime's existing tests and producer validator; preserve their
  outputs.
- Invoke the selected runtime directly using its module interface, an explicit
  absolute bundle root, and an external cache. Compare with the bundled
  wrapper if available.
- Exercise `discover`, `bundle-info`, `catalog`, `query`, `show`, `links`,
  `backlinks`, `graph`, `compose`, `trust`, `lint-links`, `verify-sources`,
  and `conformance`, where supported.
- Inspect JSON results: exit code zero alone does not establish conformance
  or clean lint results.
- Rebuild the bundle twice into fresh directories using verified source
  revisions and the same explicit generation timestamp. Compare file lists,
  hashes, and semantic content.

## 3. Reproduce the scenario family

| ID | Task |
|----|------|
| S1 | Definition and immediate superclass |
| S2 | Canonical IRI → local concept |
| S3 | Transitive superclass chain, with external boundaries |
| S4 | Direct subclasses or explicitly defined reverse dependencies |
| S5 | Directed, predicate-specific import closure |
| S6 | Answer a domain question using only composed context |
| S7 | Counts by domain and entity type |
| S8 | Link audit plus source-to-bundle coverage |
| S9 | Trust, freshness, source existence, and checksum verification |
| S10 | Ambiguous and nonexistent concept lookup |

Use Employee/Employer/Employment for applicable public-slice tasks. Do not
pretend that this slice supports the original SEC/Reg D scenarios.

Build gold answers independently from pinned RDF using rdflib/SPARQL — not
runtime or converter output. Define asserted versus inferred relationships
explicitly. Keep gold answers out of task-agent contexts. Score conversion
omissions separately from retrieval failures.

## 4. Add v0.3 regression checks

- **Discovery/conformance:** typeless Markdown is a non-concept, not a
  conformance failure. Reserved indexes/logs are never concepts; test their
  frontmatter/date rules. Preserve unknown types and nested extension keys.
- **Paths:** file-relative versus bundle-root-relative resolution; legacy root
  fallback only where allowed; case sensitivity, percent encoding, fragments,
  reference links, and angle-bracket destinations. Never read outside-root
  targets or escaping symlinks.
- **Trust:** only current verification events count; events missing `by`/`at`
  are ignored; only `human:` yields human-reviewed. Generation and source
  hashes alone do not confer verification.
- **Freshness/lifecycle:** UTC date-only interpretation, timezone-aware
  comparisons, expiry equality, malformed expiry never fresh, absent status
  defaults to stable, unknown status is not current, and replacement-chain
  handling.
- **Graph/query:** distinguish directed body/path-field edges from
  FIBO-specific typed relationships. Test nested filters and resource matching
  where implemented; generic neighborhoods are not automatically
  subclass/import closures.
- **Provenance/attestation:** distinguish external references from checked
  local files; test supported checksum keys, missing files, and mismatches.
  Zero sources checked is **not** verified integrity. Computation metadata is
  not evidence that a run was attested.
- **Cache:** compare cold/warm results and fresh rebuilds after edits,
  additions, deletions, preserved timestamps, and bundle-version changes.

Keep normative spec requirements separate from runtime-specific behavior and
optional features.

## 5. Run a fair agent comparison

- **A:** same model with runtime + skill.
- **B:** same model with plain search, file reads, terminal, and ad-hoc
  Python; no runtime or skill access.
- **Optional C:** runtime available without skill instructions, isolating the
  skill's contribution.

Use identical tasks, data, budgets, and fresh sessions; randomize order and
repeat at least three times. Measure cold and warm cache separately.

Record correctness/F1, unsupported claims, tool calls, files read, elapsed
time, and actual token telemetry — including skill-loading overhead. Label
character-based estimates explicitly. Keep scripted reference runs separate
from live-agent results.

## 6. Deliver evidence, not just conclusions

Produce a compact HTML report plus machine-readable results containing:

- pinned inputs, capability matrix, exact commands, and raw evidence;
- expected versus observed results;
- **PASS / FAIL / UNSUPPORTED / BLOCKED / NOT RUN** per test;
- component attribution: corpus, converter, runtime, skill, or harness;
- repeated-run summaries and limitations.

Treat earlier performance figures and bug reports as hypotheses to verify. Do
not claim superiority over databases or other retrieval systems without
benchmarking them.

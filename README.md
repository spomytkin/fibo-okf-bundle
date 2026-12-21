# FIBO → OKF Bundle Repo

[![CI](https://github.com/spomytkin/fibo-okf-bundle/actions/workflows/ci.yml/badge.svg)](https://github.com/spomytkin/fibo-okf-bundle/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![OKF v0.3](https://img.shields.io/badge/OKF-v0.3-green.svg)](https://github.com/open-knowledge-format/open-knowledge-format)

Generated knowledge from the Financial Industry Business Ontology (FIBO),
compiled to Open Knowledge Format (OKF) v0.3 bundles that agents can read.
This repo holds the generated bundles, their provenance, and their
validation results — nothing else. It is the **bundle repository** in the
three-repo split:

- **Converter repository** —
  [spomytkin/fibo-okf-converter](https://github.com/spomytkin/fibo-okf-converter):
  the compiler, mapping rules, tests, and the repeatable build tooling.
  The converter and the FIBO checkout stay on the producer side.
- **Bundle repository** — this repo: generated bundles + provenance
  manifest + validation results + the pinned runtime skill.
- **Runtime repository** —
  [spomytkin/OKF-Runtime](https://github.com/spomytkin/OKF-Runtime):
  the generic runtime and the canonical portable skill.

A consuming agent does not need the converter or a FIBO checkout merely
to read a prebuilt bundle, so neither is in this repo. Committing
generated Markdown is entirely reasonable at this scale (the largest
bundle is ~21 MB); downloadable release artifacts can come later if
bundles grow large.

## Layout

```
fibo-okf-bundle/
├── README.md
├── LICENSE                      # MIT License for original work
├── LICENSE-APACHE               # Apache-2.0 text for vendored upstream skills
├── NOTICE                       # attribution for vendored upstream skills
├── VERIFICATION.md              # verification log (commands + output)
├── .gitmodules                  # submodule pins (see below)
├── skills/
│   ├── okf-generate/            # upstream skill 0.1.0, copied verbatim
│   ├── okf-consume/             # upstream skill 0.1.0, copied verbatim
│   └── okf-runtime/             # OKF-Runtime as a git submodule (the
│                                #   canonical portable skill + runtime code)
└── bundles/
    ├── fibo-fnd-organizations/  # Organizations module bundle (4 concepts)
    │   ├── index.md  log.md
    │   ├── employee.md  employer.md  employment.md  group.md
    │   ├── provenance.json      # source repo + revision, source hashes,
    │   │                        #   compiler version + digest, dependencies
    │   └── validation.json      # validator + runtime + okf-schema results
    ├── fibo-all/                # whole-FIBO, tiered classes (3,037)
    │   ├── index.md  log.md     # manifest (coverage + tiers), log
    │   ├── <concept>.md × 3037  # one file per class, flat
    │   ├── provenance.json
    │   └── validation.json
    └── fibo-all-complete/       # whole-FIBO, classes + properties (4,245)
        ├── index.md  log.md
        ├── <concept>.md × 3037  # classes, flat (same files as fibo-all)
        ├── properties/          # 1,208 property concepts
        ├── provenance.json
        └── validation.json
```

The `skills/okf-generate` and `skills/okf-consume` folders are verbatim
copies from the upstream repo
(`open-knowledge-format/open-knowledge-format` @ `527e81a`); do not edit
them in place — upstream changes go through re-copy. The plugin manifests
(`.claude-plugin/`, `.codex-plugin/`) stay in the converter repo.

## Pinned versions

| Item | Pin |
|---|---|
| OKF spec / upstream skills | v0.3, upstream `open-knowledge-format/open-knowledge-format` commit `527e81a` (`okf-generate` / `okf-consume` 0.1.0) |
| FIBO release | `master-2026-12-06` (master pin, no release tag), commit `33a92cd34285d532c158da97bb42add089f135d3` — same pin as `fibo-all` / `fibo-all-complete` |
| FIBO source | Module files `FND/Organizations/FormalOrganizations.rdf` + `MetadataFNDOrganizations.rdf` (172 triples) |
| Compiler | `fibo-okf-compiler/0.2.0` ([converter repo](https://github.com/spomytkin/fibo-okf-converter)) |
| OKF Runtime (submodule) | `codex/okf-v0.3-consumer` @ `3988729` (PR #7 + PR #8 merged) — move to a v0.3 tag when one exists |
| `stale_after` | `2027-03-31` — next quarterly FIBO Production release after the pin. Re-run the compiler when it ships. |

## The bundle

`bundles/fibo-fnd-organizations/` — FIBO Foundations (FND) / Organizations
module, FormalOrganizations ontology: 4 concepts (`employee`, `employer`,
`employment`, `group`), one `.md` file per class defined in the module,
plus root `index.md` and `log.md`.

**Module choice.** Organizations beat Parties (both 6 `owl:Class` blocks):
16 property definitions vs 6, and the Employee ↔ Employer ↔ Employment
restrictions form a tight interlinked cluster, so the bundle actually
demonstrates the graph. Both files also carry 2 restriction-only blocks
for classes defined elsewhere (OMG Commons `Organization` and `Agent`);
those are **not** emitted as concepts — they have no label or definition
here — and are recorded in the bundle `log.md` instead.

**Trust.** No human steward has verified this bundle; trust tier is
machine-confirmed via `process:owl-consistency-check` (parse +
label/definition/restriction checks, no OWL reasoner run). See
`provenance.json` for the audit trail and `validation.json` for the
validation results.

## The whole-FIBO bundles: two variants

The whole FIBO repository compiled to OKF v0.3, in two variants that
differ only in converter flags. Both are built from the same pinned
FIBO master commit `33a92cd34285` (2026-10-27, pinned as
`master-2026-12-06`), generated 2026-12-13, `stale_after` 2027-03-31
(next quarterly FIBO release).

| Variant | Converter flags | Concepts | Tiers | Pick it when |
|---|---|---|---|---|
| `bundles/fibo-all/` (recommended) | `--include-ungated` | 3,037 classes | 2,711 machine-confirmed, 326 unverified, 40 deprecated | Default choice: every FIBO class, with trust tiers marking the under-annotated residue |
| `bundles/fibo-all-complete/` | `--include-ungated --include-properties` | 4,245 (3,037 classes + 1,208 properties under `properties/`) | 3,659 machine-confirmed, 586 unverified, 58 deprecated | You need property domain/range/subproperty/inverse answers, not just classes |
| *(not shipped)* verified-only | *(defaults, flags off)* | 2,098 classes | all machine-confirmed | You want only gate-passing classes; rebuild it yourself (below) — 940 classes and whole areas (Loan, Borrower, Party, …) are absent |

**What "full" means.** These bundles cover all FIBO classes (3,037 of
3,038; see below) and, in `fibo-all-complete`, all properties.
Reference-data individuals (~12,031 named individuals such as currency
and country codes) are **not** included. They are planned as a separate
reference-tier companion bundle in
[spomytkin/fibo-okf](https://github.com/spomytkin/fibo-okf) — the FIBO
fork that also holds the older OKF 0.2 full conversion (a historical
artifact, superseded by these v0.3 bundles) — generated from the same
FIBO pin with the same provenance, so this repository stays the lean
canonical home. The root `index.md` is a pointer declaring
`okf_version: "0.3"` for registries; the bundles live under `bundles/`.
Bundles are regenerated on quarterly FIBO Production releases, with
`stale_after` bumped and validation re-run in CI.

**Coverage, honestly.** Restrictions render structurally (no opaque
blank-node IDs), and emission is per class, not per ontology: the
tiered variants hold 3,037 of FIBO's 3,038 classes — the one missing
class (`WeightedAverageLifeAtIssue`) is defined outside its home
namespace and excluded by the compiler's own-namespace rule, documented
in each bundle's `index.md`. Classes only in `fibo-all`: no
reference-data individuals, and properties are folded into class files
(restrictions, typed relation fields) rather than emitted as concepts;
`fibo-all-complete` adds them as concepts with typed
`x-fibo-domain`/`-range`/`-subproperty-of`/`-inverse-of` fields.
`owl:imports` are recorded per concept as `x-fibo-imports`, not
resolved. Counts from these bundles are counts *of the bundle*, not of
FIBO.

**Trust tiers and the citation duty.** No human steward has verified
these bundles. Machine-confirmed concepts passed the compiler's OWL
consistency checks (parse + label/definition/restriction checks, no OWL
reasoner run; `process:owl-consistency-check`). Unverified concepts
failed a gate check — missing definition (326 classes) or missing label
(40, exactly the deprecated classes) — and record their reasons in
`x-fibo-gate`; a synthesized description is marked as such and is not
FIBO text. If an answer rests on an unverified concept, say so: cite
the tier instead of presenting the content as established FIBO meaning.
Deprecated concepts carry `status: deprecated` and are counted in the
tiers above.

**Index collision fix.** FND defines a class literally named `Index`,
which maps to `index.md` — the bundle manifest filename. The compiler
reserves `index`/`log` and emits `index-concept.md`/`log-concept.md`,
so no concept is overwritten by the manifest.

**Validation.** Both variants, verified 2026-12-13 on the committed
tree (details in each bundle's `validation.json`): upstream
`validate.py --strict` 0 errors / 0 warnings / 0 info (3,039 and 4,247
files checked), runtime `conformance` clean, `trust` counts as in the
table with 0 stale, `lint-links` only info-level orphans (65 in
`fibo-all`; 1,273 in `fibo-all-complete`, mostly property concepts,
which link via typed fields only). CI re-validates every bundle under
`bundles/` on each push and PR.

**Tested with agents.** In a 29-question grounded test on the earlier
1,370-concept gated build, agents using the runtime skill answered
every question correctly, declaring the bundle boundary where coverage
ended. The tiered build was then validated head-to-head: 19/19 correct
on regression, boundary, filler-identity, and trust-probe questions
(boundary questions 7/7 full correct; agents cited the unverified tier
unprompted), and 10/10 on the complete variant including property
domain/range questions. Full story:
[Testing on FIBO](https://github.com/spomytkin/OKF-Runtime/blob/main/docs/TESTING-ON-FIBO.md)
in the runtime repo.

**Rebuild.** Full-FIBO builds are staged: one compiler run per ontology
(296), then a merge with the domain/module-prefix slug-collision rule
(40 renames in `fibo-all`, 75 in `fibo-all-complete`, all recorded in
each bundle's `log.md`/`provenance.json`). The converter's
[user guide](https://github.com/spomytkin/fibo-okf-converter/blob/main/docs/USAGE.md#build-all-of-fibo)
documents the staged build and the three flag combinations in the
table above, including the verified-only default build. Rebuilds are
deterministic for a pinned FIBO revision and flags.

## Consuming agent: use the pinned bundle + runtime skill

Clone recursively so the runtime submodule comes along:

```bash
git clone --recursive https://github.com/spomytkin/fibo-okf-bundle.git
cd fibo-okf-bundle
```

The runtime skill is the submodule at `skills/okf-runtime/` — the
canonical portable skill from the runtime repo, pinned to the v0.3
branch head above. Its `SKILL.md` is the skill; the runtime code lives
in the same submodule. Run it from inside the submodule:

```bash
cd skills/okf-runtime
python3 -B -m okf_runtime.cli --root ../../bundles/fibo-fnd-organizations bundle-info
python3 -B -m okf_runtime.cli --root ../../bundles/fibo-fnd-organizations conformance
python3 -B -m okf_runtime.cli --root ../../bundles/fibo-fnd-organizations trust
python3 -B -m okf_runtime.cli --root ../../bundles/fibo-fnd-organizations lint-links
python3 -B -m okf_runtime.cli --root ../../bundles/fibo-fnd-organizations graph employee --depth 2
```

Expected (2026-11-29 build): `okf_version 0.3`, `conformant: true`,
trust 4 machine-confirmed / 0 stale, `lint-links` clean. Full results
are also committed in the bundle as `validation.json`.

Validate with the official validator (upstream skill, copied in-repo):

```bash
python3 skills/okf-generate/scripts/validate.py bundles/fibo-fnd-organizations
# 2026-11-29: 6 files, 0 errors, 0 warnings, 0 info — conformant.
```

## Producer: rebuild the bundle (converter repo)

Bundles are built in the converter repo and synced here; the build script
is the repeatable producer flow:

```bash
# in spomytkin/fibo-okf-converter:
python3 scripts/build_bundle.py --fibo-dir <fibo-at-pin> \
  --module Organizations --release master-2026-12-06 \
  --release-commit 33a92cd34285d532c158da97bb42add089f135d3 \
  --stale-after 2027-03-31 \
  --out bundles/fibo-fnd-organizations \
  --runtime <okf-runtime-checkout> \
  --sync-to <this-repo>/bundles
```

The build runs the compiler, the upstream validator, the OKF Runtime,
and `okf-schema` when installed, and writes `provenance.json` and
`validation.json` into the bundle. Commit the synced bundle here with
the submodule pointer updates when they change. Never hand-edit a
generated bundle to fix meaning — fix the compiler or the mapping, then
regenerate.

## What is still open

- **Which FIBO release to pin for real.** All three bundles now share
  the `master-2026-12-06` pin (`33a92cd3`); regenerate all of them on
  the next quarterly FIBO Production release (`stale_after`
  2027-03-31).
- **Converter defaults.** The shipped whole-FIBO variants use
  `--include-ungated` (and `--include-properties` for the complete
  variant); whether those flags become converter defaults is still
  open. SHACL validation (`pyshacl`) and a human steward verification
  step are also still open.
- **Mapping state:** recorded per concept as `x-fibo-mapping-state:
  exact` (all four classes map exactly). The design's other states
  (`close` / `extension` / `unmapped` / `rejected`) are unused so far.
- **Prior art, not rewritten:** the fork
  [spomytkin/fibo-okf](https://github.com/spomytkin/fibo-okf) holds the
  earlier `owl2okf` converter (OKF 0.2) and a full 2026-07-01 all-FIBO
  bundle. The converter repo's `fibo-okf-compiler` is the newer
  Organizations-focused implementation emitting OKF 0.3; its provenance
  recording follows the `owl2okf` pattern.

## License

The original work in this repository — including the generated bundle
content and documentation — is licensed under the MIT License; see
[LICENSE](LICENSE). This matches the `license: "MIT"` declaration in the
bundle metadata.

The vendored upstream skills in `skills/okf-generate/` and
`skills/okf-consume/` are licensed under the Apache License, Version 2.0.
They were copied verbatim and are unmodified; see [NOTICE](NOTICE) for
attribution and provenance and [LICENSE-APACHE](LICENSE-APACHE) for the full
license text. The `skills/okf-runtime/` git submodule is a separate
repository and remains governed by its own MIT License.

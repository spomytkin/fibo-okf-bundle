# FIBO → OKF Bundle Repo

One FIBO slice compiled to an Open Knowledge Format (OKF) v0.3 bundle,
with the skills needed to reproduce and consume it.

- **Conversion** — the compiler lives in the converter repo:
  https://github.com/spomytkin/fibo-okf-converter
  (`converter/fibo_to_okf.py`, design in `docs/CONVERSION-DESIGN.md`).
- **OKF Runtime skill** — `skills/okf-runtime/`, the in-repo skill for
  consuming the bundle with OKF Runtime.
- **This repo** — the converted bundle plus the skills, assembled so the
  whole pipeline runs from one directory.

No converter code lives here: the compiler is `fibo_to_okf.py` in the
converter repo (stdlib + rdflib, `fibo-okf-compiler/0.1.0`). Generated
output is never hand-edited to fix meaning — fix the compiler or the
mapping, then regenerate.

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

**Pinned versions**

| Item | Pin |
|---|---|
| OKF spec / upstream skills | v0.3, upstream `open-knowledge-format/open-knowledge-format` commit `527e81a` (`okf-generate` / `okf-consume` 0.1.0) |
| FIBO release | `2026Q3`, tag `master_2026Q3`, commit `2d73435a4419b66b7c9f44cb9763e35fe8ac7890` |
| FIBO source | FIBO repo https://github.com/edmcouncil/fibo at tag `master_2026Q3`; module files `FND/Organizations/FormalOrganizations.rdf` + `MetadataFNDOrganizations.rdf` (172 triples) |
| OKF Runtime | v0.3.0 consumer work — branch `codex/okf-v0.3-consumer`, PR #7 (unmerged) in https://github.com/spomytkin/OKF-Runtime, at commit `f38d168`; not a release |
| Compiler | `fibo-okf-compiler/0.1.0` |
| `stale_after` | `2026-12-31` — **assumption:** FIBO publishes Production releases at quarter-end, so the next release after 2026Q3 lands at the end of 2026Q4. Re-run the compiler when it ships. |

## How to run the end-to-end pipeline

Prerequisites: Python 3.12, PyYAML, and `pip install rdflib okf-schema`
(verified with `rdflib` 7.6.0, `okf-schema` 0.19.0). The runtime itself
is zero-dependency. Clone FIBO at the pinned tag `master_2026Q3`
(https://github.com/edmcouncil/fibo).

### 1. Convert (re-run the compiler)

```bash
# With FIBO cloned at the pinned tag master_2026Q3, run the compiler
# from the converter repo (https://github.com/spomytkin/fibo-okf-converter):
python3 <converter-repo>/converter/fibo_to_okf.py \
  --fibo-dir <fibo-checkout> \
  --module Organizations \
  --out bundles/fibo-fnd-organizations \
  --release 2026Q3 \
  --release-commit 2d73435a4419b66b7c9f44cb9763e35fe8ac7890 \
  --stale-after 2026-12-31 --compiler-version 0.1.0
```

The compiler records `owl:imports` as `x-fibo-imports` without resolving
them — it never walks the whole FIBO tree — and records the OWL
consistency check it actually ran (RDF/XML parses; every emitted class
has a label and a definition; every restriction has `owl:onProperty`;
every subclass IRI is absolute). No OWL reasoner and no SHACL validation
were run; no human steward has verified the output, so trust tier is
`machine-confirmed`, not `human-reviewed`.

### 2. Validate (official validator)

```bash
python3 skills/okf-generate/scripts/validate.py bundles/fibo-fnd-organizations
# 2026-11-28: 6 files, 0 errors, 0 warnings, 4 info — conformant.
# The 4 info notes (I203) are that `fibo_release` and per-concept
# `okf_version` lack the `x-` prefix; both are intentional per the
# conversion design / task spec.
```

### 3. Consume (OKF Runtime, v0.3 consumer build)

```bash
R="python3 skills/okf-runtime/scripts/okf_run.py --runtime musework \
   --bundle bundles/fibo-fnd-organizations --cache-dir /tmp/okf-cache-fibo"
$R bundle-info     # okf_version 0.3, license MIT, fibo_release 2026Q3
$R conformance    # conformant: true, 0 errors, 0 warnings
$R trust          # 4 concepts, all machine-confirmed, all stable, 0 stale
$R lint-links     # [] — no broken links, no orphans reported
$R catalog --short
$R graph employee --depth 2   # 3 nodes, 12 edges (employment cluster)
$R verify-sources # checked 0 — sources are external FIBO IRIs, not files
```

`skills/okf-runtime/config.yaml` holds the two OKF Runtime checkout
paths (`runtime_main`, `runtime_musework`); point them at your own
checkouts of https://github.com/spomytkin/OKF-Runtime — `main` for the
released v0.2 runtime, and the `codex/okf-v0.3-consumer` branch (PR #7)
for v0.3. `--cache-dir` keeps the bundle pristine (the v0.2 main CLI has
no such flag; this bundle is v0.3, so use `--runtime musework`).

### 4. Validate (okf-schema, optional third check)

```bash
okf-schema validate --path bundles/fibo-fnd-organizations
# 2026-11-28: exit 0, "Bundle is conformant (4 warning(s))".
# All 4 warnings are W7 style nits (block-style YAML lists; okf-schema
# prefers inline). Block style is valid OKF, so this was left as-is;
# do not run `okf-schema lint` on the bundle without checking what it
# rewrites first.
```

Full commands and outputs: [VERIFICATION.md](VERIFICATION.md).

## Layout

```
fibo-okf-bundle/
├── README.md
├── VERIFICATION.md              # verification log (commands + output)
├── skills/
│   ├── okf-generate/            # upstream skill 0.1.0, copied verbatim
│   ├── okf-consume/             # upstream skill 0.1.0, copied verbatim
│   └── okf-runtime/             # OKF Runtime skill (SKILL.md, skill.yaml,
│                                #   config.yaml, scripts/okf_run.py)
└── bundles/
    └── fibo-fnd-organizations/  # the converted bundle (4 concepts)
        ├── index.md  log.md
        ├── employee.md  employer.md  employment.md  group.md
```

The `skills/okf-generate` and `skills/okf-consume` folders are verbatim
copies from the upstream clone at commit `527e81a` (via the converter
repo); do not edit them in place — upstream changes go through re-copy.
The plugin manifests (`.claude-plugin/`, `.codex-plugin/`) stay in the
converter repo, not here.

## What is still open

- **Which FIBO release to pin for real.** `2026Q3` is the latest tagged
  quarterly release; the next release (2026Q4) will
  make this bundle stale on 2026-12-31 by design.
- **Whether to expand beyond one module** — e.g. the rest of FND, or a
  demoable domain such as LOAN or SEC — and whether to add SHACL
  validation (`pyshacl`) and a human steward verification step.
- **Mapping state:** recorded per concept as `x-fibo-mapping-state:
  exact` (all four classes map exactly). The design's other states
  (`close` / `extension` / `unmapped` / `rejected`) are unused so far.

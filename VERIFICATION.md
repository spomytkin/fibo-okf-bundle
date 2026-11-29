# Verification log — 2026-11-28

End-to-end verification of the FIBO→OKF bundle in this repo. All commands
run from the repo root
`~/workspace/goals/grow-okf-runtime-adoption/fibo-okf-bundle` unless stated
otherwise. Environment: Python 3.12.3, PyYAML 6.0.1; scratch venv
`../hidden_files/venv-fibo-okf` with rdflib 7.6.0 and okf-schema 0.19.0
(both `pip install`ed cleanly).

Pinned inputs: FIBO `2026Q3`, tag `master_2026Q3`, commit
`2d73435a4419b66b7c9f44cb9763e35fe8ac7890`, via git worktree
`../hidden_files/fibo-2026q3` (detached HEAD at that commit; the main FIBO
clone checkout is untouched, still at `33a92cd34`, clean). Upstream OKF
commit `527e81a`. Runtime musework clone at `f38d168`.

## 1. Conversion

```bash
../hidden_files/venv-fibo-okf/bin/python \
  ../fibo-okf-converter/converter/fibo_to_okf.py \
  --fibo-dir ../hidden_files/fibo-2026q3 --module Organizations \
  --out bundles/fibo-fnd-organizations --release 2026Q3 \
  --release-commit 2d73435a4419b66b7c9f44cb9763e35fe8ac7890 \
  --stale-after 2026-12-31 --compiler-version 0.1.0
```

Output (exit 0):

```
fibo_to_okf.py: parsed 2 file(s), 172 triples
fibo_to_okf.py: emitted 4 concepts to bundles/fibo-fnd-organizations
fibo_to_okf.py: skipped 2 external restriction-only class(es)
fibo_to_okf.py: OWL consistency check passed (4 classes)
```

Module choice: Organizations over Parties — 16 property definitions vs 6,
same 6 `owl:Class` blocks; the Employee/Employer/Employment restrictions
form an interlinked cluster. Emitted: `employee.md`, `employer.md`,
`employment.md`, `group.md`. Skipped (defined in OMG Commons, not this
module; restriction-only blocks, no label/definition): `Organization`,
`Agent`.

## 2. Upstream validate.py (official producer-side validator)

```bash
python3 skills/okf-generate/scripts/validate.py bundles/fibo-fnd-organizations
# exit 0
# 6 files checked: 0 errors, 0 warnings, 4 info. The bundle is conformant.
```

The 4 info findings are all `I203` (one per concept file): extension keys
without the `x-` prefix — `fibo_release`, `okf_version`. Both are
intentional: `fibo_release` is the design doc's own spelling (§2) and
per-concept `okf_version: "0.3"` was specified for the converter output.

## 3. OKF Runtime, musework clone (via the copied skill helper)

```bash
R="python3 skills/okf-runtime/scripts/okf_run.py --runtime musework \
   --bundle bundles/fibo-fnd-organizations --cache-dir /tmp/okf-cache-fibo"
```

| Command | Result (exit 0 throughout) |
|---|---|
| `$R bundle-info` | `okf_version 0.3`, title `FIBO FND Organizations (FormalOrganizations)`, `license MIT`, `fibo_release 2026Q3`, `x-fibo-release-tag master_2026Q3`, `x-fibo-release-commit 2d73435a…`, `stale_after 2026-12-31` |
| `$R conformance` | `conformant: true`, `errors: []`, `warnings: []` |
| `$R trust` | `concept_count 4`, `okf_version 0.3`, `stale_count 0`, tiers `machine-confirmed 4`, status `stable 4` |
| `$R lint-links` | `[]` — no errors, warnings, or info items |
| `$R catalog --short` | 4 records: `employee`, `employer`, `employment`, `group`, all `type: Ontology Class`, `okf_version 0.3` |
| `$R graph employee --depth 2` | 3 nodes (`employee`, `employer`, `employment`), 12 edges, all `via: body`. `group` correctly isolated (its only relations point at OMG Commons classes outside the bundle). |
| `$R verify-sources` | `checked 0, missing 0, mismatched 0, problems []` — every `sources[].resource` is an external FIBO IRI (a URL), not an in-bundle file, so there is nothing to check. |

The helper printed the resolved command to stderr in each case
(`python3 -B -m okf_runtime.cli --root bundles/fibo-fnd-organizations
--cache-dir /tmp/okf-cache-fibo --format json <command>`,
`PYTHONPATH=.../hidden_files/okf-runtime-musework`).

## 4. okf-consume scan.py

```bash
python3 skills/okf-consume/scripts/scan.py bundles/fibo-fnd-organizations
# exit 0 — "4 concepts, okf_version 0.3 ... Trust: human-reviewed 0,
# machine-confirmed 4, unverified 0. Stale 0, deprecated 0, draft 0,
# not current 0." Each concept "machine-confirmed, stable, fresh until
# 2026-12-31".
python3 skills/okf-consume/scripts/scan.py bundles/fibo-fnd-organizations --stale --unverified
# exit 0 — "Showing 0 concepts that match the filters."
```

## 5. okf-schema 0.19.0 (pip-installed in the scratch venv)

```bash
../hidden_files/venv-fibo-okf/bin/okf-schema validate --path bundles/fibo-fnd-organizations
# exit 0 — "Bundle is conformant (4 warning(s))."
../hidden_files/venv-fibo-okf/bin/okf-schema stats --path bundles/fibo-fnd-organizations
# 6 files · 4 concepts · 1 type · 13,700 bytes; 10 links; Health: 100% — all clear
../hidden_files/venv-fibo-okf/bin/okf-schema list --path bundles/fibo-fnd-organizations
# 4 concepts listed (employee, employer, employment, group)
```

The 4 warnings are all `W7`, one per concept file: "has block-style lists
in frontmatter. Use inline notation (e.g. 'tags: [a, b]') to keep
frontmatter compact. Run 'okf-schema lint --path <bundle>' to auto-fix."
Block-style lists are valid OKF (validate.py: 0 warnings), so the bundle
was left as-is. Note: the first attempt passed the bundle path
positionally and failed with exit 2 (`Missing option '--path'`); the
correct form is `--path <bundle>`.

One of my own commands was mistyped, not a tool failure:
`okf-schema trust --path ... --concept employee` → exit 2, no such option
`--concept` (usage: `trust [OPTIONS] CONCEPT_PATH`).

## 6. What was NOT run

- Full runtime test suites were **not** re-run (already verified in part 2:
  main 9/9, musework 59/59).
- No OWL reasoner consistency check and no SHACL validation (`pyshacl`
  not installed). The `verified: process:owl-consistency-check` entry
  covers only what the converter actually checked (parse + label /
  definition / restriction / IRI checks — see §1 and the converter
  docstring).
- No human steward verification exists, by design: no steward confirmed
  this output.
- No runtime or upstream-validator bugs were found; nothing was fixed.
  Nothing was published or pushed.

## 2026-11-29 — restructure to the submodule model + 0.3 rebuild

**What changed and why.** The repo was reworked to the final arrangement
Sergey approved: generated bundles + provenance + validation results +
the pinned runtime skill; no converter submodule (a consuming agent does
not need the converter or a FIBO checkout to read a prebuilt bundle —
those stay in the converter repo). The canonical converter is the new
`fibo-okf-compiler` in spomytkin/fibo-okf-converter (0.2.0), not `owl2okf`
in the spomytkin/fibo-okf fork (OKF 0.2, not rewritten).

**Converter 0.2.0** (converter repo, commits `74a8f5e`, `00e0191`,
`849f940`): per-concept `okf_version` removed and `fibo_release`
renamed to `x-fibo-release` — upstream `validate.py` now reports 0
errors / 0 warnings / 0 info (was 4 infos). `provenance.json` added per
bundle (source repo URL + actual git revision, per-file SHA-256,
compiler version + script digest, dependency versions). Module strings
generalized from `--domain`/`--module`. `scripts/build_bundle.py` is the
repeatable producer build (compiler + validator + runtime + okf-schema,
`validation.json` in-bundle). `tests/test_fibo_to_okf.py`: 7 tests,
0 failures.

**Bundle regenerated** with the 0.2.0 compiler from FIBO 2026Q3
(`master_2026Q3`, `2d73435a4419b66b7c9f44cb9763e35fe8ac7890`):
4 concepts, `validate.py` 0/0/0, runtime `conformance: true`, trust 4
machine-confirmed / 0 stale, `lint-links` clean, `okf-schema`
conformant (4 W7 block-style-list warnings, valid OKF, left as-is).
`provenance.json` and `validation.json` are committed in the bundle.

**Runtime skill as a submodule.** `skills/okf-runtime/` (the local
hand-copied skill: SKILL.md, skill.yaml, config.yaml, scripts/okf_run.py)
was replaced by a git submodule of spomytkin/OKF-Runtime pinned to the
`codex/okf-v0.3-consumer` head `3988729` (PR #7 + PR #8 merged). The
runtime repo's root `SKILL.md` is the canonical portable skill; the
runtime code lives in the same submodule. `skills/okf-generate` and
`skills/okf-consume` stay verbatim upstream copies.

**Fresh-clone verification (2026-11-29).** `git clone --recursive`
of the restructured repo into /tmp, then from the fresh clone:
submodule `skills/okf-runtime` present at `3988729`; upstream
`validate.py` on the bundle: 6 files, 0 errors / 0 warnings / 0 info,
conformant; runtime (from the submodule) `bundle-info` reads the bundle,
`conformance: true`, trust 4 stable / 0 stale, `lint-links` clean,
`graph employee --depth 2` returns the employment-cluster edges;
`okf-schema` conformant (4 W7 block-style-list warnings, valid OKF,
left as-is). All checks pass from a fresh recursive clone.

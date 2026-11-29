# okf-runtime skill

Local reusable skill for working with OKF (Open Knowledge Format) bundles
using the OKF Runtime. It wraps the runtime's own CLI (never the runtime's
code) and documents the v0.2-vs-v0.3 behaviour that changes the answers.

## Files

- `SKILL.md` — command reference, trust/freshness/attestation vocabulary
  (v0.3 spec terms), v0.2-vs-v0.3 differences, workflows.
- `skill.yaml` — skill metadata (`name: okf-runtime`, `include_in_prompt: false`).
- `config.yaml` — the two OKF Runtime checkout paths (`runtime_main`,
  `runtime_musework`). Point them at your own checkouts of
  https://github.com/spomytkin/OKF-Runtime. No bundle path is stored
  anywhere in this skill.
- `scripts/okf_run.py` — stdlib-only helper: resolves `--runtime
  main|musework|<path>` and `--bundle <dir>`, then forwards the command to
  `python3 -B -m okf_runtime.cli` in that checkout. Exit code is the CLI's.

## Runtime checkouts verified

| Clone | Path | Branch / commit | Version | Tests |
|---|---|---|---|---|
| main (released) | OKF Runtime checkout, `main` | main at `3ab082c` | 0.2 | 9/9 (`python3 -B -m unittest discover -s tests`, 0.099 s) |
| musework (v0.3 consumer work, PR #7, unmerged) | OKF Runtime checkout, `codex/okf-v0.3-consumer` | musework at `f38d168` | 0.3.0 | 59/59 (`python3 -B -m unittest discover -s tests`, 8.566 s) |

Test suites re-run 2026-11-28 for this skill; both green. Do not modify
either checkout's code from this skill.

## Command verification (2026-11-28)

Commands were run through the runtime CLI against copies of the fixtures in
`/tmp/okf-verify/` (copies, so the main clone's `<bundle>/.cache` writes did
not touch the checkouts). Summary per command:

### Main clone (v0.2) vs `tests/fixtures/samples` (28 md files)

| Command | Outcome | Summary |
|---|---|---|
| `discover` | works | 6 roots; top root 28 md files |
| `catalog --short` | works | 25 records (README appears with `type: null`) |
| `query type="BigQuery Table" tags=posts` | works | 4 matches: `post_links`, `posts_answers`, `posts_questions`, `votes` |
| `query trust_tier=human-reviewed` | works | 18 (v0.2 rule counts all verified events) |
| `show bundles/stackoverflow/tables/posts_questions` | works | `BigQuery Table`, human-reviewed, stable; `--body` returns 59 chars |
| `graph … --depth 2` | works | 4 nodes, 6 edges |
| `trust` | works | 25 concepts, okf_version 0.2, tiers 18 human-reviewed / 7 unverified, status 23 stable / 1 draft / 1 deprecated, stale_count 1 |
| `lint-links` | works | 15 items: 4 error/parse (README files, no frontmatter/type — intentional fixtures), 1 warning/broken_link (`edge-cases/broken-link` → `missing.md`), 10 info/orphan |
| `compose posts_questions --depth 2` | works | 4 files copied, `boundary_links` empty |
| `conformance` | not available | exit 2, `invalid choice` — no conformance command on v0.2 main (expected) |
| `bundle-info` | not available | exit 2, `invalid choice` (expected) |

### Musework clone (v0.3) vs `tests/fixtures/v03-bundle` (43 md files)

| Command | Outcome | Summary |
|---|---|---|
| `discover` | works | 3 roots; top root 43 md files |
| `catalog --short` | works | 38 records |
| `query type=Concept` | works | 32 matches |
| `query trust_tier=human-reviewed` | works | 10 |
| `show concepts/trust-after` / `trust-before` | works | `trust-after` human-reviewed; `trust-before` unverified (verification predates `generated.at` — the only-current-verifications rule) |
| `graph concepts/links --depth 1` | works | 2 nodes, 3 edges |
| `graph concepts/deprecated` | works | 2 nodes, 1 edge (`superseded_by` edge) |
| `trust` | works | 38 concepts, okf_version 0.3, tiers 10 human-reviewed / 4 machine-confirmed / 24 unverified, status 36 stable / 1 deprecated / 1 archived, stale_count 2 |
| `lint-links` | works | 47 items, mostly info/orphan (expected: the fixture is unlinked minimal cases by design) |
| `compose concepts/links --depth 1` | works | copies `links.md`, `target.md` |
| `compose concepts/deprecated --depth 1` | works | copies `deprecated.md` and `replacement.md` (follows `superseded_by`) |
| `conformance` | works | `conformant: false` — 2 errors, both deliberate fixture cases (`log.md` and `sub/index.md` carry frontmatter, violating §8/§9); 7 warnings (custom YAML tag, missing `by`/`at`/`resource` keys, malformed `stale_after`, malformed `generated.at`) |
| `bundle-info` | works | okf_version 0.3, license `LICENSE.md` + `license_path`, unknown key `x-acme-owner: acme` preserved |
| `verify-sources` | works | checked 9, missing 2, mismatched 0; missing are deliberate fixtures (`TARGET.md` case-sensitivity; `shared.md` file-relative from `concepts/`); plus one `out_of_root` (`../../outside.md`) |
| `computations` | works | 6 computations: `comp-file`, `comp-inline`, `comp-bad-params` → `attested`; `comp-no-attester` → `not attested`; `comp-indented`, `comp-no-runtime` → `not attestable` |

## Open questions / decisions needed

- **Attestation display.** The musework runtime outputs `attested` only when
  `runtime`, `attester`, and a resolvable computation source are all present.
  The original brief for that item reportedly said "never output attested";
  Sergey has not yet confirmed which reading is intended. The skill reports
  the value as computed and flags the question; it does not reinterpret it.
- **Recency of the v0.3 work.** The musework clone is unmerged PR #7 work.
  If it lands or changes, re-verify the commit hash and test count here
  before relying on the numbers above.
- **No bundle is bundled with this skill.** Every run needs an explicit
  `--bundle`; the runtime's own fixtures are the only verified corpora so
  far. Real-world bundles (e.g. via BundleDex) have not been run through
  this skill yet.

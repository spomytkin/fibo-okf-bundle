# OKF Runtime

## Run it

- Run the helper at `~/workspace/custom-skills/okf-runtime/scripts/okf_run.py` with `python3` and no extra dependencies. It only resolves which runtime checkout to use and forwards everything else to that checkout's own CLI; it never edits runtime code.

- Pass `--bundle <dir>` on every run (required; no bundle path is hard-coded) and `--runtime main | musework | <checkout-path>` to pick the runtime (default `main`). The `main` / `musework` paths come from `config.yaml` next to the skill; edit them there if the clones move.

- Pass `--format json | yaml` when you want YAML output instead of the default JSON. JSON is the default and stays parseable: the helper prints the resolved command to stderr, never stdout.

- Pass `--cache-dir <dir>` only with `--runtime musework`. The v0.2 main CLI has no such flag and rejects it (exit 2). On main the disposable cache lands in `<bundle>/.cache` (`manifest.json`, `metadata.json`, `links.json`, `reverse_links.json`); it is safe to delete, and it rebuilds when markdown files are newer than the cache. To keep a bundle pristine on main, copy it to a scratch directory first and run against the copy.

- Prefer the module form over a bare `okf` on PATH: several unrelated projects ship a binary named `okf`. The helper always uses `python3 -B -m okf_runtime.cli` with `PYTHONPATH` set to the chosen checkout, so there is no ambiguity. The direct form, from inside a checkout, is `python3 -B -m okf_runtime.cli --root <bundle-dir> <command>` (use `-B` to avoid writing `.pyc` files into the checkout).

- Read the command's stdout before you report success, and treat a nonzero exit as a failed run. Exit 2 is an argument error (unknown command or flag); anything else, report the stderr text.

- Do not fix runtime bugs. If a command fails, report the failure and the error text instead of working around it silently. Do not modify either runtime clone's code; do not publish or push anything from this skill.

## Pick the runtime: main (v0.2) vs musework (v0.3)

- Check the bundle's declared version first: read the root `index.md` frontmatter `okf_version`, or run `bundle-info` (musework only). A bundle with `okf_version: "0.3"` needs the musework clone; `"0.2"` or no version at all is a legacy bundle and main is the released code for it.

- Use `--runtime main` for v0.2 bundles and for anything that must match the released runtime: `~/workspace/goals/grow-okf-runtime-adoption/hidden_files/okf-runtime`, main branch at `3ab082c`, version 0.2, 9 tests green.

- Use `--runtime musework` for v0.3 bundles and for conformance, bundle-info, verify-sources, and computations: `~/workspace/goals/grow-okf-runtime-adoption/hidden_files/okf-runtime-musework`, branch `musework` at `f38d168`, version 0.3.0, 59 tests green. This is unmerged consumer work (PR #7 to `codex/okf-v0.3-consumer`), not a release — say so when you report results from it.

- The v0.3-only commands do not exist on main: `conformance`, `bundle-info`, `verify-sources`, `computations`. Running one with `--runtime main` exits 2 with `invalid choice: 'conformance' (choose from 'discover', 'catalog', 'query', 'show', 'links', 'backlinks', 'graph', 'compose', 'trust', 'lint-links')`. That is expected, not a bug: switch to `--runtime musework`.

## Commands

All commands take `--root <bundle-dir>` (the helper's `--bundle`) before the command, and `--format json|yaml` before it. Examples below use the helper; the direct module form is the same minus the helper flags.

### `discover`

- List every bundle root found under the root, with its markdown file count.
- `python3 okf_run.py --runtime main --bundle <dir> discover`
- Verified on the v0.2 sample bundle: 6 roots, 28 markdown files at the top root. Verified on the v0.3 test bundle: 3 roots, 43 markdown files at the top root.

### `catalog`

- Return one parsed-frontmatter record per non-reserved document. A record carries `id`, `path`, `metadata` (the frontmatter), `trust_tier`, `status`, `is_stale`, `errors`, and on musework also `is_current` (`status == "stable"`) and `warnings`.
- `python3 okf_run.py --runtime main --bundle <dir> catalog --short` — short form lists only `id`, `path`, `type`, `title` (plus `okf_version`); use it to save tokens. `--verbose` adds forward links and backlinks to each record.
- Verified: v0.2 samples give 25 records (28 files minus reserved files; `README` appears with `type: null`). v0.3 test bundle gives 38 records.
- A file with no frontmatter or no `type` is a non-concept on v0.3 (excluded from catalog/query/trust/graph) but keeps the v0.2 "type required" error and stays a concept on legacy bundles.

### `query`

- Filter concepts without loading markdown bodies. Filters are exact `key=value`; for list fields such as `tags`, a record matches when the list contains the value.
- `python3 okf_run.py --runtime main --bundle <dir> query 'type=BigQuery Table' tags=posts`
- Verified on the v0.2 samples: that query returns exactly 4 records (`post_links`, `posts_answers`, `posts_questions`, `votes`).
- Derived filters: `trust_tier=unverified|machine-confirmed|human-reviewed`, `status=draft|stable|deprecated`, `stale=true|false`. On musework you can also filter a list of mappings by a sibling key, e.g. `query "relations[kind=depends_on].target=target.md"`.
- A scalar `tags` value is ONE tag, never split on commas: `tags: legacy, posts` is the single tag `legacy, posts` and does not match `tags=posts`. Use a YAML list for multiple tags.
- An empty result is a valid result (exit 0, `[]`), not an error: it means no concept matched.

### `show`

- Return one concept record by concept ID (the path without `.md`, e.g. `bundles/stackoverflow/tables/posts_questions`). Add `--body` to include the full markdown body.
- `python3 okf_run.py --runtime main --bundle <dir> show bundles/stackoverflow/tables/posts_questions`
- Verified: type `BigQuery Table`, title `Stack Overflow Posts Questions`, trust `human-reviewed`, status `stable`. An unknown ID returns an error: check the ID with `catalog --short` first.

### `links` and `backlinks`

- `links [concept_id]` returns forward markdown links (link text, raw target, resolved path, resolved concept ID when available, anchor, whether external). `backlinks [concept_id]` returns reverse links. With no ID, both return the whole index.
- Reference-style links (`[text][label]`, collapsed `[text][]`, shortcut `[text]`) are links; `[[wikilinks]]` are not. Links to assets, directories, or non-concepts are valid, not broken.

### `graph`

- Build a deterministic neighbourhood around a concept: `graph <concept_id> --depth N` returns `start`, `depth`, `nodes`, `edges`. Default depth is 1.
- `python3 okf_run.py --runtime main --bundle <dir> graph bundles/stackoverflow/tables/posts_questions --depth 2`
- Verified: v0.2 samples give 4 nodes, 6 edges at depth 2. v0.3 test bundle: `concepts/links` at depth 1 gives 2 nodes, 3 edges; `concepts/deprecated` gives 2 nodes, 1 edge (the `superseded_by` edge).
- On musework only: `--resolve-resources` opts in to edges when a frontmatter string exactly matches another concept's `resource` value (duplicate `resource` values are reported as warnings and produce no edges). `--path-edges` / `--no-path-edges` includes or excludes path-field edges (`resource`, `sources[].resource`, `computation`, `executor.resource`, `attester.resource`, `superseded_by`); path edges default ON for v0.3 bundles and OFF for v0.2/unversioned bundles. `--via <key-path>` (repeatable) filters traversal edges by source key path; body links use `via=body`.

### `trust`

- With no argument, summarise the whole bundle: `{concept_count, okf_version, stale_count, trust_tiers, status}`. With a concept ID, return that concept's full trust surface.
- `python3 okf_run.py --runtime main --bundle <dir> trust`
- Verified on the v0.2 samples: 25 concepts, `okf_version 0.2`, tiers 18 `human-reviewed` / 7 `unverified`, status 23 stable / 1 draft / 1 deprecated, `stale_count` 1.
- Verified on the v0.3 test bundle: 38 concepts, `okf_version 0.3`, tiers 10 `human-reviewed` / 4 `machine-confirmed` / 24 `unverified`, status 36 stable / 1 deprecated / 1 `archived`, `stale_count` 2.
- The per-concept surface (musework) includes `verified_current` and `verified_history` (see the trust rule below), `stale_after_malformed`, and `superseded_by_id` (the resolved concept ID of the `superseded_by` path field, or `null`).

### `lint-links`

- Check for broken internal links, anchor issues, parser errors, and unreachable orphan documents. Output is a flat list of `{id, level, type, message}` items; `level` is `error`, `warning`, or `info`.
- `python3 okf_run.py --runtime main --bundle <dir> lint-links`
- Verified on the v0.2 samples: 15 items — 4 `error`/`parse` (the two README files have no frontmatter and no `type`; intentional fixtures), 1 `warning`/`broken_link` (`edge-cases/broken-link` → `missing.md`), 10 `info`/`orphan`.
- Verified on the v0.3 test bundle: 47 items, mostly `info`/`orphan` — the bundle is a set of unlinked minimal cases, so orphans are expected there, not a defect.
- Read `level` before alarming anyone: `info`/`orphan` means "no concept links to this file", not "broken". Internal paths are normalised lexically and compared case-sensitively, without checking the filesystem during resolution. On v0.3 bundles lint also warns on `.md` files without frontmatter/`type` (`non_concept`), on subdirectory `index.md` / `log.md` files carrying frontmatter (`reserved_frontmatter`), and on document warnings such as malformed timestamps (`parse_warning`).

### `compose`

- Build a temporary sub-bundle around a topic or start concept, copying matched markdown files unchanged and writing `boundary.json` at the composed root describing selected files and links that point outside the composed set.
- `python3 okf_run.py --runtime main --bundle <dir> compose posts_questions --output-dir /tmp/composed --depth 2`
- Verified on the v0.2 samples: 4 files (`posts_questions.md` plus three Acme payments files) and an empty `boundary_links` list. Verified on the v0.3 test bundle: `compose concepts/links --depth 1` copies `links.md` and `target.md`; `compose concepts/deprecated --depth 1` copies `deprecated.md` and `replacement.md` (see `superseded_by` below).
- `--min-trust unverified|machine-confirmed|human-reviewed` excludes concepts below the requested derived trust tier. `--depth` defaults to 1. On musework, `--resolve-resources` and `--path-edges` / `--no-path-edges` work as in `graph`.
- `boundary.json` includes absolute local paths to the source bundle. Do not publish a composed folder as-is.

### `conformance` (musework only)

- Check the bundle against the v0.3 spec §11.1 conformance rules and report `{conformant, errors, warnings}`.
- `python3 okf_run.py --runtime musework --bundle <dir> conformance`
- On v0.3 only the two §11.1 rules apply: frontmatter blocks parse as mappings, and reserved files follow §8/§9 (a subdirectory `index.md` or any `log.md` must have no frontmatter; `log.md` date headings must be ISO 8601 `YYYY-MM-DD`). On v0.2/unversioned bundles the v0.2 "type required" error is added. A `.md` file with no frontmatter or no `type` does not break conformance on v0.3.
- Verified on the v0.3 test bundle: `conformant: false` with 2 errors — `log` and `sub/index` carry frontmatter, which the fixture deliberately violates — and 7 warnings (custom YAML tag preserved as raw text, `generated`/`verified`/`sources` entries missing required keys, malformed `stale_after`, malformed `generated.at`). A `conformant: false` on this fixture is the expected outcome, not a runtime bug; check whether the errors are the fixture's deliberate cases before reporting a bundle as broken.
- This is a consumer-side conformance check, not a full spec validator. For JSONSchema-based frontmatter validation, use `okf-schema` (https://pypi.org/project/okf-schema/); for the official producer-side validator, see `skills/okf-generate/scripts/validate.py` in the spec repo.

### `bundle-info` (musework only)

- Report the bundle-root `index.md` metadata: `okf_version`, `title`, `description`, `license`, and any other root keys. When `license` is a path rather than an SPDX expression, `license_path` gives the bundle-relative path.
- `python3 okf_run.py --runtime musework --bundle <dir> bundle-info`
- Verified on the v0.3 test bundle: `okf_version 0.3`, title `OKF v0.3 consumer test bundle`, `license LICENSE.md`, `license_path LICENSE.md`, and the unknown key `x-acme-owner: acme` preserved in the output.

### `verify-sources` (musework only)

- Check each in-bundle `sources[].resource` path and compare `x-sha256` when present. Output is `{checked, missing, mismatched, problems}`.
- `python3 okf_run.py --runtime musework --bundle <dir> verify-sources`
- Verified on the v0.3 test bundle: checked 9, missing 2, mismatched 0. The two missing are deliberate fixtures: `TARGET.md` (case-sensitivity — the file on disk is lowercase `target.md`) and `shared.md` referenced file-relative from `concepts/` (there is no `concepts/shared.md`; the root `shared.md` does not count under v0.3 file-relative resolution). A third problem is `out_of_root` (`../../outside.md`).
- On v0.3 bundles a `sources[].resource` that resolves to no file may be a scope descriptor and is not flagged missing unless it starts with `/`, `./`, or `../` or ends in a file extension. On v0.2/unversioned bundles the previous counts are kept, including the bundle-root retry for bare paths.

### `computations` (musework only)

- List Attested Computation concepts with `runtime`, validated `parameters` (`name`/`type` required, `required` defaults to `false`), `computation_source` (`file` / `inline` / `missing` per the §10.3 locator), `attestable`, and `attestation_display`.
- `python3 okf_run.py --runtime musework --bundle <dir> computations`
- Verified on the v0.3 test bundle: 6 computations — `comp-file`, `comp-inline`, `comp-bad-params` display `attested`; `comp-no-attester` displays `not attested`; `comp-indented` and `comp-no-runtime` display `not attestable`.
- `attestation_display` is `attested` only when `runtime`, `attester`, and a resolvable computation source are all present; `not attested` when the computation is attestable but has no attester; `not attestable` when the runtime is missing or the source is missing. No computation is ever run here: `attested` records only that the three are present in the bundle. This reading is still awaiting Sergey's confirmation (the original brief said "never output attested"); report the display value as the runtime computes it and flag the open question rather than reinterpreting it.

## How to report trust, freshness, and attestation (v0.3 vocabulary)

Reuse the official `okf-generate` / `okf-consume` skills' terms; do not invent new ones. The authoritative text is the v0.3 spec: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md

- **Trust tier** (`trust_tier`): `unverified`, `machine-confirmed`, or `human-reviewed`. A tier comes only from verification events, never from `generated.by` alone.
- **Only current verifications count** (v0.3 §5.3, and the single biggest v0.2-vs-v0.3 behaviour change): a `verified` event counts toward the tier only when `verified[].at >= generated.at`. An event older than the last meaningful change is history, not current trust: it is kept in `verified_history` and the tier drops. An event missing `by` or `at` is ignored, with a warning. A `generated` entry without `at` means all events are current (a documented choice in this runtime).
- **Actor IDs**: only `human:` earns `human-reviewed`. `process:`, `team:`, `<producer>/<version>` (e.g. `reference_agent/gemini-2.5-pro`), and unknown schemes are non-human and earn at most `machine-confirmed`. Verified on the v0.3 test bundle: `concepts/trust-after` (verified after `generated.at`) is `human-reviewed`; `concepts/trust-before` (verified before `generated.at`) is `unverified`; `actor-process`, `actor-team`, and `actor-producer` cases are non-human.
- **Freshness** (`is_stale`, `stale_after`): a concept is stale when now >= `stale_after`, compared as instants. An unparseable `stale_after` is never fresh (`is_stale: true`, `stale_after_malformed: true`). Verified: `concepts/stale-expired` and `concepts/stale-malformed` are both stale; `concepts/stale-fresh` is not.
- **Lifecycle** (`status`, `is_current`): `status` is `draft`, `stable`, `deprecated`, or an unknown value carried as-is (the v0.3 fixture has one `archived` concept). `is_current` is `status == "stable"` only. A deprecated concept may carry `superseded_by` (a path field pointing at its replacement); `compose` follows that chain (cycle-safe, max 10 hops) and includes the replacement, and `graph` reports it as a path edge.
- **Attestation**: report `attestation_display` exactly as `computations` returns it (see above) and never claim a computation was run or its result verified. The runtime does not execute anything.
- **Sources / provenance**: `sources[].resource` is provenance, and `verify-sources` checks that the resource resolves (and its `x-sha256` when present). A missing source is a provenance gap, not a trust tier by itself.
- **Bundle self-description**: root `index.md` frontmatter may carry `description`, `license`, and `okf_version` (§8.1). Unknown keys are preserved, including `x-<producer>-<name>` extension keys — never drop them, and never treat an unknown key as an error.

## v0.2 vs v0.3 differences that matter

- **Conformance gating**: `conformance`, `bundle-info`, `verify-sources`, and `computations` exist only on the musework (v0.3) clone. On v0.2 main there is no conformance command at all; the closest checks are `lint-links` and `trust`.
- **Trust rule**: main (v0.2) counts every `verified` event toward the tier, including ones that predate `generated.at`. Musework (v0.3) counts only current events. Same sample bundle, different numbers: the v0.2 samples report 18 `human-reviewed` / 7 `unverified` on main; under the v0.3 rule two concepts (`concepts/deterministic_retrieval`, `concepts/trust_and_provenance`) drop to `unverified`, giving 16 / 9. When a trust count looks off, check which clone produced it before doubting the bundle.
- **Path resolution**: on v0.3, bare path fields resolve file-relative to the containing file (one resolver for links and path fields: URI scheme → bundle root → containing file's directory, percent-decoded, case-sensitive, `#fragment` stripped). On legacy bundles they retry from the bundle root. Body links never retry from the root. This is one of the two breaking changes vs v0.2.
- **Angle-bracket links**: `[x](<https://a/b>)` is external (CommonMark: the `<>` are stripped before the scheme check). The v0.3 fixture `concepts/links.md` covers this; before the fix it was misread as an internal path.
- **Frontmatter rules**: on v0.3 a `.md` without frontmatter or without a non-empty `type` is a non-concept (excluded from catalog/query/trust/graph; `lint-links` reports `non_concept` as a warning; conformance ignores it). On legacy bundles it keeps the v0.2 "type required" error and stays a concept. Reserved files: root `index.md` may carry frontmatter (§8.1); a subdirectory `index.md` or any `log.md` must not, and `log.md` date headings must be ISO 8601 dates.
- **Extension keys**: `x-<producer>-<name>` keys are preserved at every nesting level and never collide with future spec keys; producers must preserve unknown keys.
- **Path-field graph edges** default ON for v0.3 bundles, OFF for legacy bundles (see `graph`).
- **Cache**: musework uses cache schema v3 (caches `is_concept`/`warnings`, bundle metadata, version-dependent derived data) and rebuilds when the root `index.md` `okf_version` changes. Main's cache is older; if a bundle's version changes under main, delete `.cache` and re-run.

## Workflows

### Answer a question from a bundle (consume)

1. `discover` to confirm the bundle root, then `catalog --short` (or `query` with the topic's type/tags) to find concept IDs without reading bodies.
2. `show <id>` for the concept's metadata and trust tier; add `--body` only for the one or two files you actually need.
3. `graph <id> --depth 2` to see what it links to; `trust <id>` to report its tier, status, and freshness.
4. Report per concept: trust tier, status, freshness (`is_stale` / `stale_after`), and attestation display when it is an Attested Computation. Cite the concept ID and the bundle version.

### Validate a bundle before using or sharing it

1. `bundle-info` (musework) to confirm `okf_version`, title, description, and license.
2. `conformance` (musework) for the §11.1 verdict; read `errors` first, then `warnings`.
3. `lint-links` for broken links and orphans; `verify-sources` for provenance gaps.
4. `trust` for the tier/status/stale summary. Report `conformant` as the runtime computed it, with the error list — do not soften a `false` into a pass.

### Build a context-limited sub-bundle

1. `query` for the seed concept IDs, then `compose <topic> --output-dir <dir> --depth 2` (add `--min-trust human-reviewed` when only reviewed material may go in).
2. Read `boundary.json` in the output folder to see which links point outside the composed set, and read those source files only as needed.
3. Do not publish the composed folder as-is: `boundary.json` contains absolute local paths.

## Python API

- The runtime is library-first: the CLI is a thin wrapper around `okf_runtime.api`, so `api.discover()`, `api.catalog()`, `api.query()`, `api.show()`, `api.graph()`, `api.trust()`, `api.lint_links()`, `api.compose()`, and on musework `api.conformance()`, `api.bundle_info()`, `api.verify_sources()`, `api.computations()` behave the same as the CLI commands. Use the CLI for one-off work; use the API only when a script needs the results as Python objects.
- The runtime is zero-dependency (stdlib only, Python 3.10+). Install is optional: `pip install -e .` from a checkout gives the `okf` command, but the module form works without installing anything.

## Known limits

- The dependency-free frontmatter parser is a YAML subset (scalars, inline collections, indented mappings, list-of-dicts, folded scalar continuations), not a complete YAML 1.2 implementation. Custom YAML tags are preserved as raw text, with a warning. A malformed frontmatter block is reported in the record's `errors` without rejecting the whole bundle.
- The runtime is a consumer: it never writes bundles, never runs computations, and never fetches anything over the network. Link targets are resolved lexically; nothing is downloaded.
- The v0.3 test bundle (`tests/fixtures/v03-bundle`) is a checklist fixture, not a realistic bundle: most of its concepts are orphans by design, and its `conformance: false` is deliberate. Do not cite its lint/conformance numbers as evidence about a real bundle.
- The musework clone is unmerged work; its behaviour (including the `attested` display rule) can still change before PR #7 lands. Re-check `README.md` in this skill folder for the verified commits before relying on a number.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [OKF v0.3 spec (authoritative)](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) — the only normative text; the skill tracks this file.
- [OKF Runtime repo](https://github.com/spomytkin/OKF-Runtime) — `SKILL.md` at the repo root, `references/USAGE.md` (CLI/API syntax), `references/OKF-DELTA-0.2-to-0.3.md` (migration checklist), `references/OKF-Version-0.3-min.md` (v0.3 implementation reference).
- [Official skills `okf-generate` / `okf-consume`](https://github.com/open-knowledge-format/open-knowledge-format/tree/main/skills) — the vocabulary (trust tier, freshness, attestation) this skill reuses.
- [okf-schema (PyPI)](https://pypi.org/project/okf-schema/) — JSONSchema-based frontmatter validation, for checks this runtime does not do.
- [BundleDex](https://bundledex.net/api/bundles.json) — discovery source for real-world bundles to test against (only ~35% conformant by its measure, so expect lint/conformance failures there).

## Alternatives for better results

- When a bundle is large, run `catalog --short` first and `query` before `show --body`: bodies are the expensive part, and most questions are answered from frontmatter alone.
- When trust numbers disagree between runs, check which clone ran and whether the cache is stale (delete `.cache` or pass `--cache-dir` to a fresh directory on musework) before doubting the bundle.

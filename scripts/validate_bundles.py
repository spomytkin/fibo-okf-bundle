#!/usr/bin/env python3
"""Validate every OKF bundle in this repository.

Discovers bundles dynamically: every directory under ``bundles/`` that
contains an ``index.md`` is a bundle root. For each bundle this runs:

1. The upstream OKF validator vendored in this repo
   (``skills/okf-generate/scripts/validate.py --strict``), so warnings
   fail the build, not just errors.
2. OKF Runtime ``conformance`` — fails unless the bundle reports
   ``conformant: true`` with no errors.
3. OKF Runtime ``trust`` — informational; printed for the record.
4. OKF Runtime ``lint-links`` — fails on error/warning findings;
   info-level findings (e.g. orphans) are reported but allowed.
5. A freshness check against each bundle's ``stale_after`` date —
   warning only (GitHub ``::warning::`` annotation when in CI), never
   a failure: a stale bundle needs a rebuild, not a red build on
   unrelated changes.

The runtime CLI is invoked as ``okf`` from PATH (CI installs it from
git; locally, ``pip install git+https://github.com/spomytkin/OKF-Runtime``
or put the submodule on PATH). Its cache is directed to a temporary
directory so validation never dirties the working tree.

Exit code 0 means every bundle passed every gate.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = REPO_ROOT / "skills" / "okf-generate" / "scripts" / "validate.py"
FRESHNESS_WARN_DAYS = 30


def discover_bundles() -> list[Path]:
    bundles_dir = REPO_ROOT / "bundles"
    if not bundles_dir.is_dir():
        return []
    return sorted(
        p for p in bundles_dir.iterdir() if p.is_dir() and (p / "index.md").is_file()
    )


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    print(f"$ {' '.join(cmd)}", flush=True)
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.stdout.strip():
        print(result.stdout.rstrip())
    if result.stderr.strip():
        print(result.stderr.rstrip(), file=sys.stderr)
    return result


def check_upstream_validator(bundle: Path) -> bool:
    result = run([sys.executable, str(VALIDATOR), "--strict", str(bundle)])
    return result.returncode == 0


def okf_json(bundle: Path, cache_dir: Path, command: str) -> tuple[bool, object]:
    result = run(
        ["okf", "--root", str(bundle), "--cache-dir", str(cache_dir), command]
    )
    if result.returncode != 0:
        return False, None
    try:
        return True, json.loads(result.stdout)
    except json.JSONDecodeError:
        print(f"::error::{command} did not emit JSON for {bundle.name}")
        return False, None


def check_conformance(bundle: Path, cache_dir: Path) -> bool:
    ok, data = okf_json(bundle, cache_dir, "conformance")
    if not ok or not isinstance(data, dict):
        return False
    if data.get("conformant") is not True or data.get("errors"):
        print(f"::error::{bundle.name} is not conformant: {data}")
        return False
    return True


def check_trust(bundle: Path, cache_dir: Path) -> bool:
    ok, data = okf_json(bundle, cache_dir, "trust")
    if ok and isinstance(data, dict) and data.get("stale_count"):
        print(
            f"::warning::{bundle.name}: {data['stale_count']} stale concept(s) "
            "per runtime trust report"
        )
    return ok


def check_lint_links(bundle: Path, cache_dir: Path) -> bool:
    ok, data = okf_json(bundle, cache_dir, "lint-links")
    if not ok or not isinstance(data, list):
        return False
    bad = [f for f in data if isinstance(f, dict) and f.get("level") != "info"]
    if bad:
        print(f"::error::{bundle.name} lint-links findings: {bad}")
        return False
    return True


def check_freshness(bundle: Path) -> None:
    """Warn (never fail) when stale_after is past or near."""
    index = (bundle / "index.md").read_text(encoding="utf-8")
    match = re.search(r'^stale_after:\s*"?(\d{4}-\d{2}-\d{2})"?', index, re.M)
    if not match:
        print(f"::warning::{bundle.name}: no stale_after in index.md")
        return
    stale_after = date.fromisoformat(match.group(1))
    today = date.today()
    if stale_after < today:
        print(
            f"::warning::{bundle.name} is stale: stale_after {stale_after} "
            f"is before today {today}; rebuild against the current FIBO release"
        )
    elif stale_after <= today + timedelta(days=FRESHNESS_WARN_DAYS):
        print(
            f"::warning::{bundle.name} goes stale soon: stale_after "
            f"{stale_after} (today {today}); plan a rebuild"
        )
    else:
        print(f"{bundle.name}: fresh until {stale_after}")


def main() -> int:
    bundles = discover_bundles()
    if not bundles:
        print("::error::no bundles found under bundles/ (expected index.md roots)")
        return 1

    failures: list[str] = []
    with tempfile.TemporaryDirectory(prefix="okf-ci-cache-") as tmp:
        cache_dir = Path(tmp)
        for bundle in bundles:
            print(f"\n=== {bundle.relative_to(REPO_ROOT)} ===")
            checks = [
                ("upstream validate.py --strict", check_upstream_validator(bundle)),
                ("runtime conformance", check_conformance(bundle, cache_dir)),
                ("runtime trust", check_trust(bundle, cache_dir)),
                ("runtime lint-links", check_lint_links(bundle, cache_dir)),
            ]
            check_freshness(bundle)
            for name, passed in checks:
                print(f"{'PASS' if passed else 'FAIL'}: {bundle.name} {name}")
                if not passed:
                    failures.append(f"{bundle.name}: {name}")

    print("\n=== summary ===")
    if failures:
        for failure in failures:
            print(f"FAILED: {failure}")
        return 1
    print(f"All {len(bundles)} bundle(s) passed validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

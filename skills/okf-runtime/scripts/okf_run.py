#!/usr/bin/env python3
"""Run the OKF Runtime CLI against a bundle, with an explicit runtime clone.

Thin wrapper only: it resolves which runtime checkout to use and forwards
everything else to that checkout's own CLI (`python -B -m okf_runtime.cli`).
It never edits the runtime code and never writes into the bundle except for
the runtime's own disposable cache (use --cache-dir to keep that elsewhere).

Usage:
    python3 okf_run.py --runtime main --bundle <bundle-dir> <command> [args...]
    python3 okf_run.py --runtime musework --bundle <bundle-dir> conformance
    python3 okf_run.py --bundle <bundle-dir> --format yaml trust

    --runtime  main | musework | <path-to-a-runtime-checkout>
               (default: main; paths come from config.yaml next to this skill)
    --bundle   bundle directory (required; no bundle path is hard-coded)
    --format   json | yaml (default: json; passed through to the CLI)
    --cache-dir  cache directory (passed through; default is <bundle>/.cache)
    --dry-run  print the command that would run and exit 0

Commands (forwarded verbatim; anything after the command is passed through):
    discover catalog query show links backlinks graph trust lint-links
    compose conformance bundle-info verify-sources computations

Examples:
    python3 okf_run.py --runtime main --bundle tests/fixtures/samples discover
    python3 okf_run.py --runtime main --bundle tests/fixtures/samples \\
        query 'type=BigQuery Table' tags=posts
    python3 okf_run.py --runtime main --bundle tests/fixtures/samples \\
        show bundles/stackoverflow/tables/posts_questions
    python3 okf_run.py --runtime main --bundle tests/fixtures/samples \\
        graph bundles/stackoverflow/tables/posts_questions --depth 2
    python3 okf_run.py --runtime main --bundle tests/fixtures/samples \\
        compose posts_questions --output-dir /tmp/composed --depth 2
    python3 okf_run.py --runtime musework --bundle tests/fixtures/v03-bundle conformance
    python3 okf_run.py --runtime musework --bundle tests/fixtures/v03-bundle computations

Exit code is the runtime CLI's exit code. A nonzero exit means the run
failed: read the stderr before reporting success.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

COMMANDS = (
    "discover", "catalog", "query", "show", "links", "backlinks", "graph",
    "trust", "lint-links", "compose", "conformance", "bundle-info",
    "verify-sources", "computations",
)

# Commands that exist only on the v0.3 (musework) clone. The wrapper does not
# block them on main: it forwards them and reports the CLI's own error
# (exit 2, "invalid choice"), so a failure stays visible instead of hidden.
V03_ONLY = ("conformance", "bundle-info", "verify-sources", "computations")

DEFAULT_CONFIG = Path(__file__).resolve().parent.parent / "config.yaml"


def load_config(path: Path) -> dict[str, str]:
    """Read the flat `key: value` lines of config.yaml (stdlib only)."""
    values: dict[str, str] = {}
    if not path.is_file():
        return values
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def resolve_runtime(spec: str, config: dict[str, str]) -> Path:
    if spec in ("main", "musework"):
        raw = config.get(f"runtime_{spec}")
        if not raw:
            raise SystemExit(
                f"no runtime_{spec} path in {DEFAULT_CONFIG}; "
                "pass an explicit checkout path to --runtime instead"
            )
        path = Path(os.path.expanduser(raw))
    else:
        path = Path(os.path.expanduser(spec))
    if not (path / "okf_runtime" / "cli.py").is_file():
        raise SystemExit(
            f"not an OKF Runtime checkout (no okf_runtime/cli.py): {path}"
        )
    return path


def main(argv: list[str]) -> int:
    runtime_spec = "main"
    bundle: str | None = None
    output_format = "json"
    cache_dir: str | None = None
    dry_run = False
    rest: list[str] = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--runtime" and i + 1 < len(argv):
            runtime_spec, i = argv[i + 1], i + 2
        elif arg.startswith("--runtime="):
            runtime_spec, i = arg.split("=", 1)[1], i + 1
        elif arg == "--bundle" and i + 1 < len(argv):
            bundle, i = argv[i + 1], i + 2
        elif arg.startswith("--bundle="):
            bundle, i = arg.split("=", 1)[1], i + 1
        elif arg == "--format" and i + 1 < len(argv):
            output_format, i = argv[i + 1], i + 2
        elif arg.startswith("--format="):
            output_format, i = arg.split("=", 1)[1], i + 1
        elif arg == "--cache-dir" and i + 1 < len(argv):
            cache_dir, i = argv[i + 1], i + 2
        elif arg.startswith("--cache-dir="):
            cache_dir, i = arg.split("=", 1)[1], i + 1
        elif arg == "--dry-run":
            dry_run, i = True, i + 1
        elif arg in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            rest = argv[i:]
            break

    if bundle is None:
        print("error: --bundle <bundle-dir> is required (no bundle is hard-coded)",
              file=sys.stderr)
        return 2
    bundle_path = Path(os.path.expanduser(bundle))
    if not bundle_path.is_dir():
        print(f"error: bundle directory does not exist: {bundle_path}",
              file=sys.stderr)
        return 2
    if not rest:
        print("error: a command is required, e.g. discover, catalog, query, "
              "show, graph, trust, lint-links, compose, conformance",
              file=sys.stderr)
        return 2
    command = rest[0]
    if command not in COMMANDS:
        print(f"error: unknown command {command!r}; known commands: "
              + ", ".join(COMMANDS), file=sys.stderr)
        return 2
    if output_format not in ("json", "yaml"):
        print("error: --format must be json or yaml", file=sys.stderr)
        return 2

    config = load_config(DEFAULT_CONFIG)
    runtime = resolve_runtime(runtime_spec, config)
    if command in V03_ONLY and runtime_spec == "main":
        print(f"note: {command!r} exists only on the v0.3 (musework) clone; "
              "forwarding to main anyway so the CLI reports it",
              file=sys.stderr)

    cmd = [sys.executable, "-B", "-m", "okf_runtime.cli",
           "--root", str(bundle_path)]
    if cache_dir:
        cmd += ["--cache-dir", cache_dir]
    cmd += ["--format", output_format] + rest
    env = dict(os.environ, PYTHONPATH=str(runtime))
    print(f"+ {' '.join(cmd)}  (PYTHONPATH={runtime})", file=sys.stderr)
    if dry_run:
        return 0
    proc = subprocess.run(cmd, env=env)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

"""CLI: ``python -m drake_talley_adk.eval [golden_dir]``."""

from __future__ import annotations

import sys
from pathlib import Path

from .runner import load_golden_sessions, run_golden_session


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    default = Path(__file__).resolve().parents[2] / "tests" / "evals" / "golden"
    root = Path(args[0]) if args else default
    if not root.is_dir():
        print(f"No golden directory: {root}", file=sys.stderr)
        return 2

    sessions = load_golden_sessions(root)
    if not sessions:
        print(f"No *.json goldens in {root}", file=sys.stderr)
        return 2

    failed = 0
    for path, session in sessions:
        result = run_golden_session(session, path=path)
        status = "PASS" if result.passed else "FAIL"
        print(f"[{status}] {result.session_id} ({path.name})")
        for err in result.errors:
            print(f"  - {err}")
        if not result.passed:
            failed += 1

    print(f"{len(sessions) - failed}/{len(sessions)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

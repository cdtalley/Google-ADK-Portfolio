"""Load and execute golden trajectory sessions (deterministic, no LLM)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .assertions import assert_expect
from .registry import partition_allows, resolve_tool

REQUIRED_KEYS = ("session_id", "trajectory")


@dataclass
class StepResult:
    tool: str
    args: dict[str, Any]
    output: dict[str, Any]
    ok: bool
    error: str | None = None


@dataclass
class GoldenSessionResult:
    session_id: str
    passed: bool
    steps: list[StepResult] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    path: str | None = None

    def raise_if_failed(self) -> None:
        if not self.passed:
            detail = "; ".join(self.errors) or "unknown failure"
            raise AssertionError(f"Golden session {self.session_id!r} failed: {detail}")


def load_golden_session(path: Path | str) -> dict[str, Any]:
    p = Path(path)
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{p}: root must be a JSON object")
    for key in REQUIRED_KEYS:
        if key not in data:
            raise ValueError(f"{p}: missing required key {key!r}")
    if not isinstance(data["trajectory"], list) or not data["trajectory"]:
        raise ValueError(f"{p}: trajectory must be a non-empty list")
    return data


def load_golden_sessions(directory: Path | str) -> list[tuple[Path, dict[str, Any]]]:
    root = Path(directory)
    files = sorted(root.glob("*.json"))
    return [(p, load_golden_session(p)) for p in files]


def run_golden_session(session: dict[str, Any], *, path: Path | str | None = None) -> GoldenSessionResult:
    """Replay ``session['trajectory']`` against registered tools and assert expects."""
    session_id = str(session["session_id"])
    result = GoldenSessionResult(session_id=session_id, passed=True, path=str(path) if path else None)
    partition = session.get("required_partition")

    for i, step in enumerate(session["trajectory"]):
        if not isinstance(step, dict) or "tool" not in step:
            msg = f"step[{i}]: must be object with 'tool'"
            result.passed = False
            result.errors.append(msg)
            result.steps.append(StepResult(tool="?", args={}, output={}, ok=False, error=msg))
            continue

        tool_name = step["tool"]
        args = dict(step.get("args") or {})
        expect = step.get("expect") or {}

        if partition and not partition_allows(str(partition), tool_name):
            msg = f"step[{i}] {tool_name}: not allowed in partition {partition}"
            result.passed = False
            result.errors.append(msg)
            result.steps.append(
                StepResult(tool=tool_name, args=args, output={}, ok=False, error=msg)
            )
            continue

        try:
            fn = resolve_tool(tool_name)
            output = fn(**args)
            if not isinstance(output, dict):
                raise TypeError(f"tool {tool_name} returned {type(output).__name__}, expected dict")
            if expect:
                assert_expect(output, expect)
            result.steps.append(StepResult(tool=tool_name, args=args, output=output, ok=True))
        except Exception as exc:  # noqa: BLE001 — collect all step failures
            msg = f"step[{i}] {tool_name}: {exc}"
            result.passed = False
            result.errors.append(msg)
            result.steps.append(
                StepResult(tool=tool_name, args=args, output={}, ok=False, error=str(exc))
            )

    # Optional: tool name sequence must equal observed names (always true if we run
    # the declared trajectory; useful when comparing against an external trace).
    expected_names = session.get("expected_tool_order")
    if expected_names is not None:
        actual_names = [s.tool for s in result.steps]
        if list(expected_names) != actual_names:
            msg = f"tool order mismatch: expected {list(expected_names)}, got {actual_names}"
            result.passed = False
            result.errors.append(msg)

    return result

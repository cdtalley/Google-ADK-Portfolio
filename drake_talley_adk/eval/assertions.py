"""Dotted-path expectations over structured tool return payloads."""

from __future__ import annotations

from typing import Any


def _dig(payload: Any, path: str) -> Any:
    cur: Any = payload
    for part in path.split("."):
        if isinstance(cur, dict):
            if part not in cur:
                raise KeyError(f"missing key {part!r} under path {path!r}")
            cur = cur[part]
        else:
            raise TypeError(f"cannot traverse {path!r}: hit non-dict at {part!r}")
    return cur


def _match_value(actual: Any, expected: Any, path: str) -> None:
    if isinstance(expected, dict) and any(
        k in expected for k in ("eq", "gte", "lte", "gt", "lt", "in", "contains", "truthy")
    ):
        if "eq" in expected and actual != expected["eq"]:
            raise AssertionError(f"{path}: expected eq={expected['eq']!r}, got {actual!r}")
        if "gte" in expected and not (actual >= expected["gte"]):
            raise AssertionError(f"{path}: expected >= {expected['gte']!r}, got {actual!r}")
        if "lte" in expected and not (actual <= expected["lte"]):
            raise AssertionError(f"{path}: expected <= {expected['lte']!r}, got {actual!r}")
        if "gt" in expected and not (actual > expected["gt"]):
            raise AssertionError(f"{path}: expected > {expected['gt']!r}, got {actual!r}")
        if "lt" in expected and not (actual < expected["lt"]):
            raise AssertionError(f"{path}: expected < {expected['lt']!r}, got {actual!r}")
        if "in" in expected and actual not in expected["in"]:
            raise AssertionError(f"{path}: expected {actual!r} in {expected['in']!r}")
        if "contains" in expected:
            needle = expected["contains"]
            if needle not in actual:
                raise AssertionError(f"{path}: expected to contain {needle!r}, got {actual!r}")
        if "truthy" in expected:
            want = bool(expected["truthy"])
            if bool(actual) is not want:
                raise AssertionError(f"{path}: expected truthy={want}, got {actual!r}")
        return

    if actual != expected:
        raise AssertionError(f"{path}: expected {expected!r}, got {actual!r}")


def assert_expect(payload: dict[str, Any], expect: dict[str, Any]) -> None:
    """Assert ``expect`` keys (dotted paths) against ``payload``.

    Operator form (any of)::

        {"tier": "P1"}
        {"priority_score_0_100": {"gte": 72}}
        {"triggers.list_hit": true}
    """
    for path, expected in expect.items():
        actual = _dig(payload, path)
        _match_value(actual, expected, path)

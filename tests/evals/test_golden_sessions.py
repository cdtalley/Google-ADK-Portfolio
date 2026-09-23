"""Golden-session trajectory evals — deterministic, no LLM / API key."""

from __future__ import annotations

from pathlib import Path

import pytest

from drake_talley_adk.eval import load_golden_sessions, run_golden_session
from drake_talley_adk.eval.assertions import assert_expect
from drake_talley_adk.eval.registry import TOOL_REGISTRY, partition_allows

GOLDEN_DIR = Path(__file__).resolve().parent / "golden"
_GOLDEN_SESSIONS = load_golden_sessions(GOLDEN_DIR)


def test_golden_dir_has_sessions() -> None:
    assert len(_GOLDEN_SESSIONS) >= 4
    ids = {s["session_id"] for _, s in _GOLDEN_SESSIONS}
    assert "revops_triage_ld10043" in ids
    assert "aml_triage_alt20001" in ids


@pytest.mark.parametrize(
    "path,session",
    _GOLDEN_SESSIONS,
    ids=[s["session_id"] for _, s in _GOLDEN_SESSIONS],
)
def test_golden_session(path: Path, session: dict) -> None:
    result = run_golden_session(session, path=path)
    result.raise_if_failed()
    assert all(step.ok for step in result.steps)


def test_tool_order_mismatch_fails() -> None:
    session = {
        "session_id": "order_guard",
        "expected_tool_order": ["get_lead_record", "compute_priority_score"],
        "trajectory": [
            {"tool": "get_lead_record", "args": {"lead_id": "LD-10043"}},
            {"tool": "evaluate_contact_eligibility", "args": {"lead_id": "LD-10043"}},
        ],
    }
    result = run_golden_session(session)
    assert not result.passed
    assert any("tool order mismatch" in e for e in result.errors)


def test_partition_gate_rejects_cross_domain_tool() -> None:
    session = {
        "session_id": "partition_guard",
        "required_partition": "AML_TOOLS_POLICY",
        "trajectory": [
            {
                "tool": "compute_priority_score",
                "args": {"lead_id": "LD-10043"},
                "expect": {"status": "success"},
            }
        ],
    }
    result = run_golden_session(session)
    assert not result.passed
    assert any("not allowed in partition" in e for e in result.errors)


def test_assert_expect_operators() -> None:
    payload = {"status": "success", "score": 80, "flags": {"a": True}, "tags": ["x", "y"]}
    assert_expect(
        payload,
        {
            "status": "success",
            "score": {"gte": 72, "lte": 100},
            "flags.a": True,
            "tags": {"contains": "x"},
        },
    )
    with pytest.raises(AssertionError):
        assert_expect(payload, {"score": {"lt": 10}})


def test_registry_covers_partition_tools() -> None:
    from drake_talley_adk.aml_alert_tools import AML_TOOLS_ALL
    from drake_talley_adk.revenue_ops_tools import REVOPS_TOOLS_ALL

    for fn in (*REVOPS_TOOLS_ALL, *AML_TOOLS_ALL):
        assert fn.__name__ in TOOL_REGISTRY
        assert partition_allows("REVOPS_TOOLS_ALL", fn.__name__) or partition_allows(
            "AML_TOOLS_ALL", fn.__name__
        )

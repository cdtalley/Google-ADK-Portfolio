"""Golden-session / trajectory evaluation for tool-grounded ADK agents.

CI-safe by default: replays expected tool trajectories against deterministic
tools (no LLM). Optional live ADK ``AgentEvaluator`` runs are gated behind
``pytest.mark.live``.
"""

from __future__ import annotations

from .runner import GoldenSessionResult, load_golden_sessions, run_golden_session
from .registry import TOOL_REGISTRY, resolve_tool

__all__ = [
    "TOOL_REGISTRY",
    "GoldenSessionResult",
    "load_golden_sessions",
    "resolve_tool",
    "run_golden_session",
]

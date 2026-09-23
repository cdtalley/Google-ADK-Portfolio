"""Optional live ADK AgentEvaluator runs (requires LLM + network).

Skip by default so CI stays deterministic. Enable with::

    pytest -m live tests/evals/test_live_adk_eval.py

Requires a real ``GOOGLE_API_KEY`` (or Ollama via ``PORTFOLIO_ADK_MODEL``).
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

LIVE_FIXTURE = Path(__file__).resolve().parent / "live" / "revops_smoke.test.json"


def _llm_ready() -> bool:
    key = (os.environ.get("GOOGLE_API_KEY") or "").strip()
    if key and "your_" not in key.lower() and len(key) >= 12:
        return True
    return bool((os.environ.get("PORTFOLIO_ADK_MODEL") or "").strip())


@pytest.mark.live
@pytest.mark.asyncio
@pytest.mark.skipif(not _llm_ready(), reason="No GOOGLE_API_KEY / PORTFOLIO_ADK_MODEL for live eval")
@pytest.mark.skipif(not LIVE_FIXTURE.is_file(), reason="Live ADK eval fixture not present")
async def test_live_adk_revops_smoke() -> None:
    """Runs ADK's official AgentEvaluator against a minimal .test.json when enabled."""
    AgentEvaluator = pytest.importorskip(
        "google.adk.evaluation.agent_evaluator"
    ).AgentEvaluator
    await AgentEvaluator.evaluate(
        agent_module="drake_talley_adk",
        eval_dataset_file_path_or_dir=str(LIVE_FIXTURE),
        num_runs=1,
    )

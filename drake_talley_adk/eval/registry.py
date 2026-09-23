"""Maps golden-session tool names → callables across portfolio domains."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from drake_talley_adk import aml_alert_tools, portfolio_tools, revenue_ops_tools

TOOL_REGISTRY: dict[str, Callable[..., dict[str, Any]]] = {
    # Portfolio
    "get_portfolio_context": portfolio_tools.get_portfolio_context,
    "get_verified_track_record": portfolio_tools.get_verified_track_record,
    "get_adk_expertise": portfolio_tools.get_adk_expertise,
    "list_case_study_slugs": portfolio_tools.list_case_study_slugs,
    "get_identity_card": portfolio_tools.get_identity_card,
    "get_capability_matrix": portfolio_tools.get_capability_matrix,
    "get_repository_showcase": portfolio_tools.get_repository_showcase,
    "get_case_study_by_slug": portfolio_tools.get_case_study_by_slug,
    "get_interview_talking_points": portfolio_tools.get_interview_talking_points,
    "get_signature_positioning": portfolio_tools.get_signature_positioning,
    # RevOps
    "get_revops_problem_brief": revenue_ops_tools.get_revops_problem_brief,
    "list_open_leads": revenue_ops_tools.list_open_leads,
    "get_lead_record": revenue_ops_tools.get_lead_record,
    "get_segment_policy": revenue_ops_tools.get_segment_policy,
    "get_sla_config": revenue_ops_tools.get_sla_config,
    "get_capacity_snapshot": revenue_ops_tools.get_capacity_snapshot,
    "evaluate_contact_eligibility": revenue_ops_tools.evaluate_contact_eligibility,
    "compute_priority_score": revenue_ops_tools.compute_priority_score,
    # AML
    "get_aml_problem_brief": aml_alert_tools.get_aml_problem_brief,
    "list_open_alerts": aml_alert_tools.list_open_alerts,
    "get_alert_record": aml_alert_tools.get_alert_record,
    "get_escalation_policy": aml_alert_tools.get_escalation_policy,
    "get_sla_hints": aml_alert_tools.get_sla_hints,
    "get_analyst_queue_snapshot": aml_alert_tools.get_analyst_queue_snapshot,
    "evaluate_regulatory_triggers": aml_alert_tools.evaluate_regulatory_triggers,
    "compute_alert_severity": aml_alert_tools.compute_alert_severity,
    "recommend_disposition": aml_alert_tools.recommend_disposition,
}

_PARTITION_SETS: dict[str, frozenset[str]] = {
    "REVOPS_TOOLS_ALL": frozenset(fn.__name__ for fn in revenue_ops_tools.REVOPS_TOOLS_ALL),
    "REVOPS_TOOLS_POLICY": frozenset(
        fn.__name__ for fn in revenue_ops_tools.REVOPS_TOOLS_POLICY
    ),
    "REVOPS_TOOLS_SCORING": frozenset(
        fn.__name__ for fn in revenue_ops_tools.REVOPS_TOOLS_SCORING
    ),
    "REVOPS_TOOLS_ACTIONS": frozenset(
        fn.__name__ for fn in revenue_ops_tools.REVOPS_TOOLS_ACTIONS
    ),
    "AML_TOOLS_ALL": frozenset(fn.__name__ for fn in aml_alert_tools.AML_TOOLS_ALL),
    "AML_TOOLS_POLICY": frozenset(fn.__name__ for fn in aml_alert_tools.AML_TOOLS_POLICY),
    "AML_TOOLS_SCORING": frozenset(fn.__name__ for fn in aml_alert_tools.AML_TOOLS_SCORING),
    "AML_TOOLS_DISPOSITION": frozenset(
        fn.__name__ for fn in aml_alert_tools.AML_TOOLS_DISPOSITION
    ),
}


def resolve_tool(name: str) -> Callable[..., dict[str, Any]]:
    try:
        return TOOL_REGISTRY[name]
    except KeyError as exc:
        known = ", ".join(sorted(TOOL_REGISTRY))
        raise KeyError(f"Unknown tool {name!r}. Registered: {known}") from exc


def partition_allows(partition: str, tool_name: str) -> bool:
    if partition not in _PARTITION_SETS:
        raise KeyError(
            f"Unknown partition {partition!r}. Known: {', '.join(sorted(_PARTITION_SETS))}"
        )
    return tool_name in _PARTITION_SETS[partition]

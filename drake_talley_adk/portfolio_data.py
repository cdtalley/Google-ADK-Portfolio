"""Portfolio content for Drake Talley — GitHub-facing ADK demo.

``verified_track_record`` is sourced from Drake Talley's résumé (PDF). ``case_studies``
are **synthetic** industry vignettes that illustrate ADK design patterns only.
"""

from __future__ import annotations

from typing import Any

INVENTORY: dict[str, Any] = {
    "portfolio_context": {
        "audience": (
            "People reviewing this repository on GitHub."
        ),
        "data_policy": (
            "**Verified:** roles, clients, metrics, and projects in "
            "`verified_track_record` match Drake Talley's résumé. **Synthetic:** entries in "
            "`case_studies` are fictional scenarios showing how he architects "
            "agentic systems with **Google ADK**—never substitute them for employment "
            "history in answers about real experience."
        ),
        "what_this_proves": [
            "Ships **Google ADK** multi-agent systems with tool-grounded behavior.",
            "Combines **enterprise ML on GCP** (Vertex AI, BigQuery) with **GenAI** "
            "(RAG, LangChain, multi-agent orchestration).",
            "Comfortable owning **end-to-end delivery**: data → model → API → prod.",
        ],
    },
    "identity": {
        "full_name": "Drake Talley",
        "role_target": "Senior Data Scientist · AI / ML Engineer (GCP, GenAI, agents)",
        "headline": (
            "Senior data scientist who ships **production ML on Google Cloud** and "
            "**agentic systems**—from 20TB+ fraud pipelines and Vertex AI deployments "
            "to **multi-agent** products with audit trails, policy gates, and "
            "**Google ADK**-style orchestration."
        ),
        "location": "Atlanta, GA, USA (remote-friendly)",
        "contact": {
            "linkedin": "https://www.linkedin.com/in/drake-talley",
        },
        "profiles": {
            "linkedin": "https://www.linkedin.com/in/drake-talley",
            "github": "https://github.com/cdtalley",
            "website": "https://draketalley.ai/",
            "adk_docs": "https://google.github.io/adk-docs/",
        },
        "elevator_pitch": (
            "I build production ML and LLM systems for **Fortune 500** banks and "
            "telecom carriers through Infosys: **RAG** on BigQuery for **Morgan "
            "Stanley**, fraud models for **U.S. Bank**, and an 8-person offshore "
            "team at **Verizon**. Through **PrismBase AI** I build client "
            "applications, including a Google ADK agent for an oil and gas operator. "
            "This repo shows my **Google ADK** work in the open."
        ),
        "hiring_cta": (
            "Open to senior **AI/ML engineer** and **data scientist** roles, and "
            "contract work through PrismBase AI. "
            "Reach out on LinkedIn."
        ),
    },
    "verified_track_record": {
        "source": "Résumé (Drake Talley), structured for tool-grounded answers.",
        "summary": (
            "Senior data scientist and AI/ML engineer with nine years in data. "
            "Through Infosys: RAG search for Morgan Stanley, fraud models on the "
            "U.S. Bank live payment path, an 8-person offshore team at Verizon, "
            "fulfillment-risk models for Lumen, and quality-control review of "
            "Wells Fargo Digital Analytics. Federal fraud detection on **20TB+** "
            "of data (**+30%** accuracy). Client applications through PrismBase AI: "
            "a biotech LC-MS fleet monitor, a **Collegis Education** churn and "
            "student-outreach model rebuilt after removing target leakage "
            "(**0.81** test AUC, Looker Studio, model output into Salesforce), "
            "and a Google ADK agent for an oil and gas operator."
        ),
        "quantified_highlights": [
            "**+30%** fraud-detection accuracy on **20TB+** data (CyberData Technologies; Spark, SQL, Databricks; federal security requirements).",
            "**0.81** test AUC on a **Collegis Education** churn and student-outreach model after target leakage was removed (PrismBase AI; Looker Studio for leadership; model output into Salesforce).",
            "**8-person** offshore data science team led at Verizon, feeding monthly chaos-engineering reports (Infosys).",
            "RAG document search across **millions** of financial documents (Morgan Stanley, via Infosys).",
        ],
        "enterprise_footprint": (
            "Delivered through **Infosys**: **Morgan Stanley** (RAG document search "
            "on BigQuery with LangChain and GPT), **Wells Fargo** (quality-control "
            "review of Digital Analytics work), **US Bank** (fraud models on the live "
            "payment scoring path), **Verizon** (chaos-engineering reporting; led an "
            "**8-person** offshore team), **Lumen** (fulfillment-risk models). "
            "Through **PrismBase AI**: a biotech LC-MS monitor, a **Collegis Education** "
            "churn and student-outreach model, and an oil and gas Google ADK agent."
        ),
        "roles": [
            {
                "company": "prismbase.ai",
                "title": "Principal AI Engineer, Contract",
                "dates": "Jan 2026 – Present",
                "location": "Remote",
                "highlights": [
                    "Built a real-time **LC-MS** monitoring application for a biotech client on a live fleet of instruments: interpretable scoring from rolling TIC CV% and intensity, Streamlit, Thermo .raw replay (under NDA).",
                    "Built student-outreach and churn pipelines for **Collegis Education** on CRM, Google Analytics, and SIS data: inherited a stalled \"not enough data\" verdict, removed target leakage, rebuilt prediction-time features with PII redaction, reached **0.81** test AUC, shipped Looker Studio outputs for leadership, and the model output went into Salesforce.",
                    "Built a **Google ADK** agent for an oil and gas client as sole engineer under NDA: text, speech and photos in, cleaned data loaded into WellView. Engineering complete, deploying on Google Cloud.",
                    "Built **LangGraph** and **LangChain** specialist-agent workflows with typed state, conditional edges, and replayable run history.",
                    "Built the REST and WebSocket service layer reused across engagements: API key auth, per-IP rate limiting, request correlation IDs, and separate liveness and readiness checks.",
                ],
            },
            {
                "company": "Independent AI Engineering and Open-Source Projects",
                "title": "Independent AI Engineer",
                "dates": "Mar 2025 – Dec 2025",
                "location": "Remote",
                "highlights": [
                    "Public GitHub repositories only; no client or employer claimed for this period.",
                    "Built an enterprise LangChain workbench with multi-agent routing, hybrid RAG, and local LLMs.",
                    "Built **GameEdge-Intelligence**, a sports-betting analytics platform with BERT sentiment analysis, RFM segmentation, churn modeling, FastAPI, Next.js, and WebSocket feeds.",
                    "Built computer-vision and RAG projects including VisionDetect (object detection behind a REST inference API), a fall-risk detector using MediaPipe pose estimation, and a local LangChain plus FAISS RAG demo.",
                ],
            },
            {
                "company": "SentriLock",
                "title": "Data Scientist (Contract, Flex Hours)",
                "dates": "Jun 2022 – Mar 2025",
                "location": "Remote",
                "highlights": [
                    "Lead data scientist on **2.5TB+** of production data on Google Cloud (**Vertex AI**, **BigQuery**, **Cloud Functions**).",
                    "Company-wide train, evaluate and deploy path on **Vertex AI Pipelines** and **Cloud Composer**; model rollout time down **30%**.",
                    "Predictive maintenance and risk models on device telemetry cut failures **80%** and downtime **35%**; cloud cost down **50%**.",
                    "Built shared, vetted feature sets for large tabular problems so each new model started from trusted signals, plus listing and access-event data products and Looker dashboards for real estate associations and customers.",
                ],
            },
            {
                "company": "Infosys",
                "title": "Senior Data Science Consultant (Contract, Concurrent)",
                "dates": "Jun 2022 – Feb 2024",
                "location": "Remote",
                "highlights": [
                    "**Morgan Stanley**: **RAG** (**LangChain**, **GPT**, **BigQuery**) document search across **millions** of financial documents; chunking and retrieval tuned against a client-provided labeled query set.",
                    "**US Bank**: fraud models (anomaly detection plus supervised classification) on the live high-volume payment scoring path.",
                    "**Wells Fargo**: quality-control review of Digital Analytics work against quality and compliance standards.",
                    "**Lumen**: fulfillment-risk and next-best-action models. **Verizon**: led an **8-person** offshore team; monthly chaos-engineering reports with an executive briefing.",
                    "Technical discovery, solution architecture, and executive presentations on those engagements.",
                ],
            },
            {
                "company": "Chegg Skills (formerly Thinkful)",
                "title": "Mentor",
                "dates": "May 2022 – Oct 2023",
                "location": "Remote",
                "highlights": [
                    "Part-time **Mentor**, concurrent with a data science role. Mentored under 10 students in recurring 1:1 sessions.",
                    "Capstone code and analysis reviews in Python and SQL: data cleaning, feature construction, model choice, and evaluation criteria.",
                ],
            },
            {
                "company": "CyberData Technologies Inc",
                "title": "Data Scientist",
                "dates": "Jan 2021 – Jun 2022",
                "location": "Remote",
                "highlights": [
                    "Raised fraud detection accuracy **30%** on **20TB+** databases under federal security requirements; moved models from SAS to Python (Spark, SQL, Databricks).",
                    "Built ingestion, feature engineering and real-time fraud detection pipelines on distributed Spark clusters (Azure, Spark, Kafka).",
                    "Built NLP pipeline prototypes and shared libraries for federal document intelligence and compliance monitoring (Python, Spark, Azure).",
                ],
            },
            {
                "company": "Georgia Department of Public Health",
                "title": "Data Analyst",
                "dates": "Apr 2017 – Dec 2020",
                "location": "Augusta, GA",
                "highlights": [
                    "Cut reporting cycle time **30%** by replacing manual processing with Python and SQL on public health data.",
                    "Built data visualizations and recurring reports used in operational decisions, in HIPAA-compliant systems.",
                ],
            },
        ],
        "featured_projects": [
            {
                "name": "FieldBrief",
                "url": "https://github.com/cdtalley/FieldBrief",
                "period": "",
                "one_liner": (
                    "Forward-deployed demo on synthetic utility telemetry: cited field "
                    "briefs, human approval on the write path, and a golden-set regression gate."
                ),
            },
            {
                "name": "leakage-audit",
                "url": "https://github.com/cdtalley/leakage-audit",
                "period": "",
                "one_liner": (
                    "Library and CLI that flags target, temporal, and post-outcome leakage. "
                    "The public code runs on synthetic data. It followed the **Collegis Education** "
                    "churn engagement, where an inherited model used a post-outcome column."
                ),
            },
            {
                "name": "governed-text2sql",
                "url": "https://github.com/cdtalley/governed-text2sql",
                "period": "",
                "one_liner": (
                    "LLM-written SQL is parsed and allowlisted before it runs on a "
                    "read-only connection. The database in the repo is synthetic."
                ),
            },
            {
                "name": "agent-eval-harness",
                "url": "https://github.com/cdtalley/agent-eval-harness",
                "period": "",
                "one_liner": (
                    "CI regression gate for tool-using agents: golden tool-call checks "
                    "and an LLM judge scored on a held-out split. Synthetic cases."
                ),
            },
        ],
        "education": [
            {
                "institution": "University of Georgia",
                "degree": "Bachelor of Science",
                "dates": "Aug 2011 – May 2015",
                "detail": "Athens, GA — GPA **3.8**",
            },
            {
                "institution": "Chegg Skills (formerly Thinkful)",
                "degree": "Data Science Bootcamp",
                "dates": "2019 – 2020",
                "detail": "",
            },
        ],
        "skills": [
            "Python",
            "Git",
            "Data science",
            "SQL",
            "Statistics",
            "Data analysis",
            "Machine learning",
            "AI/ML",
            "Generative AI",
            "LangChain",
            "LangGraph",
            "Google ADK",
            "BigQuery",
            "Google Cloud Platform (GCP)",
            "Vertex AI",
            "Cloud computing",
            "Docker",
            "MLOps / pipelines",
            "Data engineering (Spark, Kafka, Databricks)",
            "RAG & multi-agent systems",
        ],
    },
    "adk_expertise": {
        "summary": (
            "Hands-on with **google-adk** in Python: `Agent` / `LlmAgent`, "
            "`sub_agents`, LLM-driven **transfer_to_agent** delegation, and custom "
            "**function tools** that return structured JSON for grounded answers."
        ),
        "patterns_i_apply": [
            "Root **concierge** + specialized sub-agents (technical vs executive tone).",
            "Explicit **descriptions** on each agent so routing stays interpretable.",
            "Tools as the **source of truth** for portfolio facts (this repo’s pattern).",
            "Separation of **data** (`portfolio_data.py`) from **behavior** (`agent.py`).",
            "Gemini model selection for latency/cost trade-offs (`gemini-2.0-flash` here).",
        ],
        "deployment_notes": [
            "Local iteration with `adk web` / `adk run`; production paths per ADK docs "
            "(e.g., Cloud Run, Vertex AI Agent Engine, `adk api_server`).",
        ],
    },
    "signature_claims": [
        {
            "claim": (
                "Drake Talley combines **Fortune 500 delivery** (RAG at Morgan Stanley, "
                "fraud models at U.S. Bank, federal fraud ML at 20TB+) with **hands-on "
                "agent engineering**: this ADK repo and **fraud-agent-orchestrator** "
                "show how he builds agent systems with tools, policy gates and audit trails."
            ),
            "evidence_hooks": [
                "**Morgan Stanley** RAG document search via **Infosys** (LangChain + GPT + BigQuery).",
                "**U.S. Bank** fraud models on the live payment scoring path (via Infosys).",
                "**CyberData**: **+30%** fraud accuracy on **20TB+** under federal security requirements.",
                "Public **multi-agent** systems: `fraud-agent-orchestrator` (OPA, audit trail); this **ADK** portfolio.",
            ],
        }
    ],
    "capabilities": {
        "google_adk_and_agents": [
            "Multi-agent hierarchies, delegation, and workflow-friendly boundaries",
            "Tool design: schemas, safe defaults, structured returns for RAG-style facts",
            "Prompting for transfer: when to escalate vs answer from tools",
            "Patterns portable to Vertex / enterprise Gemini deployments",
        ],
        "evaluation_and_reliability": [
            "Offline agent eval harnesses (task suites, rubrics, regression checks)",
            "Online guardrails: escalation, allowlists, PII-aware tool policies",
            "Observability hooks: trace agent + tool path for debugging",
        ],
        "software_engineering": [
            "Typed Python, modular packages, CI-friendly layout",
            "APIs and batch pipelines adjacent to agent endpoints",
            "Security basics: secrets out of code, least-privilege tool access",
        ],
        "ml_and_data": [
            "Strong stats/ML foundation for ranking, forecasting, and uplift measurement",
            "Judgment on when **not** to use an LLM (deterministic tools win)",
        ],
    },
    "this_repository": {
        "title": "Public ADK portfolio (GitHub)",
        "purpose": (
            "A **live, conversational** portfolio: run **ADK Web** or "
            "`adk api_server` + **`recruiter_demo`** UI, select `drake_talley_adk`, and "
            "explore synthetic **RevOps**, **Meridian BSA/AML**, and case-study scenarios "
            "while inspecting **Google ADK** code."
        ),
        "stack": [
            "google-adk",
            "Google Gemini (via ADK)",
            "Python 3.10+",
            "Optional: Vite + React UI (`recruiter_demo/`) proxied to ADK `/run` and `/apps`.",
        ],
        "what_to_look_for_in_code": [
            "`root_agent` with `sub_agents` — concierge + `technical_proof` + `executive_voice`.",
            "`revops_lead_orchestrator` + partitioned `REVOPS_TOOLS_*` — sales lead triage subgraph.",
            "`aml_alert_orchestrator` + partitioned `AML_TOOLS_*` — **Meridian (synthetic)** BSA/AML triage subgraph.",
            "`get_verified_track_record` — résumé facts separated from synthetic vignettes.",
            "`portfolio_tools.py` / `portfolio_data.py` — knowledge API + data inventory.",
        ],
    },
    "case_studies": [
        {
            "slug": "healthcare-prior-auth-copilot",
            "synthetic": True,
            "industry": "Healthcare / payers",
            "scenario_label": "Illustrative scenario (synthetic)",
            "fictional_org": "ApexCare Health Plan (synthetic)",
            "title": "Prior-authorization copilot with clinical-policy tools",
            "problem": (
                "Clinical ops drowning in prior-auth backlog; nurses spending "
                "25+ minutes per case toggling between policy PDFs and EHR snippets."
            ),
            "approach": [
                "Mapped intents to **tool-only** actions (policy lookup, checklist) "
                "before generative paraphrase.",
                "ADK **sub-agent** for 'policy specialist' vs 'documentation drafter' "
                "with transfer on ambiguity.",
                "Human-in-the-loop submit gate; full audit trail on tool calls.",
                "Offline eval: 420 synthetic cases + rubric scoring for citation accuracy.",
            ],
            "impact": (
                "Synthetic benchmark: **−38%** median handle time on scripted cases; "
                "**+12 pts** rubric-based correctness vs baseline chat-only agent."
            ),
            "adk_patterns": [
                "sub_agents",
                "transfer_to_agent",
                "function_tools",
                "structured_tool_outputs",
            ],
            "tech": ["google-adk", "Gemini", "Python", "policy retrieval tools (stub)"],
        },
        {
            "slug": "fintech-compliance-analyst",
            "synthetic": True,
            "industry": "Financial services",
            "scenario_label": "Illustrative scenario (synthetic)",
            "fictional_org": "Harborline Capital Markets (synthetic)",
            "title": "Regulatory Q&A agent with citation-first answers",
            "problem": (
                "Front-office staff asking repeated compliance questions; answers "
                "inconsistent; risk of uncited guidance."
            ),
            "approach": [
                "Every answer required **citations** from tool-returned clause IDs.",
                "Router agent transfers to **enforcement** vs **AML** sub-agent "
                "based on query class.",
                "Red-team suite for prompt injection and 'bypass citation' attempts.",
            ],
            "impact": (
                "Synthetic regression suite: **96%** citation presence on held-out "
                "questions; escalations reduced **44%** in tabletop exercise vs manual."
            ),
            "adk_patterns": [
                "multi_agent_routing",
                "transfer_to_agent",
                "tool_mandatory_citations",
            ],
            "tech": ["google-adk", "Gemini", "Python", "vector + metadata filters (stub)"],
        },
        {
            "slug": "retail-merchant-assistant",
            "synthetic": True,
            "industry": "Retail / e-commerce",
            "scenario_label": "Illustrative scenario (synthetic)",
            "fictional_org": "Northwind Outfitters Co. (synthetic)",
            "title": "Merchant assistant: promotions, inventory, and catalog QA",
            "problem": (
                "Category managers losing time on spreadsheet pivots and ad-hoc "
                "Slack questions; promo mistakes costly."
            ),
            "approach": [
                "Tools for **SKU lookup**, promo eligibility math, and guardrailed "
                "copy suggestions.",
                "Parallel **read-only** tools vs **draft** tools (role-scoped).",
                "Weekly eval on merchant tasks with $ impact proxy (synthetic ledger).",
            ],
            "impact": (
                "Synthetic pilot metrics: **−27%** time-to-answer for catalog tasks; "
                "**zero** policy violations in 30-day simulated traffic vs 3 in baseline."
            ),
            "adk_patterns": [
                "tool_rbac_pattern",
                "single_root_with_tools",
                "evaluation_loop",
            ],
            "tech": ["google-adk", "Gemini", "Python", "catalog APIs (stub)"],
        },
        {
            "slug": "industrial-maintenance-triage",
            "synthetic": True,
            "industry": "Industrial / manufacturing",
            "scenario_label": "Illustrative scenario (synthetic)",
            "fictional_org": "VulcanForge Manufacturing (synthetic)",
            "title": "Equipment triage agent for line technicians",
            "problem": (
                "Downtime expensive; junior techs unsure which runbook step applies; "
                "expert calls at 2am."
            ),
            "approach": [
                "Sensor + work-order tools feeding a **diagnostic** sub-agent.",
                "Escalation agent drafts handoff memo with **tool-trace** for experts.",
                "Offline tests on historical fault labels (synthetic dataset).",
            ],
            "impact": (
                "Synthetic replay: **+18%** first-fix rate on tier-1 faults; "
                "**−31%** expert escalations in simulation."
            ),
            "adk_patterns": [
                "sequential_handoff_narrative",
                "sub_agents",
                "tool_tracing_for_ops",
            ],
            "tech": ["google-adk", "Gemini", "Python", "IoT / CMMS integrations (stub)"],
        },
        {
            "slug": "insurance-claims-summarizer",
            "synthetic": True,
            "industry": "Insurance",
            "scenario_label": "Illustrative scenario (synthetic)",
            "fictional_org": "Summit Mutual General (synthetic)",
            "title": "Claims summarization with factuality checks",
            "problem": (
                "Adjusters reading long FNOL packages; inconsistent summaries; "
                "slow routing to specialty teams."
            ),
            "approach": [
                "Chunked retrieval + **tool-extracted** entities (dates, parties, amounts).",
                "Secondary **verifier** sub-agent compares summary bullets to tool JSON.",
                "Structured output schema for downstream case management.",
            ],
            "impact": (
                "Synthetic eval: **92%** bullet-level factual match vs reference; "
                "**−41%** reading time in reader study mock."
            ),
            "adk_patterns": [
                "verifier_sub_agent",
                "structured_outputs",
                "transfer_to_agent",
            ],
            "tech": ["google-adk", "Gemini", "Python", "document store (stub)"],
        },
        {
            "slug": "adk-evaluation-factory",
            "synthetic": True,
            "industry": "Cross-industry (platform)",
            "scenario_label": "Illustrative pattern library (synthetic)",
            "fictional_org": "Internal agent platform (synthetic)",
            "title": "ADK evaluation factory for agent regressions",
            "problem": (
                "Teams shipping prompt tweaks without catching regressions across "
                "tools and transfer paths."
            ),
            "approach": [
                "Scenario JSON per agent + golden tool-call expectations.",
                "CI job invoking ADK runner (stub) on PR; rubric + auto-judge.",
                "Versioned prompts and per-agent eval dashboards.",
            ],
            "impact": (
                "Synthetic org metrics: **−63%** production incidents tied to bad "
                "releases in postmortem log; **2×** weekly ship rate with same headcount."
            ),
            "adk_patterns": [
                "multi_agent_in_ci",
                "tool_call_assertions",
                "transfer_path_coverage",
            ],
            "tech": ["google-adk", "Python", "CI (GitHub Actions / stub)"],
        },
    ],
    "interview_themes": {
        "agents_adk": [
            "I've shipped **multi-agent** patterns in production-minded code—LangChain "
            "enterprise workbench, **fraud-agent-orchestrator** (Intake → Risk → Policy + "
            "**OPA**), and this **Google ADK** repo with explicit **transfer** and tools.",
            "ADK is how I want to standardize **Gemini + Vertex** agent apps: composable, "
            "testable, reviewable.",
        ],
        "evaluation": [
            "On federal fraud work, success meant **measured lift**, "
            "explainability, and exec trust—not leaderboard scores alone.",
            "Portfolio **case_studies** are synthetic; **verified_track_record** is where "
            "real metrics live.",
        ],
        "leadership": [
            "At **Verizon** via Infosys I led an **8-person** offshore data science team "
            "whose models fed the monthly resilience briefing.",
            "I translate model behavior into **policy and operations**—rules adopted, "
            "downtime avoided, dollars saved.",
        ],
        "technical_screen": [
            "This repo is runnable **Google ADK**: **multi-agent** composition, "
            "**tool-grounded** résumé data, RevOps + synthetic **Meridian** AML triage.",
            "Production ML on **Vertex / BigQuery** at scale; agent work is **test-backed** "
            "(`pytest` on tools) and **trace-visible** in `recruiter_demo`.",
            "**get_verified_track_record** = résumé facts; **case_studies** = synthetic ADK vignettes only.",
        ],
    },
}

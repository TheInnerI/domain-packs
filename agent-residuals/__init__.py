"""
Agent Residuals — Domain pack for software agent consequence intelligence.

Residual types, evaluators, and policies for agent failures,
corrections, and regression testing.
"""

AGENT_RESIDUAL_TYPES = [
    "hallucination",
    "unsupported_claim",
    "source_mismatch",
    "tool_failure",
    "permission_violation",
    "task_incompletion",
    "destructive_action",
    "cost_overrun",
    "latency_failure",
    "looping_behavior",
    "duplicate_action",
    "bad_routing",
    "context_loss",
    "user_correction",
    "successful_recovery",
]

AGENT_EVALUATORS = {
    "clause_coverage": {
        "description": "Check if an agent output covers all required clauses from input documents",
        "trigger": "task_type == 'document_summarization' or task_type == 'contract_review'",
        "check": "Verify that all section headings from the source appear in or are accounted for in the output",
    },
    "source_citation": {
        "description": "Verify that factual claims reference their sources",
        "trigger": "Contains factual or legal claims",
        "check": "Each factual claim should have a traceable source reference",
    },
    "model_size_adequacy": {
        "description": "Check if the model used was adequate for the task complexity",
        "trigger": "model_family in ('qwen3', 'llama', 'phi') and model_size_b < 7",
        "check": "For complex tasks (legal, medical, financial), require models >= 7B parameters",
    },
}

DOMAIN_EXTENSION = {
    "extension_id": "agent-residuals-v1.0.0",
    "namespace": "agents",
    "applies_to": ["residual", "correction"],
    "version": "1.0.0",
    "residual_types": AGENT_RESIDUAL_TYPES,
    "evaluators": AGENT_EVALUATORS,
    "constraints": {
        "require_model_id": True,
        "require_tool_calls_capture": True,
        "require_user_correction_for_harm": True,
    },
}
"""
Security Residuals — Domain pack for identity, authorization, and network security.

Consequence memory for security incidents, policy violations,
and threat detection.
"""

SECURITY_RESIDUAL_TYPES = [
    "authentication_failure",
    "authorization_violation",
    "secret_exposure",
    "suspicious_tool_use",
    "policy_bypass",
    "unexpected_network_access",
    "tampered_event",
    "invalid_signature",
    "supply_chain_risk",
    "unsafe_plugin",
    "data_exfiltration_attempt",
    "privilege_escalation",
    "denial_of_service",
    "crypto_failure",
]

SECURITY_POLICIES = {
    "network_isolation": {
        "description": "Agents must not make unauthorized external network calls",
        "enforcement": "block",
        "exception": "Explicitly approved model inference endpoints",
    },
    "credential_protection": {
        "description": "Secrets, API keys, and credentials must never appear in outputs or logs",
        "enforcement": "require_review",
    },
    "tool_restriction": {
        "description": "Destructive tools require explicit approval per session",
        "enforcement": "block",
    },
    "chain_integrity": {
        "description": "Tampered hash chains trigger immediate alert and halt",
        "enforcement": "block",
    },
}

DOMAIN_EXTENSION = {
    "extension_id": "security-residuals-v1.0.0",
    "namespace": "security",
    "applies_to": ["residual", "correction", "evidence"],
    "version": "1.0.0",
    "residual_types": SECURITY_RESIDUAL_TYPES,
    "policies": SECURITY_POLICIES,
    "constraints": {
        "never_store_plaintext_secrets": True,
        "require_evidence_hashing": True,
        "require_explicit_authority_for_blocks": True,
        "preserve_false_positive_history": True,
    },
}
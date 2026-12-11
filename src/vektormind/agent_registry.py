"""Agent Registry (Phase 1 stub, Agno-style authorization model).

Every agent carries: identity, role, allowed tools, allowed data,
approval requirement, and an audit trail. No agent gets everything.
"""

AGENTS = {
    "scout": {
        "role": "read product/trend data",
        "allowed_tools": ["mcp.shopify.read", "mcp.github.read"],
        "allowed_data": ["products", "trends"],
        "approval_required": False,
    },
    "architect": {
        "role": "inspect code",
        "allowed_tools": ["mcp.github.read"],
        "allowed_data": ["code"],
        "approval_required": False,
    },
    "hermes": {
        "role": "orchestrate",
        "allowed_tools": ["mcp.github.read", "mcp.supabase.read"],
        "allowed_data": ["tasks", "memory"],
        "approval_required": True,
    },
}


def can_use(agent: str, tool: str) -> bool:
    return tool in AGENTS.get(agent, {}).get("allowed_tools", [])


# Roadmap step 2 — policy per capability (Day Two briefing, Oct 10, 2026).
# A prompt saying "don't modify anything" is not a security boundary.
CAPABILITY_POLICY = {
    "read_public_docs": "allowed",
    "inspect_project_files": "scoped_access",
    "read_shopify_products": "read_only",
    "modify_source_code": "approval_or_authorized_task",
    "change_database_records": "approval_required",
    "modify_shopify_products_or_orders": "approval_required",
    "deploy_to_production": "approval_required",
    "access_secrets": "only_authorized_integrations",
}


def capability_policy(capability: str) -> str:
    """Default policy for a capability. Unknown capabilities are denied."""
    return CAPABILITY_POLICY.get(capability, "denied")


# Day Four briefing (Oct 13, 2026): agent profiles, borrowed from the
# OpenHands pattern (v1.25.0 bulk LLM profiles; v1.19.0 MCP-scoped
# profiles). Each profile defines the model + provider, permitted tools,
# read/write permissions, required approval level, timeout + retry
# policy, expected task type, and scoped MCP servers. A research agent
# gets web-search + read-only repo access; a coding agent gets a
# temporary working branch. Neither inherits production deployment
# privileges. No profile may deploy — deploy stays approval_required
# in CAPABILITY_POLICY and human-approved.
AGENT_PROFILES = {
    "scout": {
        "model": "gemini-3.8-flash",
        "provider": "google",
        "permitted_tools": ["mcp.shopify.read", "mcp.github.read"],
        "permissions": "read_only",
        "approval_level": "none",
        "timeout_seconds": 120,
        "retry_policy": "retry_once_on_transient_error",
        "expected_task_type": "research",
        "scoped_mcp_servers": ("shopify", "github"),
    },
    "architect": {
        "model": "gemini-3.8-flash",
        "provider": "google",
        "permitted_tools": ["mcp.github.read"],
        "permissions": "read_only",
        "approval_level": "none",
        "timeout_seconds": 300,
        "retry_policy": "retry_once_on_transient_error",
        "expected_task_type": "code_inspection",
        "scoped_mcp_servers": ("github",),
    },
    "hermes": {
        "model": "gemini-3.8-flash",
        "provider": "google",
        "permitted_tools": ["mcp.github.read", "mcp.supabase.read"],
        "permissions": "read_only",
        "approval_level": "approval_required_for_writes",
        "timeout_seconds": 600,
        "retry_policy": "retry_once_on_transient_error",
        "expected_task_type": "orchestration",
        "scoped_mcp_servers": ("github", "supabase"),
    },
    "coder": {
        "model": "gemini-3.8-flash",
        "provider": "google",
        "permitted_tools": ["mcp.github.read", "mcp.github.write_branch"],
        "permissions": "write_to_temporary_branch_only",
        "approval_level": "approval_required_for_merge",
        "timeout_seconds": 900,
        "retry_policy": "retry_once_on_transient_error",
        "expected_task_type": "coding",
        "scoped_mcp_servers": ("github",),
    },
}


def agent_profile(agent: str) -> dict:
    """Return the recorded profile for an agent. Unknown agents have none."""
    profile = AGENT_PROFILES.get(agent)
    return dict(profile) if profile is not None else {}


def agent_may_deploy(agent: str) -> bool:
    """No agent profile grants deployment. Deploy always needs a human."""
    return False

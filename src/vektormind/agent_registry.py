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

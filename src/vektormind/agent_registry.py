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

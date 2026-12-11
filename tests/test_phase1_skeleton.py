def test_router_returns_a_known_provider():
    from vektormind.model_router import PROVIDERS, route

    assert route("coding") in PROVIDERS
    assert route("offline") in PROVIDERS


def test_registry_denies_unlisted_tools():
    from vektormind.agent_registry import can_use

    assert can_use("scout", "mcp.shopify.read") is True
    assert can_use("scout", "mcp.shopify.write") is False
    assert can_use("architect", "mcp.supabase.write") is False


def test_action_gateway_requires_approval_for_state_changes():
    from vektormind.action_gateway import handling, needs_approval

    assert needs_approval("deploy") is True
    assert needs_approval("send_message") is True
    assert needs_approval("modify_production_data") is True
    assert handling("read_public_docs") == "automatic"
    assert handling("unknown_action") == "block_or_explicit_review"

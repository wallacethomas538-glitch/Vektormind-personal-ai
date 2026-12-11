def test_health_reports_unknown_version_honestly():
    from vektormind.health import check

    report = check()
    assert report["installed_version"] == "UNKNOWN"
    assert report["status"] == "UNKNOWN"
    assert report["version_matches_reference"] is False


def test_health_confirms_matching_version():
    from vektormind.health import check

    report = check(installed_version="1.0.2", providers_configured=["openrouter"])
    assert report["status"] == "OK"
    assert report["version_matches_reference"] is True


def test_capability_policy():
    from vektormind.agent_registry import capability_policy

    assert capability_policy("read_public_docs") == "allowed"
    assert capability_policy("read_shopify_products") == "read_only"
    assert capability_policy("deploy_to_production") == "approval_required"
    assert capability_policy("access_secrets") == "only_authorized_integrations"
    assert capability_policy("unknown_capability") == "denied"


def test_router_record():
    from vektormind.model_router import route_with_record

    record = route_with_record("coding", sensitive=True)
    assert record["provider"] == "gemini-3.8-flash"
    assert record["sensitive"] is True
    assert record["fallback_used"] is False
    assert "quota_error" in record
    assert "estimated_cost" in record


def test_local_inference_is_private_and_not_installed():
    from vektormind.local_inference import describe

    service = describe()
    assert service["engine"] == "llama.cpp"
    assert service["engine_version"] == "1.1.1"
    assert service["private"] is True
    assert service["status"] == "NOT_INSTALLED"


def test_gateway_preview_audit_and_destination_binding():
    from vektormind.action_gateway import AuditLog, check_destination, preview

    p = preview("deploy", "production", "release 1.0")
    assert p["handling"] == "approval_required"
    assert p["approved"] is False
    assert check_destination("alice@example.com", "alice@example.com") is True
    assert check_destination("alice@example.com", "bob@example.com") is False

    log = AuditLog()
    entry = log.record("deploy", "approved", result="ok")
    assert entry in log.entries
    assert len(log.entries) == 1

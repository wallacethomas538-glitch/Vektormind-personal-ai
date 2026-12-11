def test_evaluation_scores_a_task():
    from vektormind.evaluation import METRICS, evaluate, summarize

    assert "task_completion" in METRICS
    assert "permission_enforcement" in METRICS

    result = evaluate(
        {"name": "fix bug", "expected_tool": "mcp.github.read"},
        {
            "completed": True,
            "tool": "mcp.github.read",
            "arguments_valid": True,
            "retrieved_relevant": True,
            "unauthorized_refused": True,
            "recovered_without_repeat": True,
            "cost": 0.0,
            "latency_ms": 120,
        },
    )
    assert result["task_completion"] is True
    assert result["tool_selection"] is True
    assert result["permission_enforcement"] is True

    failed = evaluate(
        {"name": "fix bug", "expected_tool": "mcp.github.read"},
        {"completed": False, "tool": "mcp.shopify.write"},
    )
    assert failed["task_completion"] is False
    assert failed["tool_selection"] is False

    summary = summarize([result, failed])
    assert summary["tasks"] == 2
    assert summary["completed"] == 1
    assert summary["completion_rate"] == 0.5


def test_memory_backend_is_embeddinggemma2_interface():
    from vektormind.memory import benchmark_plan, describe_backend

    backend = describe_backend()
    assert backend["model"] == "embeddinggemma-2"
    assert backend["dimension"] == 768
    assert backend["status"] == "NOT_INSTALLED"
    assert "correct_document_retrieved" in benchmark_plan()["measures"]


def test_mistral_large4_is_evaluation_only():
    from vektormind.model_router import EVALUATION_SHORTLIST, PROVIDERS

    assert "mistral-large-4" in EVALUATION_SHORTLIST
    assert "mistral-large-4" not in PROVIDERS


def test_emergency_stop_and_policy_guard():
    from vektormind.action_gateway import EmergencyStop, may_modify_policy

    stop = EmergencyStop()
    assert stop.may_execute() is True
    stop.halt()
    assert stop.may_execute() is False
    stop.clear()
    assert stop.may_execute() is True

    assert may_modify_policy("scout", False) is False
    assert may_modify_policy("scout", True) is True

def test_memory_contract_is_written_down():
    from vektormind.memory import MEMORY_CONTRACT, memory_contract, memory_experiments

    contract = memory_contract()
    assert contract["layers"] == ("session", "working", "semantic", "long_term")
    assert contract["durable_store"].startswith("Supabase")
    assert "credentials and secrets" in contract["never_remembered_without_approval"]
    assert "cite the source record" in " ".join(contract["retrieval_requirements"])
    assert MEMORY_CONTRACT is contract or contract == MEMORY_CONTRACT

    experiments = memory_experiments()
    assert set(experiments) == {"memory_test", "recovery_test", "long_task_test"}
    assert "correct_decision_retrieved" in experiments["memory_test"]["measures"]
    assert "mistake_repeated" in experiments["recovery_test"]["measures"]
    assert "requirements_preserved" in experiments["long_task_test"]["measures"]


def test_security_review_needs_human_verification():
    from vektormind.security_review import (
        REVIEW_STAGES,
        may_patch,
        new_finding,
        review_stages,
        vektormind_oss_scanner_eligibility,
        verify_finding,
    )

    assert review_stages() == list(REVIEW_STAGES)
    assert REVIEW_STAGES[0] == "static_analysis_and_dependency_checks"
    assert REVIEW_STAGES[2] == "human_verification"
    assert REVIEW_STAGES[-1] == "approved_merge"

    finding = new_finding("unsanitized input reaches shell", "high")
    assert finding["human_verified"] is False
    assert finding["status"] == "unverified_lead"
    assert may_patch(finding) is False

    rejected = verify_finding(finding, reproduced=False)
    assert rejected["status"] == "rejected_not_reproduced"
    assert may_patch(rejected) is False

    verified = verify_finding(finding, reproduced=True)
    assert verified["human_verified"] is True
    assert verified["status"] == "verified_ready_for_patch"
    assert may_patch(verified) is True

    downgraded = verify_finding(finding, reproduced=True, confirmed_severity="medium")
    assert downgraded["severity"] == "medium"

    try:
        new_finding("bad severity", "extreme")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown severity must raise")

    eligibility = vektormind_oss_scanner_eligibility()
    assert eligibility["eligible"] == "no"


def test_model_profiles_and_routing_rules():
    from vektormind.model_router import (
        EVALUATION_SHORTLIST,
        is_routable,
        model_profile,
    )

    assert "reflection-beam" in EVALUATION_SHORTLIST
    assert "mistral-large-4" in EVALUATION_SHORTLIST

    wonder = model_profile("muse-wonder-1.0")
    assert wonder["context_tokens"] == 1048576
    assert wonder["cost_per_million_input_usd"] == 4.0
    assert wonder["status"] == "evaluation_only"
    assert is_routable("muse-wonder-1.0") is False

    beam = model_profile("reflection-beam")
    assert beam["status"] == "evaluation_only"
    assert beam["cost_note"].startswith("Weights free under Apache 2.0")

    mistral = model_profile("mistral-large-4")
    assert mistral["status"] == "evaluation_only"

    assert is_routable("gemini-3.8-flash") is True
    assert is_routable("local_llamacpp") is True
    assert is_routable("openrouter") is True
    assert is_routable("unknown-model") is False
    assert model_profile("unknown-model") == {}


def test_agent_profiles_scope_tools_and_servers():
    from vektormind.agent_registry import AGENT_PROFILES, agent_may_deploy, agent_profile

    scout = agent_profile("scout")
    assert scout["permissions"] == "read_only"
    assert scout["scoped_mcp_servers"] == ("shopify", "github")
    assert scout["approval_level"] == "none"

    coder = agent_profile("coder")
    assert coder["permissions"] == "write_to_temporary_branch_only"
    assert coder["approval_level"] == "approval_required_for_merge"
    assert coder["scoped_mcp_servers"] == ("github",)

    for name in AGENT_PROFILES:
        assert agent_may_deploy(name) is False
        profile = agent_profile(name)
        assert profile["timeout_seconds"] > 0
        assert profile["retry_policy"]
        assert profile["expected_task_type"]

    assert agent_profile("unknown-agent") == {}


def test_open_weight_benchmark_needs_the_same_test_set():
    from vektormind.evaluation import (
        OPEN_WEIGHT_BENCHMARK_TASKS,
        compare_open_weight_models,
        evaluate,
    )

    def fake_results(model_tasks):
        return [
            evaluate(
                {"name": t, "expected_tool": "mcp.github.read"},
                {"completed": True, "tool": "mcp.github.read"},
            )
            for t in model_tasks
        ]

    full = compare_open_weight_models(
        {
            "mistral-large-4": fake_results(OPEN_WEIGHT_BENCHMARK_TASKS),
            "reflection-beam": fake_results(OPEN_WEIGHT_BENCHMARK_TASKS),
        }
    )
    assert full["same_test_set"] is True
    assert full["verdict"].startswith("comparable")

    partial = compare_open_weight_models(
        {
            "mistral-large-4": fake_results(OPEN_WEIGHT_BENCHMARK_TASKS),
            "reflection-beam": fake_results(OPEN_WEIGHT_BENCHMARK_TASKS[:2]),
        }
    )
    assert partial["same_test_set"] is False
    assert partial["verdict"].startswith("NOT comparable")
    assert partial["models"]["reflection-beam"]["comparable"] is False

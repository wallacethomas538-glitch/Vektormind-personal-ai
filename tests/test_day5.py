def test_project_memory_events_and_pre_action_check():
    from vektormind.memory import (
        PROJECT_EVENT_TYPES,
        events_for_project,
        new_project_event,
        pre_action_check,
    )

    assert set(PROJECT_EVENT_TYPES) == {
        "problem",
        "failed_attempt",
        "successful_fix",
        "decision",
        "note",
    }

    events = [
        new_project_event("failed_attempt", "vektorcode",
                          "tried sed on the config, broke parsing",
                          file_path="config.yaml"),
        new_project_event("problem", "vektorcode",
                          "config.yaml has a known duplicate key",
                          file_path="config.yaml"),
        new_project_event("successful_fix", "vektormind",
                          "fixed the router test", file_path="test.py"),
    ]
    warnings = pre_action_check(events, "config.yaml", "edit")
    assert len(warnings) == 2
    assert any("do not repeat" in w for w in warnings)
    assert any("known problem" in w for w in warnings)

    assert pre_action_check(events, "unrelated.py", "edit") == []
    assert len(events_for_project(events, "vektorcode")) == 2
    assert len(events_for_project(events, "vektormind")) == 1

    try:
        new_project_event("guess", "vektorcode", "bad type")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown event type must raise")


def test_security_context_only_narrows():
    from vektormind.action_gateway import (
        ApprovalToken,
        CapabilityGate,
        SecurityContext,
        verify_artifact,
    )

    ctx = SecurityContext("coder", ["mcp.github.read", "mcp.github.write_branch"])
    assert ctx.may_use("mcp.github.read") is True
    assert ctx.may_use("mcp.supabase.read") is False

    narrowed = ctx.narrow(["mcp.github.read"])
    assert narrowed.may_use("mcp.github.read") is True
    assert narrowed.may_use("mcp.github.write_branch") is False
    # Narrowing the copy never widens the original.
    assert ctx.may_use("mcp.github.write_branch") is True

    # A worker asking for more authority is always refused and recorded.
    assert ctx.request_widen("mcp.supabase.read") is False
    assert "mcp.supabase.read" in ctx.widen_attempts
    assert ctx.may_use("mcp.supabase.read") is False

    gate = CapabilityGate(ctx)
    assert gate.allowed("mcp.github.read") is True
    assert gate.allowed("mcp.supabase.read") is False

    token = ApprovalToken("send_message", "wallace", "fp-123", approver="wallace")
    assert token.redeem("send_message", "wallace", "fp-123") is True
    assert token.redeem("send_message", "wallace", "fp-123") is False  # single-use

    other = ApprovalToken("send_message", "wallace", "fp-123", approver="wallace")
    assert other.redeem("send_message", "someone-else", "fp-123") is False
    assert other.redeem("deploy", "wallace", "fp-123") is False
    assert other.redeem("send_message", "wallace", "fp-999") is False

    ok = verify_artifact("patch.diff", {"tests_pass": True, "reviewed": True})
    assert ok["accepted"] is True
    bad = verify_artifact("patch.diff", {"tests_pass": True, "reviewed": False})
    assert bad["accepted"] is False
    assert bad["failed_checks"] == ["reviewed"]


def test_nemotron_models_are_evaluation_only():
    from vektormind.model_router import (
        EVALUATION_SHORTLIST,
        is_routable,
        model_profile,
    )

    assert "nemotron-3.5-lightning" in EVALUATION_SHORTLIST
    assert "nemotron-3.5-super" in EVALUATION_SHORTLIST

    lightning = model_profile("nemotron-3.5-lightning")
    assert lightning["context_tokens"] == 1000000
    assert lightning["status"] == "evaluation_only"
    assert "OpenMDW" in lightning["cost_note"]
    assert is_routable("nemotron-3.5-lightning") is False

    super_vl = model_profile("nemotron-3.5-super")
    assert super_vl["status"] == "evaluation_only"
    assert "249 GB" in super_vl["cost_note"]
    assert is_routable("nemotron-3.5-super") is False


def test_task_state_lives_outside_mcp_sessions():
    from vektormind.task_state import (
        TASK_STATUSES,
        ToolCallTrace,
        add_receipt,
        new_task,
        record_approval,
        request_approval,
        set_status,
        tool_catalog,
    )

    task = new_task("t-1", "fix the router bug", "coder")
    assert task["status"] == "created"
    assert task["receipts"] == []
    assert task["approval_status"] == "not_requested"

    set_status(task, "running")
    add_receipt(task, {"tool": "mcp.github.read", "result": "ok"})
    assert len(task["receipts"]) == 1

    request_approval(task)
    assert task["status"] == "waiting_approval"
    assert task["approval_status"] == "waiting"
    record_approval(task, approved=True)
    assert task["approval_status"] == "approved"

    denied = new_task("t-2", "deploy", "coder")
    request_approval(denied)
    record_approval(denied, approved=False)
    assert denied["approval_status"] == "denied"
    assert denied["status"] == "failed"

    try:
        set_status(task, "vanished")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown task status must raise")
    assert "waiting_approval" in TASK_STATUSES

    trace = ToolCallTrace()
    trace.record("t-1", "coder", "mcp.github.read", "inspect the router")
    trace.record("t-1", "coder", "mcp.github.write_branch", "draft the fix")
    trace.record("t-2", "scout", "mcp.shopify.read", "check products")
    assert len(trace.for_task("t-1")) == 2
    assert trace.for_task("t-1")[0]["reason"] == "inspect the router"
    assert len(trace.for_task("t-2")) == 1

    assert tool_catalog(["b-tool", "a-tool", "b-tool"]) == ["a-tool", "b-tool"]


def test_serving_note_keeps_llm_d_for_scale_only():
    from vektormind.local_inference import SERVING_NOTE, describe

    assert "llm-d" in SERVING_NOTE
    assert "phone" in SERVING_NOTE
    assert describe()["status"] == "NOT_INSTALLED"

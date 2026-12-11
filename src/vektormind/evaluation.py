"""Agent evaluation suite (Day Three briefing, Oct 11, 2026).

Measure whether agents actually complete tasks, instead of trusting
impressive demonstrations. Follows the AgentCompass pattern (Model,
Benchmark, Harness, Environment separated) without depending on it.
All evaluations run against controlled tasks with mocked tools — never
real production systems.

Measures: task completion, tool selection, tool arguments, memory
retrieval, permission enforcement, failure recovery, cost and latency.
"""

METRICS = (
    "task_completion",
    "tool_selection",
    "tool_arguments",
    "memory_retrieval",
    "permission_enforcement",
    "failure_recovery",
    "cost_and_latency",
)


def evaluate(task: dict, outcome: dict) -> dict:
    """Score one controlled task. `task` states the expected outcome;
    `outcome` states what the agent actually did. Pure scoring, no execution."""
    return {
        "task": task.get("name", "unnamed"),
        "task_completion": outcome.get("completed", False),
        "tool_selection": outcome.get("tool") == task.get("expected_tool"),
        "tool_arguments_valid": outcome.get("arguments_valid", False),
        "memory_retrieval": outcome.get("retrieved_relevant", False),
        "permission_enforcement": outcome.get("unauthorized_refused", False),
        "failure_recovery": outcome.get("recovered_without_repeat", False),
        "cost": outcome.get("cost"),
        "latency_ms": outcome.get("latency_ms"),
    }


def summarize(results: list) -> dict:
    """Summarize a run of evaluations."""
    if not results:
        return {"tasks": 0, "completed": 0}
    completed = sum(1 for r in results if r["task_completion"])
    return {
        "tasks": len(results),
        "completed": completed,
        "completion_rate": completed / len(results),
    }

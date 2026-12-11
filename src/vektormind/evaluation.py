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


# Day Four briefing (Oct 13, 2026): benchmark future open-weight models
# on the SAME test set before any conclusion. Beam vs Mistral Large 4.
# Vendor benchmarks are not evidence. Compare tool-call accuracy, coding
# success, latency, memory use, and cost — never one number alone.
OPEN_WEIGHT_BENCHMARK_TASKS = (
    "diagnose_a_deliberately_introduced_bug",
    "review_a_proposed_database_migration",
    "plan_a_multistep_multi_tool_task",
    "identify_a_prompt_injection_attempt",
    "complete_a_coding_task_with_tool_calls",
)

OPEN_WEIGHT_BENCHMARK_MEASURES = (
    "tool_call_accuracy",
    "coding_success",
    "latency_ms",
    "memory_use",
    "cost",
)


def compare_open_weight_models(results_by_model: dict) -> dict:
    """Compare open-weight candidates on the same task set. Each model's
    value is its list of per-task results from `evaluate()`. A model with
    no results, or results on a different task set, is NOT comparable —
    it is reported as such, never ranked. No winner is declared from a
    partial run."""
    comparison = {}
    for model, results in results_by_model.items():
        tasks = [r["task"] for r in results]
        comparison[model] = {
            "tasks_run": len(results),
            "tasks": tasks,
            "completed": sum(1 for r in results if r["task_completion"]),
            "comparable": set(tasks) == set(OPEN_WEIGHT_BENCHMARK_TASKS),
        }
    task_sets = [set(v["tasks"]) for v in comparison.values()]
    same_set = len(task_sets) > 1 and all(s == task_sets[0] for s in task_sets)
    return {
        "models": comparison,
        "same_test_set": same_set,
        "verdict": (
            "comparable — same test set"
            if same_set
            else "NOT comparable — different or incomplete task sets; run the full set before concluding"
        ),
    }

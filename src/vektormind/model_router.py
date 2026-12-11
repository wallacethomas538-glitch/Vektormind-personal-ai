"""Model Router interface (Phase 1 stub).

Ask: "best available model for this task under this budget."
Providers are registered, not hard-coded. No live calls here.
"""

PROVIDERS = ("gemini-3.8-flash", "gemini-4-hydrogen", "openai", "openrouter", "local_llamacpp")

# Day Three briefing (Oct 11, 2026): future evaluation shortlist only.
# Mistral Large 4 — weights released Oct 29, 2026, Mistral Ecosystem
# Open-Weight license (modified MIT), API $0.70/$2.10 per M tokens.
# NOT active, NOT purchased, NOT a core dependency. Evaluate first:
# diagnose a bug, review a migration, plan a multistep task, spot a
# prompt injection, compare quality/latency/cost. 1T params — not a phone model.
EVALUATION_SHORTLIST = ("mistral-large-4",)


def route(task_kind: str, budget: str = "free") -> str:
    """Return a provider name for a task kind. Stub only."""
    if task_kind in ("planning", "coding", "long_context"):
        return "gemini-3.8-flash"
    if task_kind in ("offline", "simple"):
        return "local_llamacpp"
    return "openrouter"


def route_with_record(task_kind: str, sensitive: bool = False, budget: str = "free") -> dict:
    """Route and record what the router decided (Roadmap step 3).

    Records: provider/model, availability/quota errors, latency and
    failure rate, estimated cost, sensitive flag, fallback used.
    No live call is made here; values are the record's defaults.
    """
    provider = route(task_kind, budget)
    return {
        "provider": provider,
        "model": provider,
        "availability_error": None,
        "quota_error": None,
        "latency_ms": None,
        "failure_rate": None,
        "estimated_cost": None,
        "sensitive": sensitive,
        "fallback_used": False,
        "note": "Sensitive requests must not be routed to a free endpoint without checking its terms.",
    }

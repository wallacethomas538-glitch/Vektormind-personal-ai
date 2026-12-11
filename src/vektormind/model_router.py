"""Model Router interface (Phase 1 stub).

Ask: "best available model for this task under this budget."
Providers are registered, not hard-coded. No live calls here.
"""

PROVIDERS = ("gemini-3.8-flash", "gemini-4-hydrogen", "openai", "openrouter", "local_llamacpp")


def route(task_kind: str, budget: str = "free") -> str:
    """Return a provider name for a task kind. Stub only."""
    if task_kind in ("planning", "coding", "long_context"):
        return "gemini-3.8-flash"
    if task_kind in ("offline", "simple"):
        return "local_llamacpp"
    return "openrouter"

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
# Day Four briefing (Oct 13, 2026): Reflection Beam joins the shortlist —
# weights released Oct 16, 2026, Apache 2.0, 501B total / 23B active.
# Same rule: evaluate first, on the same test set as Mistral.
# Nov 1 briefing (catch-up, Oct 14-30): NVIDIA Nemotron 3.5 joins —
# Lightning (text/coding) and Super VL (multimodal). OpenMDW 1.1 license.
EVALUATION_SHORTLIST = (
    "mistral-large-4",
    "reflection-beam",
    "nemotron-3.5-lightning",
    "nemotron-3.5-super",
)


# Day Four briefing (Oct 13, 2026): formalize the model-router interface.
# Every candidate carries one profile: provider, model id, context and
# output limits, tool-calling support, actual cost, latency, task
# completion, data-handling terms, availability and fallback behavior.
# "status" is honest: "active" only for models the router may actually
# call under the free-tier-only rule; paid candidates stay
# "evaluation_only" and are never routed to.
MODEL_PROFILES = {
    "gemini-3.8-flash": {
        "provider": "google",
        "model_id": "gemini-3.8-flash",
        "context_tokens": None,  # UNKNOWN until checked on the account
        "tool_calling": True,
        "cost_per_million_input_usd": 0.75,
        "cost_per_million_output_usd": 3.75,
        "cost_note": "Paid-tier price through Dec 31, 2026, then $1.50/$7.50; free-tier eligibility is per project.",
        "data_terms": "Free-tier data may be used to improve Google's products; do not route credentials or sensitive records.",
        "status": "active",
        "fallback": "gemini-4-hydrogen",
    },
    "gemini-4-hydrogen": {
        "provider": "google",
        "model_id": "gemini-4-hydrogen",
        "context_tokens": None,
        "tool_calling": None,  # UNKNOWN until verified
        "cost_per_million_input_usd": None,
        "cost_per_million_output_usd": None,
        "cost_note": "Free-tier candidate; verify price and quota on the account.",
        "data_terms": "Free-tier data may be used to improve Google's products; do not route credentials or sensitive records.",
        "status": "active",
        "fallback": "local_llamacpp",
    },
    "local_llamacpp": {
        "provider": "local",
        "model_id": "llama.cpp v1.1.1",
        "context_tokens": None,
        "tool_calling": False,
        "cost_per_million_input_usd": 0.0,
        "cost_per_million_output_usd": 0.0,
        "cost_note": "Local inference; no per-token charge. Hardware cost is separate.",
        "data_terms": "Data stays local.",
        "status": "active",
        "fallback": None,
    },
    "openrouter": {
        "provider": "openrouter",
        "model_id": "openrouter :free models (aggregate)",
        "context_tokens": None,
        "tool_calling": None,  # UNKNOWN — varies per free model
        "cost_per_million_input_usd": 0.0,
        "cost_per_million_output_usd": 0.0,
        "cost_note": ":free models only; paid OpenRouter models are never routed under the free-tier-only rule.",
        "data_terms": "Terms vary per model; check the specific free model's terms before routing anything sensitive.",
        "status": "active",
        "fallback": "local_llamacpp",
    },
    "muse-wonder-1.0": {
        "provider": "meta",
        "model_id": "muse-wonder-1.0",
        "context_tokens": 1048576,
        "tool_calling": True,
        "cost_per_million_input_usd": 4.0,
        "cost_per_million_output_usd": 20.0,
        "cost_note": "Paid API ($4/$20 per M, cached input $0.20). Limited free window Dec 8-15, 2026 only — do not depend on it.",
        "data_terms": "Proprietary API; check terms before routing anything sensitive.",
        "status": "evaluation_only",
        "fallback": None,
    },
    "mistral-large-4": {
        "provider": "mistral",
        "model_id": "mistral-large-4",
        "context_tokens": 1000000,
        "tool_calling": True,
        "cost_per_million_input_usd": 0.70,
        "cost_per_million_output_usd": 2.10,
        "cost_note": "API price Dec 2026. Weights on Hugging Face under Mistral Ecosystem Open-Weight (modified MIT).",
        "data_terms": "Check current terms before routing anything sensitive.",
        "status": "evaluation_only",
        "fallback": None,
    },
    "reflection-beam": {
        "provider": "reflection",
        "model_id": "reflection/Beam-1.0-501B-A23B",
        "context_tokens": 1000000,
        "tool_calling": True,
        "cost_per_million_input_usd": None,
        "cost_per_million_output_usd": None,
        "cost_note": "Weights free under Apache 2.0 (Oct 16, 2026); you pay for your own GPUs. BF16 ~1 TB, NVFP4 ~280 GB — not a phone model.",
        "data_terms": "Self-hosted weights; data stays on your hardware when self-hosted.",
        "status": "evaluation_only",
        "fallback": None,
    },
    "nemotron-3.5-lightning": {
        "provider": "nvidia",
        "model_id": "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
        "context_tokens": 1000000,
        "tool_calling": True,
        "cost_per_million_input_usd": None,
        "cost_per_million_output_usd": None,
        "cost_note": "Weights free under OpenMDW 1.1 (released Aug 11, 2026). BF16 ~66 GB, NVFP4 ~22 GB, single GPU. Free tier on OpenRouter.",
        "data_terms": "Self-hosted weights; data stays on your hardware when self-hosted. OpenMDW 1.1 is NOT Apache/MIT — check terms before commercial distribution.",
        "status": "evaluation_only",
        "fallback": None,
    },
    "nemotron-3.5-super": {
        "provider": "nvidia",
        "model_id": "nvidia/NVIDIA-Nemotron-3.5-Super-120B-A12B-BF16",
        "context_tokens": 1000000,
        "tool_calling": True,
        "cost_per_million_input_usd": None,
        "cost_per_million_output_usd": None,
        "cost_note": "Weights free under OpenMDW 1.1 (released Oct 15, 2026). Multimodal (text/image/video). BF16 ~249 GB — 4x H100 or 2x GB200. Not a phone model.",
        "data_terms": "Self-hosted weights; data stays on your hardware when self-hosted. OpenMDW 1.1 is NOT Apache/MIT — check terms before commercial distribution.",
        "status": "evaluation_only",
        "fallback": None,
    },
}


def model_profile(model: str) -> dict:
    """Return the recorded profile for a model. Unknown models have none."""
    profile = MODEL_PROFILES.get(model)
    return dict(profile) if profile is not None else {}


def is_routable(model: str) -> bool:
    """Only 'active' models may be routed to. Evaluation-only and
    unknown models are never selected by the router."""
    return MODEL_PROFILES.get(model, {}).get("status") == "active"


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

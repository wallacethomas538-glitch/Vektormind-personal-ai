"""Local inference service interface (Roadmap step 4, Phase 1).

Inference is separate from orchestration. VektorMind does not know how a
local model is executed. Current engine: llama.cpp stable v1.1.1
(Dec 4, 2026). The service stays private and authenticated. This is an
interface definition only — no install, no model download, no execution.
"""

ENGINE = "llama.cpp"
ENGINE_VERSION = "1.1.1"


def describe(model="gguf-model-not-selected", host="127.0.0.1", authenticated=True):
    """Describe the local inference service configuration."""
    return {
        "engine": ENGINE,
        "engine_version": ENGINE_VERSION,
        "model": model,
        "host": host,
        "private": host in ("127.0.0.1", "localhost", "::1"),
        "authenticated": authenticated,
        "status": "NOT_INSTALLED",
        "note": "Benchmark latency, peak memory, and accuracy before making this a default.",
    }

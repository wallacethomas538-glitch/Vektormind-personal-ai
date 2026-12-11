"""Local inference service interface (Roadmap step 4, Phase 1).

Inference is separate from orchestration. VektorMind does not know how a
local model is executed. Current engine: llama.cpp stable v1.1.1
(Dec 4, 2026). The service stays private and authenticated. This is an
interface definition only — no install, no model download, no execution.
"""

ENGINE = "llama.cpp"
ENGINE_VERSION = "1.1.1"

# Nov 1 briefing (catch-up, Oct 14-30): llm-d 1.0 (Oct 20, 2026,
# Apache 2.0, CNCF) is distributed inference for Kubernetes — prefix
# caching, load-aware routing, KV-cache offloading, prefill/decode
# separation, multi-tenant QoS. Keep ordinary vLLM/SGLang as the
# simpler start; consider llm-d only when the platform needs concurrent
# model serving, multiple users, or larger-scale parallel execution.
# NOT a phone install. Red Hat's 5-10x cost / 3x throughput claims are
# workload-specific, not guaranteed savings.
SERVING_NOTE = (
    "Start with plain vLLM or SGLang. llm-d 1.0 only when concurrent "
    "multi-user serving is actually needed. Never on the phone."
)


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

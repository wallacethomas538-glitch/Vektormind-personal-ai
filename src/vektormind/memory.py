"""Memory / embedding backend interface (Day Three briefing, Oct 11, 2026).

Keep separate: memory (what to retain), embeddings (how info is
represented), vector storage (where embeddings live), retrieval (what is
selected), generation (how the model uses it). Supabase stays the durable
data layer; the embedding model stays replaceable.

Optional embedding backend: EmbeddingGemma 2 (Google, Oct 6, 2026,
Apache 2.0, 740M params, 768-dim shared space, 8,192-token context,
modular encoders: text 270M, vision 170M, audio 300M). No model is
downloaded or run here — this is the interface + the benchmark design.
"""

EMBEDDING_MODEL = "embeddinggemma-2"
EMBEDDING_DIMENSIONS = (128, 256, 512, 768)
DEFAULT_DIMENSION = 768


def describe_backend(model=EMBEDDING_MODEL, dimension=DEFAULT_DIMENSION):
    """Describe the configured embedding backend."""
    return {
        "model": model,
        "dimension": dimension,
        "modalities": ["text", "image", "audio", "video"],
        "status": "NOT_INSTALLED",
        "note": "Benchmark on 30-50 known-answer questions before adopting.",
    }


def benchmark_plan():
    """The first experiment: compare current retrieval vs EmbeddingGemma 2."""
    return {
        "questions": "30-50 known-answer questions from VektorFlow docs",
        "measures": [
            "correct_document_retrieved",
            "answer_supported_by_retrieved_material",
            "retrieval_latency",
            "storage_requirements",
            "memory_usage",
        ],
    }

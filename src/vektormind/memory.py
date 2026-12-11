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


# Day Four briefing (Oct 13, 2026): durable memory is a written contract,
# not an assumption. Memory (what to retain) stays separate from
# embeddings, vector storage, retrieval, and generation. A model's
# built-in memory features do not replace a durable, inspectable store.
MEMORY_CONTRACT = {
    "layers": ("session", "working", "semantic", "long_term"),
    "durable_store": "Supabase (inspectable; the model never owns the record)",
    "remembered": (
        "decisions and their reasons",
        "user preferences and standing rules",
        "project facts that later work depends on",
        "what was tried, what worked, what failed",
    ),
    "never_remembered_without_approval": (
        "credentials and secrets",
        "private records the user did not ask to keep",
    ),
    "retrieval_requirements": (
        "return the record that actually supports the answer",
        "cite the source record, not a paraphrase of it",
        "say when nothing relevant was found instead of inventing one",
    ),
    "retention_rule": "human review before a routine or memory is saved as trusted",
}


def memory_contract():
    """The durable-memory contract (Day Four roadmap step 1)."""
    return dict(MEMORY_CONTRACT)


# Day Four briefing: the three controlled experiments for memory and
# sustained focus (Muse Wonder section). Record completion, latency,
# token cost, and errors for each; a model passing one does not imply
# the others.
MEMORY_EXPERIMENTS = {
    "memory_test": {
        "question": "Can the model retrieve the correct project decision from earlier conversations?",
        "measures": ("correct_decision_retrieved", "source_cited", "latency_ms", "cost"),
    },
    "recovery_test": {
        "question": "Can it recover from a failed tool call without repeating the same mistake?",
        "measures": ("recovered", "mistake_repeated", "attempts", "latency_ms", "cost"),
    },
    "long_task_test": {
        "question": "Can it complete a multistep coding task while preserving the original requirements?",
        "measures": ("task_completion", "requirements_preserved", "steps_taken", "latency_ms", "cost"),
    },
}


def memory_experiments():
    """The three memory/focus experiments (Day Four roadmap step 1)."""
    return {name: dict(spec) for name, spec in MEMORY_EXPERIMENTS.items()}

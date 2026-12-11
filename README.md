# VektorMind — Personal AI

A second personal-AI project, separate from Vektor.

VektorMind is the brain. This repo follows the Oct 9, 2026 Daily Agent-Builder
Briefing from Big Chat: Hermes runtime concepts, Agno 3.1 authorization,
MCP gateway, model router, Supabase memory, and reviewed routines.

Status: Phase 1 scaffold. Not a working system yet. No keys, no paid services.

Current versions are in `docs/CURRENT-VERSIONS-2026-12-11.md` (verified
Dec 11, 2026 — the Oct briefings are old): Hermes 1.0.2, Agno 3.3.2,
llama.cpp v1.1.1, Gemini 3.8 Flash, MCP spec 2026-07-28.

This is a NEW project. The existing Vektor is NOT altered by anything here.

## Architecture

```
VektorMind (brain)
  -> Model Router (Gemini 3.8 Flash / OpenAI / OpenRouter / local llama.cpp)
  -> Agent Router (Scout, Architect, Hermes concepts, Codex)
  -> Authorization Layer (Agno-style: identity, role, tools, data, approval, audit)
  -> Action Gateway (risk check: low-risk restricted, high-risk needs approval)
  -> MCP Gateway (github, shopify, supabase — writes need approval)
  -> Memory (session -> working -> semantic -> long-term, Supabase / vector)
  -> Scheduler + trusted routines (reviewed before reuse)
```

## Phases

1. Stabilize foundation: VektorMind + Codex + VektorFlow + Supabase
2. Control boundaries: Model Router + Agent Router + MCP Gateway
3. Memory as a first-class subsystem
4. Local fallback: llama.cpp / GGUF

See `docs/ARCHITECTURE.md` and `docs/PHASE1.md`. The briefing roadmap,
followed exactly and in order with updated systems, is in
`docs/ROADMAP.md`. Day Three briefing (Oct 11, 2026) is in
`docs/BRIEFING-2026-10-11.md`: Mistral Large 4, EmbeddingGemma 2,
AgentCompass, GitLab workflow, Anthropic safety report. Day Four briefing
(Oct 13, 2026) is in `docs/BRIEFING-2026-10-13.md`: Muse Wonder, OSS
Scanner, Reflection Beam, Mistral Large 4, OpenHands v1.25.0. Nov 1
catch-up briefing (Oct 14–30) is in `docs/BRIEFING-2026-11-01.md`:
Nemotron 3.5, LightAgent, ProjectMem, MCP 2026-07-28, MongoDB Atlas
Agent Engine, llm-d 1.0.

## Rules

- Free-tier only.
- No agent gets every credential. Writes and deployments need approval.
- Verify-first, test-first. Label claims VERIFIED / SUPPORTED / ASSUMED / UNKNOWN / FAILED.
- No merge, deploy, release, or sale is authorized by this repo alone.

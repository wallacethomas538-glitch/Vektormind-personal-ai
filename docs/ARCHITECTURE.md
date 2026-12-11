# Architecture — VektorMind personal AI

Source: Daily Agent-Builder Briefing, Oct 9, 2026 (Big Chat).

> UPDATED Dec 11, 2026: the briefing's versions are old. Current verified
> versions are in `docs/CURRENT-VERSIONS-2026-12-11.md` — Hermes 1.0.2,
> Agno 3.3.2, llama.cpp v1.1.1, Gemini 3.8 Flash, MCP 2026-07-28.
> Use those, not the Oct numbers below.

## Systems borrowed, not copied wholesale

### Hermes Agent v0.21.3 (MIT)
Reference runtime: persistent memory, cron with persistent memory, MCP,
remote MCP catalogs, multi-agent Kanban/task coordination, worktrees,
execution safeguards, provider plugins, security scanning for skills,
session persistence/recovery. Do not rebuild chat → memory → tools →
scheduling → agents → context → execution from scratch.

### Agno 3.1 (Apache-2.0)
Borrow the authorization model only; do not migrate VektorFlow to Agno.
AgentOS authorization: role-based access control, user directory, scope
policies, audit logs, authorization middleware, native + fine-grained FGA
engine, filesystem service backed by an `agno_fs` table.

Flow: User → Identity → Policy → Agent → Tool → Resource.

Example: Scout reads product/trend data. Architect inspects code.
Hermes orchestrates. No agent automatically gets Shopify credentials,
Supabase service keys, deployment credentials, personal files, or
financial information.

Agent Registry per agent: identity, role, allowed tools, allowed data,
approval requirement, audit trail.

Agno 3.1 breaking change (Oct 10 briefing): MCP default tools and
lifecycle tools are opt-in — tools must be explicitly configured, never
exposed by default.

### Action Gateway
Between every agent and every state-changing tool. Agent proposes →
risk assessment → low-risk restricted action, or high-risk human approval
→ execute permitted action → audit log. Controls: destination binding
(an approved message cannot be redirected), preview before execution,
dry-run testing with mocks / isolated environments only, full auditability.
See `src/vektormind/action_gateway.py`.

### MCP ecosystem (Linux Foundation)
MCP is the tool bus, not a gimmick. Reference servers are NOT
production-ready. Known warning: the reference memory server can silently
lose writes when multiple processes share one memory file — test
concurrent writes before trusting it.

Current spec (Dec 11, 2026): revision 2026-07-28, stateless — no
initialize handshake, no protocol sessions, every server must implement
`server/discover`; roots, sampling, logging deprecated. Servers show each
caller only the tools their permissions allow.

VektorFlow MCP Gateway (planned):
- github.read, github.write [approval]
- shopify.read, shopify.write [approval]
- supabase.read, supabase.write [approval]
- filesystem.project
- deployment [approval]

Never dump the whole shell environment into MCP processes. Credentials
are explicitly scoped per tool/server.

### Gemini 3.8 Flash
Model-router candidate for hard planning, coding, and long context.
1M-token context, up to 64K output, adjustable thinking. Free tier
varies — do not assume every capability is free.

Oct 10 briefing: consumer Gemini free is now limited to Flash-Lite;
capable models are moving behind paid subscriptions. The developer API
is separate — free tier continues for some models (briefing names
Gemini 3.7 Flash). Verify the actual model and limits on the account
before depending on them. Gemma 4 is the open-weight local option
(Apache 2.0, E2B weights ~1 GB — not total RAM).

Privacy: free-tier API data may be used to improve Google's products;
paid-tier data is not. Do not route credentials, private files, or
sensitive records to a free endpoint without checking its current terms.

### llama.cpp (MIT)
Local fallback: basic classification, summarization, local retrieval,
simple coding, memory extraction, routing, offline operation.
High priority for the architecture, low priority to install on the
current phone. Hardware determines what is practical.

v0.6.0 stable (Oct 5, 2026): extended batching API, GLM-5.3-Flash,
multi-token-prediction speculative decoding, Metal/Vulkan improvements,
refreshed Web UI, Android ARM64 builds. Keep the local service private
and authenticated; benchmark latency, peak memory, and accuracy before
making it a default.

## Model Router

```
Router
  ├─ Fast LLM — simple tasks
  ├─ Gemini 3.8 Flash — hard planning / coding / long context
  ├─ Local model (llama.cpp / GGUF) — offline / cheap
  └─ Future providers
```

Ask: "Give me the best available model for this task under this budget."
Do not hard-code one provider into the core.

## Training environment

**Kaggle (free GPU notebooks)** — the planned environment for building
the custom model, chosen Dec 10, 2026: the phone cannot train a model
and the VM is too slow. Notebook built with 126 training pairs from
collected personal data (921 files); nothing trained or uploaded yet.
The brain is trained on Kaggle; this repo holds the project code.

## Memory

Short-term session → working memory → semantic memory → long-term
personal knowledge → Supabase / vector storage. Not "dump everything
into a JSON file."

## Routines (RoutineKit pattern)

Agent discovers procedure → procedure succeeds → human reviews it →
save as trusted routine → future agent can reuse it. Approval is
required before saving/reusing routines. Safer than letting an agent
remember and repeat whatever it thinks worked.

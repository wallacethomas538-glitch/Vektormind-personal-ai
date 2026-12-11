# Architecture — VektorMind personal AI

Source: Daily Agent-Builder Briefing, Oct 9, 2026 (Big Chat).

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

### MCP ecosystem (Linux Foundation)
MCP is the tool bus, not a gimmick. Reference servers are NOT
production-ready. Known warning: the reference memory server can silently
lose writes when multiple processes share one memory file — test
concurrent writes before trusting it.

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

### llama.cpp (MIT)
Local fallback: basic classification, summarization, local retrieval,
simple coding, memory extraction, routing, offline operation.
High priority for the architecture, low priority to install on the
current phone. Hardware determines what is practical.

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

## Memory

Short-term session → working memory → semantic memory → long-term
personal knowledge → Supabase / vector storage. Not "dump everything
into a JSON file."

## Routines (RoutineKit pattern)

Agent discovers procedure → procedure succeeds → human reviews it →
save as trusted routine → future agent can reuse it. Approval is
required before saving/reusing routines. Safer than letting an agent
remember and repeat whatever it thinks worked.

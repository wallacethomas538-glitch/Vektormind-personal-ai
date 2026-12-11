# Phase 1 — Stabilize the foundation

Goal: get VektorMind + Codex + VektorFlow + Supabase working reliably.
Do not install five new frameworks at once.

## Scope

- [ ] VektorMind brain skeleton: router interfaces only, no provider hard-coded
- [ ] Model Router interface: Gemini / OpenAI / OpenRouter / local stubs
- [ ] Agent Registry skeleton: identity, role, allowed tools/data, approval, audit
- [ ] Action Gateway skeleton: risk policy, approval required for state-changing actions
- [ ] MCP Gateway catalog (read-only first): github, shopify, supabase — MCP tools opt-in only
- [ ] Memory layers defined: session / working / semantic / long-term
- [ ] Supabase connection defined (no service keys in repo)
- [ ] One smoke test per interface: import + config validation only

## Out of scope for Phase 1

- Migrating VektorFlow to Agno
- Installing llama.cpp on the phone
- Deploying anything
- Any paid service
- Real credentials in the repo

## Definition of done

Each interface has a test that proves it loads and rejects bad config.
Nothing is claimed working without a test run.

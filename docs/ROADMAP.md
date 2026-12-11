# Roadmap — follow the briefing exactly, with updated systems

Source: Daily AI Agent Builder Briefing, Oct 10, 2026 (Big Chat), Day Two
roadmap. Versions updated Dec 11, 2026 — see
`docs/CURRENT-VERSIONS-2026-12-11.md`. This is the NEW VektorMind
personal AI project only. Current Vektor is not altered.

Order is the briefing's order. Do not reorder, do not skip ahead.

## 1. Hermes stability — Immediate
Confirm the installed version, provider configuration, and health checks.
- Review release notes and compare with the installed version.
- Do NOT run an update command merely because a release exists.
- Current reference version: Hermes Agent v1.0.2 (Dec 11, 2026).
  A new upstream release does not mean the installed build has those features.
- Implemented here: `src/vektormind/health.py` — records the installed
  version and provider config as reported, runs diagnostics, reports
  UNKNOWN when it cannot verify. It does not update anything.

## 2. Agent permissions — Immediate
Define which agents may read, write, deploy, and access sensitive resources.
- Policy per agent-tool combination (see `src/vektormind/agent_registry.py`):
  read public documentation — allowed; inspect project files — scoped;
  read Shopify products — read-only; modify source code — approval or
  explicitly authorized task; change database records — approval;
  modify Shopify products/orders — approval; deploy — approval;
  access secrets — only through specifically authorized integrations.
- Audit every sensitive action: who requested, which agent proposed,
  what resource, whether approved.

## 3. Model independence — High
Add provider routing, quota handling, and controlled fallback.
- Router records per request: provider/model, availability and quota
  errors, latency and failure rate, estimated cost, whether the request
  contains sensitive information, whether a fallback was used.
  See `src/vektormind/model_router.py`.
- Current defaults: gemini-3.8-flash for hard planning/coding/long context;
  gemini-4-hydrogen as a free-tier candidate; local llama.cpp fallback.
  Gemini 2.5 Pro/Flash are deprecated (Dec 1, 2026) — do not route to them.
- Free-tier warning: free-tier data may be used to improve Google's
  products. Do not route credentials or sensitive records to a free endpoint.

## 4. Local inference — Later
Establish a separate inference interface and benchmark a suitable model
when hardware permits.
- Inference is separate from orchestration. VektorMind does not know how
  a local model is executed. See `src/vektormind/local_inference.py`.
- Current: llama.cpp stable v1.1.1 (Dec 4, 2026). Keep the service private
  and authenticated. Do NOT install on the phone today. Benchmark latency,
  peak memory, and task accuracy before making it a default.

## 5. Action safety — Before expanding autonomy
Implement approval gates, destination checks, dry runs, and audit logs.
- Action Gateway: agent proposes → risk assessment → low-risk restricted
  action, or high-risk human approval → execute permitted action → audit log.
  See `src/vektormind/action_gateway.py`.
- Controls: destination binding (an approved message cannot be redirected),
  preview before execution (exact operation, target, material data),
  dry-run testing with mock services / isolated environments only
  (never real public forms or production integrations), auditability
  (proposed action, authorization decision, execution result, error).

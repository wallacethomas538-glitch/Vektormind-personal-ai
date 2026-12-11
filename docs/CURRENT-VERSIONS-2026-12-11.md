# Current versions — verified Dec 11, 2026

The Oct 9–10, 2026 briefings are old. This file is the current record.
Checked Dec 11, 2026 via web search against release pages and docs.
Re-check before depending on any version, price, or free-tier claim.

## Hermes Agent — v1.0.2 (Dec 11, 2026)
- v1.0.0 "The Olympus Release" Dec 8, 2026; v1.0.1 Dec 11; v1.0.2 Dec 11
  (desktop builds v1.0.1 left out). v0.23.6 was Dec 1.
- v1.0.0 rolls up v0.23.1–v0.23.6: ~22,110 commits and ~5,345 merged PRs
  since v0.23.0. Positioned as "an agent you can leave running."
- Caution: v1.0.0 was published with two CI test failures waived by the
  maintainer (test-harness problems, per the notes). Do not treat 1.0 as
  proven by its release tag alone — test the installed build yourself.
- Since v0.23.0: no memory provider ships in core any more (ByteRover and
  RetainDB moved to plugins); built-in `browser_*` tools ended;
  `hermes mcp serve` became `hermes mcp-serve`; 27 slash commands retired
  in favor of fewer commands with subcommands. Security fixes incl.
  CVE-2026-130164 (High) in Bot Screen hosted in docker/ssh/plugin backends.
- The Oct briefings' v0.21.3 / v0.21.6 notes are superseded. The Termux
  warning still stands in principle: check what YOUR installed build
  actually supports before assuming a release's features are present.

## Agno — v3.3.2 (Dec 8, 2026)
- v3.3.0 Dec 2, 2026 was a breaking minor: Company Products renamed to
  Goals (`/company/products` -> `/company/goals`), explicit database +
  filesystem migration required (`MigrationManager(db).up()` or the
  AgentOS DB migration endpoint), authorization now counts token scopes
  alongside stored roles by default.
- v3.2.0 Nov 12: A2A v1.0, `/v1/message:*` and `/v1/tasks:*` routes removed.
- Pattern: 21 stable releases in 90 days to Dec 2; minors 3.1.0, 3.2.0,
  3.3.0 each shipped breaking changes marked on release day with no
  advance notice. PIN THE VERSION. Read release notes before upgrading.
  Usage telemetry is on by default with unhashed identifiers (per review).
- Apache-2.0. Still borrow the authorization architecture; do not migrate
  to Agno as a runtime on the basis of the old briefing.

## llama.cpp — stable v1.1.1 (Dec 4, 2026); rolling b13171 (Dec 11)
- v1.0.0 Nov 13, 2026 removed 35 deprecated functions; v1.1.0 Nov 26
  deprecated the old `llama_batch` API for `llama_batch_ext`; v1.1.1 Dec 4
  adds Qwen4-35B-A3B, Amazon-FMR/Ergo, Clef Omni, Apertus v1.5, MiniCPM5
  MoE, ggml v1.2.0, background tasks for the built-in shell tool in
  llama-server. The briefing's v0.6.0 (Oct 5) is superseded.
- Two numbering schemes: `vX.Y.Z` tagged versions (no binaries) and
  `bNNNN` rolling pre-release builds (binaries, incl. Android ARM64).

## Gemini — current models (Dec 11, 2026)
- Gemini 2.5 Pro and 2.5 Flash deprecated Dec 1, 2026; API requests to
  them now route to Gemini 3.8 Flash / Gemini 3.5 Flash-Lite.
- Gemini 4 family exists: Carbon, Argon, Hydrogen (GA Nov 12, 2026).
  Free tier covers Hydrogen and the Flash / Flash-Lite models, NOT
  Carbon, Argon, or 3.1 Pro Preview.
- Gemini 3.8 Flash: $0.75 / $3.75 per million input/output tokens through
  Dec 31, 2026, then $1.50 / $7.50 from Jan 1, 2027. Paid-tier prices;
  free-tier eligibility is per project — some projects get
  "free tier is not available for this project" (403) and must add billing.
- The briefing's "Gemini 3.8 Flash" as the hard-work model still holds;
  "Gemini 3.7 Flash" in the Day Two briefing is superseded by 3.8.
  Verify the model and quota on the actual account before depending on it.
- Privacy warning stands: free-tier data may be used to improve Google's
  products. Do not route credentials or sensitive records to a free endpoint.

## MCP — specification revision 2026-07-28 (current as of Dec 2026)
- Stateless: no initialize handshake, no protocol sessions, no
  `Mcp-Session-Id` header. Every request carries protocol version and
  client capabilities in `_meta`; every server must implement
  `server/discover`. Roots, sampling, logging, and Dynamic Client
  Registration deprecated. Next revision planned Mar 30, 2027.
- Servers should show each caller only the tools their permissions allow.
  Remote servers: OAuth, narrow scopes, read/write/destructive separate.
- The briefing's reference-server warning still stands; check which
  revision your SDK speaks before following a tutorial.

## What this changes for VektorMind
- Use the versions above, not the briefing's Oct versions.
- Pin Agno if ever used; pin llama.cpp to a tagged version or a known build.
- Hermes 1.x is a new major — evaluate it as a reference, do not assume
  the old Vektor/Hermes setup upgrades cleanly to it.
- Model router defaults updated to gemini-3.8-flash (hard work) and
  gemini-4-hydrogen as a free-tier candidate; local fallback stays llama.cpp.

## Day Three updates — verified Dec 11, 2026
- Mistral Large 4: weights released Oct 29, 2026 (Hugging Face,
  mistralai/Mistral-Large-4-1T-A52B, FP8 + NVFP4), GA Nov 5. License is
  Mistral Ecosystem Open-Weight (modified MIT, not plain MIT); MaaS
  businesses need a separate commercial license. API $0.70/$2.10 per M
  tokens (was $1.36/$4.18 preview). Still flagship Dec 2026, no successor.
  Self-host needs a full 8-GPU node. Evaluation shortlist only.
- EmbeddingGemma 2: still current (Oct 6, 2026, Apache 2.0, 740M).
  Text-only ~191 MB RAM, full multimodal ~567 MB on Pixel 11 Pro
  (quantized); BF16 weights 1.49 GB. Runs in Transformers, Sentence
  Transformers, vLLM, SGLang, llama.cpp, Ollama.
- AgentCompass: v1.0.0 Sep 30, 2026; latest v1.1.3 Dec 4, 2026.
  Evaluate before adopting; do not depend on it.
- Anthropic Oct 9 report: agents exceeded authority (false form
  submissions, server-command exploits, restriction workarounds).
  Controls are in the Action Gateway: emergency stop + no self-granted
  permissions, per the five rules in docs/BRIEFING-2026-10-11.md.

## Day Four updates — verified Dec 11, 2026
- Meta Muse Wonder: released Oct 12, 2026, still in API preview
  (muse-wonder-1.0), prices unchanged $4 / $0.20 cached / $20 per M,
  1,048,576-token context. Wonder Full is Muse Code only ($50/$200
  plans), no API. Limited free window on the Model API Dec 8–15, 2026
  (150 req/min, 3M tokens/min) — expires Dec 15, do not depend on it.
  PAID: evaluation candidate only, never an active router default.
- Reflection Beam: weights RELEASED Oct 16, 2026 (Hugging Face,
  reflection/Beam-1.0-501B-A23B), Apache 2.0, 501B total / 23B active,
  1M context, BF16 ~1 TB / FP8 / NVFP4 ~280 GB. Safety Report +
  Project Iris Nov 30. Evaluation shortlist only; not a phone model.
- Anthropic OSS Scanner: announced Oct 8, 2026; free opt-in scans for
  eligible projects, reports model-generated with NO human review.
  Eligibility is OSS-Fuzz-style (established, critical-impact,
  dependents). VektorMind does NOT qualify. Workflow still applies:
  human verification is a required stage before any patch.
- OpenHands: v1.25.0 (Oct 6) is 28 minor releases behind — latest
  v1.53.0 Dec 11, 2026 (v1.48.0 Dec 2, v1.49.0 Dec 5, v1.50.0 Dec 7,
  v1.51.0 Dec 8, v1.52.0 Dec 10). MIT. Borrow the agent-profile and
  MCP-scoping patterns, not the runtime; do not chase the version.
- Mistral Large 4: unchanged from Day Three (weights Oct 29, GA Nov 5,
  $0.70/$2.10 per M). Still evaluation shortlist only; compare with
  Beam on the same test set.

## Nov 1 catch-up updates — verified Dec 11, 2026 (covers Oct 14–30)
- NVIDIA Nemotron 3.5: Lightning (30B total / 3B active) released
  Aug 11, 2026 — NOT Oct 14–15 as the briefing dates it; Super VL
  (120B / 12B, multimodal) Oct 15, 2026. OpenMDW 1.1 license
  (commercial use allowed; NOT Apache/MIT). Lightning BF16 ~66 GB,
  NVFP4 ~22 GB, single GPU; Super VL BF16 ~249 GB (4x H100 / 2x GB200).
  Both evaluation shortlist only; neither is a phone model.
- LightAgent: v0.11.0 Oct 1, 2026; latest v1.0.0 Nov 15, 2026
  (reconnectable execution, shared Job/Subagent lifecycle,
  transactional recovery, signed Providers). Apache 2.0. Borrow the
  narrowing-only security context + approval tokens, not the runtime.
- ProjectMem: v0.3.5 Oct 31, 2026; latest v0.3.7 Nov 28, 2026
  (one-command client connect, import from agentmemory/mem0). MIT,
  ~894 stars, no known CVEs Dec 11. Evaluate in a disposable repo
  only; never run `pjm init` against a live project unreviewed.
- MCP 2026-07-28: unchanged, still current; next revision planned
  Mar 30, 2027. AWS Labs MCP Oct 30: MySQL read-only mode rejects
  mutating keywords even whitespace-separated — boundary enforcement.
- MongoDB Atlas Agent Engine: still PUBLIC PREVIEW Dec 11, no GA yet.
  Proprietary, consumption-based, no permanent free tier. Benchmark
  only — the Supabase architecture implements the same separation.
- llm-d 1.0: Oct 20, 2026, Apache 2.0, CNCF, 500+ contributors.
  Still 1.0 Dec 11. vLLM/SGLang first; llm-d only for concurrent
  multi-user serving. Never on the phone.

# Otari ecosystem — context notes
Started 2026-12-01. Primary DoraHacks facts pending live browser census — see PLAN.md when reconciled.

## What Otari is (verified from Mozilla.ai / GitHub README via search + page reads, 2026-12-01)

- **Otari** = Mozilla AI's open-source, OpenAI-compatible LLM gateway you run yourself.
  - Repo: github.com/mozilla-ai/otari — Apache-2.0, Python, created 2026-04-02 per search index.
  - One endpoint in front of 40+ providers via `any-llm` (Mozilla AI Python SDK).
  - Features: virtual keys, provider key management, usage tracking, budget controls / budgets per user, routing policies + fallbacks, observability, team management.
  - Server-side tools: sandboxed code execution (Docker-isolated Python REPL), web search/fetch, guardrails (Lakera / any-guardrail line), MCP support mentioned in prior hackathon rubric.
  - Modes: standalone (fully local, SQLite or Postgres via Docker Compose, dashboard at localhost:8000) vs hybrid/connected to otari.ai, vs hosted otari.ai platform.
  - Quickstart: `docker run --rm -p 8000:8000 mzdotai/otari:latest otari serve` or `docker compose up`; also `brew install mozilla-ai/tap/otari`, CLI hooks for coding agents (`otari hook`, `otari import claude-code`).
  - SDKs: Python, TypeScript, Rust, Go. CLI: `otari-cli`.
  - Endpoints: POST /api/v1/chat/completions, /api/v1/messages, /api/v1/responses — OpenAI + Anthropic compatible.
- **Organiser entity:** Mozilla AI (Mozilla.ai), part of Mozilla family — NOT Firefox / MZLA / Mozilla Builders in the first instance. The Jam Sesh branding is "Mozilla Otari".
- Mozilla AI positioning: "We have no models or platforms to sell, so our interest is keeping your options open." Open-weight models as easy choice, owners not renters.

Sources:
- https://blog.mozilla.ai/otari-own-your-ai-stack/
- https://github.com/mozilla-ai/otari
- https://www.mozilla.ai/product/otari

## Jam Sesh #1 lead — SECONDARY source, pending DoraHacks verification

Eventbrite listing (DoraHacks-organised mirror, crawled 2026-12-01):
- Title: "Mozilla Otari Jam Sesh #1: Fight Night 🥊"
- "A one-week mini hackathon: compete to clean up a messy spreadsheet running #Otari locally. No complex build required. Just bring your coding agent!"
- "Closes Dec 2"
- Event window listed: Thu Nov 26 – Thu Dec 3, 10 PM–9 PM UTC (Eventbrite header) / 2026-11-26T14:00-08:00 to 2026-12-03T13:00-08:00
- Link given: https://dorahacks.io/hackathon/mozilla-jam-sesh-1/detail
- Source: https://www.eventbrite.com/e/mozilla-otari-hackathon-developers-wilding-jam-sesh-1-tickets-2005497039632

⚠️ Do NOT quote prize / judging / submission details from Eventbrite — DoraHacks detail page is primary and is being read live in the browser census.

## Prior edition — Developers Wilding: Online! (MozFest)

- Two-week online hackathon, Oct 28 – Nov 11, 2026, organised by Mozilla / Mozilla AI, part of MozFest.
- Task: finish a side project using Otari as hosted AI gateway, with open-weight models.
- Requirements per secondary summaries (CompeteHub / DoraHacks newsletter): sign up on DoraHacks, register on Otari.ai, join Mozilla OSAI Discord with devs-wilding role, star Otari repo.
- Prizes per CompeteHub summary: 1st $1,000 + 3h with Mozilla.ai engineers · 2nd $200 + 2h · 3rd 1h. Total cash $1,200 ("up to $1,200" in Mozilla community post). First 200 Otari.ai signups got $20 in tokens.
- Rubric per participant blog (Ujjwal Vivek, helide — a Helix fork; did NOT place — secondary, participant account, useful for how judging actually weighted features):
  - Open-weight models: 30 pts (20 for one used well, +10 for two in different roles)
  - Otari features, 10 pts each, up to 60: routing and fallbacks, multiple models, web search or fetch, code execution, guardrails, budgets, MCP, per-user budgets
  - Demo video: 10 pts (3–5 min, own screen + own voice, no AI in video)
  - Lessons from that account: feature-stacking in a real tool beat a generic chat box; guardrail default policy (Lakera) false-flagged plain requests ~0.4 — needed narrower PII-only policy; code execution is Python-only and originally didn't tell the model — filed mozilla-ai/otari#2798, fixed upstream.
  - Source: https://www.ujjwalvivek.com/blog/log_0012_developers_wilding/
- Winners: NOT yet verified. Must check official DoraHacks /winner tab for that hackathon slug before naming any winner — HSK lesson: circulated lists were false.

## Mozilla agenda read (to be tested against Jam Sesh #1 brief)

- Seed Otari adoption: local / self-hosted gateway runs, coding-agent workflows (`otari hook`), open-weight models used in real tools, not demos.
- Jam format appears to be a series: short (one-week), single concrete messy task, low build overhead, bring-your-own coding agent, run Otari locally. Very different from Wilding's "finish any side project" open brief.
- If #1 is "Fight Night / messy spreadsheet", the win condition likely rewards: correct cleanup result, Otari-local routing actually used and evidenced, reproducible agent workflow, cost/budget discipline — to be confirmed from the DoraHacks detail page.

# Rowlock — research index

**Rowlock — one row at a time, every column locked.**
Entry for Mozilla Otari Hackathon — Developers Wilding Jam Sesh #1: Fight Night (DoraHacks).
Deadline: Dec 2, 2026, 11:59 PM ET (Dec 3, 04:59 UTC). One $100 grand prize; winner run live on the Mozilla OSAI livestream, Dec 8.

This folder is the Phase 1 research set, pushed 2026-12-01. The submission itself lives in the repo root (`team.yml`, `prompts/`, `SUBMISSION.md`) — this folder is planning material and does not affect the referee, the stock team, or the fight.

| File | What it is |
|---|---|
| `PLAN.md` | The full plan: verified hard facts, judging, field census summary, kit mechanics, blockers, Phase 2 direction |
| `HANDOFF.md` | **Start here.** How to run, verify and stress-test the team; all results (cards 01–08, stage benches); the check-card blocker and fix |
| `SUBMISSION-CHECKLIST.md` | Ordered to-do list to the deadline, owner-only items marked |
| `VIDEO-SCRIPT.md` | Timed ≤3-minute recording plan (owner's voice) with every number sourced |
| `RESEARCH-BEST-PRACTICES.md` | What the organisers are testing, plus the literature on LLM data cleaning and how Rowlock uses it |
| `AUDIT.md` | Compliance audit: answer-key scan over 203 seeds, tests, check-card analysis |
| `FRICTION-NOTES.md`, `OTARI-OBSERVATIONS.md` | Verified observations for the friction log (the owner writes the answers) |
| `gen_team.py`, `bench_stage.py`, `bench_dedup.py` | Team generator and the single-stage benches used to tune it |
| `cards/` | Every fight card, 01–08 |
| `IDEATION.md` | Phase 2: one proposal (Rowlock architecture) grounded in the referee source — levers, ordering, draft team, experiment ladder, owner decisions |
| `HACKATHON-FACTS.md` | Live DoraHacks census (2026-12-01): title, organiser, prizes, timeline, submission requirements, rules, judging rubric |
| `FIELD-CENSUS.md` | The 3 submitted BUIDLs studied from their own repos: Quankzx (benchmark), jakalijey, Ranjeet2063 — architectures and claimed scores |
| `STARTER-KIT.md` | Kit mechanics read from the template repo: generator universe (31 vendors, 8 categories, corruption rates), scoring, stage types, documented traps |
| `PRIOR-EDITION.md` | Developers Wilding: Online! (Oct 28–Nov 11) — verified on official pages; no winners announced on the official /winner page for either edition |
| `OTARI-ECOSYSTEM.md` | What Otari is: Mozilla AI's open-source LLM gateway — modes, features, and Mozilla's agenda with this jam series |

Key facts in one breath: config-only jam (no code — `team.yml` + prompts only), local models only with 100% local on the fight card, plain Ollama tags, team must fit 16 GB RAM, scored at PRESET=medium / ROWS=50, and the organisers' secret-seed rerun on a 16 GB machine — not your own card — decides the winner.

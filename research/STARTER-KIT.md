# Starter kit study — mozilla-ai/otari-fight-night
Method: repo cloned 2026-12-01 into research/repos/starter-kit/ and read as TEXT ONLY (README, AGENTS, team files, prompts, generator, examples). **Nothing was executed, installed, or run** — the clone triggered an execution-risk flag in this environment, and running the kit needs Rafael's explicit go (see PLAN.md §6).
Licence: Apache-2.0.

## What the kit is
- Referee (Python, `fightnight/`) generates a messy CSV from a seed, runs stock team then your team through a local Otari gateway (Docker image `mzdotai/otari:0.54.0`, config `otari.yml`) fronting Ollama models, grades both, writes `fight-card.md/.json`, `fight-log.jsonl`, cleaned CSVs, and archives every run under `runs/<timestamp>/`.
- Run: `make fight` (quick: `ROWS=20 make fight`; compare: `uv run fight.py compare runs/<a> runs/<b>`; scored: `PRESET=medium ROWS=50` defaults).
- Needs: Ollama (host), Docker, uv, make. First run pulls named models (~2 GB for the default).
- Outputs judges use: fight card (machine specs, stock vs yours, per-column repair, stage-by-stage table with seconds/rows lost, Otari usage per team key, integrity section), log, SUBMISSION.md.

## The data (fightnight/corrupt.py — read in full)
- Golden: 50 rows × (id T0001…, date in 2026, vendor, amount, category, note).
- **31 vendors, each locked to one category:**
  - groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
  - dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
  - transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
  - utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
  - rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
  - entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
  - health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
  - office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot
- 8 categories; each has 4 messy synonyms (e.g. dining ← "Food & Dining", "restaurants", "eating out"; utilities ← "bills", "power/water"; rent ← "housing", "apartment"; health ← "medical", "pharmacy"; office ← "Supplies", "work"; transport ← "Travel", "commute"; groceries ← "food shopping", "supermarket"; entertainment ← "Movies & Music", "fun", "leisure") — plus case/space mangling on top.
- Notes: one of "", "monthly", "reimbursable", "shared with roommate", "receipt attached", "paid by card", "auto-pay", "gift" (empty weighted 3/10).
- Amount ranges by category: rent 900–2400, health 10–400, utilities 30–260, office 3–220, groceries 8–190, entertainment 5–150, dining 6–120, transport 2–80. (A range check can catch amount/category swaps and absurd amounts.)
- Dates: month 1–12, day 1–28, year always 2026.
- Corruptions (medium rates/row): date 0.45 — 7 formats: M/D/YYYY, YYYY.MM.DD, "D Mon YYYY", "Month D, YYYY", M/D/YY, YYYYMMDD, and D/M/YYYY **only when day > 12** (so every messy date has exactly one correct reading — no ambiguity excuse); amount 0.40 — $1,234.56 / 1,234.56 / USD x.xx / 1-decimal / x.xx USD / "$ x.xx" / 3-decimal; category synonym 0.40; vendor case 0.35 (upper/lower/title/swapcase); spacing 0.30 (vendor/note/category: leading/trailing/double spaces, tab); curly quotes around note 0.10; blank note-or-category 0.06; exact duplicate 0.08; near-duplicate 0.06 (vendor with two adjacent letters swapped — a typo'd vendor, same id); amount↔category swap 0.03; junk 0.04 (header-repeat / TOTAL row / all-blank / dashes — always id "").
- Rows are shuffled after corruption. At least one junk row is guaranteed.
- Ids are never corrupted. Duplicates share an id.

## Scoring (fightnight/grade.py via README/AGENTS)
- Net repair = (dirty cells fixed − clean cells broken) / dirty cells, exact string match.
- Doing nothing = 0; breaking clean data goes negative.
- Real row dropped = 5 broken cells; junk row kept = 5 broken cells.
- Removing dups/junk earns nothing by itself; a duplicated id left in the output scores none of its repairs (so dedup is a gate on repair credit, not a bonus).
- Headline = delta vs stock on the same file + machine. Raw scores not comparable across machines.
- Card gets you top five; organisers rerun on unpublished seed on a 16 GB machine — that run decides.

## Stage types (the only levers — no code)
- `map`: model receives batches, returns corrected rows; may add keys (e.g. tag) or mark `"drop": true`. Knobs: model, batch, prompt.
- `route`: split by a column's value to named stages; `"*"` catches rest; without `"*"`, unmatched rows pass through untouched. Knobs: by, to.
- `vote`: several models answer for ONE column; majority wins, ties → first model. Knobs: models, column, prompt, batch. (Field discovery: a single-model vote still column-locks the stage — the referee only takes that column from the reply.)
- `verify`: model re-checks rows against the clean sample ({sample} = 20 clean rows injected into prompt); rows marked `"flag": true` are re-sent `retry` times. Knobs: model, prompt, batch, retry.
- Prompts are .md/.txt only, never under data/. Referee reads the last JSON array in each reply. Team sha256 covers team.yml + all referenced prompts.
- Drop is honoured only for empty-id rows or ids another row shares. Models cannot change ids or delete real rows; attempts are counted on the card.
- RAM guide from README: 8 GB → one 3B or two 1–2B; 16 GB → two 3B or one 7B/8B; 32 GB/GPU → 7B/8B pairs, a 14B. Both teams' models load during a fight.

## Stock team & baselines
- Stock: clean (map, qwen2.5:3b, batch 10, teams/stock/clean.md) → check (verify, batch 10). Stock sha256 `13571dac3037`.
- Shipped starter team.yml ("small-batches") = stock prompts with batch 5 → reference card (M2 Pro 16 GB, seed 20261120, 88 problems): stock 40.9% (54 fixed, 18 broken, 3 junk kept, 130s) vs small-batches 47.7% (57 fixed, 15 broken, 2 junk, 124s).
- Per-column stock weakness (that card): date 83.3%, amount 72.2%, vendor 57.1%, note 50.0%, category 31.6%. Small-batches: date 91.7%, amount 88.9%, category 42.1%, vendor fell to 38.1%, note 50.0% — i.e. batch reduction alone trades vendor accuracy away; that's the opening the column-locked entries exploited.
- Stock prompts (teams/stock/) are the baseline clean/check texts; prompts/ clean.md already contains the core rules: ISO dates + 5 named input formats, Title Case vendor, 2-decimal plain amount, 8 categories + 4 named synonym mappings + infer-blank-from-vendor, note trim + curly-quote removal, unswap amount/category, strict drop rules.

## Documented traps & evidence in the kit
- `teams/triage-and-route.yml` LOSES 28.4% vs 42.0% (seed 20261120): 3B triage tags dirty rows "ok" → they skip every model; dates specialist received zero rows. Lesson printed in the kit: route on something a 3B can judge, or on deterministic values.
- `teams/no-verifier.yml` + examples/verifier-comparison.md: removing verify from the starter on one 20-row pair: 44.4% → 0.0%, but organisers warn the unchanged stock itself varied 47.2–55.6% across runs — variance is large; multi-seed or it didn't happen.
- `teams/hosted-check.yml` exists for the hosted stretch goal (not prize-eligible here).
- AGENTS.md fence (for the coding agent): may edit team.yml, prompts/*.md|txt outside data/, .env knobs, draft SUBMISSION.md. Must not touch fightnight/, teams/stock*, data/, otari.yml, docker-compose.yml. Disqualifiers: any non-local request, >16 GB team, retagged weights (digests on card), golden rows/ids in prompts, card from a modified referee / non-main commit.
- SUBMISSION.md sections: 1) fight card pasted (must show 100% local, stock sha `13571dac3037`, clean answer-key check; second seed welcomed), 2) team story in a few sentences, 3) friction log (3 questions), 4) video link.

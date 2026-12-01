# DoraHacks Mozilla Jam Sesh 1 — Research & Plan
Started 2026-12-01 ~02:10 GMT. Status: Phase 1 research DONE. No building yet, no concept locked — Rafael judges the proposal.
Workspace: ~/workspace/dorahacks-mozilla-jam/

## 0. THE HEADLINE — this is NOT an app-build hackathon

Jam Sesh #1 is a **config-only, single-task jam**. Everyone gets the same starter kit, the same messy spreadsheet, and the same stock team to beat. **You write no code.** Your entire submission is one file — `team.yml` — plus its prompt files: which local models, in what order, in what batch sizes, with which prompts.

That changes everything about strategy: no UI, no illustrations, no Pinterest phase in the usual sense. The design work is pipeline architecture + prompt engineering, proven by a fight card, explained in a ≤3-minute human-voiced video.

**Time left at research time (2026-12-01 02:12 GMT): ~50 hours.** Deadline **Dec 2, 23:59 ET = Dec 3, 04:59 UTC = 04:59 Ghana time** (Ghana is UTC+0 year-round). Sidebar said "2 days left".

## 1. Hard facts — VERIFIED from live DoraHacks pages 2026-12-01 02:10–02:12 GMT

- **Exact title:** "Mozilla Otari Hackathon - Developers Wilding Jam Sesh #1!" — banner: "Developers Wilding: Jam Sesh #1 / Fight Night / 25 NOV – 2 DEC"
- **URL:** https://dorahacks.io/hackathon/mozilla-jam-sesh-1/detail · /build · org https://dorahacks.io/org/16304
- **Organiser:** shown only as "Mozilla" on DoraHacks (org tagline "People first.", mozilla.org). Detail text signed "Marcus from Mozilla.org"; the tech is "Otari by Mozilla AI". No sponsor/partner listed anywhere. Org members: marcus (Owner), DoraHacks (Admin), davidd.
- **Status:** Ongoing, Virtual. **Hackers 40 · Builds 3.**
- **Tags:** ai, open source ai, local ai, open source.
- **Tracks:** ONE — "Default Track", no details. No themes beyond Fight Night.

### What a Jam Sesh is (detail page, summarised — full notes in research/HACKATHON-FACTS.md)
- "The Developers Wilding series continues with something smaller and faster. Jam Sesh is a one-week online jam where everyone builds the same thing and we all see whose approach wins."
- "Two teams of local models. One messy spreadsheet. One gateway."
- You get a starter kit that runs Otari on your own machine in front of local Ollama models, trying to clean a messy spreadsheet. The stock team's settings are in the kit. Yours can be better.
- "Your team is one file, team.yml. You don't write code. You pick the models, the batch sizes, the prompts, the order of operations. Everything runs locally. Bring your coding agent. The repo has an AGENTS.md that tells it what it can edit and what gets you disqualified."

### Prize
- **Grand prize: $100. One winner.** Total pool $100 USD. No payment method/timing stated anywhere.
- Winner announced on the **Mozilla OSAI livestream, Dec 8**, where they run the winning team live and walk through how it beat the stock team.
- Real value is not the $100 — it's the livestream feature + Mozilla AI relationship, same pattern as Wilding's engineer-hours prizes.

### Timeline (UTC)
- Submission opened: 2026/11/25 16:00 UTC (Nov 25, 12:00 PM ET)
- **DEADLINE: 2026/12/03 04:59 UTC (Dec 2, 11:59 PM ET)**
- No registration deadline, judging period, or judging dates published separately.
- Winner: Dec 8 OSAI livestream.

### Judging — 100 points (detail page + starter-kit README agree exactly)
| Criterion | Pts | What counts |
|---|---|---|
| Beat the stock team | 30 | Net-repair delta on your machine; **must hold when organisers rerun your team on the unpublished scoring seed, on a 16 GB machine — the rerun is the score that counts.** Your card only gets you into the top five. |
| Architecture story | 25 | Why you split the job this way. **A stage only counts if the log shows it changed the result.** |
| Pound for pound | 20 | Net repair per GB of model weights, and seconds taken. Small and fast beats big and slow. |
| Show and tell | 15 | Video ≤3 min: the fight, the card, what you changed and why. |
| Friction log | 10 | Specific, honest answers to the 3 feedback questions in SUBMISSION.md. |

Judges: no names published. Judging is reproduction-based: they run your team file themselves.

### Submission requirements (all required or ineligible)
1. **Public GitHub repo made from the starter-kit template** (https://github.com/mozilla-ai/otari-fight-night — "Use this template"), containing `team.yml` + every prompt it uses + `SUBMISSION.md` filled in with `fight-card.md` pasted in.
2. **Demo video, ≤3 minutes** — screen recording **with your own voice/audio, NO AI video**. Show `make fight` running, your fight card, what you changed in team.yml and why. ⚠️ Owner-only element: Rafael's voice, or a team member's — Muse cannot fake this, and AI video is explicitly banned.
3. **Written feedback** (the friction log, 3 questions): where setup/fight slowed or broke (repro steps); what you looked for in Otari (dashboard/logs/config) and didn't find; would you put Otari in front of your own local models, why/why not.
4. **Email address** in the DoraHacks form (not in the repo).
- DoraHacks sidebar: GitHub link REQUIRED, Demo Video REQUIRED.
- **BUIDL/register form fields NOT verifiable logged-out** — Submit/Register redirect to login. Sign-up info stated on detail page: name or pseudonym + **one sentence on your machine (RAM and GPU)**. Form census needs Rafael's signed-in session before submission.

### Eligibility / rules (prize eligibility, verbatim substance)
- **Local models only.** Fight card must show "Requests served locally: 100%". (Jam Sesh #2 will allow hosted models; this one doesn't.)
- **Plain public Ollama tags only.** No `-cloud` tags (kit refuses them), no custom Modelfiles, no retagged weights (`ollama cp` cheating — card records model digests; qwen2.5:3b official digest `357c53fb659c`).
- **Team must fit in 16 GB RAM.** Top entries rerun on a 16 GB machine.
- **Scored settings: PRESET=medium, ROWS=50** (the defaults).
- **Leave the stock team and the referee alone.** Card prints referee sha256 + stock sha256 (official stock `13571dac3037`); modified referee = failed check.
- **Generator knowledge is fair game:** vendor list, category synonyms, date formats, fixed year — all may go into prompts. **Golden rows / dataset ids (T0000-style) in prompts = disqualified** (referee scans prompts, prints answer-key check on card).
- Scoring seed never published; organisers rerun top entries on it.
- NOT stated anywhere: team-size limit, geography, age. No open-source licence requirement stated (starter kit itself is Apache-2.0).

### Mandatory tech
- **Otari run locally** as the gateway every model call goes through (kit pulls `mzdotai/otari:0.54.0` Docker image, configured by `otari.yml`).
- **Ollama** on the host serving the models. **Docker + uv + make** to run the kit.
- No Firefox requirement. No Mozilla API other than Otari.

## 2. The kit mechanics — read from the starter-kit repo itself (text only, NOT executed)

Full study: research/STARTER-KIT.md. Essentials:

- **Data:** 50 clean transaction rows (id, date, vendor, amount, category, note) → ~58–63 messy rows. Corruptions (medium preset rates): date reformatting 45% (7 formats), amount mangling 40% ($, commas, USD, 1-decimal, 3-decimal), category synonyms 40%, vendor case mangling 35%, spacing 30%, curly quotes on notes 10%, blanks 6%, exact dups 8%, near-dups (vendor typo swap) 6%, amount↔category swaps 3%, junk rows 4% (repeated header / TOTAL / blank / dashes — junk has empty id).
- **The universe is closed and known:** 31 vendors, each with ONE fixed category; 8 categories; 32 category synonyms; notes from a 10-value list; amounts in per-category ranges; dates always 2026, day 1–28. All of it is in `fightnight/corrupt.py` and **all of it may legally be put in prompts**.
- **Score = net repair** = (dirty cells fixed − clean cells broken) / dirty cells. Exact string match. Doing nothing = 0. A real row dropped or a junk row kept = 5 broken cells each. Removing dups/junk earns nothing by itself; a duplicated id left in output scores none of its repairs.
- **Stage types (the only levers):** `map` (model cleans batches; may add keys, mark drop), `route` (split by a column value to named stages; unmatched pass through untouched), `vote` (several models answer for ONE column, majority wins), `verify` (re-check against clean sample; flagged rows re-sent `retry` times).
- **Stock team:** one `map` clean (qwen2.5:3b, batch 10) + one `verify` check (batch 10). Reference card (M2 Pro 16 GB, seed 20261120): stock 40.9% net repair. Weakest columns for stock: category ~32–43%, note ~33–50%, vendor ~29–57%.
- **Shipped starter `team.yml`** = stock with batch 5 → 47.7% (+6.8) on the reference machine.
- **Known trap (kit's own example):** `teams/triage-and-route.yml` LOSES (28.4% vs 42.0%) — a 3B triage stage tags dirty rows "ok" and they skip every model. Route-on-model-judgement is the documented failure mode; route on deterministic column values instead (see winner-pattern below).
- **Verifier evidence is noisy:** kit's verifier-comparison shows removing verify crashed one 20-row pair 44.4%→0.0%, but organisers themselves flag run-to-run variance (stock alone varied 47.2–55.6%). Single runs prove nothing — multi-seed averages decide.

## 3. The field — census DONE (research/FIELD-CENSUS.md)

**Only 3 BUIDLs from 40 hackers.** All solo, all qwen2.5:3b (1.93 GB), all the same task. The bar is one strong entry:

| BUIDL | Architecture | Claimed result |
|---|---|---|
| **Quankzx — "surgical-column-lock-dedup"** ⭐ benchmark | route junk by empty id → clean_core batch 4 → **vote-lock vendor** → **vote-lock category** → route by category into 8 dedup buckets | **92.6% vs stock 21.0% (+71.6)** on SEED=12345; second seed 87.5% vs 47.7% (+39.8), 0–1 clean cells broken, 0 junk kept, 48.0 repair/GB, ~86 request-seconds on RTX 5070 Ti laptop |
| **jakalijey — "Two Small Specialists"** | two `map` stages only, **batch 1**: format (date/amount/note) then vendor (full 31-vendor → category lookup in prompt, runs last) | avg **84.5% over 12 seeds** (from ~63% at batch 4); official cards +9.5 and +45.1 on two seeds; ~70s/fight on RTX 3080 laptop |
| Ranjeet2063 — "Titan Precision" | single `map`, batch 2, no verify | 60.0% vs 40.0% (+20.0), 307s — weakest of the three; video link is a placeholder (`watch?v=xxx`) |

**Patterns that win (evidence, not theory):**
1. **Small batches win big.** Batch 10 (stock) → 5 → 4 → 2 → 1: every step down raised repair in someone's measured runs. Batch 1 was jakalijey's single biggest lever (+21 pts average).
2. **Column-locking stops collateral damage.** Quankzx's insight: one map stage fixing everything lets the model break clean cells in other columns (vendor repair 28.6% when mixed). `vote` stages locked to a single column drove clean-cells-broken to 0–1.
3. **Route on facts, not judgements.** Routing by `id == ""` (junk) and by cleaned `category` (dedup buckets) works; routing by a model's "is this dirty?" tag fails (kit's own losing example).
4. **Category-bucketed dedup.** Duplicates scatter across batches when shuffled; re-bucketing by category co-locates dup pairs so one small batch can flag them.
5. **Full lookup tables in prompts are legal and used by the strongest entries** (31 vendors → exact name + fixed category).
6. **No verify stage in either top entry.** Both dropped the stock checker — the winning architectures spend all their time on specialised cleaning, not re-checking. (Verify evidence in the kit is one noisy pair; treat as open, test it.)
7. **Pound-for-pound is free if you stay on one 1.93 GB model** — both top entries did, scoring 45–48 repair/GB. A 7B model would need to nearly double repair just to tie on that criterion.

**Gaps / what's NOT in the field:** no entry uses a second model at all (no llama3.2 / phi / gemma specialist, no multi-model vote); no entry uses `verify` with retries productively; nobody has published multi-seed robustness as the headline except jakalijey (12 seeds); no team entries. The rerun-on-secret-seed format rewards **robustness across seeds**, which only jakalijey evidences — and his ceiling (84.5% avg) is below Quankzx's peaks. A team that combines both profiles has a clear lane.

## 4. Prior edition — Developers Wilding: Online! (the ONLY prior Mozilla hackathon on DoraHacks)

Verified on the official pages (research/PRIOR-EDITION.md):
- https://dorahacks.io/hackathon/mozilla-devs-wilding/detail — Ended. Oct 28 – Nov 11, 2026, part of MozFest Developers Wilding. **98 Builds, 177 Hackers, $1,200 pool**: 1st $1,000 + 3h with Mozilla.ai engineers · 2nd $200 + 2h · 3rd 1h. First 200 Otari.ai signups got $20 tokens.
- That edition used the **HOSTED** Otari.ai gateway and open side projects; Jam Sesh #1 inverts both: local-only Otari, one fixed task.
- Its rubric (per a participant's account, secondary): open-weight models 30, Otari features up to 60 (routing/fallbacks, multiple models, web search, code execution, guardrails, budgets, MCP, per-user budgets), demo video 10.
- **WINNERS: none announced on the official /winner page for EITHER edition** — both state "No Winners Announced Yet" (checked directly 2026-12-01). Do not trust any circulated winners list for Wilding; none was used here.

## 5. Mozilla's real agenda (research/OTARI-ECOSYSTEM.md)

- Organiser is **Mozilla AI** (Mozilla.ai) pushing **Otari**, its open-source LLM gateway: "owners not renters" — run your own gateway, own your keys/data, open-weight models as the easy choice.
- Jam Sesh is a **series format** (#2 already announced in the rules: hosted models allowed). Each sesh = product research for Otari: the friction log (10 pts) is literally a UX-research deliverable; the fight cards build a public "what runs on what" hardware/model table; the livestream rerun is content.
- What Mozilla lacks and this seeds: proof that local 3B-class models + good pipeline design do real data work on consumer hardware (16 GB), and a bench of developers who have actually run Otari locally and filed specific feedback.
- Implication for judging taste: entries that make Otari look good *honestly* — real dashboard/log use, specific friction, a team they'd be proud to run live on Dec 8 — fit the agenda. A cheated or fragile card dies on the rerun by design.

## 6. Blockers / owner decisions before any build

1. **⚠️ Execution approval needed:** the starter kit was cloned for reading and its clone triggered an execution-risk flag in this environment. I have **read its text only — run nothing, installed nothing**. Running the fight (`make fight` → Docker pulls the Otari image, Ollama pulls ~2 GB models, uv runs the referee) is executing that repo's code. That needs Rafael's explicit go before I run it anywhere.
2. **Which machine fights?** The fight card records the machine it ran on; top entries are rerun on a 16 GB machine, so our card's machine just needs to be honest, not identical. Options: (a) this VM — 6 GB RAM, shared CPU, no GPU: fits one 3B model, but a 50-row fight at batch 1 could take very long on CPU and may be impractical; (b) Rafael's own machine — needs Ollama + Docker + uv + make installed, and his machine description (RAM/GPU) is what goes in the DoraHacks registration ("one sentence on your machine"). **This is his call + his info.**
3. **Video:** ≤3 min, Rafael's (or a teammate's) real voice, no AI. Owner-only.
4. **DoraHacks account actions** (register, star is GitHub, submit BUIDL) are owner-gated as always.
5. **Discord:** joining Mozilla OSAI Discord for the devs-wilding role is how organisers reach entrants — account action, his call.

## 7. Next — Phase 2 ideation (one strong proposal, his taste bar)

The proposal will be an architecture, judged against Quankzx (peak) and jakalijey (robustness): the working hypothesis the research supports is **column-locked specialists at batch 1–2, deterministic routing only (junk by empty id, dedup by category bucket), full legal lookup tables in prompts, one 1.93 GB model for pound-for-pound, multi-seed validation as the headline evidence** — with the open questions (second small model for a true multi-model vote? a verify-with-retry stage that actually earns its 25-pt architecture story?) settled by measured fights, not theory, if/when execution is approved.

Files:
- research/HACKATHON-FACTS.md — DoraHacks live census, full
- research/FIELD-CENSUS.md — the 3 BUIDLs + competitor repo study
- research/STARTER-KIT.md — kit mechanics, generator, scoring, traps
- research/PRIOR-EDITION.md — Developers Wilding, verified
- research/OTARI-ECOSYSTEM.md — Otari / Mozilla AI context
- research/repos/starter-kit/ — the kit, cloned for TEXT READING ONLY (not executed)

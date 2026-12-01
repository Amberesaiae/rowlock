# Rowlock — Phase 2 ideation (one proposal)
Written 2026-12-01 after reading the referee source in this repo (`fightnight/`, read only, nothing run or edited).
Status: **proposal for the owner's call.** Nothing built, no fight run. Phase 1 facts live in `PLAN.md`.

> **Status (2026-12-01, after building and measuring): partly superseded.** The final team differs from this
> proposal in three measured ways: (1) the clean-date gate (idea B) was dropped, because its no-op `hold` stage echoed
> full rows and cost more than fixing every date; (2) dedup buckets by cleaned **vendor** (31 tiny buckets), not
> category, because 10+ row buckets missed 4 of 19 duplicates; (3) every specialist runs one row per request, because
> batch 5 bled values across rows. See `research/HANDOFF.md` §5 and `team.yml` for what actually ships.

## 0. The pitch in one breath

**Rowlock — one row at a time, every column locked.** Six single-column specialists on one
1.93 GB model (`qwen2.5:3b`). Every fix is a `vote` stage, so the model can only touch its own
column. Each specialist gets the full generator knowledge (31 vendors, 8 categories,
7 date formats, fixed year, the note list). Junk and clean dates are routed around the models
by exact values. Duplicates are handled by plain code: the model only says "this id repeats".
The stages run in an order chosen so that no stage destroys evidence a later one needs.

The name already says the architecture. The analysis below is about the five things that
should put it above the field's best entry (Quankzx, 92.6% / 87.5%), and about holding that score on the secret-seed rerun.

## 1. Where the 88 points live (medium, 50 rows)

Expected dirty cells per column, from the rates in `fightnight/corrupt.py:41` and the order of the
corruptions in `corrupt()`:

| Column | ≈ dirty cells | Share | What the right answer depends on | Stock repair (ref card) |
|---|---|---|---|---|
| date | 22 | 25% | **only the messy date string** (7 formats, year fixed, day-first only when day > 12) | 83–92% |
| category | 21 | 24% | **only the vendor** (each vendor has one fixed category) | 32–42% |
| amount | 20 | 23% | only the messy amount, or the category cell when the two were swapped | 72–89% |
| vendor | 17 | 19% | closest of 31 known names (case, spaces, one adjacent-letter swap) | 38–57% |
| note | 8 | 9% | closest of 8 known notes (spaces, curly quotes) | 50% |

Every cell's right answer is a pure function of the messy row plus public generator knowledge.
The only exception is a blanked note (≈1 cell, can't be recovered). **So the ceiling is about 98%.** The
gap between stock and the ceiling is not about reasoning. A 3B model executing string
transforms makes mistakes, and its edits spill into columns it shouldn't touch.
Category is the biggest prize: stock gets a third of it, yet it's a 31-line lookup.

## 2. What the referee code actually allows (the levers)

Read from `fightnight/pipeline.py` and `fightnight/team.py`. Some of these the field hasn't used:

1. **A vote reads only its column** (`pipeline.py:263`). A single-model vote is a column lock.
   Votes also accept *partial* replies. `_apply` writes only the keys the model returned
   (`pipeline.py:330`), so a voter can answer `[{"id":"…","date":"2026-03-14"}]` instead of echoing
   the full row. That's about 3× fewer output tokens per call, and decode time dominates the
   seconds on the card. **Nobody in the field does this.**
2. **Route matches exact `strip()`ped values** (`pipeline.py:291`). Unmatched rows pass through
   untouched only when there is no `"*"`. Route targets must be model stages, not routes
   (`team.py:131`), so "pass through" for a listed value needs a cheap *hold* stage.
3. **Drops are plain code's decision** (`pipeline.py:211-218`). A drop is honoured only for an
   empty id or an id with another live copy. If every copy of an id is flagged, the first is kept. So a
   dedup model should **flag *every* row whose id repeats**: over-flagging is safe, and
   under-flagging is the only failure. That's a simpler and more robust instruction than "drop the
   second one".
4. **Temperature is fixed at 0.1** (`otari.py:130`). Three copies of the same model in a vote
   will almost always agree, so they cost 3× the time for nearly nothing. Real diversity needs a different model,
   which costs GB.
5. **`max_tokens` = 120 × rows + 200** (`pipeline.py:25`). Batch 1 has plenty of room, so truncation
   only bites at big batches.
6. **The leak scanner matches substrings** (`integrity.py:118-141`). A prompt line that contains a
   golden row's vendor, amount *and* category together flags the card. `amount in line` is a
   substring test, so a few-shot line like `Taco Lane | 45.10 | dining` can trip it on an unknown
   seed just by collision (golden `5.10` is inside `45.10`). **Rule: no prompt line names a vendor,
   a category and a number together.** No `T0000`-style ids in examples either (the shipped sample
   uses `S0001`, so `{sample}` is safe).

## 3. The five ideas that should beat the field

### A. Category comes from the vendor and nothing else
The category specialist ignores the category cell entirely: *"category = the category of this
row's vendor"* with the full 31-row table. That removes all 32 synonyms, case/space mangling, blanks
and swapped-in amounts in one stroke. The model no longer interprets "power/water". It does a
table lookup on a name it can almost always recognise. Target ≈100% on 24% of the points.

### B. Exact date gate: clean dates never meet a model
The date column is never space-mangled, blanked or swapped (`corrupt.py:111-119`). So a date cell is
either clean ISO or one of the 7 messy formats. A route keyed on all **336 valid 2026 dates**
(12 months × days 1–28, written compactly in YAML flow style) sends clean dates to a one-call
`hold` stage and everything else (`"*"`) to the date specialist. The gate is exact and can't leak. It skips
≈55% of date calls, and a clean date can never be broken. This is the "route on facts" lesson from the
kit's losing triage team, taken to its limit. (It's generator knowledge, the
year and format, not answers. It sits in team.yml, which the scanner doesn't read for rows, and it carries
no ids.)

The same gate does *not* work for vendor, category or note: route values are stripped, so
`"  dining"` would pass as clean. That's ≈2–3 leaked cells per column. Those columns get specialists on every row instead.

### C. The order protects evidence
- **Amount runs before category.** In a swap row the real amount sits in the category cell.
  The category specialist (idea A) would overwrite it, so the amount specialist goes first.
- **Vendor runs before category.** Category then looks up a clean name.
- **Dedup runs after vendor and category, before date and note.** Near-duplicates differ only by a vendor typo, so
  once vendor is fixed the copies are identical and it doesn't matter which survives. Running the date and note
  specialists after dedup saves ~7 rows × 2 stages of calls.

### D. Dedup by category bucket, "flag every repeat"
This is Quankzx's category-bucketing (8 route targets, ~7 rows each, so copies of an id land in the same
small batch), with lever 3's instruction and an id-only reply:
`[{"id":"…","drop":true}]` for each row whose id appears twice or more in the list. A missed
duplicate costs that id's repairs (≈2 cells). An extra flag costs nothing.

### E. Junk by exact empty id
`route by: id`, `"": drop_junk`. Every row in that slice is junk by construction, so the junk
stage just answers `drop: true` per row. This is deterministic, and it's what the top entry does.

## 4. Proposed team (draft, to be tuned by measured fights)

| # | Stage | Type | Batch | Rows in | ≈Calls | Does |
|---|---|---|---|---|---|---|
| 1 | `route_junk` | route by `id` | – | 57 | 0 | `""` → `drop_junk` |
| 1a | `drop_junk` | map | 10 | ~2 | 1 | drop every row |
| 2 | `fix_amount` | vote [qwen2.5:3b], col amount | 1 | 55 | 55 | `$`, `,`, `USD`, 1/3 decimals, swap recovery |
| 3 | `fix_vendor` | vote, col vendor | 5 | 55 | 11 | nearest of 31 exact names |
| 4 | `fix_category` | vote, col category | 5 | 55 | 11 | vendor → category table (idea A) |
| 5 | `route_dedup` | route by `category` | – | 55 | 0 | 8 buckets (+`*`) |
| 5a | `dedup_<cat>` ×8 | map, id-only reply | 20 | ~7 each | 8 | flag every repeated id |
| 6 | `route_date` | route by `date` | – | 50 | 0 | 336 clean dates → `hold`, `*` → `fix_date` |
| 6a | `hold` | map, id-only reply | 50 | ~28 | 1 | no-op |
| 6b | `fix_date` | vote, col date | 1 | ~22 | 22 | 7 formats → ISO |
| 7 | `fix_note` | vote, col note | 5 | 50 | 10 | nearest of 8 notes, whitespace-only → "" |

About **120 short calls**, against stock's 14 long ones. With id+column replies (~15 output tokens) and a
system prompt cached once per stage, the estimate is **≈70–110 s on an M2-Pro-class 16 GB machine**, against stock's
~130 s. One model, 1.93 GB. **No verify stage** unless a fight shows it changes the result (the
architecture criterion only credits stages the log shows mattered).

Batch sizes are a starting point. Batch 1 goes where the transform is fiddly (amount, date). Batch 5 goes where it's a
lookup (vendor, category, note). Each one gets tuned on measured fights, not taste.

### Prompt rules (all specialists)
- Plain algorithm first, then 6–10 worked input → output pairs for *that column only*. Examples use
  no ids and never put a vendor, a category and a number on one line (lever 6).
- Reply contract: `[{"id": "<same id>", "<column>": "<value>"}]`, nothing else.
- Date prompt: the month-name table, "the first number is a day only when it is over 12", "a
  two-digit year is 2026", and `YYYYMMDD`/`YYYY.MM.DD` slicing, each shown once.
- Amount prompt: strip `$`, `USD`, spaces and commas, then exactly two decimals. "If the amount has no digits, the
  number is in the category cell."
- Vendor prompt: the 31 names. "Pick the one this is, ignoring case, spaces and two swapped letters; copy it exactly."

## 5. Ideas considered and dropped

| Idea | Why not |
|---|---|
| Second model (llama3.2:3b / gemma) in a true multi-model vote | +2 GB roughly halves repair-per-GB. Only worth it if one column stays below ~90% after tuning. Keep it as a fallback experiment for dates. |
| Same model ×3 in a vote | Temperature is 0.1, so the voters agree. 3× time for ~0 gain. |
| Lookup tables *in routing*: route each messy date or synonym to a per-value stage whose prompt states the answer | It would score near 100%, but it's code smuggled into YAML: hundreds of stages and no model judgement. It breaks the spirit of "you write no code", and it's a bad look on a live Mozilla stream that reruns it. Not doing it. |
| "Drop everything" dedup (plain code keeps one of each id) | Works mechanically, but it's an exploit of the referee rather than a model decision, and the refused-drop count would advertise it. Idea D gets the same robustness honestly. |
| Gates for vendor, category or note on clean values | Route strips whitespace, so it leaks ~2–3 dirty cells per column (see B). |
| Model-judged triage routing | It's the kit's own documented loser. |
| `verify` with retries | No evidence it helps a column-locked pipeline. Test it once, and keep it only if the card shows it changed cells. |

## 6. Risks and how we'd know

- **A 3B model ignores the id+column reply contract** and echoes full rows. That's still correct (the vote
  takes only the column), just slower. Watch completion tokens per call on the card.
- **The 336-key route looks odd to a judge.** Explain it in one line in the story ("the date column
  can only be ISO or messy, so we check, not guess"). If it reads as gaming, fall back to a date
  specialist on all rows (≈+28 calls).
- **The rerun machine is slower** (CPU-only 16 GB box): 120 calls at batch 1 could hit `TIMEOUT_SECONDS=120`
  per request. That won't happen for a 15-token reply, but log the max request latency.
- **Seed variance.** Stock alone swings 21–56%. The evidence has to be multi-seed:
  **≥6 seeds, report mean and worst delta**. That's the robustness profile only jakalijey shows, at a higher ceiling.

## 7. Experiment ladder (once execution is approved)

Each rung is one change, 3 seeds at `ROWS=20`, then 6 seeds at `ROWS=50` for the final card. Kill a change that doesn't help the mean.

1. Baseline: starter `team.yml` (small-batches), 3 seeds, to calibrate this machine.
2. Column-locked skeleton (stages 2–4 + 7, no routes). Expect the category and vendor jump.
3. + junk route and category-bucket dedup. Expect junk kept = 0 and dup kept ≈ 0.
4. + date gate. Expect date seconds roughly halved, date broken = 0.
5. id+column reply contract vs full-row echo. Measure seconds and completion tokens.
6. Batch sweep per specialist (1 / 3 / 5).
7. Only if a column is stuck below 90%: a second-model vote on that column alone, then compare repair per GB.

## 8. Owner decisions needed before building

1. **Go / no-go on running the kit** (Docker + Ollama + uv: executes the template's code). This is still the
   Phase 1 blocker.
2. **Which machine fights**, and its one-line RAM/GPU description for DoraHacks.
3. **The date gate** (idea B): yes, or keep the date specialist on all rows for a plainer story?
4. Video voice and DoraHacks submission remain owner-only.

## 9. Lessons borrowed from OCRia-nano-1 (LlamaIndex, Nov 2026)

OCRia-nano-1 is an 8.1M-parameter document parser that runs on CPUs. It's a pipeline of seven tiny
specialist models orchestrated by plain code (LiteParse), and it reaches about two-thirds of its 4B
teacher's score at 1/500th of the size. It can't be used in the jam itself (it isn't an Ollama tag, and our
input is text, not scans). Its technical report is a model for how to build and *argue for* a small pipeline:

| OCRia practice | What it means for Rowlock |
|---|---|
| Plain code extracts what is already there; OCR runs only on pages that lack a usable text layer | Deterministic routes first: junk by empty id, clean dates by exact value. A model sees only what plain code can't settle. |
| Seven single-job models plus a 39k-param router; no generalist | One column per stage. A tiny router decides, the specialists act. |
| Additive ablation (text layer → +OCR → +LayoutNet) with a 95% bootstrap CI per step | Our architecture story: add stages one at a time over ≥6 seeds and report each stage's delta with an interval. This is exactly the 25-point criterion ("a stage only counts if the log shows it changed the result"). |
| They find which parts are capacity-bound (Latin recognizer) and which aren't (detector, LayoutNet: 18× smaller at no cost) | Test a smaller model (`qwen2.5:1.5b`, ~1 GB) on the lookup columns (vendor, category, note, dedup) and keep 3B only where it measurably matters (date, amount). That's a pound-for-pound win if it holds. |
| Spend saved capacity on speed: shipped the slim recognizer (−0.3 pts, 14× faster) | Accept a ≤0.5-pt loss if it buys a large cut in seconds. Pick operating points on a repair-vs-seconds frontier, not on repair alone. |
| Training labels kept only where two independent readers agree | If one column stays weak, a two-model vote on that column alone (not on every column). |
| A heuristic is kept only when the model agrees (heuristic-table filter, +1.2) | Gates should be exact. Where a gate would leak (whitespace-stripped vendor/category/note), let the specialist see every row. |

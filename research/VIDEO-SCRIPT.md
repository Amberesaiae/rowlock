# Video plan: Rowlock show-and-tell (3 minutes or less, your own voice)

The rules: a screen recording of up to 3 minutes, **with your own voice**, no AI-generated video. It must show
`make fight` running, the fight card, and what you changed in `team.yml` and why (README "Judging" and "Submit";
research/HACKATHON-FACTS.md). It's worth 15 points, but it's also where you tell the 25-point architecture story
out loud.

These are **talking points, not a script**. Say them your own way. Reading AI-written sentences word for word
sounds like it, and the voice has to be yours. Where a number is shown as `[final card]`, read it off the
card you are submitting. Older numbers are labelled with the file they come from, so say "in an earlier run" when
you use them.

## The one idea the whole video argues

> Small models should only do what they can judge. Plain code decides the rest. The card's stage table proves each stage mattered.

The organisers set this up themselves. The kit's losing example, `teams/triage-and-route.yml`, is "the hackathon
in one card" (README): a 3B triage model tags dirty rows `ok`, and they skip every model. Rowlock is the answer
to that card.

---

## Timeline

### 0:00 – 0:20 · Hook: the card the organisers called "the hackathon in one card"

**On screen:** `teams/triage-and-route.yml`, the comment block at the top (lines 1–5): "28.4% vs 42.0% ... triage
tagged dirty rows "ok" so they skipped every model".

**Talking points:**
- Your name, and the entry: Rowlock, one row at a time, every column locked.
- This is the kit's own smart-sounding team, and it lost to the stock team. It asked a 3B model to *judge* which rows were dirty. It got that wrong, and the rows it marked ok never got fixed.
- So my rule was: never ask a small model to judge anything plain code can decide.

### 0:20 – 0:55 · What I changed in team.yml, and why

**On screen:** `team.yml`. Scroll slowly: the header comment, then `route_junk`, the `fix_amount`, `fix_vendor` and
`fix_category` lines, `route_dedup` with its vendor buckets (scroll past most of them), then `fix_date` and `fix_note`.
For a second or two, have `teams/stock.yml` open beside it, or show it first, so the contrast is visible.

**Talking points (one per stage group):**
- **Plain code decides junk:** a row with an empty id is junk. That's a route on an exact value, not a model's opinion.
- **Plain code decides duplicates:** the referee keeps exactly one copy of an id. The model only has to say "this id repeats". Rows are bucketed by their cleaned vendor, so the copies meet in a batch of about two rows.
- **Each model fixes one column, one row at a time:** amount, vendor, category, date and note are separate `vote` stages with one model. A vote stage can only write its own column, so it can't break the others.
- **Category is a lookup, not a judgement:** every vendor has exactly one category in the generator, so the category comes from the vendor and the messy category word is ignored.
- **The order protects evidence:** amount runs before category, because in a swapped row the real amount is sitting in the category cell.
- It's all public generator knowledge in the prompts (31 vendors, their categories, 7 date formats, the fixed year, the note list). No answers: the card's answer-key check proves it.
- One model, `qwen2.5:3b`, the same 1.93 GB the stock team uses.

### 0:55 – 1:20 · The fight running

**On screen:** the terminal running the fight (see the checklist below for which run). Show the command being typed
(`make fight`, or `SEED=... make fight`), the preflight lines (Ollama, Otari 0.54.0, "roster ready"), and the
stock and team lines appearing. Fast-forward the middle.

**Talking points:**
- Every call goes through Otari, the gateway, running locally in Docker in front of Ollama.
- Say the real duration and that you sped it up: "this takes about N minutes on my machine, so I've sped it up." On the CPU-only box we developed on, one 50-row fight was about 45 minutes of model time (card 06: stock 879.1 s + ours 1774.0 s of request seconds).
- Optional, a few seconds: the Otari dashboard at http://localhost:8000 showing the two team keys.

### 1:20 – 1:45 · The card: headline and per-column repair

**On screen:** `fight-card.md`, the headline line ("**rowlock** beat the stock team by ..."), then the "Stock vs your team"
table, then the two "Repair rate per column" lines.

**Talking points:**
- Read the headline: `[final card]` net repair vs stock, and the delta.
- The per-column lines are the story in two rows: the stock team's weak columns are vendor and category. On seed 777 (card 06) stock got vendor 47.4% and category 66.7%; Rowlock got 100% on every column.
- Clean cells broken: `[final card]`. On card 06 it was 1 against stock's 4. "Rows a model lost or garbled": 0 against stock's 12 (card 06).
- If the card isn't 100% on notes: a note that the generator blanked can't be recovered from anything else in the row. We measured that at about 1.2% of dirty cells across 300 seeds, so we don't guess (research/HANDOFF.md §5).

### 1:45 – 2:30 · The stage table: proof each stage mattered

**On screen:** the "Your team, stage by stage" table. Point at, in order: `drop_junk` (1 request, 1 row on card 06),
a few `dedup_NN` rows (1–4 rows each), then `fix_amount`, `fix_vendor`, `fix_category`, `fix_date` and `fix_note`
(one request per row, **0 rows lost or garbled**). Then a quick look at "Where the work went".

**Talking points:**
- Rows per stage show the routing working: junk goes to one stage and no other, and the dedup buckets are tiny, so the 3B model only has to compare two or three rows.
- Zero rows lost or garbled in every stage. The stock team lost or garbled 12 rows on the same file (card 06).
- **Each design choice was kept or dropped on a measurement.** Pick two or three:
  - *Batch 5 to batch 1 on vendor and category:* 94.4% → 100.0% on the same seed (cards 02 → 03). On a 168-row edge-case set, batch 5 bled values between rows: 160/168 against 168/168 at batch 1 (HANDOFF §5).
  - *Dedup buckets by category to buckets by vendor:* duplicates kept 3 → 0 on seed 777 (cards 05 → 06). In the bench: 15 of 19 caught in category buckets, 37 of 37 in vendor buckets (HANDOFF §5).
  - *A clean-date gate we built and then removed:* its pass-through stage took 53.3 s for 8 rows, while fixing 12 dates took 52.3 s (card 03, `hold` vs `fix_date`). It cost more than it saved, so it's gone.
- Honest cost: one request per row means many more requests (302 vs 12 on card 06) and about twice the request seconds (1774 vs 879). Short requests, though: average gateway latency was 5.9 s against stock's 73.2 s (card 06, Otari usage table).

### 2:30 – 2:50 · Pound for pound and integrity

**On screen:** the "Net repair per GB" and "Requests served locally" rows, then the "Integrity" section.

**Talking points:**
- One 1.93 GB model, the same as stock, so all the gain is architecture. Net repair per GB: `[final card]` (card 06: 51.2 vs 36.0).
- 100% of requests served locally, by Ollama, as the card shows from Otari's own response headers.
- Stock sha `13571dac3037`, the official `qwen2.5:3b` digest `357c53fb659c`, and a clean answer-key check: no ids and no golden rows in the prompts.

### 2:50 – 3:00 · Close

**On screen:** back to `team.yml`, or the headline.

**Talking points:**
- One line: the small model never decides *whether* to act, only *what* a single cell should be. Plain code does the deciding.
- The friction log is in SUBMISSION.md. Thanks.

**Spare material, if you're under time:** the vendor-typo rule ("Calbe Depot" was read as Desk Depot on card 06; a
confusable-name rule took typo repair from 88/93 to 92/93, and 93/93 on a fresh set, HANDOFF §5). Or the stock team
swinging between seeds (47.2%, 58.3% and 55.6% on the same 20-row seed across cards 01–03), which is why only multi-seed deltas mean anything.

---

## Recording checklist

**Which run to show**
- [ ] Show the **submission run**: the final card made with the default `.env` (`ROWS=50`, `PRESET=medium`, `TIMEOUT_SECONDS=120`), the same `fight-card.md` you paste into SUBMISSION.md §1. The numbers you say out loud must be on that card.
- [ ] Don't show dev card 04 as a result. Its stock team had 2 timeouts, so its +63.6 delta isn't fair (HANDOFF §5).
- [ ] If you made a second-seed card, flash its headline for two seconds ("and it holds on seed N").

**The fight is long, so plan for it**
- [ ] On a slow CPU a 50-row fight takes **about 45 minutes** (card 06: 879.1 s stock + 1774.0 s ours, in request seconds, on a 4-core Xeon with no GPU). Record on the fastest machine you have.
- [ ] Either way, record the start (command, preflight lines, the stock line appearing) and the end (both result lines, "wrote fight-card.md ..."), then **cut or fast-forward the middle and say so out loud** ("sped up 20×"). A cut is not AI video. Pretending it ran in 30 seconds is the only thing to avoid.
- [ ] Alternative: record the scored run's terminal live in the background while you do the rest, then edit.

**Screen**
- [ ] Terminal font at 18–20 pt or larger, a dark or light theme with strong contrast, window about 100 columns wide, so the card tables don't wrap.
- [ ] Open `fight-card.md` in a Markdown preview (VS Code: Ctrl/Cmd+Shift+V) so the tables render. Zoom so a whole table fits.
- [ ] Tabs ready before you hit record: `teams/triage-and-route.yml`, `team.yml`, `teams/stock.yml`, `fight-card.md` (preview), terminal.
- [ ] Hide `.env` and anything showing keys. Don't run `make keys` on camera. The admin key signs into the dashboard.
- [ ] Close notifications, email and chat. Screen at 1080p.

**Card sections to show, in this order**
- [ ] Headline line
- [ ] "Stock vs your team" table, then the two "Repair rate per column" lines
- [ ] "Your team, stage by stage" (and a glance at "Where the work went")
- [ ] "Integrity" section (stock sha `13571dac3037`, digest `357c53fb659c`, answer-key check clean), plus the "Requests served locally 100%" row

**Voice and length**
- [ ] Your own voice, live or as a voice-over on the screen recording. No text-to-speech.
- [ ] Rehearse once with a timer. If you run over, cut "spare material" first, then shorten the team.yml walk-through. Don't cut the stage table.
- [ ] Final file is 3:00 or less. Upload it (YouTube unlisted, Loom or similar, viewable without login) and put the link in SUBMISSION.md §4 and the DoraHacks form.

## Where each number comes from

| Number | Source |
|---|---|
| triage-and-route lost 28.4% vs 42.0% | `teams/triage-and-route.yml` header comment |
| 98.8% vs 69.4%, +29.4; 85/85 fixed; 1 vs 4 broken; 0 vs 12 lost or garbled; vendor 47.4%, category 66.7% for stock; 302 vs 12 requests; 1774.0 vs 879.1 s; 51.2 vs 36.0 per GB; latency 5856 vs 73243 ms | `research/cards/06-rowlock-v5-seed777-rows50.md` |
| duplicates kept 3 (category buckets) | `research/cards/05-rowlock-v4-seed777-rows50.md` |
| 94.4% → 100.0% after batch 1 | cards 02 and 03 |
| `hold` 53.3 s for 8 rows vs `fix_date` 52.3 s for 12 | card 03, stage table |
| 160/168 vs 168/168; 15/19 vs 37/37; 88/93 → 92/93, 93/93 fresh; blanked notes 1.22% | `research/HANDOFF.md` §5 |
| stock 47.2 / 58.3 / 55.6 on seed 12345, 20 rows | cards 01–03 |
| stock 2 timeouts on card 04 | card 04, HANDOFF §5 |

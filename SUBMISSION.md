# Submission

Fill this in, commit it to your public repo, and link the repo on DoraHacks. Your email address
goes in the DoraHacks form, not here: this file is public.

## 1. Fight card

Paste your `fight-card.md` here. Its "Requests served locally" row must show 100% for your team, the official
stock sha256 `13571dac3037`, and a clean answer-key check in the Integrity section. Run it on a second seed too if you can; judges like a delta that holds.

*Made from a clean clone of `mozilla-ai/otari-fight-night` main with this repo's `team.yml` and `prompts/` copied in (this repo was created from the template, so its own history isn't on upstream main). `make check-card` there: **PASS**. JSON: `research/cards/09-SUBMISSION-upstream-seed12345-rows50.json`.*

> # Fight card: Otari Fight Night
>
> **rowlock** beat the stock team by **+69.1 points**: net repair 100.0% vs 30.9% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-01T19:22:49+00:00.
>
> Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.
>
> ## Machine
>
> - OS: Linux 6.18.44-fc-v1045 (x86_64)
> - CPU: Intel(R) Xeon(R) Processor @ 2.10GHz
> - RAM: 16 GB
> - GPU: none detected
> - Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000
>
> ## Stock vs your team
>
> | | stock | yours |
> |---|---|---|
> | Team file | `teams/stock.yml` | `team.yml` |
> | Models | `qwen2.5:3b` | `qwen2.5:3b` |
> | Net repair | 30.9% | **100.0%** (+69.1) |
> | Problems fixed | 45 / 81 | 81 / 81 |
> | Clean cells broken | 20 | 0 |
> | Cells exactly right (reference) | 78.5% | 100.0% |
> | Duplicates kept | 0 | 0 |
> | Real rows dropped | 0 | 0 |
> | Junk rows kept | 2 | 0 |
> | Rows a model lost or garbled (kept as-is) | 14 | 0 |
> | Failed requests (timeouts, gateway errors) | 0 | 0 |
> | Real rows a model tried to delete (refused) | 30 | 24 |
> | Request seconds (including failures) | 826.6 | 1564.2 |
> | Requests | 12 | 282 |
> | Model weights loaded | 1.93 GB | 1.93 GB |
> | Net repair per GB | 16.0 | 51.8 |
> | Requests served locally | 100% | 100% |
>
> Repair rate per column, stock: date 80.0%, vendor 23.5%, amount 76.9%, category 42.9%, note 100.0%
>
> Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%
>
> ## Otari usage (from the gateway's own log, per team key)
>
> | | stock | yours |
> |---|---|---|
> | Requests | 12 | 282 |
> | Errors | 0 | 0 |
> | Prompt tokens | 17573 | 151017 |
> | Completion tokens | 6555 | 12400 |
> | Avg gateway latency (ms) | 68869 | 5532 |
> | Cost | $0.00 | $0.00 |
>
> ## Your team, stage by stage
>
> | Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
> |---|---|---|---|---|---|---|
> | drop_junk | qwen2.5:3b | 1 | 3 | 4.0 | 0 | 0 |
> | fix_vendor | qwen2.5:3b | 55 | 55 | 376.3 | 0 | 0 |
> | dedup_00 | qwen2.5:3b | 1 | 4 | 7.1 | 0 | 0 |
> | dedup_01 | qwen2.5:3b | 1 | 3 | 6.3 | 0 | 0 |
> | dedup_02 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
> | dedup_03 | qwen2.5:3b | 1 | 4 | 9.8 | 0 | 0 |
> | dedup_04 | qwen2.5:3b | 1 | 2 | 4.4 | 0 | 0 |
> | dedup_05 | qwen2.5:3b | 1 | 3 | 7.1 | 0 | 0 |
> | dedup_06 | qwen2.5:3b | 1 | 1 | 2.7 | 0 | 0 |
> | dedup_07 | qwen2.5:3b | 1 | 1 | 2.7 | 0 | 0 |
> | dedup_08 | qwen2.5:3b | 1 | 3 | 5.0 | 0 | 0 |
> | dedup_09 | qwen2.5:3b | 1 | 3 | 7.1 | 0 | 0 |
> | dedup_10 | qwen2.5:3b | 1 | 1 | 2.6 | 0 | 0 |
> | dedup_11 | qwen2.5:3b | 1 | 1 | 2.7 | 0 | 0 |
> | dedup_12 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
> | dedup_13 | qwen2.5:3b | 1 | 3 | 7.0 | 0 | 0 |
> | dedup_14 | qwen2.5:3b | 1 | 1 | 2.6 | 0 | 0 |
> | dedup_15 | qwen2.5:3b | 1 | 1 | 2.5 | 0 | 0 |
> | dedup_16 | qwen2.5:3b | 1 | 3 | 7.0 | 0 | 0 |
> | dedup_17 | qwen2.5:3b | 1 | 4 | 9.4 | 0 | 0 |
> | dedup_18 | qwen2.5:3b | 1 | 1 | 2.4 | 0 | 0 |
> | dedup_19 | qwen2.5:3b | 1 | 2 | 5.8 | 0 | 0 |
> | dedup_20 | qwen2.5:3b | 1 | 2 | 4.5 | 0 | 0 |
> | dedup_21 | qwen2.5:3b | 1 | 2 | 4.6 | 0 | 0 |
> | dedup_22 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
> | dedup_23 | qwen2.5:3b | 1 | 2 | 5.0 | 0 | 0 |
> | dedup_24 | qwen2.5:3b | 1 | 2 | 4.8 | 0 | 0 |
> | dedup_25 | qwen2.5:3b | 1 | 2 | 4.6 | 0 | 0 |
> | dedup_26 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
> | dedup_27 | qwen2.5:3b | 1 | 2 | 4.3 | 0 | 0 |
> | dedup_28 | qwen2.5:3b | 1 | 1 | 2.7 | 0 | 0 |
> | dedup_29 | qwen2.5:3b | 1 | 1 | 2.6 | 0 | 0 |
> | dedup_30 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
> | dedup_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
> | fix_amount | qwen2.5:3b | 50 | 50 | 209.0 | 0 | 0 |
> | fix_category | qwen2.5:3b | 50 | 50 | 379.0 | 0 | 0 |
> | fix_date | qwen2.5:3b | 50 | 50 | 208.5 | 0 | 0 |
> | fix_note | qwen2.5:3b | 50 | 50 | 260.1 | 0 | 0 |
>
> ### Where the work went
>
> | Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
> |---|---|---|---|---|---|
> | drop_junk | 233 | 17 | 0.2% | 0.3% | ollama: 1 |
> | fix_vendor | 42025 | 2973 | 27.5% | 24.1% | ollama: 55 |
> | dedup_00 | 395 | 51 | 0.3% | 0.5% | ollama: 1 |
> | dedup_01 | 342 | 47 | 0.2% | 0.4% | ollama: 1 |
> | dedup_02 | 0 | 0 | 0.0% | 0.0% | n/a |
> | dedup_03 | 399 | 71 | 0.3% | 0.6% | ollama: 1 |
> | dedup_04 | 288 | 32 | 0.2% | 0.3% | ollama: 1 |
> | dedup_05 | 339 | 51 | 0.2% | 0.5% | ollama: 1 |
> | dedup_06 | 230 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_07 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_08 | 339 | 32 | 0.2% | 0.3% | ollama: 1 |
> | dedup_09 | 346 | 51 | 0.2% | 0.5% | ollama: 1 |
> | dedup_10 | 229 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_11 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_12 | 0 | 0 | 0.0% | 0.0% | n/a |
> | dedup_13 | 347 | 47 | 0.2% | 0.4% | ollama: 1 |
> | dedup_14 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_15 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_16 | 354 | 54 | 0.2% | 0.5% | ollama: 1 |
> | dedup_17 | 410 | 71 | 0.3% | 0.6% | ollama: 1 |
> | dedup_18 | 236 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_19 | 286 | 32 | 0.2% | 0.4% | ollama: 1 |
> | dedup_20 | 289 | 32 | 0.2% | 0.3% | ollama: 1 |
> | dedup_21 | 280 | 32 | 0.2% | 0.3% | ollama: 1 |
> | dedup_22 | 0 | 0 | 0.0% | 0.0% | n/a |
> | dedup_23 | 290 | 32 | 0.2% | 0.3% | ollama: 1 |
> | dedup_24 | 286 | 32 | 0.2% | 0.3% | ollama: 1 |
> | dedup_25 | 286 | 32 | 0.2% | 0.3% | ollama: 1 |
> | dedup_26 | 0 | 0 | 0.0% | 0.0% | n/a |
> | dedup_27 | 284 | 32 | 0.2% | 0.3% | ollama: 1 |
> | dedup_28 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_29 | 234 | 17 | 0.2% | 0.2% | ollama: 1 |
> | dedup_30 | 0 | 0 | 0.0% | 0.0% | n/a |
> | dedup_other | 0 | 0 | 0.0% | 0.0% | n/a |
> | fix_amount | 26615 | 1453 | 17.2% | 13.4% | ollama: 50 |
> | fix_category | 22215 | 3222 | 15.6% | 24.2% | ollama: 50 |
> | fix_date | 33359 | 1585 | 21.4% | 13.3% | ollama: 50 |
> | fix_note | 18926 | 2266 | 13.0% | 16.6% | ollama: 50 |
>
> Most request time: **fix_category** (24.2%). Most tokens: **fix_vendor** (27.5%).
>
> These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.
>
> ## Integrity (what the organizers check against the rerun)
>
> - Referee code sha256 `f8ffb651e804`, git `c90c3df`
> - Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
> - Otari reached Ollama at `http://host.docker.internal:11434`
> - Prompt bytes: stock 1746, yours 8353
> - Answer-key check: no dataset ids or golden rows found in prompts
>
> ## Reproduce
>
> `TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `d180b236140d`, stock `13571dac3037`.

## 2. Team

Your `team.yml` and every prompt it uses are in the repo. The team sha256 on your card must match
them. In a few sentences: why did you split the job this way, and which stage made the difference?

**Rowlock: one row at a time, every column locked.** *(Draft, to be checked against the final cards.)*

The kit's losing triage team shows the trap: a 3B model asked to *judge* which rows are dirty tags them `ok`, and
they skip every fix. Rowlock leaves every decision plain code can make to plain code. Each model gets one narrow question.

- **Plain code decides junk and duplicates.** An empty id is junk (`route by: id`). The dedup model flags every copy
  of a repeated id, and the referee keeps one. Buckets are keyed on the cleaned vendor (about 2 rows each): in our
  bench, category buckets of 10+ rows caught 15 of 19 duplicates; vendor buckets caught 37 of 37.
- **One column, one row per call.** Each fix is a single-model `vote` stage, so it can change only its own column.
  Prompts carry public generator knowledge: 31 vendors, the vendor → category table, 7 date formats, the fixed year,
  the note list.
- **Category is looked up from the vendor**, never read from the messy category cell.
- **The order protects evidence.** Amount runs before category (a swapped row's amount sits in the category cell).
  Vendor runs before category and dedup.

What made the difference was one row per request. At five rows, the vendor and category specialists bled values
across rows (160/168 on our edge-case set); at one row both scored 168/168. A confusable-name rule took vendor-typo
repair from 88/93 to 92/93 (93/93 on a fresh set). Measured and dropped: a clean-date gate (its pass-through stage
took 53.3 s for 8 rows; fixing 12 dates took 52.3 s) and batching for speed.

## 3. Feedback (the friction log)

Specific beats polite.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

**What did you look for in Otari (dashboard, logs, config) and not find?**

**Would you put Otari in front of your own local models after this? Why or why not?**

## 4. Video

Link to your screen recording, up to 3 minutes, with your voice: `make fight` running, your fight
card, and what you changed in `team.yml` and why.

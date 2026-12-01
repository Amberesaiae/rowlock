# Fight card: Otari Fight Night

**rowlock** beat the stock team by **+37.9 points**: net repair 100.0% vs 62.1% on 50 rows (54 messy, 87 problems), preset `medium`. Generated 2026-12-01T10:20:50+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 6.18.44-fc-v1045 (x86_64)
- CPU: Intel(R) Xeon(R) Processor @ 2.10GHz
- RAM: 16 GB
- GPU: none detected
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 62.1% | **100.0%** (+37.9) |
| Problems fixed | 56 / 87 | 87 / 87 |
| Clean cells broken | 2 | 0 |
| Cells exactly right (reference) | 86.8% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 48 | 23 |
| Request seconds (including failures) | 828.1 | 1766.2 |
| Requests | 12 | 285 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 32.2 | 51.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 81.8%, vendor 38.1%, amount 93.8%, category 45.8%, note 100.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 285 |
| Errors | 0 | 0 |
| Prompt tokens | 17115 | 150825 |
| Completion tokens | 6247 | 12282 |
| Avg gateway latency (ms) | 68992 | 6178 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 1 | 5.3 | 0 | 0 |
| fix_amount | qwen2.5:3b | 53 | 53 | 217.9 | 0 | 0 |
| fix_vendor | qwen2.5:3b | 53 | 53 | 367.5 | 0 | 0 |
| fix_category | qwen2.5:3b | 53 | 53 | 391.7 | 0 | 0 |
| dedup_00 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_01 | qwen2.5:3b | 1 | 2 | 5.5 | 0 | 0 |
| dedup_02 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_03 | qwen2.5:3b | 1 | 3 | 7.7 | 0 | 0 |
| dedup_04 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_05 | qwen2.5:3b | 1 | 2 | 5.9 | 0 | 0 |
| dedup_06 | qwen2.5:3b | 1 | 8 | 21.4 | 0 | 0 |
| dedup_07 | qwen2.5:3b | 1 | 2 | 5.9 | 0 | 0 |
| dedup_08 | qwen2.5:3b | 1 | 2 | 6.1 | 0 | 0 |
| dedup_09 | qwen2.5:3b | 1 | 1 | 3.8 | 0 | 0 |
| dedup_10 | qwen2.5:3b | 1 | 1 | 3.2 | 0 | 0 |
| dedup_11 | qwen2.5:3b | 1 | 2 | 6.9 | 0 | 0 |
| dedup_12 | qwen2.5:3b | 1 | 2 | 5.2 | 0 | 0 |
| dedup_13 | qwen2.5:3b | 1 | 1 | 3.0 | 0 | 0 |
| dedup_14 | qwen2.5:3b | 1 | 1 | 3.3 | 0 | 0 |
| dedup_15 | qwen2.5:3b | 1 | 1 | 3.2 | 0 | 0 |
| dedup_16 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_17 | qwen2.5:3b | 1 | 2 | 5.4 | 0 | 0 |
| dedup_18 | qwen2.5:3b | 1 | 3 | 6.7 | 0 | 0 |
| dedup_19 | qwen2.5:3b | 1 | 2 | 5.6 | 0 | 0 |
| dedup_20 | qwen2.5:3b | 1 | 2 | 5.7 | 0 | 0 |
| dedup_21 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_22 | qwen2.5:3b | 1 | 1 | 5.9 | 0 | 0 |
| dedup_23 | qwen2.5:3b | 1 | 5 | 14.4 | 0 | 0 |
| dedup_24 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_25 | qwen2.5:3b | 1 | 1 | 3.2 | 0 | 0 |
| dedup_26 | qwen2.5:3b | 1 | 1 | 3.8 | 0 | 0 |
| dedup_27 | qwen2.5:3b | 1 | 1 | 3.2 | 0 | 0 |
| dedup_28 | qwen2.5:3b | 1 | 3 | 8.3 | 0 | 0 |
| dedup_29 | qwen2.5:3b | 1 | 1 | 3.2 | 0 | 0 |
| dedup_30 | qwen2.5:3b | 1 | 3 | 10.2 | 0 | 0 |
| dedup_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| fix_date | qwen2.5:3b | 50 | 50 | 256.0 | 0 | 0 |
| fix_note | qwen2.5:3b | 50 | 50 | 371.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 157 | 36 | 0.1% | 0.3% | ollama: 1 |
| fix_amount | 28254 | 1523 | 18.3% | 12.3% | ollama: 53 |
| fix_vendor | 40491 | 2596 | 26.4% | 20.8% | ollama: 53 |
| fix_category | 23554 | 2956 | 16.3% | 22.2% | ollama: 53 |
| dedup_00 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_01 | 289 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_02 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_03 | 344 | 47 | 0.2% | 0.4% | ollama: 1 |
| dedup_04 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_05 | 287 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_06 | 626 | 131 | 0.5% | 1.2% | ollama: 1 |
| dedup_07 | 287 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_08 | 282 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_09 | 229 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_10 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_11 | 292 | 32 | 0.2% | 0.4% | ollama: 1 |
| dedup_12 | 282 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_13 | 234 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_14 | 230 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_15 | 229 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_16 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_17 | 294 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_18 | 350 | 32 | 0.2% | 0.4% | ollama: 1 |
| dedup_19 | 290 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_20 | 288 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_21 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_22 | 235 | 17 | 0.2% | 0.3% | ollama: 1 |
| dedup_23 | 446 | 88 | 0.3% | 0.8% | ollama: 1 |
| dedup_24 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_25 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_26 | 232 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_27 | 232 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_28 | 338 | 51 | 0.2% | 0.5% | ollama: 1 |
| dedup_29 | 234 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_30 | 346 | 51 | 0.2% | 0.6% | ollama: 1 |
| dedup_other | 0 | 0 | 0.0% | 0.0% | n/a |
| fix_date | 33366 | 1600 | 21.4% | 14.5% | ollama: 50 |
| fix_note | 17645 | 2713 | 12.5% | 21.0% | ollama: 50 |

Most request time: **fix_category** (22.2%). Most tokens: **fix_vendor** (26.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `403bb09`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 8186
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=31337 PRESET=medium ROWS=50 make fight`. Messy file sha256 `3af8414a628a`. Team file sha256 `959903db1b31`, stock `13571dac3037`.

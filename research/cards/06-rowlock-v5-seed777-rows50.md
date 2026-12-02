# Fight card: Otari Fight Night

**rowlock** beat the stock team by **+29.4 points**: net repair 98.8% vs 69.4% on 50 rows (58 messy, 85 problems), preset `medium`. Generated 2026-12-01T08:44:58+00:00.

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
| Net repair | 69.4% | **98.8%** (+29.4) |
| Problems fixed | 63 / 85 | 85 / 85 |
| Clean cells broken | 4 | 1 |
| Cells exactly right (reference) | 88.0% | 99.6% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 26 | 23 |
| Request seconds (including failures) | 879.1 | 1774.0 |
| Requests | 12 | 302 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 36.0 | 51.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.0%, vendor 47.4%, amount 100.0%, category 66.7%, note 75.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 302 |
| Errors | 0 | 0 |
| Prompt tokens | 17583 | 147832 |
| Completion tokens | 6821 | 13223 |
| Avg gateway latency (ms) | 73243 | 5856 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 1 | 35.1 | 0 | 0 |
| fix_amount | qwen2.5:3b | 58 | 58 | 277.1 | 0 | 0 |
| fix_vendor | qwen2.5:3b | 58 | 58 | 326.1 | 0 | 0 |
| fix_category | qwen2.5:3b | 58 | 58 | 399.0 | 0 | 0 |
| dedup_00 | qwen2.5:3b | 1 | 2 | 13.3 | 0 | 0 |
| dedup_01 | qwen2.5:3b | 1 | 1 | 2.6 | 0 | 0 |
| dedup_02 | qwen2.5:3b | 1 | 2 | 5.6 | 0 | 0 |
| dedup_03 | qwen2.5:3b | 1 | 3 | 8.0 | 0 | 0 |
| dedup_04 | qwen2.5:3b | 1 | 2 | 5.7 | 0 | 0 |
| dedup_05 | qwen2.5:3b | 1 | 1 | 2.7 | 0 | 0 |
| dedup_06 | qwen2.5:3b | 1 | 2 | 5.2 | 0 | 0 |
| dedup_07 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_08 | qwen2.5:3b | 1 | 3 | 8.6 | 0 | 0 |
| dedup_09 | qwen2.5:3b | 1 | 1 | 3.0 | 0 | 0 |
| dedup_10 | qwen2.5:3b | 1 | 1 | 2.8 | 0 | 0 |
| dedup_11 | qwen2.5:3b | 1 | 4 | 6.9 | 0 | 0 |
| dedup_12 | qwen2.5:3b | 1 | 1 | 2.8 | 0 | 0 |
| dedup_13 | qwen2.5:3b | 1 | 1 | 3.2 | 0 | 0 |
| dedup_14 | qwen2.5:3b | 1 | 1 | 2.7 | 0 | 0 |
| dedup_15 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_16 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_17 | qwen2.5:3b | 1 | 1 | 2.8 | 0 | 0 |
| dedup_18 | qwen2.5:3b | 1 | 3 | 8.2 | 0 | 0 |
| dedup_19 | qwen2.5:3b | 1 | 3 | 8.1 | 0 | 0 |
| dedup_20 | qwen2.5:3b | 1 | 1 | 2.8 | 0 | 0 |
| dedup_21 | qwen2.5:3b | 1 | 4 | 10.4 | 0 | 0 |
| dedup_22 | qwen2.5:3b | 1 | 1 | 2.9 | 0 | 0 |
| dedup_23 | qwen2.5:3b | 1 | 2 | 5.3 | 0 | 0 |
| dedup_24 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_25 | qwen2.5:3b | 1 | 3 | 6.3 | 0 | 0 |
| dedup_26 | qwen2.5:3b | 1 | 3 | 17.1 | 0 | 0 |
| dedup_27 | qwen2.5:3b | 1 | 2 | 3.8 | 0 | 0 |
| dedup_28 | qwen2.5:3b | 1 | 2 | 5.8 | 0 | 0 |
| dedup_29 | qwen2.5:3b | 1 | 4 | 10.4 | 0 | 0 |
| dedup_30 | qwen2.5:3b | 1 | 4 | 12.1 | 0 | 0 |
| dedup_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| fix_date | qwen2.5:3b | 50 | 50 | 242.2 | 0 | 0 |
| fix_note | qwen2.5:3b | 50 | 50 | 325.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 162 | 320 | 0.3% | 2.0% | ollama: 1 |
| fix_amount | 30878 | 1951 | 20.4% | 15.6% | ollama: 58 |
| fix_vendor | 32096 | 2508 | 21.5% | 18.4% | ollama: 58 |
| fix_category | 25750 | 3199 | 18.0% | 22.5% | ollama: 58 |
| dedup_00 | 275 | 112 | 0.2% | 0.7% | ollama: 1 |
| dedup_01 | 234 | 17 | 0.2% | 0.1% | ollama: 1 |
| dedup_02 | 284 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_03 | 349 | 47 | 0.2% | 0.4% | ollama: 1 |
| dedup_04 | 292 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_05 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_06 | 287 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_07 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_08 | 334 | 47 | 0.2% | 0.5% | ollama: 1 |
| dedup_09 | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_10 | 229 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_11 | 405 | 62 | 0.3% | 0.4% | ollama: 1 |
| dedup_12 | 228 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_13 | 233 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_14 | 233 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_15 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_16 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_17 | 233 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_18 | 347 | 47 | 0.2% | 0.5% | ollama: 1 |
| dedup_19 | 343 | 47 | 0.2% | 0.5% | ollama: 1 |
| dedup_20 | 230 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_21 | 389 | 71 | 0.3% | 0.6% | ollama: 1 |
| dedup_22 | 235 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_23 | 286 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_24 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_25 | 344 | 32 | 0.2% | 0.4% | ollama: 1 |
| dedup_26 | 343 | 125 | 0.3% | 1.0% | ollama: 1 |
| dedup_27 | 279 | 19 | 0.2% | 0.2% | ollama: 1 |
| dedup_28 | 284 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_29 | 405 | 62 | 0.3% | 0.6% | ollama: 1 |
| dedup_30 | 398 | 71 | 0.3% | 0.7% | ollama: 1 |
| dedup_other | 0 | 0 | 0.0% | 0.0% | n/a |
| fix_date | 33349 | 1619 | 21.7% | 13.7% | ollama: 50 |
| fix_note | 17636 | 2554 | 12.5% | 18.3% | ollama: 50 |

Most request time: **fix_category** (22.5%). Most tokens: **fix_date** (21.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `403bb09`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7446
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=777 PRESET=medium ROWS=50 make fight`. Messy file sha256 `435f77353445`. Team file sha256 `9729a6c45c22`, stock `13571dac3037`.

# Fight card: Otari Fight Night

**rowlock** beat the stock team by **+67.7 points**: net repair 97.1% vs 29.4% on 50 rows (59 messy, 102 problems), preset `medium`. Generated 2026-12-01T11:44:01+00:00.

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
| Net repair | 29.4% | **97.1%** (+67.7) |
| Problems fixed | 48 / 102 | 99 / 102 |
| Clean cells broken | 18 | 0 |
| Cells exactly right (reference) | 71.2% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 16 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 39 | 22 |
| Request seconds (including failures) | 948.0 | 1667.5 |
| Requests | 12 | 285 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 15.2 | 50.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.2%, vendor 18.2%, amount 55.6%, category 29.6%, note 37.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 62.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 285 |
| Errors | 0 | 0 |
| Prompt tokens | 17814 | 153434 |
| Completion tokens | 6780 | 12372 |
| Avg gateway latency (ms) | 78984 | 5833 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 1 | 37.4 | 0 | 0 |
| fix_vendor | qwen2.5:3b | 58 | 58 | 391.6 | 0 | 0 |
| dedup_00 | qwen2.5:3b | 1 | 1 | 3.0 | 0 | 0 |
| dedup_01 | qwen2.5:3b | 1 | 1 | 2.9 | 0 | 0 |
| dedup_02 | qwen2.5:3b | 1 | 2 | 4.9 | 0 | 0 |
| dedup_03 | qwen2.5:3b | 1 | 1 | 2.6 | 0 | 0 |
| dedup_04 | qwen2.5:3b | 1 | 4 | 9.6 | 0 | 0 |
| dedup_05 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_06 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_07 | qwen2.5:3b | 1 | 1 | 2.9 | 0 | 0 |
| dedup_08 | qwen2.5:3b | 1 | 1 | 2.8 | 0 | 0 |
| dedup_09 | qwen2.5:3b | 1 | 4 | 9.9 | 0 | 0 |
| dedup_10 | qwen2.5:3b | 1 | 1 | 3.0 | 0 | 0 |
| dedup_11 | qwen2.5:3b | 1 | 2 | 3.5 | 0 | 0 |
| dedup_12 | qwen2.5:3b | 1 | 4 | 9.3 | 0 | 0 |
| dedup_13 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_14 | qwen2.5:3b | 1 | 2 | 5.6 | 0 | 0 |
| dedup_15 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_16 | qwen2.5:3b | 1 | 1 | 2.9 | 0 | 0 |
| dedup_17 | qwen2.5:3b | 1 | 1 | 2.6 | 0 | 0 |
| dedup_18 | qwen2.5:3b | 1 | 2 | 5.5 | 0 | 0 |
| dedup_19 | qwen2.5:3b | 1 | 1 | 3.0 | 0 | 0 |
| dedup_20 | qwen2.5:3b | 1 | 2 | 5.7 | 0 | 0 |
| dedup_21 | qwen2.5:3b | 1 | 1 | 2.9 | 0 | 0 |
| dedup_22 | qwen2.5:3b | 1 | 5 | 12.4 | 0 | 0 |
| dedup_23 | qwen2.5:3b | 1 | 3 | 7.8 | 0 | 0 |
| dedup_24 | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_25 | qwen2.5:3b | 1 | 3 | 24.4 | 0 | 0 |
| dedup_26 | qwen2.5:3b | 1 | 3 | 6.2 | 0 | 0 |
| dedup_27 | qwen2.5:3b | 1 | 3 | 8.0 | 0 | 0 |
| dedup_28 | qwen2.5:3b | 1 | 3 | 21.8 | 0 | 0 |
| dedup_29 | qwen2.5:3b | 1 | 3 | 8.2 | 0 | 0 |
| dedup_30 | qwen2.5:3b | 1 | 3 | 8.0 | 0 | 0 |
| dedup_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| fix_amount | qwen2.5:3b | 50 | 50 | 219.7 | 0 | 0 |
| fix_category | qwen2.5:3b | 50 | 50 | 341.2 | 0 | 0 |
| fix_date | qwen2.5:3b | 50 | 50 | 216.3 | 0 | 0 |
| fix_note | qwen2.5:3b | 50 | 50 | 282.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 178 | 320 | 0.3% | 2.2% | ollama: 1 |
| fix_vendor | 44325 | 2851 | 28.5% | 23.5% | ollama: 58 |
| dedup_00 | 233 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_01 | 232 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_02 | 286 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_03 | 233 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_04 | 410 | 67 | 0.3% | 0.6% | ollama: 1 |
| dedup_05 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_06 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_07 | 232 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_08 | 230 | 17 | 0.1% | 0.2% | ollama: 1 |
| dedup_09 | 403 | 67 | 0.3% | 0.6% | ollama: 1 |
| dedup_10 | 230 | 17 | 0.1% | 0.2% | ollama: 1 |
| dedup_11 | 285 | 19 | 0.2% | 0.2% | ollama: 1 |
| dedup_12 | 402 | 62 | 0.3% | 0.6% | ollama: 1 |
| dedup_13 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_14 | 287 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_15 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_16 | 233 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_17 | 228 | 17 | 0.1% | 0.2% | ollama: 1 |
| dedup_18 | 296 | 32 | 0.2% | 0.3% | ollama: 1 |
| dedup_19 | 234 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_20 | 283 | 35 | 0.2% | 0.3% | ollama: 1 |
| dedup_21 | 231 | 17 | 0.1% | 0.2% | ollama: 1 |
| dedup_22 | 457 | 83 | 0.3% | 0.7% | ollama: 1 |
| dedup_23 | 349 | 51 | 0.2% | 0.5% | ollama: 1 |
| dedup_24 | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_25 | 343 | 184 | 0.3% | 1.5% | ollama: 1 |
| dedup_26 | 352 | 35 | 0.2% | 0.4% | ollama: 1 |
| dedup_27 | 335 | 54 | 0.2% | 0.5% | ollama: 1 |
| dedup_28 | 341 | 181 | 0.3% | 1.3% | ollama: 1 |
| dedup_29 | 340 | 54 | 0.2% | 0.5% | ollama: 1 |
| dedup_30 | 345 | 54 | 0.2% | 0.5% | ollama: 1 |
| dedup_other | 0 | 0 | 0.0% | 0.0% | n/a |
| fix_amount | 26623 | 1471 | 16.9% | 13.2% | ollama: 50 |
| fix_category | 22209 | 2699 | 15.0% | 20.5% | ollama: 50 |
| fix_date | 33345 | 1608 | 21.1% | 13.0% | ollama: 50 |
| fix_note | 18924 | 2211 | 12.7% | 16.9% | ollama: 50 |

Most request time: **fix_vendor** (23.5%). Most tokens: **fix_vendor** (28.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `403bb09`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 8353
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=2026 PRESET=medium ROWS=50 make fight`. Messy file sha256 `90e209f94db2`. Team file sha256 `d180b236140d`, stock `13571dac3037`.

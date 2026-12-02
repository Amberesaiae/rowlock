# Fight card: Otari Fight Night

**rowlock** beat the stock team by **+63.6 points**: net repair 97.7% vs 34.1% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-12-01T04:59:23+00:00.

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
| Net repair | 34.1% | **97.7%** (+63.6) |
| Problems fixed | 51 / 88 | 86 / 88 |
| Clean cells broken | 21 | 0 |
| Cells exactly right (reference) | 76.3% | 99.2% |
| Duplicates kept | 2 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 4 | 0 |
| Rows a model lost or garbled (kept as-is) | 38 | 0 |
| Failed requests (timeouts, gateway errors) | 2 | 0 |
| Real rows a model tried to delete (refused) | 27 | 3 |
| Request seconds (including failures) | 1014.8 | 1419.4 |
| Requests | 14 | 240 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 17.7 | 50.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 33.3%, amount 94.4%, category 26.3%, note 33.3%

Repair rate per column, yours: date 95.8%, vendor 100.0%, amount 100.0%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 240 |
| Errors | 0 | 0 |
| Prompt tokens | 19906 | 128046 |
| Completion tokens | 8554 | 11244 |
| Avg gateway latency (ms) | 75731 | 5897 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 6 | 5.3 | 0 | 0 |
| fix_amount | qwen2.5:3b | 57 | 57 | 228.7 | 0 | 0 |
| fix_vendor | qwen2.5:3b | 57 | 57 | 278.8 | 0 | 0 |
| fix_category | qwen2.5:3b | 57 | 57 | 358.0 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 10 | 70.7 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 6 | 13.6 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 8 | 16.6 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 1 | 2.8 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 10 | 21.9 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 6 | 36.0 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 9 | 21.7 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 7 | 15.8 | 0 | 0 |
| dedup_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| fix_date | qwen2.5:3b | 50 | 50 | 226.0 | 0 | 0 |
| fix_note | qwen2.5:3b | 10 | 50 | 123.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 312 | 32 | 0.2% | 0.4% | ollama: 1 |
| fix_amount | 30421 | 1659 | 23.0% | 16.1% | ollama: 57 |
| fix_vendor | 31599 | 2188 | 24.3% | 19.6% | ollama: 57 |
| fix_category | 25343 | 3123 | 20.4% | 25.2% | ollama: 57 |
| dedup_groceries | 743 | 628 | 1.0% | 5.0% | ollama: 1 |
| dedup_dining | 511 | 99 | 0.4% | 1.0% | ollama: 1 |
| dedup_transport | 618 | 131 | 0.5% | 1.2% | ollama: 1 |
| dedup_utilities | 231 | 17 | 0.2% | 0.2% | ollama: 1 |
| dedup_rent | 747 | 163 | 0.7% | 1.5% | ollama: 1 |
| dedup_entertainment | 527 | 326 | 0.6% | 2.5% | ollama: 1 |
| dedup_health | 686 | 163 | 0.6% | 1.5% | ollama: 1 |
| dedup_office | 560 | 115 | 0.5% | 1.1% | ollama: 1 |
| dedup_other | 0 | 0 | 0.0% | 0.0% | n/a |
| fix_date | 30272 | 1700 | 23.0% | 15.9% | ollama: 50 |
| fix_note | 5476 | 900 | 4.6% | 8.7% | ollama: 10 |

Most request time: **fix_category** (25.2%). Most tokens: **fix_vendor** (24.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `403bb09`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7181
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `f244b6558da5`. Team file sha256 `54005b986aba`, stock `13571dac3037`.

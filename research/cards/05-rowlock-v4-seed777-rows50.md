# Fight card: Otari Fight Night

**rowlock** beat the stock team by **+29.4 points**: net repair 96.5% vs 67.1% on 50 rows (58 messy, 85 problems), preset `medium`. Generated 2026-12-01T07:36:15+00:00.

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
| Net repair | 67.1% | **96.5%** (+29.4) |
| Problems fixed | 61 / 85 | 82 / 85 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 88.8% | 94.0% |
| Duplicates kept | 0 | 3 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 26 | 9 |
| Request seconds (including failures) | 920.7 | 1725.1 |
| Requests | 12 | 289 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 34.8 | 50.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.0%, vendor 47.4%, amount 100.0%, category 58.3%, note 75.0%

Repair rate per column, yours: date 92.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 289 |
| Errors | 0 | 0 |
| Prompt tokens | 17584 | 147567 |
| Completion tokens | 6863 | 13187 |
| Avg gateway latency (ms) | 76709 | 5952 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 1 | 5.6 | 0 | 0 |
| fix_amount | qwen2.5:3b | 58 | 58 | 281.1 | 0 | 0 |
| fix_vendor | qwen2.5:3b | 58 | 58 | 317.2 | 0 | 0 |
| fix_category | qwen2.5:3b | 58 | 58 | 392.7 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 8 | 18.6 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 5 | 13.1 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 9 | 23.7 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 3 | 8.2 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 4 | 10.6 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 9 | 22.7 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 8 | 18.9 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 12 | 28.4 | 0 | 0 |
| dedup_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| fix_date | qwen2.5:3b | 53 | 53 | 246.8 | 0 | 0 |
| fix_note | qwen2.5:3b | 53 | 53 | 337.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 162 | 46 | 0.1% | 0.3% | ollama: 1 |
| fix_amount | 30878 | 1951 | 20.4% | 16.3% | ollama: 58 |
| fix_vendor | 32096 | 2537 | 21.5% | 18.4% | ollama: 58 |
| fix_category | 25750 | 3248 | 18.0% | 22.8% | ollama: 58 |
| dedup_groceries | 617 | 125 | 0.5% | 1.1% | ollama: 1 |
| dedup_dining | 460 | 88 | 0.3% | 0.8% | ollama: 1 |
| dedup_transport | 674 | 156 | 0.5% | 1.4% | ollama: 1 |
| dedup_utilities | 344 | 54 | 0.2% | 0.5% | ollama: 1 |
| dedup_rent | 405 | 71 | 0.3% | 0.6% | ollama: 1 |
| dedup_entertainment | 672 | 156 | 0.5% | 1.3% | ollama: 1 |
| dedup_health | 623 | 131 | 0.5% | 1.1% | ollama: 1 |
| dedup_office | 841 | 195 | 0.6% | 1.6% | ollama: 1 |
| dedup_other | 0 | 0 | 0.0% | 0.0% | n/a |
| fix_date | 35350 | 1732 | 23.1% | 14.3% | ollama: 53 |
| fix_note | 18695 | 2697 | 13.3% | 19.6% | ollama: 53 |

Most request time: **fix_category** (22.8%). Most tokens: **fix_date** (23.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `403bb09`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7446
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=777 PRESET=medium ROWS=50 make fight`. Messy file sha256 `435f77353445`. Team file sha256 `66149830c001`, stock `13571dac3037`.

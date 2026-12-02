# Fight card: Otari Fight Night

**rowlock** beat the stock team by **+44.4 points**: net repair 100.0% vs 55.6% on 20 rows (22 messy, 36 problems), preset `medium`. Generated 2026-12-01T03:39:08+00:00.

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
| Net repair | 55.6% | **100.0%** (+44.4) |
| Problems fixed | 23 / 36 | 36 / 36 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 84.0% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 3 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 17 | 9 |
| Request seconds (including failures) | 275.8 | 544.9 |
| Requests | 6 | 89 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 28.8 | 51.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 75.0%, vendor 14.3%, amount 100.0%, category 60.0%, note 100.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 6 | 89 |
| Errors | 0 | 0 |
| Prompt tokens | 8011 | 43451 |
| Completion tokens | 2497 | 4504 |
| Avg gateway latency (ms) | 45954 | 6107 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 1 | 4.1 | 0 | 0 |
| fix_amount | qwen2.5:3b | 21 | 21 | 81.7 | 0 | 0 |
| fix_vendor | qwen2.5:3b | 21 | 21 | 133.6 | 0 | 0 |
| fix_category | qwen2.5:3b | 21 | 21 | 135.3 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 3 | 6.6 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 1 | 2.3 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 5 | 8.0 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 1 | 2.4 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 3 | 6.4 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 4 | 6.9 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 3 | 6.2 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 1 | 2.4 | 0 | 0 |
| dedup_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| hold | qwen2.5:3b | 1 | 8 | 53.3 | 0 | 0 |
| fix_date | qwen2.5:3b | 12 | 12 | 52.3 | 0 | 0 |
| fix_note | qwen2.5:3b | 4 | 20 | 43.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 163 | 41 | 0.4% | 0.8% | ollama: 1 |
| fix_amount | 11188 | 614 | 24.6% | 15.0% | ollama: 21 |
| fix_vendor | 10182 | 1138 | 23.6% | 24.5% | ollama: 21 |
| fix_category | 9326 | 1161 | 21.9% | 24.8% | ollama: 21 |
| dedup_groceries | 342 | 47 | 0.8% | 1.2% | ollama: 1 |
| dedup_dining | 233 | 17 | 0.5% | 0.4% | ollama: 1 |
| dedup_transport | 454 | 67 | 1.1% | 1.5% | ollama: 1 |
| dedup_utilities | 231 | 17 | 0.5% | 0.4% | ollama: 1 |
| dedup_rent | 347 | 51 | 0.8% | 1.2% | ollama: 1 |
| dedup_entertainment | 399 | 71 | 1.0% | 1.3% | ollama: 1 |
| dedup_health | 339 | 51 | 0.8% | 1.1% | ollama: 1 |
| dedup_office | 231 | 17 | 0.5% | 0.4% | ollama: 1 |
| dedup_other | 0 | 0 | 0.0% | 0.0% | n/a |
| hold | 577 | 454 | 2.1% | 9.8% | ollama: 1 |
| fix_date | 7261 | 408 | 16.0% | 9.6% | ollama: 12 |
| fix_note | 2178 | 350 | 5.3% | 8.0% | ollama: 4 |

Most request time: **fix_category** (24.8%). Most tokens: **fix_amount** (24.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `403bb09`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7198
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=20 make fight`. Messy file sha256 `ccc8608b8c8a`. Team file sha256 `15b13f3a8c1c`, stock `13571dac3037`.

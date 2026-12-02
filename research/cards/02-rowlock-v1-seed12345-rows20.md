# Fight card: Otari Fight Night

**rowlock** beat the stock team by **+36.1 points**: net repair 94.4% vs 58.3% on 20 rows (22 messy, 36 problems), preset `medium`. Generated 2026-12-01T03:24:43+00:00.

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
| Net repair | 58.3% | **94.4%** (+36.1) |
| Problems fixed | 24 / 36 | 34 / 36 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 85.0% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 18 | 9 |
| Request seconds (including failures) | 293.1 | 412.1 |
| Requests | 6 | 58 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 30.2 | 48.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 28.6%, amount 100.0%, category 50.0%, note 100.0%

Repair rate per column, yours: date 100.0%, vendor 85.7%, amount 100.0%, category 90.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 6 | 58 |
| Errors | 0 | 0 |
| Prompt tokens | 8011 | 30314 |
| Completion tokens | 2562 | 3058 |
| Avg gateway latency (ms) | 48827 | 7089 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 1 | 5.6 | 0 | 0 |
| fix_amount | qwen2.5:3b | 21 | 21 | 83.5 | 0 | 0 |
| fix_vendor | qwen2.5:3b | 5 | 21 | 57.0 | 0 | 0 |
| fix_category | qwen2.5:3b | 5 | 21 | 57.6 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 3 | 6.6 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 1 | 2.6 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 5 | 12.1 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 1 | 2.7 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 2 | 4.7 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 4 | 8.4 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 3 | 7.2 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 1 | 2.5 | 0 | 0 |
| dedup_other | qwen2.5:3b | 1 | 1 | 2.6 | 0 | 0 |
| hold | qwen2.5:3b | 1 | 8 | 52.3 | 0 | 0 |
| fix_date | qwen2.5:3b | 12 | 12 | 56.7 | 0 | 0 |
| fix_note | qwen2.5:3b | 4 | 20 | 49.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 163 | 41 | 0.6% | 1.4% | ollama: 1 |
| fix_amount | 11188 | 614 | 35.4% | 20.2% | ollama: 21 |
| fix_vendor | 3224 | 426 | 10.9% | 13.8% | ollama: 5 |
| fix_category | 2997 | 419 | 10.2% | 14.0% | ollama: 5 |
| dedup_groceries | 342 | 47 | 1.2% | 1.6% | ollama: 1 |
| dedup_dining | 233 | 17 | 0.7% | 0.6% | ollama: 1 |
| dedup_transport | 456 | 83 | 1.6% | 2.9% | ollama: 1 |
| dedup_utilities | 231 | 17 | 0.7% | 0.7% | ollama: 1 |
| dedup_rent | 288 | 32 | 1.0% | 1.2% | ollama: 1 |
| dedup_entertainment | 399 | 62 | 1.4% | 2.0% | ollama: 1 |
| dedup_health | 341 | 54 | 1.2% | 1.7% | ollama: 1 |
| dedup_office | 231 | 17 | 0.7% | 0.6% | ollama: 1 |
| dedup_other | 234 | 17 | 0.8% | 0.6% | ollama: 1 |
| hold | 544 | 454 | 3.0% | 12.7% | ollama: 1 |
| fix_date | 7263 | 408 | 23.0% | 13.8% | ollama: 12 |
| fix_note | 2180 | 350 | 7.6% | 12.1% | ollama: 4 |

Most request time: **fix_amount** (20.2%). Most tokens: **fix_amount** (35.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `403bb09`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6846
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=20 make fight`. Messy file sha256 `ccc8608b8c8a`. Team file sha256 `81a3a33451f9`, stock `13571dac3037`.

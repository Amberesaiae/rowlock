# Fight card: Otari Fight Night

**small-batches** beat the stock team by **+19.5 points**: net repair 66.7% vs 47.2% on 20 rows (22 messy, 36 problems), preset `medium`. Generated 2026-12-01T03:12:43+00:00.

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
| Net repair | 47.2% | **66.7%** (+19.5) |
| Problems fixed | 20 / 36 | 25 / 36 |
| Clean cells broken | 3 | 1 |
| Cells exactly right (reference) | 81.0% | 88.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 3 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 17 | 28 |
| Request seconds (including failures) | 340.5 | 306.1 |
| Requests | 6 | 9 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 24.5 | 34.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 75.0%, vendor 0.0%, amount 100.0%, category 40.0%, note 100.0%

Repair rate per column, yours: date 100.0%, vendor 28.6%, amount 100.0%, category 40.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 6 | 9 |
| Errors | 0 | 0 |
| Prompt tokens | 8009 | 10762 |
| Completion tokens | 2493 | 2593 |
| Avg gateway latency (ms) | 56724 | 33994 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| clean | qwen2.5:3b | 5 | 22 | 156.6 | 0 | 0 |
| check | qwen2.5:3b | 4 | 20 | 149.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| clean | 6217 | 1328 | 56.5% | 51.2% | ollama: 5 |
| check | 4545 | 1265 | 43.5% | 48.8% | ollama: 4 |

Most request time: **clean** (51.2%). Most tokens: **clean** (56.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `403bb09`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 1746
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=20 make fight`. Messy file sha256 `ccc8608b8c8a`. Team file sha256 `ae6f6df082b8`, stock `13571dac3037`.

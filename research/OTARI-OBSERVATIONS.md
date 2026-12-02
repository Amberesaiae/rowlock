# Otari observations (raw material for the friction log; the human writes the answers)

Gathered 2026-12-01 ~10:10 UTC against the running gateway `rowlock-otari-1` (mzdotai/otari:0.54.0,
http://localhost:8000) while a fight was running. Read-only: GETs to admin/usage/health endpoints and the
dashboard's static files only; no chat requests, no config or container changes. `$MK` below is the
master key from `.env` (value never printed). All curl calls used `--noproxy '*'`.

## Observations

### Dashboard

1. **The dashboard is a React single-page app and only accepts the master key to sign in.**
   `curl http://localhost:8000/` returns a 6.7 KB HTML shell (`<title>Otari</title>`, meta description
   "Otari admin dashboard: browse and price models, manage aliases, and toggle runtime settings.") plus
   JS chunks under `/assets/`. The unauthenticated `GET /api/v1/bootstrap` returns
   `"sign_in_methods":["master_key"]`, `"open_signup":false`. Strings in the bundle: "Sign in with your
   master key to browse models, set pricing, and manage settings.", "Enter your master key." The startup
   log also says `Sign in at http://localhost:8000/`. The team/stock scoped keys can't sign in to the dashboard.
   `GET /api/v1/usage/summary` without auth returns `401`.

2. **Dashboard pages (route chunks named in the main bundle via dynamic `import()`):**
   `_overview.index` (Home: spend, tokens, top model, "Break down by" model/API key/person/provider,
   budgets), `_overview.requests` ("Activity log": columns/filters Endpoint, Model key, Source, Status
   code, Tool, Total time, User, Session, "In flight", "Request detail", "View trace"),
   `_overview.sessions`, `models.*`, `routing.*`, `rules.*`, `keys`, `budgets`, `members`, `people.*`,
   `playground`, `health-checks`, `tools.*` (code-execution, guardrails, mcp-servers, web-search),
   `organization.*` (domains, guardrails, members, provider-keys, sso, web-search-keys), `workspaces.*`,
   `admin.*` (accounts, code-execution, hosted-providers, recommender, web-search), `settings`, `account`,
   `invitations`. Request detail (`RequestDetail-*.js`) shows: Request ID, API key, Model, Provider,
   Prompt/Completion/Reasoning/Cache tokens, Cost, Total time, Provider time, Time to first token,
   Throughput, Status, Error, Session, Source, Data location.

3. **The dashboard has no UI for request tags.** After fetching all 176 JS chunks (recursively following
   `import()`), `grep -E 'group_by_tag|by_tag'` matches nothing, and the only `.tags` hits are in
   guardrail settings (`patronus.tags`) and a sessions-column helper. The tag-based breakdown described in
   observation 7 can only be read from the API.

### HTTP API

4. **Full OpenAPI spec is served unauthenticated at `/api/v1/openapi.json`** (1.19 MB, 327 paths,
   `info.version: "v0.54.0"`), with Swagger UI at `/api/v1/docs`. `/openapi.json`, `/docs`, `/health`,
   `/metrics` at the root are 404. `GET /api/v1/health` → `{"status":"healthy"}`, response headers carry
   only `server: uvicorn` (no version header). `fightnight/otari.py` `version()` has a docstring saying
   "the API does not expose it" and falls back to headers, but the version is in the OpenAPI `info` block.

5. **Usage/log endpoints that exist (from the spec):**
   `GET /api/v1/usage` (raw per-request rows, paginated, bare JSON array), `/usage/count`,
   `/usage/summary`, `/usage/series`, `/usage/in-flight`, `/usage/requests/{request_id}` (lookup by the
   `Otari-Request-ID` response header), `GET /api/v1/key/usage/summary` and `/key/usage/series` (scoped
   key reads its own usage, which the referee uses), `/api/v1/traces` (+ `/count`, `/series`,
   `/{trace_id}`, `/requests/{request_id}`), `/api/v1/users/{user_id}/usage`, `/api/v1/keys`,
   `/api/v1/hosted-providers/{p}/models`, `/api/v1/end-users`, `/api/v1/budgets/...`, and OTLP ingest at
   `/otlp/v1/{logs,metrics,traces}`.

6. **A request-level log exists, with timing, tokens and provider.**
   `curl -H "Authorization: Bearer $MK" '.../api/v1/usage?limit=2'` (trimmed):
   ```
   {"user_id":"team","api_key_name":"team","timestamp":"2026-12-01T10:10:39.79Z",
    "model":"qwen2.5:3b","provider":"ollama","endpoint":"/v1/chat/completions",
    "prompt_tokens":669,"completion_tokens":34,"cost":0.0,"status":"success",
    "latency_ms":6230,"provider_latency_ms":6195,"ttft_ms":null,
    "output_tokens_per_second":5.457,"source":"gateway","source_label":null,"tags":null,
    "request_group_id":"9cdc0ff6-...", ...}
   ```
   Row fields: id, user_id, user_alias, api_key_id, api_key_name, timestamp, model, provider,
   data_location, endpoint, token counts (prompt/completion/total/cache/reasoning), billing_meters,
   pricing_breakdown, cost, status, error_message, status_code, latency_ms, provider_latency_ms, ttft_ms,
   output_tokens_per_second, source, source_label, tags, counts_toward_budget, policy_name,
   selection_reason, attempt_position/count, request_group_id, stream_cut_by.
   Filters on `/usage` and `/usage/summary`: start/end date, user_id, status, status_code, model,
   endpoint, provider, source, source_label, **tag (`key:value`)**, api_key_id, priced, tool,
   workspace_id, request_group_id. `ttft_ms` is null on all rows (requests are non-streaming).

7. **Otari supports per-request tags for cost attribution, and the referee doesn't send any.**
   From the spec, `POST /api/v1/chat/completions` accepts:
   - body `metadata`: "Tags for cost attribution, recorded on the request's usage rows and filterable in
     the usage API: up to 16 string pairs, keys up to 64 characters and values up to 512 ... never
     forwarded to the provider."
   - header `Otari-Tags`: "comma-separated `key=value` pairs (`agent=bug-fix,run=1234`), for a client that
     cannot set the body's `metadata`."
   - `/usage/summary` and `/key/usage/summary` take `group_by_tag=<key>` → `by_tag`; the key summary's
     description says: "Tag a request with `metadata` and pass `group_by_tag` to read what each kind of
     request cost."
   - Evidence that nothing is tagged now: over the latest 500 rows, `tags` non-null = 0,
     `source_label` non-null = 0. `grep -nE 'metadata|Otari-Tags' fightnight/*.py` finds nothing; the
     body built in `Otari.chat()` is only `model, messages, max_tokens, temperature`.
     So a per-stage split in Otari would need a `metadata={"stage": ...}` (or `Otari-Tags` header) in
     `fightnight/otari.py`/`pipeline.py`, which AGENTS.md forbids entrants to edit.
     The `user` body field exists too, but the endpoint doc says it must name a user that already exists
     ("Master key + user field: Use specified user (must exist)").

8. **What attribution is available today:** per key, per model, per provider, per day/hour.
   `GET /api/v1/usage/summary?start_date=2026-12-01T00:00:00Z&dimensions=api_key&dimensions=model&dimensions=status_code`:
   ```
   totals: cost 0.0, prompt_tokens 707186, completion_tokens 91973, request_count 1258,
           error_count 0, avg_latency_ms 9481.5, unpriced_requests 0
   by_model:   qwen2.5:3b  requests 1258  tokens 799159  cost 0.0
   by_api_key: stock 75 req / 132522 tok ; team 1183 req / 666637 tok
   by_tag: [] ; by_source_label: [] ; errors_by_status_code: []
   ```
   Dimensions allowed: model, user, api_key, source, source_label, endpoint, provider, status_code, tool,
   none. No "stage" dimension, and only one model has been used all day, so `by_model` doesn't
   separate stages either.

9. **Every request shows up as its own one-step "session"/trace.** `GET /api/v1/traces/count` →
   `{"count":1258}` (= request count). Sample trace item: `"session_source":"none"`,
   `"harness":"python-httpx"`, `"client_version":"0.28.1"`, `"name":null`. So the Sessions page has
   ~1,258 one-request sessions with nothing grouping them by fight or stage.

10. **Client timeouts are logged by Otari as successes.** The referee's `TIMEOUT_SECONDS=120`. In run
    `runs/20261201T041848685242Z/fight-log.jsonl` two stock `check` calls ended with
    `"error": "ReadTimeout: timed out"`, `seconds ≈ 120.1`, `provider: "unknown"`, 0 tokens. Otari's usage
    log for that window has two stock rows with `latency_ms` 129933 and 155943, `status: "success"`,
    `completion_tokens` 1128 and 1400, `stream_cut_by: null`, `error_message: null`. Across all 1,258 rows
    Otari records `status` = `success` only and `error_count` 0; 54 rows took ≥ 60 s. So the gateway's
    count (which the card's "Otari usage" table uses) shows 0 errors when the caller gave up, and Ollama
    kept generating after the client left. (The match between the two sets of rows comes from their
    timestamps and the 120 s cutoff, not from a shared ID: the timed-out calls have no `request_id`.)

11. **Cost is $0.00 everywhere, by design of this kit.** `otari.yml` sets `require_pricing: false` and the
    referee PATCHes each Ollama model to `input/output_price_per_million: 0`. Roster entry:
    `"model":"qwen2.5:3b","input_price_per_million":0.0,"price_source":"deployment","vendor":"Alibaba"`.
    The card's Otari table prints `Cost | $0.00 | $0.00`. Spend-based views (budgets, "Spent", cost sort)
    therefore show nothing useful for a local fight; tokens and latency are the useful columns.

12. **Keys and provider config (GET, secrets redacted):** `GET /api/v1/keys` lists `team` and `stock`
    (user_id = key name, `key_suffix` only, `allowed_models: null`, 14 scopes including `usage:read`).
    `GET /api/v1/hosted-providers` shows `ollama` from `source: "config"`,
    `api_base: http://host.docker.internal:11434`, `models: {total:1, serving:1, unpriced:0}`.

### Container logs

13. **Startup warnings** (`docker logs rowlock-otari-1 2>&1 | head -100`):
    - `OTARI_PROVIDER_USER_IDENTIFIER_KEY ... is unset; set it to a random value of at least 32 characters`
    - `OTARI_PROVIDER_ACCOUNT_PEPPER is unset, so provider copies of attached files are off`
    - `models.dev v2 catalog fetch failed: [Errno -2] Name or service not known; reading the models.dev v1 catalog instead`
      then `models.dev v1 catalog fetch failed ... keeping the stored copy`
    - Info: `Applied 0 declared budget(s) and 2 declared API key(s) from config`,
      `Provisioned the default organization and operator identity on first boot`,
      `Otari v0.54.0 is running at http://localhost:8000`.
    None of the warnings stopped anything.

14. **The models.dev failure repeats every minute, for as long as the container runs.** It is logged
    roughly every 60 s (03:01:44, 03:02:44, 03:03:44 ... 10:09:21). Count over ~7 h: 430 v2 failures and
    430 v1 failures (`grep -c`), 860 WARNING lines, against 4 other warning/info lines. In `tail -50`
    the warnings are interleaved with request lines.

15. **Per-request log lines are plain uvicorn access lines:** `INFO: 172.18.0.1:58544 - "POST
    /api/v1/chat/completions HTTP/1.1" 200 OK`. No model, key, tokens, latency or request ID. Totals in
    the log: 1243 chat POSTs (all 200), 13 `GET /api/v1/key/usage/summary`, 7 models/refresh POSTs,
    7 roster GETs, 2 PATCHes. No ERROR lines or tracebacks.

## Candidate friction points (candidates only: the human should confirm each before using it)

- C1. No per-stage view anywhere in Otari for a team with many stages under one key. Otari has the
  feature (`metadata` / `Otari-Tags` + `group_by_tag`), but the referee doesn't tag requests and entrants
  may not edit the referee, so the stage split comes only from the referee's own `fight-log.jsonl`.
  (obs 7, 8)
- C2. The dashboard has no tag/`by_tag` view even when requests are tagged; it's API-only. (obs 3)
- C3. Timed-out requests show as `success` in Otari's usage (and 0 errors on the card's Otari table),
  and the model keeps running after the client left. (obs 10)
- C4. The models.dev catalog fetch fails every minute when offline, and those warnings take up most of the
  container log. (obs 13, 14)
- C5. Container access logs carry no model/key/latency/tokens; you have to go to the usage API or the
  dashboard for anything per request. (obs 15)
- C6. Dashboard sign-in is master key only, so a teammate with only a team key can't look at their own
  requests in the UI (the API `key/usage/summary` works with a scoped key). (obs 1, 5)
- C7. Cost is $0.00 for every local row, so spend/budget-oriented screens are empty in this setting.
  (obs 11)
- C8. Each request is its own "session" (1,258 one-step traces), so the Sessions page doesn't group a
  fight. (obs 9)
- C9. Version isn't exposed in a header, which the kit's code works around. It is in
  `/api/v1/openapi.json`, which isn't obvious. (obs 4)
- C10. Two "set a random 32-char value" warnings at startup that a local user doesn't need to act on.
  (obs 13)

# Raw friction notes for SUBMISSION.md §3 (the human writes the answers; these are observations)

Observed while running the kit in a cloud Linux container (4-core Xeon, 15 GB, no GPU), 2026-12-01:

1. **Ollama in Docker on a host behind an HTTPS proxy.** The kit assumes Ollama on the host. Running
   `ollama/ollama` in Docker needed `--network host` (so `host.docker.internal:11434` from Otari reaches it), plus
   `HTTPS_PROXY` and `SSL_CERT_FILE` passed in, or `ollama pull` fails with a DNS error on registry.ollama.ai.
2. **Otari logs a models.dev fetch failure at start** when offline/firewalled ("models.dev v2 catalog fetch
   failed ... keeping the stored copy"). Harmless, but alarming the first time you see it.
3. **CPU-only machines time out the stock team.** Stock's batch-10 requests take ~60–90 s at ~8 tok/s,
   close to `TIMEOUT_SECONDS=120`. One 50-row fight had 2 stock timeouts, which deflates stock and inflates
   the delta. The card does show "Failed requests", but nothing warns that the delta is then unfair.
4. **Prompts are read lazily** (when a stage first runs), while the team sha256 is computed at start. Editing a
   prompt during a fight gives a card whose sha doesn't match what ran. Worth a warning in the docs.
5. **Single-model `vote` stages make small models echo the whole row** when nothing needs changing, despite the
   prompt asking for `{id, column}` only. The fixed user message ("Return the corrected rows ... with the same
   keys") wins. It costs output tokens, not accuracy.
6. **Per-stage usage (verified, see `research/OTARI-OBSERVATIONS.md`):** Otari 0.54.0 can tag requests (a `metadata`
   body field or `Otari-Tags` header) and group usage by tag (`/api/v1/usage/summary?group_by_tag=...`), but the referee
   sends no tags and entrants may not change it. So the dashboard can't split a 40-stage team's usage by stage, and
   all usage rows have `tags=null`. The per-request log (`GET /api/v1/usage`, with tokens and `latency_ms`) exists,
   and the dashboard shows every request as its own one-step session.
6b. **Timeouts look like successes in Otari:** two stock requests the referee abandoned at 120 s (ReadTimeout) are
   logged by Otari as `success` (at 130 s and 156 s, with tokens). Otari's error count stayed 0.
6c. **Log noise:** the models.dev catalog fetch fails every minute when offline (about 430 times each for v1 and v2
   in roughly 7 hours).
6d. **check-card vs "Use this template":** a repo made from the template has its own history, so cards made in it
   record a referee commit that isn't on upstream main, and `check-card` fails, although the files are identical
   (`research/AUDIT.md`).
7. **What worked well:** the stage table on the card, `runs/` archiving every fight, and `fight.py compare`.

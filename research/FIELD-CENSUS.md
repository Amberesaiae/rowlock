# Field census — the 3 BUIDLs
Source: live DoraHacks /build census 2026-12-01 02:10–02:12 GMT + competitor public repos read via raw files 02:13 GMT. Claims are the entrants' own — organisers' rerun on the secret seed is what counts, so treat scores as claimed, not verified by Mozilla.

Field size: 40 hackers registered, 3 BUIDLs submitted, all solo, all Default Track, all qwen2.5:3b (1.93 GB) via Ollama + Otari.

## 1. Quankzx — "Otari Fight Night — surgical-column-lock-dedup" ⭐ benchmark
- BUIDL: https://dorahacks.io/build/52327 (2 upvoters) · Repo: https://github.com/Quankzx/otari-fight-night · Video: https://youtu.be/kEBGokxvDlQ (2m21s)
- Claimed: 92.6% net repair vs stock 21.0% (+71.6) on SEED=12345; second seed (20261120) 87.5% vs 47.7% (+39.8). Clean cells broken 0–1, junk kept 0, duplicates kept 1 on primary seed. 48.0 / 45.3 repair per GB. Machine: Windows 11, RTX 5070 Ti Laptop GPU, 31 GB RAM (team itself 1.93 GB, fits 16 GB rerun).
- team.yml (read from repo, main):
  1. `route_junk` — route by `id`, empty-id rows → `drop_junk`
  2. `drop_junk` — map, batch 5, prompt returns rows verbatim with drop:true
  3. `clean_core` — map, batch 4, prompts/clean.md (amount/category unswap, ISO dates with explicit month table + DD/MM>12 rule, 2-decimal amounts, non-destructive notes)
  4. `fix_vendor` — **vote, column: vendor**, models [qwen2.5:3b], batch 5
  5. `fix_category` — **vote, column: category**, models [qwen2.5:3b], batch 8
  6. `route_by_category` — route by cleaned category → 8 dedup stages + `*` → dedup_other
  7. `dedup_*` ×9 — map, batch 20 (10 for other), shared prompts/dedup_verify.md
  - **No verify stage.**
- Their stated insights (SUBMISSION.md): single-model vote stages "column-lock" a fix so the model can't break other columns — mixed map cleaning had vendor repair at 28.6% and broke clean cells; column-locking took broken cells to 0–1 and vendor/category repair to ~88% / ~96%. Category-bucketing co-locates duplicate pairs that shuffling scatters across batches; refused drop attempts fell from ~43 (stock) to 8. Deterministic junk routing saved the 5-cell-per-junk penalty (stock kept 3 junk = 15 cells).
- Friction log quality is also strong (Windows CRLF breaking integrity hashes with repro + fix; Ollama OLLAMA_HOST on Windows; specific Otari dashboard gaps). This entry competes on all 100 points, not just the fight.

## 2. jakalijey (Eyüp Kondu) — "Two Small Specialists"
- BUIDL: https://dorahacks.io/build/52262 · Repo: https://github.com/jakalijey/otari-fight-night · Video: https://youtu.be/Sy0jGzAD310
- Claimed: beats stock on every seed tried; average over 12 seeds 63% → **84.5%** net repair when batch dropped to 1; official cards +9.5 (seed 20261128: 75.2 vs 65.7) and +45.1 (seed 4242: 86.0 vs 40.9); ~70s/fight, RTX 3080 laptop.
- team.yml (read from repo, main) — name `format-then-vendor`, only two stages, **no verify, no route, no vote**:
  1. `format` — map, qwen2.5:3b, **batch 1**, prompts/format.md (date/amount/note; seven date formats, fixed year 2026)
  2. `vendor` — map, qwen2.5:3b, **batch 1**, prompts/vendor.md (maps every vendor to its exact name + fixed category from the list of 31 vendors; runs last so no later stage can re-case a name)
- Their documented dead ends (in team.yml comments — a strong architecture-story artefact): one long rulebook stage; a separate category stage (copied categories unchanged); vendor stage first (guessed vendors: 83%→50%); short prompts with no examples (45%); a model-written prompt (50%); whole-file duplicate stage (80.6%).
- Profile: lower peak than Quankzx, but the only entry whose headline evidence is **multi-seed robustness** — which is exactly what the secret-seed rerun rewards.

## 3. Ranjeet2063 — "Titan Precision - Mozilla Otari Fight Night"
- BUIDL: https://dorahacks.io/build/52644 · Repo: https://github.com/Ranjeet2063/otari-fight-night · Video link on BUIDL is a placeholder: "youtube.com/watch?v=xxx" (not a working link — as submitted, that risks the video requirement).
- Claimed: 60.0% net repair (+20.0 over stock 40.0%) in 307s, zero clean cells broken. Otari 0.54.0, Ollama 0.31.2.
- team.yml (read from repo, main) — name `titan-precision`: single stage only:
  1. `clean` — map, qwen2.5:3b, **batch 2**, prompts/clean.md. No verify, no specialists.
- Read: batch-size reduction alone, no architecture. Weakest of the three on every criterion except simplicity.

## Clusters & gaps
- Total cluster: one model, one task, batch-size + prompt tuning. Nobody varies the model.
- Unused by the whole field: a second model (llama3.2:3b, phi4-mini, gemma3, qwen2.5:7b etc.), a true multi-model vote, verify-with-retry that earns its time, any team entry.
- Evidence gap: only jakalijey publishes multi-seed averages. Quankzx publishes 2 seeds with a huge spread in delta (+71.6 vs +39.8 — driven mostly by stock's variance, 21.0% vs 47.7%).
- Presentation gap: Ranjeet's placeholder video shows the field is thin — a complete, eligible submission with a real video already clears a third of the field.

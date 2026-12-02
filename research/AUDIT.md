# Rowlock compliance audit (2026-12-01)

**Verdict: problems found. One will block submission.** The config is clean: no answer-key leaks, a valid team, a reproducible generator, and no edits to the referee or the stock team. But **`make check-card` run by the organisers will FAIL** on every card this repo produces as it stands. The card's referee commit is `403bb09`, and that commit does not exist in `mozilla-ai/otari-fight-night` main (see section 5). Fix: rebase onto upstream main, or make the scored card from a clean upstream clone. Then regenerate the card.

The audit was read-only. Nothing under `fightnight/`, `teams/`, `data/`, `team.yml`, `prompts/`, `otari.yml` or `docker-compose.yml` was edited. No fights were run and no model endpoints were called. Scratch scripts are in the session scratchpad, not in the repo.

---

## 1. Answer-key scanner (`prompt_leaks`, fightnight/integrity.py:118-141)

How the scanner works:
- The id regex `\bT\d{4}\b` is defined at integrity.py:15.
- It flags a line when one golden `(vendor, amount, category)` tuple matches it as substrings (integrity.py:134-138).
- Golden amounts are `f"{x:.2f}"` and golden ids are `T0001..` (fightnight/corrupt.py:46-60).

Prompts referenced by team.yml: amount.md, category.md, date.md, dedup.md, junk.md, note.md, vendor.md.

- **(a) T-style ids:** none in any of the 7 prompts. Checked with `re.findall(r"\bT\d{4}\b")` on each file.
- **(b) Lines with all three:** no line in any prompt has one of the 31 vendors, one of the 8 category words, and a `\d\.\d` number together.
  - category.md has vendor + category lines with no number, as designed (e.g. category.md:5 `Whole Harvest Market: groceries`). These cannot trip the scanner, because an amount is required.
- **Simulation:** the script imports `load_team` and `prompt_leaks`, and builds `make_golden(50, random.Random(seed))` for seeds 0..199, plus seeds 20261120, 12345 and 777.

```
team: rowlock stages: 40 models: ['qwen2.5:3b']
seeds with leaks: 0 / 200
seed 20261120 [] / seed 12345 [] / seed 777 []
vendor count 31
```

**PASS.**

## 2. team.yml loads, local models only

- `load_team(Path("team.yml"))` succeeds: name `rowlock`, 40 stages. The prompt-exists, `.md`, not-under-`data/` and no-`cloud` checks are at team.py:103-114.
- `Team.models()` = `['qwen2.5:3b']`. In the file, `model: qwen2.5:3b` appears 33 times and `models: [qwen2.5:3b]` 5 times. No other model names appear.
- No model name contains `cloud`, and none starts with `otari-ai:`.

**PASS.**

## 3. Generator reproduces team.yml

```
python3 research/gen_team.py > gen.yml   # rc=0
cmp gen.yml team.yml                       # IDENTICAL
sha256 41f555dde935ff853283ead3dfc076810f0c00485c43bfbd1cca994e5fc9bc3f (both)
```

**PASS.** The output is byte-identical.

## 4. Prompt files

All 7 referenced prompts exist; `load_team` would raise otherwise. Four files in `prompts/` are **not referenced by team.yml**:

| File | Origin | Still used by |
|---|---|---|
| prompts/check.md | starter kit (commit 403bb09) | teams/triage-and-route.yml, teams/hosted-check.yml |
| prompts/clean.md | starter kit | teams/no-verifier.yml, triage-and-route.yml, hosted-check.yml |
| prompts/dates.md | starter kit | triage-and-route.yml, hosted-check.yml |
| prompts/triage.md | starter kit | triage-and-route.yml, hosted-check.yml |

These are cleanup candidates, but the starter-kit example teams still reference them, and deleting them would break those teams. They are harmless where they are: `prompt_leaks` and the team sha only read prompts the team references. **I recommend keeping them.**

## 5. `make check-card`: what it checks, and why it will FAIL

`make check-card CARD=...` runs `uv run fight.py check-card` (Makefile:19-21). That calls `cmd_check_card` (cli.py:191), which calls `verify_card(path)` with `upstream="origin/main"` (integrity.py:72-115). The checks:

1. The card's `gateway.integrity.referee.git` is not `unknown` (l.82-83).
2. It contains no `(modified)` (l.85-86).
3. After `git fetch origin`, `git merge-base --is-ancestor <commit> origin/main` succeeds in the **organisers' clone** (l.87-91).
4. If it is on main: `fingerprint_at(commit)` equals the card's `code_sha256` (l.93-94), and `stock_sha_at(commit)` equals the card's `stock.sha256` (l.95-96).
5. The `qwen2.5:3b` digest is `357c53fb659c`, if reported (l.97-100).
6. There are no `prompt_leaks` notes on the card (l.101-103).
7. `team.local_requests_pct` is 100 (l.105-106).
8. No team model contains `cloud` or starts with `otari-ai:` (l.107-109).
9. `dataset.preset == "medium"` and `dataset.rows == 50` (l.111-112).
10. The stock team has no `failed_requests` (l.113-114).

docs/organizers.md: "verifies that the referee commit on the card is a commit on **this repo's** `main`". This is the organisers' repo, `mozilla-ai/otari-fight-night`.

**What the card's referee commit is.** `referee_fingerprint()` (integrity.py:36-46) records `git log -1 --format=%h -- fightnight`. In this repo that is **`403bb09`**, the entrant's own "Initial commit" (author amber.the.menace, 2026-12-01). Every archived card and the current `fight-card.json` show `"git": "403bb09"`.

**Is 403bb09 on upstream main? No.** Evidence:
- Upstream main is at `5b04833`, from `git ls-remote https://github.com/mozilla-ai/otari-fight-night`.
- A blob-less clone of upstream cannot fetch it: `git merge-base --is-ancestor 403bb09fc6e4... origin/main` gives `upload-pack: not our ref`, rc=128.
- The root tree of `403bb09` (`3a04a1b1aa35...`) is **identical** to the tree of upstream main `5b04833`. The repo was created as a re-rooted copy (template or fresh init), not a fork. The content matches; the commit ids do not.
- Tree hashes are identical between our HEAD and upstream main for `fightnight/` (6d1b8ba...), `teams/stock.yml`, `teams/stock/`, `otari.yml`, `docker-compose.yml`, `Makefile` and `fight.py`.
  - So `code_sha256` (`f8ffb651e804`) and the stock sha would match upstream.
  - Only the commit id fails.
  - The last upstream commit touching `fightnight/` is **`c90c3df`**.

**The result.** check-card in the organisers' clone prints `FAIL - referee commit 403bb09 is not on origin/main`. That matches AGENTS.md: "A fight card from ... a commit that is not on this repo's `main`" disqualifies.

**A local check is misleading.** Run here, `verify_card('fight-card.json', upstream='main')` returns `(True, [])`, because our own `main` and `origin/main` contain 403bb09. A local PASS proves nothing about the organisers' check.

**What the card's commit must be.** The card must be produced in a checkout where `git log -1 -- fightnight` resolves to a commit on mozilla-ai/otari-fight-night `main`, today `c90c3df`. The working tree also needs a clean `fightnight/`. Two options:

- **Option A: rebase the entrant repo onto upstream history.** This is a history rewrite and needs a force-push, so the human must decide:
  ```
  git remote add upstream https://github.com/mozilla-ai/otari-fight-night
  git fetch upstream
  git rebase --onto upstream/main 403bb09 claude/funny-babbage-4dsp2f
  ```
  The kit trees are identical, so the rebase should replay cleanly. Then `git log -1 --format=%h -- fightnight` reads `c90c3df`.
- **Option B: fight from a clean upstream clone.** This mirrors the organisers' rerun. Clone upstream `main`, copy `team.yml` and `prompts/` over it (team.yml paths are `prompts/*.md`, relative to the repo root), then run `make fight` with the scored config (`ROWS=50 PRESET=medium`).

Either way, **re-run the scored fight after the fix**. The commit is baked into the card, and editing the card by hand would not match the organisers' rerun.

**Other card fields** (current `fight-card.json`, seed 777): preset medium, 50 rows, local 100%, digest 357c53fb659c, no answer-key flags, stock failed_requests 0. These all pass. HANDOFF.md:83 notes that dev cards used `TIMEOUT_SECONDS=300`. Make the submitted card with the defaults, and confirm stock shows 0 failed requests (check 10).

Required diff check:
```
git log --oneline origin/main..HEAD -- fightnight teams/stock.yml teams/stock   # (empty)
```

## 6. Protected paths never modified on this branch

```
git log --oneline origin/main..HEAD -- fightnight teams/stock.yml teams/stock data otari.yml docker-compose.yml   # (empty)
git log --format='%h %an %s' -- <same paths>    # only: 403bb09 amber.the.menace Initial commit
git diff --stat origin/main HEAD -- <same paths> # (empty)
git status --porcelain                           # (empty; fightnight/__pycache__ is gitignored)
```

The only commit that touches these paths is the import commit, and its content is byte-identical to upstream (section 5). **PASS.**

## Unit tests

`uv run --group dev pytest -q`: **84 passed in 0.81s.**

## Not checked

- I could not use the GitHub API for `mozilla-ai/otari-fight-night`: the session has no access to it. I used plain `git ls-remote` and a blob-less clone instead.
- I did not compute `fingerprint_at(c90c3df)` directly against the upstream clone. The tool permission system blocked repointing `integrity.REPO`. Equality follows from the identical `fightnight/` tree hash.
- The 16 GB RAM fit and the Ollama digest on the organisers' machine were not checked; no models were touched.

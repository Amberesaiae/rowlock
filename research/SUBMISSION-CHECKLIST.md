# Submission checklist: Rowlock, Otari Fight Night (Jam Sesh #1)

**Deadline: Dec 3 2026, 04:59 UTC** (Dec 2, 11:59 PM ET; research/HACKATHON-FACTS.md). Missing any required item
makes the entry ineligible. Work top to bottom: later steps depend on earlier ones.

**OWNER** = only the human can do it (their voice, their accounts, their words, their machine). **Agent OK** = a
coding agent may do it or prepare it, with the human checking.

## A. Freeze the team

1. [ ] **Agent OK.** `git pull` on the fight machine, then confirm `team.yml` matches the generator:
   `python3 research/gen_team.py | diff - team.yml` should print nothing. (The defaults are batch 1 everywhere,
   which matches the current `team.yml`. The `1 5 5 1 5` example in HANDOFF §1 is out of date and does **not** match.)
2. [ ] **OWNER decides.** Freeze `team.yml` and `prompts/`. From here, **don't edit a prompt** unless you then redo every step from A.3 on. The card's team sha256 covers `team.yml` and every prompt it references, and prompts are read lazily during a fight (FRICTION-NOTES #4).
3. [ ] **Agent OK.** Check the answer-key rule by eye: no prompt line holds a vendor, a category and a number together, and there are no `T0000`-style ids (IDEATION §2, lever 6).

## B. The final card (on a normal machine, default settings)

> **Run the final fight in a clean clone of the upstream repo, not in this repo.** This repo was made with "Use this
> template", so its history isn't on `mozilla-ai/otari-fight-night` main, and the organisers' `check-card` fails any
> card made here ("referee commit 403bb09 is not on origin/main"). Steps are in `research/HANDOFF.md` §3: clone
> upstream, copy `team.yml` and `prompts/*.md` in, fight, `check-card` there. See `research/AUDIT.md`.

4. [ ] **OWNER** (their machine). Use a machine with 16 GB RAM or less in use by the fight, and fast enough that the stock team doesn't time out. On the 4-core CPU-only box a 50-row fight took about 45 minutes of request time and stock came close to the 120 s timeout (card 06; HANDOFF §2).
5. [ ] **Agent OK.** `.env` matches the defaults in `.env.example`: `ROWS=50`, `PRESET=medium`, `TIMEOUT_SECONDS=120`, `TEAM=team.yml`, `OLLAMA_URL_FROM_DOCKER` pointing at the real Ollama. Dev cards 04–06 used `TIMEOUT_SECONDS=300`, so **reset it** (HANDOFF §5). Don't print or commit `.env`: it holds the keys.
6. [ ] **Agent OK.** `ollama list` shows `qwen2.5:3b` with digest `357c53fb659c`. Referee is untouched: `git status` shows nothing under `fightnight/`, `teams/`, `otari.yml`, `docker-compose.yml`.
7. [ ] **OWNER runs** `SEED=12345 make fight` (the seed HANDOFF §3 names), or `make fight` with a blank seed.
8. [ ] **Agent OK** (reading the card). On `fight-card.md` check:
   - "Requests served locally" is **100%** for both teams
   - stock **"Failed requests" = 0**. If not, the delta is unfair: discard the card and rerun (HANDOFF §2)
   - stock sha `13571dac3037`, `qwen2.5:3b` digest `357c53fb659c`
   - Integrity: "Answer-key check: no dataset ids or golden rows found in prompts", and the referee hash **without** `(modified)`
9. [ ] **Agent OK.** `make check-card CARD=fight-card.json` prints **PASS**. If it FAILs, fix the reason and rerun the fight. Don't edit the card.
10. [ ] **OWNER runs** (optional, recommended). A second seed: `SEED=<another> make fight`, then `check-card` again. Judges score "whether it holds on a second seed" (README Judging).
11. [ ] **Agent OK.** Keep the evidence: copy the final card(s) into `research/cards/` (e.g. `07-rowlock-final-seed12345-rows50.md`, plus the `.json`). `fight-card.*` is gitignored at the root, and organisers run `check-card` on the JSON. `runs/<timestamp>/` keeps everything locally.

## C. Fill in SUBMISSION.md

12. [ ] **Agent OK.** §1: paste the whole final `fight-card.md` (and the second-seed card below it, labelled).
13. [ ] **Agent OK, OWNER approves.** §2: check every number against the final card. Update any that changed and remove "(Draft, to be checked against the final cards.)" only when it's true.
14. [ ] **OWNER ONLY.** §3: write the three friction answers **in your own words**. `research/FRICTION-NOTES.md` has raw observations to jog your memory (Ollama in Docker needs `--network host`, proxy and CA for pulls, the models.dev warning, stock timeouts on CPU, lazy prompt reads vs the team sha, vote stages echoing full rows, no per-stage view from the card). Be specific, with steps to reproduce. "Would you put Otari in front of your own models?" needs a real yes or no, with your reason. An agent must not write these.
15. [ ] **OWNER ONLY.** No email address or other private details anywhere in the repo. The email goes in the DoraHacks form.

## D. Video

16. [ ] **OWNER ONLY.** Record 3:00 or less, your own voice, screen recording, no AI video. Plan: `research/VIDEO-SCRIPT.md` (`make fight` running, the fight card, what changed in `team.yml` and why). Show the **final** card. If you sped up the fight footage, say so.
17. [ ] **OWNER ONLY.** Upload it so it's viewable without logging in (YouTube unlisted, Loom, etc.).
18. [ ] **Agent OK.** Put the link in SUBMISSION.md §4.

## E. Commit and publish

19. [ ] **OWNER** (or an agent on the owner's explicit say-so). Commit `SUBMISSION.md`, `research/cards/*` and any other changes. **Don't** commit `.env`, `data/` outputs or anything under `fightnight/`.
20. [ ] **Agent OK.** Check that the committed `team.yml` and prompts are exactly what produced the card: no edits to `team.yml` or `prompts/` after the final fight (`git log -- team.yml prompts/` shows nothing newer than the fight's timestamp, and `git diff` is clean for them). A judge's sha256 of the committed files must equal the card's "Team file sha256".
21. [ ] **OWNER.** `git push` to `main` of the public repo.
22. [ ] **Agent OK.** Confirm the repo is public and the push landed. `github.com/Amberesaiae/rowlock` showed as public on 2026-12-01. Open it logged out and check that `team.yml`, `prompts/` and `SUBMISSION.md` are visible.

## F. DoraHacks and community

23. [ ] **OWNER ONLY.** Star https://github.com/mozilla-ai/otari (a sign-up step on the detail page).
24. [ ] **OWNER ONLY.** DoraHacks BUIDL form (https://dorahacks.io/hackathon/mozilla-jam-sesh-1/detail, needs login):
    - the public repo link
    - the video link
    - **an email address** for if you win (form only, never the repo)
    - **one sentence describing your machine** (RAM and GPU), matching the card's Machine section, e.g. "MacBook Pro M2 Pro, 16 GB, integrated GPU". Use the machine the final card ran on.
25. [ ] **OWNER ONLY.** Join the Mozilla OSAI Discord (https://discord.gg/TqvzGH9mwz) for the `devs-wilding` role. That's how organisers send updates, answers and results. The winner is announced on the livestream on December 8.
26. [ ] **OWNER.** Submit well before 04:59 UTC Dec 3. After submitting, reopen the BUIDL page and check that both links work.

## Don'ts until judging is over

- Don't edit `team.yml` or `prompts/` on `main` after submitting: the rerun clones the repo, and the card's team sha has to match.
- Don't touch `fightnight/`, `teams/stock*`, `data/`, `otari.yml`, `docker-compose.yml` (AGENTS.md).

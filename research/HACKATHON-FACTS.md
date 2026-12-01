# Hackathon facts — Mozilla Jam Sesh 1
Source: live DoraHacks browser census, 2026-12-01 02:10–02:12 GMT (Environment 1). Pages visited: detail, build, tracks, hackers, team, question, winner for mozilla-jam-sesh-1; org page; 3 BUIDL pages; prior edition detail + winner; hackathon search.

## Identity
- Title: "Mozilla Otari Hackathon - Developers Wilding Jam Sesh #1!"
- Banner: "Mozilla | Developers Wilding: Jam Sesh #1 / Fight Night / 25 NOV - 2 DEC"
- Detail: https://dorahacks.io/hackathon/mozilla-jam-sesh-1/detail
- Organizer on DoraHacks: "Mozilla" only — org https://dorahacks.io/org/16304, heading "Mozilla", tagline "People first.", About "mozilla.org", website mozilla.org. Members: marcus (Owner), DoraHacks (Admin), davidd (Member). Detail text signed "Marcus from Mozilla.org", describes "Otari by Mozilla AI". No more specific entity named as organizer; no sponsors/partners listed anywhere.
- Status: Ongoing, Virtual. Builds 3, Hackers 40.
- Tags / platform tech: ai, open source ai, local ai, open source.

## Jam Sesh format (detail page substance)
- Series continuation of Developers Wilding, "smaller and faster": a one-week online jam where everyone builds the same thing and we see whose approach wins.
- "Two teams of local models. One messy spreadsheet. One gateway."
- Starter kit runs Otari on your own machine in front of local Ollama models that try to clean a messy spreadsheet. Stock team's settings are in the kit.
- "Your team is one file, team.yml. You don't write code. You pick the models, the batch sizes, the prompts, the order of operations. Everything runs locally. Bring your coding agent. The repo has an AGENTS.md that tells it what it can edit and what gets you disqualified."
- Otari: "Otari by Mozilla AI is an open-source AI infrastructure platform… For this jam, you run Otari yourself as the gateway every model call goes through."
- Sign-up steps: 1) sign up on DoraHacks with name/pseudonym + one sentence on your machine (RAM and GPU); 2) star github.com/mozilla-ai/otari; 3) starter kit github.com/mozilla-ai/otari-fight-night — "Use this template" to make a public copy; 4) install Ollama, Docker, uv, make; 5) run `make fight` (first run pulls ~2 GB model; `ROWS=20 make fight` is the quick version); 6) edit team.yml + prompts, rerun until you beat stock; 7) Discord discord.gg/TqvzGH9mwz gives the devs-wilding role.
- Tracks page: one "Default Track", "No details available."

## Prizes
- Sidebar (all pages): prize pool "100 USD". Detail: "Grand prize: $100. One winner."
- No breakdown, no payment method/timing stated.
- Winner announced on the Mozilla OSAI livestream December 8th, where the winning team is run live and walked through.

## Timeline
- Sidebar EVENT TIMELINE (UTC): Submission 2026/11/25 16:00 · Deadline 2026/12/03 04:59.
- Detail prose: opens November 25th 12:00 PM ET, closes December 2nd 11:59 PM ET. The two agree (Dec 2 23:59 ET = Dec 3 04:59 UTC).
- No separate registration deadline / judging period published.

## Submission requirements
- Sidebar: GitHub/GitLab/Bitbucket Link Required · Demo Video Required.
- Public GitHub repo from the starter-kit template, including team.yml + every prompt it uses; SUBMISSION.md filled in with fight-card.md pasted in.
- Demo video ≤3 min: show make fight running, fight card, what you changed in team.yml and why. Video cannot use AI; must be a screen recording with audio of you demonstrating.
- Written feedback — 3 questions: (1) Where did setup or the fight slow you down or break? Repro steps if possible. (2) What did you look for in Otari (dashboard, logs, config) and not find? (3) Would you put Otari in front of your own local models after this? Why or why not?
- Email address reachable if you win (in DoraHacks form).
- Missing any item = not eligible for the prize.
- BUIDL form: NOT visible logged out. Submit Build and Register both redirect to https://dorahacks.io/login (Email code / Google / GitHub). No fields guessed.

## Eligibility / rules (prize)
- Local models only; fight card must show "Requests served locally: 100%". Jam Sesh #2 will open hosted models.
- Plain public Ollama tags; no -cloud tags (kit refuses), no custom Modelfiles.
- Team must fit in 16 GB RAM; top entries rerun on a 16 GB machine.
- Scored settings: PRESET=medium, ROWS=50 (defaults).
- Leave stock team and referee alone; card's Integrity section checked against the repo's own results.
- Reading the generator is fine — vendor list, category synonyms etc. may go into prompts.
- Scoring seed never published; organisers rerun top entries on it; that result counts.
- Not stated: team-size limit, geography, age. No open-source licence requirement stated (public template repo only).

## Judging (100 pts)
- Beat the stock team — 30 — net-repair delta on your machine; must hold up on rerun.
- Architecture story — 25 — why you split the job this way; a stage only counts if the log shows it changed the result.
- Pound for pound — 20 — net repair per GB of model weights + seconds; small and fast beats big and slow.
- Show and tell — 15 — ≤3 min video showing the fight and explaining changes.
- Friction log — 10 — specific, honest answers to the 3 feedback questions.
- Judges: no names published anywhere.

## Mandatory tech
- Otari run locally (gateway for every call), Ollama, local models only, plain public Ollama tags, team.yml, ≤16 GB RAM.
- No Firefox requirement; no Mozilla API besides Otari mentioned.

## Team / Q&A pages
- Team page: no open roles/teams listed.
- Question page: no questions visible.

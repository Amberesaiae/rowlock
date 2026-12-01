# Prior edition — Developers Wilding: Online!
Verified on official DoraHacks pages 2026-12-01 (browser census). This is the ONLY prior Mozilla hackathon on DoraHacks: the Mozilla org page lists exactly 2 hackathons, and a site-wide DoraHacks search for "Mozilla" returns the same 2.

## Facts (official detail page)
- Title: "Mozilla Otari Hackathon - Devs Wilding Online!"
- URL: https://dorahacks.io/hackathon/mozilla-devs-wilding/detail
- Status: Ended. Banner: "28 OCT - 11 NOV". Builds 98, Hackers 177, prize pool 1,200 USD.
- Timeline (UTC): Submission 2026/10/28 16:00 · Deadline 2026/11/11 16:59 · Extended 2026/11/12 04:59.
- Prizes (verbatim): 1st: $1,000 + 3 hours with Mozilla.ai engineers · 2nd: $200 + 2 hours with Mozilla.ai engineers · 3rd: 1 hour with the Mozilla.ai engineers.
- Format: two-week online hackathon, part of MozFest's Developers Wilding — finish a side project using the HOSTED platform at Otari.ai as your AI gateway, with open-weight models. First 200 Otari.ai signups got $20 in tokens.
- Welcome video: https://youtu.be/6B0Nqao86zE · Otari repo: https://github.com/mozilla-ai/otari
- Tags: open source ai, llm gateway, open source, ai, llm, online.

## Winners — OFFICIAL CHECK
- https://dorahacks.io/hackathon/mozilla-devs-wilding/winner states: "No Winners Announced Yet — The winners for this hackathon have not been announced yet."
- https://dorahacks.io/hackathon/mozilla-jam-sesh-1/winner states the same.
- No winner tab appears in either hackathon's navigation; the /winner URLs were checked directly.
- ⚠️ HSK lesson applied: no winners are named in this workspace from any secondary source, because the official page names none.

## Secondary context (labelled as such — not official facts)
- Participant blog (Ujjwal Vivek, "Developers Wilding: My First Hackathon Since College", https://www.ujjwalvivek.com/blog/log_0012_developers_wilding/): rubric was open-weight models 30 (20 for one used well, +10 for two in different roles), Otari features 10 each up to 60 (routing/fallbacks, multiple models, web search/fetch, code execution, guardrails, budgets, MCP, per-user budgets), demo video 10 (3–5 min, own screen + voice, no AI). His project (helide, a Helix editor fork) did not place. Useful lessons: a generic chat box would have ticked boxes but read generic; the default Lakera guardrail policy false-flagged plain requests (~0.4) until narrowed to PII-only; Otari code execution is Python-only and originally didn't tell the model — he filed mozilla-ai/otari#2798, fixed upstream. Filing a real upstream issue was, in his account, the most valuable outcome.
- CompeteHub summary repeats the prize/requirement structure (sign up on DoraHacks, register Otari.ai, join Mozilla OSAI Discord with devs-wilding role, star the Otari repo) — consistent with the official page.

## Lessons folded into Jam Sesh #1 planning
1. Mozilla rewards **real Otari use in a real tool**, evidenced concretely — Jam Sesh makes this mechanical: the card + log ARE the evidence.
2. **Engineer access is part of the prize culture** (Wilding hours; Jam Sesh livestream rerun) — the relationship/stream feature outweighs the cash ($1,200 → $100 as the format shrank).
3. The format inverted: hosted → local-only, open project → one fixed task, build anything → configure one file. Mozilla is now testing Otari's local story and collecting structured friction, not seeding app ideas.
4. Deadlines can extend (Wilding extended ~12h) — do not plan on an extension for Jam Sesh; none is announced.

# Submission

Fill this in, commit it to your public repo, and link the repo on DoraHacks. Your email address
goes in the DoraHacks form, not here: this file is public.

## 1. Fight card

Paste your `fight-card.md` here. Its "Requests served locally" row must show 100% for your team, the official
stock sha256 `13571dac3037`, and a clean answer-key check in the Integrity section. Run it on a second seed too if you can; judges like a delta that holds.

## 2. Team

Your `team.yml` and every prompt it uses are in the repo. The team sha256 on your card must match
them. In a few sentences: why did you split the job this way, and which stage made the difference?

**Rowlock: one row at a time, every column locked.** *(Draft, to be checked against the final cards.)*

The kit's losing triage team shows the trap: a 3B model asked to *judge* which rows are dirty tags them `ok`, and
they skip every fix. Rowlock leaves every decision plain code can make to plain code. Each model gets one narrow question.

- **Plain code decides junk and duplicates.** An empty id is junk (`route by: id`). The dedup model flags every copy
  of a repeated id, and the referee keeps one. Buckets are keyed on the cleaned vendor (about 2 rows each): in our
  bench, category buckets of 10+ rows caught 15 of 19 duplicates; vendor buckets caught 37 of 37.
- **One column, one row per call.** Each fix is a single-model `vote` stage, so it can change only its own column.
  Prompts carry public generator knowledge: 31 vendors, the vendor → category table, 7 date formats, the fixed year,
  the note list.
- **Category is looked up from the vendor**, never read from the messy category cell.
- **The order protects evidence.** Amount runs before category (a swapped row's amount sits in the category cell).
  Vendor runs before category and dedup.

What made the difference was one row per request. At five rows, the vendor and category specialists bled values
across rows (160/168 on our edge-case set); at one row both scored 168/168. A confusable-name rule took vendor-typo
repair from 88/93 to 92/93 (93/93 on a fresh set). Measured and dropped: a clean-date gate (its pass-through stage
took 53.3 s for 8 rows; fixing 12 dates took 52.3 s) and batching for speed.

## 3. Feedback (the friction log)

Specific beats polite.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

**What did you look for in Otari (dashboard, logs, config) and not find?**

**Would you put Otari in front of your own local models after this? Why or why not?**

## 4. Video

Link to your screen recording, up to 3 minutes, with your voice: `make fight` running, your fight
card, and what you changed in `team.yml` and why.

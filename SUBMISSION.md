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

The kit's own losing team shows the trap: a 3B model asked to *judge* which rows are dirty gets it
wrong, and the rows skip every fix. So Rowlock never asks a small model to judge anything plain code can
decide, and asks each model only one narrow question it can answer.

- **Plain code decides what it can.** An empty id is junk (`route by: id`). Copies of an id are duplicates:
  the dedup stage flags *every* copy, and the referee's own rule keeps exactly one. Rows are bucketed by
  cleaned vendor (31 buckets of about 2 rows), so the copies of an id meet in a tiny batch. Category buckets of
  10+ rows let the model miss 4 of 19 duplicates in our bench; vendor buckets caught 37 of 37.
- **Each model fixes one column, on one row.** Amount, vendor, category, date and note are separate `vote` stages
  with a single model, so a stage can change only its own column and can't break the others. Each prompt
  carries the generator's public knowledge: the 31 vendors, the vendor → category table, the 7 date formats and
  the fixed year, the 8 notes.
- **Category is computed from the vendor**, not from the messy category word. That's a functional dependency the
  data guarantees, and it turns the stock team's worst column into a lookup.
- **The order protects evidence.** Amount runs before category, because a swapped row's amount sits in the category
  cell. Vendor runs before category and dedup.

What made the difference, measured: one row per request. At five rows per request the vendor and category
specialists bled values across rows (160/168 on our edge-case set); at one row they scored 168/168.
Also measured: a confusable-name rule for typo'd vendors (Cable/Desk Depot) took typo repair from 88/93 to 93/93 on a fresh set.
Measured and dropped: a clean-date gate (its no-op stage cost more than fixing every date) and batching for speed.

## 3. Feedback (the friction log)

Specific beats polite.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

**What did you look for in Otari (dashboard, logs, config) and not find?**

**Would you put Otari in front of your own local models after this? Why or why not?**

## 4. Video

Link to your screen recording, up to 3 minutes, with your voice: `make fight` running, your fight
card, and what you changed in `team.yml` and why.

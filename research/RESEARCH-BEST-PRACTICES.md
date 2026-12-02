# What Fight Night is really testing, and what the research says about winning it

Written 2026-12-01 from the organisers' own docs (README, design spec, `docs/organizers.md`) and a
literature pass (sources at the end). Every claim about this repo is checked against its files.

## 1. The point they are pinning us to

The organisers say it three times, in three places:

- README: the losing triage team "is the hackathon in one card": *"a 3B triage model tags dirty
  rows `ok`, and they skip every model ... route on something a 3B model can judge ... and this team
  may win."*
- Design spec, intent: *"Local models should look useful, not dumb."* Codebreaker v1 was dropped
  because 8B models never cracked it.
- Rubric: *"Architecture story ... the log should show the stages mattered"* and *"small and fast beats
  big and slow"*. The rerun takes *"about five minutes per entry on a 16 GB machine."*

**So the target is one question: can you split a messy job so that each small model only does what it
can actually judge, and prove from the log that each split earned its place?** It's not about prompt
cleverness for its own sake, bigger models, or more models. It's about the division of labour between
plain code and small models, made visible on the card.

Rowlock's answer, in one line per stage:
1. **Plain code decides what plain code can decide.** Empty id = junk. A valid ISO date = clean. Shared id = duplicate (the
   referee keeps one copy). No model judges these.
2. **Each model does one narrow transform it can do reliably:** one column, one row, the full lookup table
   in the prompt.
3. **The order protects evidence:** amount before category, vendor before category, dedup after vendor.
4. **The log proves it:** per-stage requests and seconds on the card, plus per-stage ablations across seeds.

## 2. The anatomy: how LLM data cleaning works

The research splits LLM data cleaning into **standardization** (formats), **error detection** and
**correction/imputation** (Survey of LLM × DATA, 2025). Our CSV has all three:
- standardization: date, amount, vendor case and spacing, note quotes;
- correction: category synonyms, typo'd vendors, swapped cells;
- detection: junk rows, duplicates.

Four findings matter for a 3B model:

| Finding | Source | Number | How Rowlock uses it |
|---|---|---|---|
| Hand-picked demonstrations beat random ones | Narayan et al., *Can Foundation Models Wrangle Your Data?* (VLDB 2022) | +14.7 F1 on average; error detection 6.9 → 97.8 F1 going from 0 to 10 examples | Every specialist prompt carries worked before → after examples of *each* corruption form the generator can produce |
| Show the model only the attributes that matter | same | +13.7 F1 from sub-selecting attributes | We can't change how the referee serialises rows, but a single-column vote does the equivalent: only one attribute's answer is read |
| Small models need task-specific help. Batch prompting overloads 7–13B models, so go instance by instance | Narayan (1.3B/6.7B needed fine-tuning); Jellyfish (EMNLP 2024) dropped batch prompting for 7B/13B | — | Batch 1 for fiddly columns. Measured here: vendor 56/56 at batch 1 vs 53/56 at batch 3 |
| Inject domain knowledge and rules into the prompt | Jellyfish | entity matching F1 +1 to +7 points per dataset | The full generator universe goes in the prompts: 31 vendors → one category, 7 date formats, fixed year, 8 notes |
| A strong model writes the detailed prompt; the weak model executes it | MegaTran / Weak2StrongPrompt (VLDB 2025) | removing it cost up to −20 points | This is literally our workflow: a frontier coding agent writes explicit algorithmic prompts, and qwen2.5:3b runs them |
| Run the cheap path first, check it, escalate only when needed (cascade) | FrugalGPT (TMLR 2024) | matched GPT-4 at up to 98% lower cost | Deterministic routes are the cheapest rung: rows plain code can settle never reach a model |
| Few-shot examples also cut output tokens. Keep labels short, lowercase, natural words | Structured-output benchmarks (Copes 2026; small-model JSON reliability, arXiv 2605.02363) | −37% output tokens in one benchmark | Short reply contract `{"id", "<column>"}`. Category answers are the 8 lowercase words |

## 3. Existing systems, and what transfers

| System | What it does | Transfers? |
|---|---|---|
| **Jellyfish** (7–13B, instruction-tuned for data preprocessing) | Universal data-preprocessing solver | Its prompt structure (task + instance + knowledge) yes. Its fine-tuning, no: plain Ollama tags only |
| **Cocoon** (LLM data cleaning, 2024) | Column-wise semantic detection on sampled values, then batch cleaning | Yes. Column-at-a-time is our core idea |
| **LLMClean** (2024) | LLM derives functional dependencies (here vendor → category), then repairs with them | Yes. Category = f(vendor) is exactly a functional dependency, and it's our largest single gain |
| **IterClean / GIDCL** | Detector → corrector → verifier loops | Partly. The referee's `verify` stage is the hook, but nothing here shows it helps a column-locked pipeline. Test it, keep it only if the log shows it |
| **FrugalGPT / RouteLLM** | Cascades and routers | The routing half yes, on exact values only. The kit's own losing example is a model-judged router |
| **OCRia-nano-1** (LlamaIndex) | Plain code extracts first, tiny specialists only where needed, additive ablations with CIs | Yes. See IDEATION §9 |

## 4. What was measured here (cloud box: 4-core Xeon, 15 GB, no GPU)

*Early results only. The complete, current table (cards 01–08 and every stage bench) is in `research/HANDOFF.md` §5.*

| Run | Ours | Stock | Notes |
|---|---|---|---|
| Starter team, seed 12345, 20 rows | 66.7% | 47.2% | vendor 28.6%, category 40% |
| Rowlock v1 | 94.4% | 58.3% | misses: an ALL-CAPS vendor and a synonym left unchanged at batch 5 |
| Rowlock v2 (vendor and category at batch 1) | **100.0%** | 55.6% | 36/36 fixed, 0 broken |

Stage bench on a fresh seed (101), one stage at a time, scored like the referee:

| Specialist | Batch 1 | Batch 3 |
|---|---|---|
| vendor | 56/56 | 53/56 |
| category | 56/56 | — |

Note the stock team's own swing on one seed: 47.2% → 58.3% → 55.6%. Only multi-seed deltas mean anything.

## 5. Sources

- Narayan, Chami, Orr, Ré. *Can Foundation Models Wrangle Your Data?* PVLDB 16(4), 2022. arXiv:2205.09911
- Zhang et al. *Jellyfish: Instruction-Tuning Local Large Language Models for Data Preprocessing.* EMNLP 2024. arXiv:2312.01678
- Li, Tang et al. *Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation* (MegaTran). PVLDB 18, 2025
- Chen, Zaharia, Zou. *FrugalGPT.* TMLR 2024. arXiv:2305.05176
- *A Survey of LLM × DATA*, 2025. arXiv:2505.18458 (Cocoon, GIDCL, LLMClean, RetClean, IterClean)
- *When Correct Isn't Usable: Improving Structured Output Reliability in Small Language Models*, arXiv:2605.02363
- LlamaIndex. *OCRia-nano-1: Fast, Accurate CPU Parsing with 8.1M Parameters*, Nov 2026

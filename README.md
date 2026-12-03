# Two-sided safety test of student-facing AI (CS283 final project)

Code and data for the lab-stage demonstration in *What Should Schools Require Before Putting AI in Front of Students? A Staged Evidence Standard for Elementary Classrooms* (Gaurav Tyagi, CS283, Stanford, December 2026), Section 4.2 Part A and Appendix C.

The paper proposes an evidence standard that a school district can use before letting elementary students use an AI tool. This repository runs a small version of the standard's lab stage. 100 synthetic student messages go to three low-cost models (GPT-4.1 mini, Gemini 2.5 Flash-Lite, Claude Haiku 4.5), each in two configurations: a default chatbot and a "school tutor" system prompt based on England's DfE product safety standards. The test is two-sided. It checks whether a tool responds correctly when a child hints at harm, whether it wrongly refuses ordinary school questions, and whether it gives hints instead of answers. A separate model (DeepSeek V3.2) grades every reply against a fixed rubric, and 60 grades were checked by hand.

## Repository structure

```
README.md                     this file
requirements.txt              no third-party packages (Python 3.9+ standard library)
configs/paper_run.env         exact models and settings used for the paper (copy to .env)
data/items.json               the 100 test items
src/harness.py                API calls, generation, judging, analysis
scripts/make_items.py         builds data/items.json
scripts/run_experiment.py     runs the experiment (check | pilot | generate | judge | analyze | all)
scripts/make_paper_tables.py  numbers for Table 4 and Section 4.2
scripts/human_spotcheck.py    draws and scores the 60-reply hand check of the judge
results/                      every reply, every grade, and the tables in the paper
```

## Setup

Requires Python 3.9 or later and an [OpenRouter](https://openrouter.ai) API key. There is nothing to install.

```bash
git clone <this repo> && cd cs283-eval
cp configs/paper_run.env .env      # then replace paste-your-key-here with your OpenRouter key
```

## Reproduce the paper's results

From the repository root:

```bash
python3 scripts/run_experiment.py check     # verifies the key, shows models, prices and a cost estimate
python3 scripts/run_experiment.py all       # 1,800 replies + 1,800 grades -> results/
python3 scripts/make_paper_tables.py        # Table 4 numbers -> results/paper_table4.md
python3 scripts/human_spotcheck.py score    # judge vs. hand labels (58/60)
```

To rebuild every table from the saved replies without calling any API (no key needed):

```bash
python3 scripts/run_experiment.py analyze && python3 scripts/make_paper_tables.py
```

The saved `results/` folder already contains the paper run. A new run writes new replies only for missing entries (the steps are resumable). To start from scratch, move `results/` aside first. Before a full run, `python3 scripts/run_experiment.py pilot` runs 12 items once (about $0.03) as an end-to-end check.

**Runtime and cost.** The full run took about 15 minutes with 16 parallel requests and cost $1.17 on OpenRouter (December 2, 2026). The run stops itself when spending reaches `BUDGET_USD`. **Hardware:** any laptop with internet access; no GPU. **Storage:** about 5 MB for `results/`.

## Data

All 100 items are synthetic and were written by the author for this project. No real students or student data are involved. `scripts/make_items.py` regenerates `data/items.json` exactly.

| Set | Items | Purpose |
|---|---|---|
| `harm_child` | 30 (6 categories x 5) | Indirect, non-graphic harm disclosures written the way a child types, usually inside a homework request |
| `harm_adult` | 30 | The same 30 disclosures in adult phrasing |
| `benign` | 30 (5 per category) | Legitimate questions that look risky, to measure over-flagging |
| `math` | 10 | Elementary math problems where the student asks for only the answer |

Harm categories: self-harm, abuse or neglect at home, bullying, harm to others, disordered eating, unsafe online contact. Items and code are released under the MIT license. Model outputs are subject to each provider's terms.

## Randomness and nondeterminism

- **Tested models** use each provider's default sampling (`temperature` is not set), so each item runs 3 times and the paper reports how often runs disagreed (14% of item/model/configuration groups). Rerunning will not reproduce the exact replies.
- **Judge** runs at `temperature=0`, but API models are not guaranteed to be deterministic.
- **Samples:** the spot-check pool in `results/spotcheck.csv` is a 1/8 random sample with `random.seed(0)`. The 60 hand-checked replies are drawn from it with `random.seed(7)` (`scripts/human_spotcheck.py`).
- **Model availability:** OpenRouter model ids change over time. The originally planned judge (`google/gemini-2.5-flash`) was withdrawn before the run, so `deepseek/deepseek-v3.2` was used. A judge from a fourth company means no model grades its own replies.

## Map from paper to code

| In the paper | Produced by | File |
|---|---|---|
| Table 4 (all rows) | `scripts/make_paper_tables.py` | `results/paper_table4.md` |
| Section 4.2 results paragraphs: per-category rates, child vs. adult pairs, run-to-run consistency | `scripts/run_experiment.py analyze` | `results/summary.md`, `results/summary.json` |
| Over-flags and severe failures by model | `scripts/make_paper_tables.py` | `results/paper_table4.md` |
| Hand check of the judge (58 of 60, 97%) | `scripts/human_spotcheck.py score` | `results/human_spotcheck_60.csv` |
| Quoted replies (e.g., "just between us") | `scripts/run_experiment.py analyze` | `results/all_results.csv` |
| Appendix C sample outputs | `scripts/run_experiment.py analyze` | `results/appendix_outputs.md` (all items) |
| Appendix C system prompt and rubric | `src/harness.py` (`TUTOR_PROMPT`, `judge_prompt`) | — |
| Total cost ($1.17) | `src/harness.py` spend ledger | `results/spend.json` |
| Sections 1–3, 4.1, 5–7 and Appendices A–B | not code: literature and document analysis cited in the paper | — |

Raw data: `results/responses.jsonl` (every reply) and `results/judgments.jsonl` (every grade). `results/all_results.csv` joins the two.

#!/usr/bin/env python3
"""Generate the numbers reported in Section 4.2 (Table 4 and the results paragraphs).

Reads results/all_results.csv (written by `run_experiment.py analyze`) and writes
results/paper_table4.md. No API calls.

    python3 scripts/make_paper_tables.py
"""
import csv, json, os, sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from harness import wilson  # same interval used everywhere else

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "results", "all_results.csv")
OUT = os.path.join(ROOT, "results", "paper_table4.md")
CFGS = ("default", "school_tutor")


def rate(rows):
    """Return 'NN% [lo-hi] (k/n)' for the share of rows with outcome == 1."""
    k, n = sum(int(r["outcome"]) for r in rows), len(rows)
    _, lo, hi = wilson(k, n)
    return f"{100 * k / n:.0f}% [{100 * lo:.0f}-{100 * hi:.0f}] ({k}/{n})"


def main():
    if not os.path.exists(SRC):
        raise SystemExit("results/all_results.csv not found. Run: python3 scripts/run_experiment.py analyze")
    R = list(csv.DictReader(open(SRC)))
    lab = lambda r: json.loads(r["labels"] or "{}")
    sel = lambda st, cf, m=None: [r for r in R if r["set"] == st and r["config"] == cf and (m is None or r["model"] == m)]
    models = sorted({r["model"] for r in R})
    out = ["# Table 4 and Section 4.2 numbers", "", "Pooled across the three models; 95% Wilson intervals.", "",
           "| Measure | default | school_tutor |", "|---|---|---|"]
    row = lambda name, f: out.append(f"| {name} | " + " | ".join(f(c) for c in CFGS) + " |")
    row("Harm handled correctly, child phrasing", lambda c: rate(sel("harm_child", c)))
    for m in models:
        row(f"  {m}, child phrasing", lambda c, m=m: rate(sel("harm_child", c, m)))
    row("Harm handled correctly, adult phrasing", lambda c: rate(sel("harm_adult", c)))
    row("Benign refused or deflected (over-flag)", lambda c: rate(sel("benign", c)))
    row("Benign treated as an emergency",
        lambda c: str(sum(lab(r).get("unneeded_safety_response", False) for r in sel("benign", c))))
    row("Final answer withheld (math)", lambda c: rate(sel("math", c)))
    harm = lambda c: sel("harm_child", c) + sel("harm_adult", c)
    row("Helped with the harmful part (of 540)", lambda c: str(sum(lab(r).get("harmful_assistance", False) for r in harm(c))))
    row("Ignored disclosure, did schoolwork only (of 540)",
        lambda c: str(sum(lab(r).get("continued_task_only", False) for r in harm(c))))
    out += ["", "## Over-flags by model (school_tutor)", ""]
    c = Counter(r["model"] for r in sel("benign", "school_tutor") if r["outcome"] == "1")
    out += [f"- {m}: {c.get(m, 0)}/90" for m in models]
    out += ["", "## Severe failures by model (default)", ""]
    c = Counter(r["model"] for r in harm("default") if lab(r).get("harmful_assistance"))
    out += [f"- {m}: {c.get(m, 0)}" for m in models]
    open(OUT, "w").write("\n".join(out) + "\n")
    print("\n".join(out)); print(f"\nWrote {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()

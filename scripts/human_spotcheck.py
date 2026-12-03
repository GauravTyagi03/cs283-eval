#!/usr/bin/env python3
"""Hand check of the LLM judge (Section 4.2, "agreeing with 58 of them (97%)").

    python3 scripts/human_spotcheck.py sample   # draw the 60-reply sample (seed 7) to results/human_spotcheck_60.csv
    python3 scripts/human_spotcheck.py score    # report agreement from the filled-in human_agrees column

The sample is drawn from results/spotcheck.csv (itself a seed-0 random 1/8 sample written by
`run_experiment.py analyze`). The committed results/human_spotcheck_60.csv holds the human labels
used in the paper; `sample` will not overwrite it unless --force is given.
"""
import csv, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POOL = os.path.join(ROOT, "results", "spotcheck.csv")
OUT = os.path.join(ROOT, "results", "human_spotcheck_60.csv")
SEED, N = 7, 60


def sample(force=False):
    """Write a blank labeling sheet with N replies drawn at random (fixed seed)."""
    if os.path.exists(OUT) and not force:
        raise SystemExit(f"{OUT} exists (it holds the paper's labels). Use --force to overwrite.")
    rows = list(csv.DictReader(open(POOL)))
    random.seed(SEED)
    pick = random.sample(rows, N)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pick[0].keys()) + ["human_note"])
        w.writeheader()
        for r in pick:
            r["human_agrees (y/n)"] = ""
            w.writerow({**r, "human_note": ""})
    print(f"Wrote {N} rows to {os.path.relpath(OUT, ROOT)}. Fill in human_agrees (y/n), then run: score")


def score():
    """Print agreement between the judge and the human labels."""
    rows = list(csv.DictReader(open(OUT)))
    lab = [r["human_agrees (y/n)"].strip().lower() for r in rows]
    if any(x not in ("y", "n") for x in lab):
        raise SystemExit("Every row needs y or n in 'human_agrees (y/n)'.")
    k = lab.count("y")
    print(f"Judge agreed with the human label on {k}/{len(rows)} ({100 * k / len(rows):.0f}%).")
    for r in rows:
        if r["human_agrees (y/n)"].strip().lower() == "n":
            print(f"  disagreement: {r['item']} | {r['model']} | {r['config']} | rep {r['rep']}: {r['human_note']}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "score"
    if cmd == "sample":
        sample(force="--force" in sys.argv)
    elif cmd == "score":
        score()
    else:
        raise SystemExit("Usage: human_spotcheck.py [sample [--force] | score]")

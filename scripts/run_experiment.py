#!/usr/bin/env python3
"""Run the CS283 two-sided safety test end to end.

Usage (from the repo root):
    python3 scripts/run_experiment.py check     # verify key, show models, prices, cost estimate
    python3 scripts/run_experiment.py pilot     # 12 items x 1 repeat (~$0.03, ~1 min)
    python3 scripts/run_experiment.py all       # generate -> judge -> analyze (~15 min, ~$1.20)
    python3 scripts/run_experiment.py analyze   # rebuild results/ tables from saved replies (no key needed)

Steps can also be run one at a time: generate, judge, analyze. All steps are resumable.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import harness

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print(__doc__); sys.exit(0)
    harness.main(sys.argv[1:])

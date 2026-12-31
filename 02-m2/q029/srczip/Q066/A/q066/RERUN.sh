#!/bin/sh
# PT019-Q066-A02 rerun (deterministic seeds); compare outputs with SHA256SUMS
python3 -I bounds.py strict > strict.out
python3 -I bounds.py hkz 1 2000 > hkz.out        # also writes hkz_levels.tsv
python3 -I bounds.py lll1 2 2000 > lll1.out      # also writes lll1_runs.tsv

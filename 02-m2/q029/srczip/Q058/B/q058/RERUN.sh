#!/bin/sh
# PT019-Q058-A02 -- rerun script, RECONSTRUCTED 2026-12-09 for Q098 (not part of the original zip d6c7e786...).
# Run inside the unpacked zip directory. Regenerates the five outputs and compares them byte for byte with SHA256SUMS.
set -e
cd "$(dirname "$0")"
sha256sum -c --ignore-missing SHA256SUMS
python3 -I g2.py chain 45 8 > chain7a.out
python3 -I g2.py chain 46 8 > chain7b.out
python3 -I g2.py stress 2 3000 > stress7.out
python3 -I g2.py edge 3 20 > edge7.out
python3 -I g2.py w6 1 2000 > w6.out
sha256sum -c SHA256SUMS

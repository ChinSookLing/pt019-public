#!/bin/sh
# PT019-Q052-A02 -- rerun script, RECONSTRUCTED 2026-12-09 for Q098 (not part of the original zip 86ed9dd6...).
# Run inside the unpacked zip directory. Regenerates the five outputs and compares them byte for byte with SHA256SUMS.
set -e
cd "$(dirname "$0")"
sha256sum -c --ignore-missing SHA256SUMS
python3 -I zrd4.py lll 1 2000 > lll.out
python3 -I zrd4.py const > const.out
python3 -I zrd4.py stress 2 3000 > stress.out
python3 -I zrd4.py chain 49 12 > chain_a.out
python3 -I zrd4.py chain 50 12 > chain_b.out
sha256sum -c SHA256SUMS

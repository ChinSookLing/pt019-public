#!/bin/sh
# PT019-Q055-A02 -- rerun script, RECONSTRUCTED 2026-12-09 for Q098 (not part of the original zip a48785b9...).
# Run inside the unpacked zip directory. Regenerates the four outputs and compares them byte for byte with SHA256SUMS.
# const needs numpy.
set -e
cd "$(dirname "$0")"
sha256sum -c --ignore-missing SHA256SUMS
python3 -I g1.py inv 1 5000 > inv.out
python3 -I g1.py lll 2 2000 > lll5.out
python3 -I g1.py const 3 200000 > const4.out
python3 -I g1.py stress 4 3000 > stress5.out
sha256sum -c SHA256SUMS

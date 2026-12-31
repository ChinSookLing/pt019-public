#!/bin/sh
# A03 wrapper: runs frozen author replay.sh unchanged with sandbox Lean.
set -eu
cd /workspace/work/sweep/key12b/a00/PT019-KEY-12B-A00
export LEAN=/workspace/work/leanenv/elan/toolchains/leanprover--lean4---v4.16.0/bin/lean
start=$(date +%s)
sh replay.sh
python3 -B reader.py 1 2 37
python3 -B reader.py --mode uniform 1 2 37
echo "ELAPSED $(( $(date +%s) - start )) s"

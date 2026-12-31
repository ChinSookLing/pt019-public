#!/bin/sh
# A03 wrapper: runs the frozen author replay.sh unchanged with sandbox Lean, JOBS=2.
set -eu
cd /workspace/work/sweep/key10/a00/PT019-KEY-10-A00
export LEAN=/workspace/work/leanenv/elan/toolchains/leanprover--lean4---v4.16.0/bin/lean
export JOBS=${JOBS:-2}
start=$(date +%s)
sh replay.sh
echo "ELAPSED $(( $(date +%s) - start )) s"

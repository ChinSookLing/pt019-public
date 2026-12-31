#!/bin/sh
# A03 wrapper: runs the frozen author replay.sh unchanged with sandbox Lean 4.16.0, Python 3.12.
set -eu
cd /workspace/work/sweep/key12c/a00/PT019-KEY-12C-A00
export LEAN=/workspace/work/leanenv/elan/toolchains/leanprover--lean4---v4.16.0/bin/lean
start=$(date +%s)
sh replay.sh
echo "ELAPSED $(( $(date +%s) - start )) s"

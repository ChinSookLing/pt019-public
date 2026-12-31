#!/bin/sh
# A03 wrapper: runs frozen author replay.sh unchanged with sandbox Lean.
set -eu
cd /workspace/work/sweep/key12/a00/PT019-KEY-12-A00
export LEAN=/workspace/work/leanenv/elan/toolchains/leanprover--lean4---v4.16.0/bin/lean
start=$(date +%s)
sh replay.sh
echo "ELAPSED $(( $(date +%s) - start )) s"

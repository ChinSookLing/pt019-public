#!/bin/sh
# A03 wrapper: runs the frozen author replay.sh unchanged with sandbox Lean, JOBS=2.
# Sandbox has no g++: CXX=zig c++ (clang 22.1.8, pip ziglang) with -Werror dropped (see zigcxx).
set -eu
cd /workspace/work/sweep/key11/a00/PT019-KEY-11-A00
export LEAN=/workspace/work/leanenv/elan/toolchains/leanprover--lean4---v4.16.0/bin/lean
export JOBS=${JOBS:-2}
export CXX=/workspace/work/sweep/key11/hesper/zigcxx
start=$(date +%s)
sh replay.sh
echo "ELAPSED $(( $(date +%s) - start )) s"

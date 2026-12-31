#!/bin/sh
# usage: sh RUN214.sh OUTDIR LR7IP_DIR PLANE7_DIR   (python3.12, isolated mode, fixed seeds)
set -e
mkdir -p "$1"
for m in brute a00 xs0 tight none big table; do
  python3.12 -I t214.py "$2" "$3" $m > "$1/$m.out"
done

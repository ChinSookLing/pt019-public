#!/bin/sh
set -eu
cd "$(dirname "$0")"
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
if ! "${CXX:-c++}" -O3 -std=c++17 -fopenmp census.cpp -o "$t/run" 2>/dev/null; then
    "${CXX:-c++}" -O3 -std=c++17 census.cpp -o "$t/run"
fi
OMP_NUM_THREADS=8 "$t/run" > "$t/out"
cat "$t/out"
cmp "$t/out" census.txt

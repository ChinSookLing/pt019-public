#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
. ./tests.sh
lean_bin=$(command -v "${LEAN:-lean}") || { echo "Lean 4.16.0 required"; exit 1; }
case "$lean_bin" in /*) ;; *) lean_bin="$(pwd)/$lean_bin";; esac
"$lean_bin" --version | grep 'version 4\.16\.0'
cp ./*.lean "$tmp/"
for mod in Chain Z Rank Slot Tick Count Capacity Window Ledger Back Owners Pair Origin Residue Sample Cover Steps Cascade Small Main Orbit Triple Wide Lift Middle Limits Meter Forest Readout Band Density Margin Attach Credit Combine Dyad Shift Witness Exit Guard Balance Sectors Quota LiftCount HalfLift
do
   (cd "$tmp" && LEAN_PATH=. "$lean_bin" -o "$mod.olean" "$mod.lean" > "$mod.log") || { cat "$tmp/$mod.log"; exit 1; }
   cmp "axioms-$mod.txt" "$tmp/$mod.log"
   if grep -E 'sorryAx|error:|warning:' "$tmp/$mod.log"; then exit 1; fi
   echo "PASS $mod"
done
echo "Replay OK. Unrestricted WHY remains open."

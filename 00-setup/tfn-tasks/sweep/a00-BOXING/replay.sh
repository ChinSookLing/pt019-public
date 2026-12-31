#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for i in 1 2
do
  python3 -B -E -s audit.py > "$tmp/test.$i"
  cmp trace.txt "$tmp/test.$i"
  echo "TEST rational $i"
done
if [ -n "${LEAN:-}" ]
then
  lean_bin=$(command -v "$LEAN")
  case "$lean_bin" in
    /*) ;;
    *) lean_bin="$(pwd)/$lean_bin" ;;
  esac
  "$lean_bin" --version
  cp Chain.lean Z.lean Cuts.lean Transfer.lean Weak.lean Barrier.lean Central.lean Descent.lean Together.lean Tail.lean Front.lean Packing.lean Slots.lean Drop.lean Mediant.lean "$tmp/"
  for pair in Chain:11 Z:16 Cuts:14 Transfer:8 Weak:4 Barrier:6 Central:5 Descent:4 Together:4 Tail:5 Front:4 Packing:5 Slots:3 Drop:6 Mediant:3
  do
    name=${pair%:*}
    count=${pair#*:}
    (cd "$tmp" && LEAN_PATH=. "$lean_bin" -o "$name.olean" "$name.lean" > "$name.log")
    cmp "axioms-$name.txt" "$tmp/$name.log"
    if grep -q sorryAx "$tmp/$name.log"; then exit 1; fi
    test "$(grep -c "^'" "$tmp/$name.log")" -eq "$count"
    echo "TEST Lean $name $count"
  done
else
  echo 'Lean not run. Set LEAN to the absolute path to Lean 4.16.0.'
fi

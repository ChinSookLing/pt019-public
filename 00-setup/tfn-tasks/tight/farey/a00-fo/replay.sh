#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "${1:-quick}" in quick|full|lean|all) ;; *) echo "sh replay.sh [quick|full|lean|all]" >&2; exit 2;; esac
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -I audit.py > "$tmp/out"
cmp "$tmp/out" test.out
cat "$tmp/out"
case "${1:-quick}" in
 lean|all)
  cp lean/*.lean "$tmp/"
  (cd "$tmp"; export LEAN_PATH=.; lean --version; lean -o TFN_Spec_v02.olean TFN_Spec_v02.lean; lean Farey7.lean) >"$tmp/lean.log"
  cat "$tmp/lean.log"
  if grep -E 'sorryAx|warning:|error:' "$tmp/lean.log"; then exit 1; fi
  test "$(grep -c 'depends on axioms:' "$tmp/lean.log")" = 5
  diff -u lean/expected.txt "$tmp/lean.log" || { echo "Check Lean version and axiom list" >&2; exit 1; }
  ;;
esac
case "${1:-quick}" in
 full|all)
  unzip -q original/PT019-FAREY-FABLE.zip -d "$tmp/f"
  unzip -q original/PT019-FAREY-OPUS-A02.zip -d "$tmp/o"
  (cd "$tmp/f/PT019-FAREY-FABLE"; sh replay.sh) > "$tmp/f.log"
  cmp "$tmp/f.log" original/original.log
  (cd "$tmp/o"; sh replay.sh) > "$tmp/o.log"
  cmp "$tmp/o.log" original/opus.log
  echo "Both seat replays match (o_attack.py excluded)"
  ;;
esac
echo "A00 replay OK"

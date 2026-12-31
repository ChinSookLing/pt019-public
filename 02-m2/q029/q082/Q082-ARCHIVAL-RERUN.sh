#!/bin/sh
# PT019-Q082 archival rerun (Hesper, sandbox): q071 + q076 hkzc/aff1/aff2, then compare with zip SHA256SUMS
set -u
echo "START $(date -u +%FT%TZ) python=$(python3 -V 2>&1) nproc=$(nproc)"
sha256sum a49/lattice.py a49/selector.py a49/poly45.py
for h in q071 q076; do
  cd $h
  if [ $h = q071 ]; then P="harness.py"; else P="q076.py"; fi
  for m in hkzc aff1; do s=$(date +%s); python3 -I $P $m > $m.rr; echo "$h $m rc=$? sec=$(( $(date +%s)-s ))"; done
  s=$(date +%s); python3 -I $P aff2 2 > aff2.rr; echo "$h aff2 rc=$? sec=$(( $(date +%s)-s ))"
  for m in hkzc aff1 aff2; do a=$(sha256sum $m.rr|cut -c1-64); b=$(grep " $m.out\$" SHA256SUMS|cut -c1-64); [ "$a" = "$b" ] && r=MATCH || r=DIFF; echo "$h/$m.out $a zip=$b $r"; done
  cd ..
done
echo "END $(date -u +%FT%TZ)"

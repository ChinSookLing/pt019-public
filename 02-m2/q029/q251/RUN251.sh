#!/bin/bash
# PT019-Q251 (Hesper A03) regeneration. CPython 3.12.16, -I, asserts on.  REPO = pt019-archive clone.
# Part 1: python3 -I k251.py REPO OUT  (twice, identical SHA).  Part 2 (Q215 audits): needs /tmp/pt019a -> REPO (read only) and
# Q215 FINAL unzipped (02-m2/q029/q199/gptc-q215-final/PT019-Q215-GPT-C-G6-R1-FINAL.zip) in a scratch copy per run.
set -e; REPO=$1; OUT=$2; Q215=$3; D=$(cd "$(dirname "$0")" && pwd)
for k in 1 2; do python3 -I $D/k251.py $REPO $OUT/run$k; (cd $OUT/run$k && sha256sum bind251.tsv cite251.tsv dpath251.tsv sum251.txt xcheck251.tsv xmax251.tsv) > $OUT/hash251_run$k.txt; done
cmp $OUT/hash251_run1.txt $OUT/hash251_run2.txt
ln -sfn $REPO /tmp/pt019a
for k in 1 2; do rm -rf $OUT/q215c$k; cp -a $Q215 $OUT/q215c$k
  (cd $OUT/q215c$k && python3 -I audit_stderr.py && python3 -I cmp211_final.py) > $OUT/q215_run$k.txt 2>&1
  (cd $OUT/q215c$k/continuation && sha256sum stderr_compare.tsv shadow_counts.tsv cmp211_core_compare.tsv cmp211_local_run1.txt cmp211_local_run2.txt) > $OUT/q215_hash_run$k.txt; done
cmp $OUT/q215_hash_run1.txt $OUT/q215_hash_run2.txt

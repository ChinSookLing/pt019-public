#!/bin/sh
# PT019-Q078-A03 CL7 loader v3 (Hesper): capability-restricted loader + all v2 regressions + v3 negatives + +-1/2 rounding.
# Python 3.12 (run here: 3.12.16), stdlib only. ALL OUTPUTS TEST. Serial run ~15 min (here run as background chunks of the
# same commands on 2 cores). Diffs the joint count lines against the Q063 separate-process logs in g3/reg/ and the v2 FB lines.
# Not rerun (no loader involved, inputs/code unchanged): scan/*.py -- their v2 logs g3/q067v2/reg/SCAN-*.out are referenced by SHA.
set -e
W=/workspace/work; Q=$W/pt019/q029; D=$Q/g3/q067v3; R=$D/reg; OLD=$Q/g3/reg; V2=$Q/g3/q067v2/reg; T=/tmp/g3
for z in Q040 Q043; do mkdir -p $T/PT019-$z-A02; (cd $T/PT019-$z-A02 && unzip -oq $Q/PT019-$z-A02.zip && sha256sum -c --quiet SHA256SUMS); done
S7=$T/PT019-Q040-A02/sample7.out; P1=$T/PT019-Q043-A02/prof1.out
cd $D
sha256sum -c --quiet SHA256SUMS && echo 'delivered SHA256SUMS OK (checked before the rerun; re-check the rerun by the asserts below)'
python3 -I -B audit.py $R/AUDIT.tsv $R/CAPS-DERIVED.json > $R/AUDIT.out   # 1. dependency audit; exits 1 unless caps == manifest
python3 -I -B joint.py AB W6 1000            > $R/J-W6-AB.out
python3 -I -B joint.py BA W6 1000            > $R/J-W6-BA.out
python3 -I -B joint.py BA KEY $S7 3 1        > $R/J-K3-BA.out
python3 -I -B joint.py AB KEY $S7 2 1        > $R/J-K2-AB.out
python3 -I -B joint.py BA KEY $S7 1 15       > $R/J-K1-BA.out
python3 -I -B joint.py AB R12 $P1 1 2000     > $R/J-R12a-AB.out
python3 -I -B joint.py BA R12 $P1 2001 3500  > $R/J-R12b-BA.out
python3 -I -B joint.py AB R12 $P1 5501 2744  > $R/J-R12c-AB.out
python3 -I -B joint.py AB F5 1000            > $R/J-F5-AB.out
: > $R/J-FB-ALL.out                                                # forced-fallback regression, all 40 Q040 sample keys
for k in $(seq 1 40); do o=AB; [ $((k % 2)) -eq 0 ] && o=BA; e=25; [ $k -eq 1 ] && e=250
  python3 -I -B joint.py $o FALLBACK $S7 $k $e | grep -v '^# [ac]' >> $R/J-FB-ALL.out; done
python3 -I -B neg.py                         > $R/NEG.out         # 65 cases: v2's 27 + v3 indirect-access / contrast cases
python3 -I -B c6probe.py $P1 600             > $R/C6PROBE.out
python3 -I -B probe.py $R/PROBE.tsv          > $R/PROBE.out
python3 -I -B alpha_max.py                   > $R/ALPHA-MAX.out
python3 -I -B halfround.py A                 > $R/HALF-A.out      # 4. +-1/2 rounding: constructed
python3 -I -B halfround.py B49 1 2000 400    > $R/HALF-B49-1.out  #    A49 pipeline search
python3 -I -B halfround.py B49 2 1000 1500   > $R/HALF-B49-2.out
python3 -I -B halfround.py B45 1 1000 40     > $R/HALF-B45-1.out  #    C45 pipeline search
python3 -I -B halfround.py B45 2 600 150     > $R/HALF-B45-2.out
python3 -I -B mkdeps.py > PT019-Q078-DEPS-v3.tsv 2> $R/DEPS.out
cd $R
grep -q 'caps == manifest: YES' AUDIT.out
grep '^T3' J-W6-AB.out | cmp - $OLD/T3.out && grep '^T3' J-W6-BA.out | cmp - $OLD/T3.out
for k in 1 2 3; do sed 's/; [0-9.]*s$//' $OLD/T2k$k.out > /tmp/q078_T2k$k; grep -h '^T2' J-K$k-*.out | cmp - /tmp/q078_T2k$k; done
grep '^T5' J-R12a-AB.out | cmp - $OLD/T5.out; grep '^T5' J-R12b-BA.out | cmp - $OLD/T5b.out; grep '^T5' J-R12c-AB.out | cmp - $OLD/T5c.out
grep '^T4' J-F5-AB.out | cmp - $OLD/T4.out
grep '^FB' J-FB-ALL.out | cmp - /dev/stdin <<X
$(grep '^FB' $V2/J-FB-ALL.out)
X
test "$(grep -c '^FB constructed' J-FB-ALL.out)" = 40
test "$(grep -c 'natural C45 sub-threshold fallbacks = 0)' J-FB-ALL.out)" = 40
test "$(grep '^FB constructed' J-FB-ALL.out | sed 's/.*forced pair-step miss on \([0-9]*\) members.*/\1/' | awk '{s+=$1} END {print s}')" = 11797
grep -q '^SUMMARY 65/65' NEG.out
cmp PROBE.tsv $Q/g3/q067/reg/PROBE.tsv && cmp ALPHA-MAX.out $Q/g3/q067/reg/ALPHA-MAX.out
grep -q 'violations 0' C6PROBE.out
grep -q 'mismatches 0; Q070 §4 baseline rows found 3/3' DEPS.out
for f in HALF-B*.out; do grep -q 'errors none' $f; if grep '^SUMMARY' $f | grep -q "FAIL"; then exit 1; fi; done
grep -q 'output DIFFERS' HALF-A.out
echo 'AUDIT caps == manifest; JOINT == SEPARATE-PROCESS COUNTS (T3,T2k1-3,T5,T5b,T5c,T4); FB lines == v2, 40 keys, 11797 forced, natural 0; NEG 65/65; C6 0 violations; DEPS 0 mismatches; PROBE/ALPHA == A03; HALF: integer check passes in both modes; RESULT TEST'

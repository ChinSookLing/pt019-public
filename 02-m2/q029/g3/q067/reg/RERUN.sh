#!/bin/sh
# PT019-Q067 CL7 loader + same-process joint regression (Hesper A03). Python 3.10+ (run here: 3.12.16), stdlib only.
# ALL OUTPUTS TEST. Total ~5 min. Diffs the joint count lines against the Q063 separate-process logs in g3/reg/.
set -e
W=/workspace/work; Q=$W/pt019/q029; D=$Q/g3/q067; R=$D/reg; OLD=$Q/g3/reg; T=/tmp/g3
for z in Q040 Q043; do mkdir -p $T/PT019-$z-A02; (cd $T/PT019-$z-A02 && unzip -oq $Q/PT019-$z-A02.zip && sha256sum -c --quiet SHA256SUMS); done
S7=$T/PT019-Q040-A02/sample7.out; P1=$T/PT019-Q043-A02/prof1.out
cd $D
python3 -I -B joint.py AB W6 1000            > $R/J-W6-AB.out     # R2 W6 centre (A49) + interleaved C45, order A49->C45
python3 -I -B joint.py BA W6 1000            > $R/J-W6-BA.out     # same, order C45->A49
python3 -I -B joint.py BA KEY $S7 3 1        > $R/J-K3-BA.out     # R2 centre + R3 sub-threshold (pair-first, C45) key 3
python3 -I -B joint.py AB KEY $S7 2 1        > $R/J-K2-AB.out
python3 -I -B joint.py BA KEY $S7 1 15       > $R/J-K1-BA.out
python3 -I -B joint.py AB R12 $P1 1 2000     > $R/J-R12a-AB.out   # R4 C45 + interleaved A49 W6 centres
python3 -I -B joint.py BA R12 $P1 2001 3500  > $R/J-R12b-BA.out
python3 -I -B joint.py AB R12 $P1 5501 2744  > $R/J-R12c-AB.out
python3 -I -B joint.py AB F5 1000            > $R/J-F5-AB.out     # R5 F5-INT with A49 + C45 loaded
python3 -I -B neg.py                         > $R/NEG.out         # 18 negative / order cases
python3 -I -B probe.py $R/PROBE.tsv          > $R/PROBE.out       # per-loop observed counts (TEST)
python3 -I -B alpha_max.py                   > $R/ALPHA-MAX.out   # F5-INT alpha tries per centre call (TEST)
cd $R
grep '^T3' J-W6-AB.out | cmp - $OLD/T3.out && grep '^T3' J-W6-BA.out | cmp - $OLD/T3.out
for k in 1 2 3; do sed 's/; [0-9.]*s$//' $OLD/T2k$k.out > /tmp/q067_T2k$k; grep -h '^T2' J-K$k-*.out | cmp - /tmp/q067_T2k$k; done
grep '^T5' J-R12a-AB.out | cmp - $OLD/T5.out; grep '^T5' J-R12b-BA.out | cmp - $OLD/T5b.out; grep '^T5' J-R12c-AB.out | cmp - $OLD/T5c.out
grep '^T4' J-F5-AB.out | cmp - $OLD/T4.out
grep -q '^SUMMARY 18/18' NEG.out
echo 'JOINT == SEPARATE-PROCESS COUNTS (T3,T2k1-3,T5,T5b,T5c,T4); NEG 18/18; RESULT TEST'
sha256sum ../cl7load.py ../joint.py ../neg.py ../probe.py ../alpha_max.py *.out PROBE.tsv RERUN.sh

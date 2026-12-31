#!/bin/sh
# PT019-Q067-A03-v2 CL7 loader v2 + same-process joint regression (Hesper). Python 3.10+ (run here: 3.12.16), stdlib only.
# ALL OUTPUTS TEST. Serial run ~12 min (here it was run in parallel chunks of the same commands). Scan logs carry wall times. Diffs the joint count lines against the Q063 separate-process logs in g3/reg/.
set -e
W=/workspace/work; Q=$W/pt019/q029; D=$Q/g3/q067v2; R=$D/reg; OLD=$Q/g3/reg; T=/tmp/g3
for z in Q040 Q043; do mkdir -p $T/PT019-$z-A02; (cd $T/PT019-$z-A02 && unzip -oq $Q/PT019-$z-A02.zip && sha256sum -c --quiet SHA256SUMS); done
S7=$T/PT019-Q040-A02/sample7.out; P1=$T/PT019-Q043-A02/prof1.out
cd $D
sha256sum -c --quiet SHA256SUMS && echo 'delivered SHA256SUMS OK (checked before the rerun; scan logs carry wall times, so re-check the rerun by the asserts below, not by SHA)'
python3 -I -B joint.py AB W6 1000            > $R/J-W6-AB.out     # R2 W6 centre (A49) + interleaved C45, order A49->C45
python3 -I -B joint.py BA W6 1000            > $R/J-W6-BA.out     # same, order C45->A49
python3 -I -B joint.py BA KEY $S7 3 1        > $R/J-K3-BA.out     # R2 centre + R3 sub-threshold chain (pair-first, C45) key 3
python3 -I -B joint.py AB KEY $S7 2 1        > $R/J-K2-AB.out
python3 -I -B joint.py BA KEY $S7 1 15       > $R/J-K1-BA.out
python3 -I -B joint.py AB R12 $P1 1 2000     > $R/J-R12a-AB.out   # R4 C45 + interleaved A49 W6 centres
python3 -I -B joint.py BA R12 $P1 2001 3500  > $R/J-R12b-BA.out
python3 -I -B joint.py AB R12 $P1 5501 2744  > $R/J-R12c-AB.out
python3 -I -B joint.py AB F5 1000            > $R/J-F5-AB.out     # R5 F5-INT with A49 + C45 loaded
: > $R/J-FB-ALL.out                                                # v2: main-chain C45 fallback, all 40 Q040 sample keys
for k in $(seq 1 40); do o=AB; [ $((k % 2)) -eq 0 ] && o=BA; e=25; [ $k -eq 1 ] && e=250   # key 1: 30,247 members
  python3 -I -B joint.py $o FALLBACK $S7 $k $e | grep -v '^# [ac]' >> $R/J-FB-ALL.out; done
python3 -I -B neg.py                         > $R/NEG.out         # 27 negative / order / data-swap cases
python3 -I -B c6probe.py $P1 600             > $R/C6PROBE.out     # c6 statement checked on real lll_pairs calls (TEST)
python3 -I -B probe.py $R/PROBE.tsv          > $R/PROBE.out       # per-loop observed counts (TEST)
python3 -I -B alpha_max.py                   > $R/ALPHA-MAX.out   # F5-INT alpha tries per centre call (TEST)
python3 -I -B scan/brute.py 6 32             > $R/SCAN-BRUTE-6-32.out   # natural pair-step misses: all primitive 6-tuples, max 6..32
python3 -I -B scan/brute.py 33 45            > $R/SCAN-BRUTE-33-45.out
python3 -I -B scan/brute.py 46 52            > $R/SCAN-BRUTE-46-52.out
python3 -I -B scan/keys.py 1 18              > $R/SCAN-KEYS-1.out       # natural pair-step misses on the 40 Q040 keys' finite domains
python3 -I -B scan/keys.py 19 30             > $R/SCAN-KEYS-19.out
python3 -I -B scan/keys.py 31 40             > $R/SCAN-KEYS-31.out
for k in 1 7 13 19 25 31; do python3 -I -B scan/nearES.py $k $((k+5)) 2 > $R/SCAN-NEAR-$k.out; done   # near-tight k*b+e probes
python3 -I -B mkdeps.py > PT019-Q067-DEPS-v2.tsv 2> $R/DEPS.out                                     # full dependency SHA list
cd $R
grep '^T3' J-W6-AB.out | cmp - $OLD/T3.out && grep '^T3' J-W6-BA.out | cmp - $OLD/T3.out
for k in 1 2 3; do sed 's/; [0-9.]*s$//' $OLD/T2k$k.out > /tmp/q067v2_T2k$k; grep -h '^T2' J-K$k-*.out | cmp - /tmp/q067v2_T2k$k; done
grep '^T5' J-R12a-AB.out | cmp - $OLD/T5.out; grep '^T5' J-R12b-BA.out | cmp - $OLD/T5b.out; grep '^T5' J-R12c-AB.out | cmp - $OLD/T5c.out
grep '^T4' J-F5-AB.out | cmp - $OLD/T4.out
grep -q '^SUMMARY 27/27' NEG.out
test "$(grep -c '^FB constructed' J-FB-ALL.out)" = 40
test "$(grep -c 'natural C45 sub-threshold fallbacks = 0)' J-FB-ALL.out)" = 40
cmp PROBE.tsv $Q/g3/q067/reg/PROBE.tsv && cmp ALPHA-MAX.out $Q/g3/q067/reg/ALPHA-MAX.out
grep -q 'mismatches 0; Q070 §4 baseline rows found 3/3' DEPS.out; grep -q 'violations 0' C6PROBE.out; if grep -h 'misses [1-9]\|pairmiss [1-9]' SCAN-*.out; then exit 1; fi
echo 'JOINT == SEPARATE-PROCESS COUNTS (T3,T2k1-3,T5,T5b,T5c,T4); NEG 27/27; FB 40 keys (natural fallbacks 0; constructed fallbacks pass); C6 0 violations; scans 0 natural pair-step misses; DEPS 0 mismatches; PROBE/ALPHA == A03; RESULT TEST'

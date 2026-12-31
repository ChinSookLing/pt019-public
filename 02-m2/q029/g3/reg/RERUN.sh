#!/bin/sh
# PT019-Q063 G3 minimal regression (Hesper A03). Python 3.10+, stdlib only. All outputs TEST.
set -e
W=/workspace/work; Q=$W/pt019/q029; T=/tmp/g3
A49=$W/pt008/close1413/a49; C45=$W/pt008/close1413/c45/reader
F5=$W/pt008/r003a/f5int/unz/PT008-TFN-F5-INT-v1.0/F5INT
(cd $A49 && sha256sum -c SHA256SUMS)              # A49 package incl. selector.py 43310791...
(cd $W/pt008/close1413/c45 && sha256sum -c SHA256SUMS)   # C45 package incl. reader/t7.py da69f104...
for z in Q037 Q040 Q043 Q045 Q049; do mkdir -p $T/PT019-$z-A02; (cd $T/PT019-$z-A02 && unzip -oq $Q/PT019-$z-A02.zip && sha256sum -c SHA256SUMS); done
# byte-identical reruns of Opus' own commands (stand-ins, not the bound versions)
(cd $T/PT019-Q049-A02 && python3 -I chain6.py edge 2 20 > $Q/g3/reg/Q049-edge-rerun.out && cmp edge.out $Q/g3/reg/Q049-edge-rerun.out)
(cd $T/PT019-Q049-A02 && python3 -I chain6.py e0 1 300 > $Q/g3/reg/Q049-e0-rerun.out && cmp e0.out $Q/g3/reg/Q049-e0-rerun.out)
(cd $T/PT019-Q040-A02 && python3 -I -S -B d4.py sample7.out 3 > $Q/g3/reg/Q040-d4-rerun.out && cmp d4.out $Q/g3/reg/Q040-d4-rerun.out)
cd $Q/g3/reg
python3 -I -B reg_a49.py $A49 T1 > T1.out                      # A49-T01 @ CL6 finite core
python3 -I -B reg_a49.py $A49 T3 1000 > T3.out                 # A49-T01 @ CL7 W6 centre
python3 -I -B reg_f5.py $F5 1000 > T4.out                      # F5-INT @ CL6 centre
python3 -I -B reg_c45.py $C45 T2 $T/PT019-Q040-A02/sample7.out 3 1 > T2k3.out
python3 -I -B reg_c45.py $C45 T2 $T/PT019-Q040-A02/sample7.out 2 1 > T2k2.out
python3 -I -B reg_c45.py $C45 T2 $T/PT019-Q040-A02/sample7.out 1 15 > T2k1.out
python3 -I -B reg_c45.py $C45 T5 $T/PT019-Q043-A02/prof1.out 1 2000 > T5.out
python3 -I -B reg_c45.py $C45 T5 $T/PT019-Q043-A02/prof1.out 2001 3500 > T5b.out
python3 -I -B reg_c45.py $C45 T5 $T/PT019-Q043-A02/prof1.out 5501 2744 > T5c.out
sha256sum *.py *.out RERUN.sh

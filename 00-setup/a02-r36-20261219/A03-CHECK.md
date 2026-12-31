# A03 check — A02 Opus R36 (Extract_N any N), 2026-12-19 18:35
zip sha b28ad58e29cc9c026b238176e1166a95731ab6a603dc54bd71f7dd5fc0c15261; SUMS 26/26 (excludes itself); lib/c16r.py = A00 iterative 56c888b0.
replay.sh x2: OK, logs identical.
A03 brute (left-endpoint enumeration a=1..D-1, D=N*lcm|U|) vs extract36.extract: default 700 cases (N=2..7, signs, repeats, internal thresholds; 121 empty) 0 mismatch, no MISS; c16n.QUICK=False 400 cases (76 empty) 0 mismatch.
(L2) checked: new ||b*_{i-1}||^2 >= old ||b*_i||^2 so new ||b*_i||^2 <= old ||b*_{i-1}||^2. (L4) (3/2)^k growth left for A00 per A02 request.
Lean v8: see lean line below.
Lean v8 TFN_R36_v8.lean: A03 compiled rc=0, 6m10s, no warnings output; sorry/axiom only in comments; new theorems scale_phase, scaleLift_iff, scaleLift.

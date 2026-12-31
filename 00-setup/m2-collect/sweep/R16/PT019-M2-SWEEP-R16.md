# PT019-M2-SWEEP-R16 · S078–S086

2026-12-12 (+08) | GPT-C → Hesper / A00 | TEST / conditional | WEB OFF | TF OPEN

## 0. Freeze and receipt

Only S078–S086 of the frozen v2 list (ZIP SHA 99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9) are reviewed. R15 was received at 77/88, P1 T53 K15 X8 M0. Its original ZIP SHA was independently checked at 268ca2168f7ec61ea8c2e08c9ab2964d54bd446e66ac8627ed4fab7fe5ffcf87. No rewrite of old R15 or any upstream ledger. R15 supply SHA 746c904a67bd8f054e0e381cc05c15af03f25d9f8caf04e6a3e53673dd8eb167; outer 56/56. Selected manifests 109/109 (including overlapping directory/ZIP/receipt checks and 2 frozen list members), no mismatch. The q253–255 bytes are covered by outer hashes only, reserved for the final two cells, no early decision. Q251 inner archive and loose original contents match. Q252 original A05 text received, not a new DeepSeek run.

Interpreter CPython 3.13.5; assertions enabled, Python stdlib, network off. Original k251.py pins 3.12.16. Original is untouched in supply. k251_local.py is a separate copy with exactly one version-guard substitution to 3.13.5; no other source or arithmetic change. All six k251 output files are byte-identical to the 3.12.16 originals in two deterministic local rebuilds. The reconstructed read-only archive tree in inputs/repo holds the exact nine pinned Python files, CP02 original ZIP recovered from nested Q173 archive (63e2779153e3ed33d9a9eaf4ae17ac6fb79bc2bb3e10ce0db2ced565eb8407e7), and both Q246 sets of five original TSVs and hash lists. No execution of whole dispatch chain.

## 1. S078 T — source-level binding table

27/27 rows (12 CL6, 6 CL7, 5 stress, 4 n/a); 49 source assertions, 11 pins (9 Python source files + CP02 ZIP + inner height table) all match. 15 CP02 path rows regenerated, including 9 relation-kernel layers and 6 rank-two endpoints excluded from the relation-kernel table. Q251 s_x, s_E, s_R and temporary-width columns are conditional derivation / TEST only. C3/UMN int_kernel entries remain separate. Q246 did not instrument CL7, D1, or stress R2 L351; these replay gaps remain.

Three textual errata independently detected in Q251-A03 §0/§3, not changes to the actual table: G1 CL6 cites C6-5/6/7 (r=3), correct r=4 rows C6-1/2/3. G1 CL7 cites C7-14/15/17, correct r=4/5 rows C7-13/14/16. G4 D1 says 4 rows, actual table has 3 (C6-4/8/12). Stress r4 S-21/S-23 are separate TEST rows, not natural chain slots. Please attach errata to original, do not overwrite original or promote any cell on this basis. See Q251_text_errata.tsv.

## 2. S079 T — entry width propagation

Use Q251 convention b=bitlen(max|u|), not silently the old log2 variable (if old b is real log2, B<=b+1 is the separate safe conversion). From CP02 bound A and Cramer, d=ceil(log2(r!*A^(r-1))), s_x<=b+d. From signed single-row IE condition in Q240 §4, ell<=s_x+ceil(log2 r), s_E<=3s_x+3ceil(log2 r)+1. Nine path substitutions independently checked against 18 natural relation-kernel binding rows, including D1 whose reduced output is not given the same s_x-based bound. CL6 offsets 166,559,457; CL7 229,892,2299,706,1852,1750. Max CL6 3b+559, CL7 3b+2299. IE raw-product bound 4b+4d+4ceil(log2 r)+3 under inherited model; reduced-state offsets for non-D1 r3/4/5 use c_R=1/3/5 under indicated exit invariants. CP02 height caps and failure/C3 assumptions retained. This resolves a conditional entry-map candidate, not all arbitrary-input transient widths or final B5/B7 repricing; prior S076 K not retrospectively changed.

## 3. S080 T — Q246 12,322 records

Two historical sets of five TSVs byte-identical; k251 rechecks all original recorded inequalities, xmax empty. Additionally independently execute the exact AST-extracted int_kernel function from pinned m2_first.py on every historical x; 12,322/12,322 input bitlen, gcd, squared norm bitlen, kernel count/orthogonality and resulting s_E match. No import-time chain side effects and no full dispatch or fresh GSO trace. Counts chain6 57, chain6b 47, chain6s 72, zr7 1440, zr8 10706. Chain 176 records (max s_x=14, s_E=13), stress 12,146 (max s_x=17, s_E=18); do not call chain maximum a universal width. Original reduced/temporary basis observations and inequalities are historical readouts, not newly traced. No extrapolation to CL7/D1.

## 4. S081 T — Q215 supplemental 3.12.16 audit receipt

Q251 §2(2)/§4 reports original R1 tree recovered by Hesper: audit_stderr and cmp211_final each twice, rc0; 36 normalized stderr comparisons all match, 40 shadow banners with zero stated failures/differences/misorders, core 4/4 match. Two stdout and two five-file hash manifests identical; all five output files equal our archived 3.13.5 continuation bytes. This turn verifies historical receipt and cross-version file equality, not a new run under 3.12.16 (unavailable locally). The full R1 tree used by Hesper and full 184 commands are not re-run; do not claim local verification of historical q211 293/293 or q132 logs 70/70 beyond Hesper receipt. The missing-tree obligation has supplemental TEST evidence for A00; 407 listsort binding remains GAP.

## 5. S082 K / S083 K / S084 K

G1: intermediate LLL integer basis width and GSO Fraction slots at rank4/5 remain without source-level all-input envelope; output LLL constraints and finite trace do not establish intermediate bounds. Correct source-row refs above. G2: rank3 nearest-integer Lagrange steps provide a conditional norm-nonincreasing integer-basis argument, but Fraction ratios/temporary products and reductions are not priced by that alone. G3: B5/B7 lll34 exit properties are a textbook conditional invariant; implementation does not assert them. Finite historical s_ok/reduced widths do not substitute a global proof. G4 missing CL7/D1 and stress L351 coverage remains explicit. Q241 G1/G2 earlier original cards absent per Hesper, not reconstructed or inferred. No extra P recommendation.

## 6. S085 T — Q252 items 1–4

Independent exact Fraction recheck of seven Q248 tables from R15 receipt (each original SHA pinned). 119 ledger rows: 114 B_d entries and five separate L_d entries (NA, explicitly outside B_d). Sum of new-old coefficients per dim matches the five B_d rows: c0 deltas 695022820452 / 365814786012 / 307227121320 / 2117928 / 947560012; c1–c4 each unchanged. Unique NEW row dim5 site410: 220*Phi_V2(50)+A(3)=945442084, not duplicated. 20 common-tail rows; each applicable C01/C02/C04/C05 counted once, C02 zero in dims4/5, C05 merged event, no CL6 D1/D2 in CL7 B_d. Six early ZR rows: all five coefficients independently match prefix + actual tail and removed HIT slots; reserve minus actual tail matches as well. No full dynamic execution or new all-domain cost proof. Q252 original items1–4 TEST confirmed. 48 Delta7 remains unchanged.

## 7. S086 K — key width reserve

Q252 item5 remains OPEN; no counterexample supplied. On the six high-rank rows, conditional 2a+1 stored width, 4a+3 comparison product envelope and proposed 2a+3 uniform Fraction operand widths agree arithmetically with angle_widths.tsv. In contrast to A05 input, angle_primitives.tsv is available from our R15 archived outputs and pinned here, but the priced rows are not a continuous operand/transient/gcd/normalization proof. Q234 width binding remains OPEN. Do not infer uniform operand reserve from storage width or a comparison bound. 407 actual sort implementation and 48 Delta7 not closed.

## 8. Reproduction and stop

Run `python3 -I -S -B verify.py /tmp/r16-a` and repeat to a new directory `/tmp/r16-b`; `diff -rq /tmp/r16-a /tmp/r16-b`. 21 deterministic outputs, both identical to result/. The local script only uses frozen copies and scratch output; actual 3.13.5, no spoofed version. One initial audit-script parsing error on the five NA L_d rows was corrected by explicitly excluding L_d; frozen inputs and mathematical outputs unchanged. See result tables, INPUT_SHA256SUMS and SHA256SUMS. S078–S086 T,T,T,T,K,K,K,T,K; cumulative 86/88 P1 T58 K19 X8 M0. S018 P remains a recommendation only, for A00 consolidated review. No ledger/color/wall update, no PROOF signature. Next R17 only S087–S088 (Q253–Q255 already included). STOP pending Tuzi Next.

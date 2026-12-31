# KEY-12 (A00 Astra) — A03 processing summary, 2026-12-27 (+08)

Title: 短整關係分流（RANK-GATE） — A00 verdict FAIL on Hesper's gate card wording (card sha256 prefix 2601d374, matches local PT019-KEY-12-GATE-card.txt 2601d374fa8e…).

- Zip upload PT019-KEY-12-A00-948ff66ae679.zip (archived as PT019-KEY-12-A00.zip) sha256 ed4e2b00cfd64dc42244cd3a1298b33e95a49deb86c7431dece9f3239abc3e96; SHA256SUMS 16/16 OK.
- Local replay ×2 (Lean 4.16.0, no Mathlib; frozen author replay.sh unchanged via hesper/replay-a03.sh): PASS manifest 16; PASS D3 15 witnesses (7 supplied scale checks); PASS nonzero triples 559,104 B=3..23; d3.tsv/bounds.tsv/run.txt cmp-identical; 5 Lean modules (Rank12, Edges12, Merge12, Child12, Bounds12) rebuilt clean, logs cmp-identical to axioms-*.txt; PASS axiom reports 29 (only propext/Classical.choice/Quot.sound). Runs 49 s each, logs identical apart from ELAPSED.
- A03 exact checks (own Python, exact ints/Fractions; hv/hv.py → hv/hv.out):
  - a) (100,110,111): complete search |z|∞≤10 → shortest nonzero relation sup-norm exactly 10 (none <10); (−10,−1,10)·W=0; t=1/222 passes D3, margin 89/444.
  - b) W=(B²,B²+B,B²+B+1), B=3..60: all primitive; complete search |z|∞≤B gives shortest sup-norm = B for every B; t=1/(2Z) passes D3, min margin 5/52 (≥1/12).
  - c) (1,2,3): short relations |z|∞<3 span rank 2; max D3 margin over all a/D, D≤200, is 0; the only (reduced) equality times are 1/4, 3/4 — no positive margin.
  - g) S3 (1,2,3,4,6) at 1/5: folded residues 1,2,2,1,1; D3 margin 1/30 (passes).
  - d–f (§3.1 height bound, §3.2 child reduction, §3.3 Fourier transfer): SKIPPED by instruction — §3 superseded by KEY-12B (same-box residue difference, no rank, no Fourier).
- Circling note (A03): FAIL lands on Hesper's gate-card wording, owned by A03. The card had the direction reversed: it put "a nonzero short relation exists" as the trigger for reduction and asked for a height bound on the rest; §1 gives, for every K,H, a primitive 4-person table with no relation shorter than B and height >H that still has a roomy safe time. The rank logic runs the other way (full short-relation rank → height bound; low rank → two free directions → merge). KEY-12 §3 sketched that corrected direction (cofactor bound + one-row reduction + Fourier return, paper only); it is now superseded by KEY-12B. Seeds kept: the 4-person counterexample family (Lean Rank12), the (1,2,3) equality guardrail (Edges12), and Child12/Merge12 one-row merge lemmas.
- Seats: none (Tuzi/Hesper scope change 19:12 — KEY-12 seat cards and Puck email skipped; review effort goes to KEY-12B).
- Status: TEST (non-author replay + A03 hand checks) of the literal FAIL; no PROOF ruling (A00/A00-R only). WHY OPEN · TF-N OPEN.

# Qwen R21 card (Fast, https://chat.qwen.ai/c/8312d7b2-23b5-4dda-b390-17c39fbbfe5c) — non-human review
Verdicts: 1 GAP, 2 GAP, 3 OK, 4 GAP, 5 OK.
Hesper reading:
- Item 1(b): wording objection only. Open intervals covering a connected closed segment must have total length strictly > segment length (positive overlap), contradiction with total ≤ L0. Argument valid. Rejected.
- Item 2: w_i = 1/(k f_i) left implicit on card (card omission). "Shift invariance" objection misreads: each row is shifted by its OWN T+ε_i = a_i/f_i, an exact multiple of its period, so left endpoints map to same-row left endpoints. Rejected; no concrete counterexample.
- Item 4: card omitted §4 fact that slow group is safe throughout [1/N, 1/(N−2)) (A00 §4 text). With that, only fast rows (speed ≥ a) can fail, step ≤ 2/(Na). Card omission; Hesper chk21 confirms t* earliest N=5..8. Rejected.
Net: no substantive GAP.

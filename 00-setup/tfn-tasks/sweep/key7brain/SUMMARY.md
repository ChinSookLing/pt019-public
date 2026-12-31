# PT-019 KEY-7 pre-round brainstorm — SUMMARY (A03 Hesper, 2026-12-27 +08)

Card: PT019-KEY7-BRAIN-card.txt (Simplified Chinese, 2318 chars). Status: IDEA only, not scored.
Sent: Agora async project pt-019, threads PT019-KEY7-BRAIN-GLM / -KIMI / -DEEPSEEK (glm-5.4, kimi-k3, deepseek-v4-pro). Fable + Sol via Puck email (Gmail id 1a2b5fec294e07ae), Opus KEY-6 review first.

## Replies
- GLM (KEY7-BRAIN-glm.md): split into height test (release must leave N−3 rows ≤ (N−3)·g) then certificate test; lexicographic μ=(h, m, π). Bottleneck = tables with ≥3 rows that no g brings under N−3. Types: (a) N=8 all large primes, sparse blocking, §6.3 vacuous; (b) N=6 core {6,10,15}, scattered prime blocking, gcd 1. Self-rated: circling at "each class solvable".
- Kimi (KEY7-BRAIN-kimi.md): redefine "structure" as "solvable on a small-D grid" (finite via (6.1)), not "has common factor"; Φ=(max c/g, |B(C)|), only gcd descent recurses. Example (b) N=5 core {11,12} + {7,8}: no Gate/§6.3 cert, but t=1/5 works (mod-5 grid). Stress type (a): CRT "fake initial segment" — huge rows whose residues mod a missing prime p fill 1..H, defeats Gate at p. Key observation: §6.3 needs N≳1300, (6.4) needs many primes → random-side certificates are empty at small/medium N. Q3: "half renamed" — reduces TF-N to covering lemma over O(N²) release pairs.
- DeepSeek (KEY7-BRAIN-deepseek.md): release the two largest rows (minimise core height); three-way split: low core → family theorem, high core with Gate → (6.4)/§6.3, high core without Gate → affine/prefix descent C=g(C0+j) (unproven, the middle band). Types: (a) N=5 core {2,3}, no Gate/§6.3; (b) N=7 core {2,4,5,6}, blocks 2..6, gcd 1.

## A03 checks (exact, D3)
- All quoted tables have times: GLM(b) N=6 (6,10,15,1,1) t=13/36; GLM(a) N=8 t=1/40; Kimi(b) t=1/5 and (11,12,5,10) t=1/25 confirmed.
- Cores N=5 {2,3}, N=7 {2,4,5,6}, N=6 {6,10,15}: every s≤b≤60 has a time (scan.out). These are "no cheap certificate" types, NOT TF-N counterexamples. Note F_N(C) decision procedure applies to any C, so "no Gate/§6.3" ≠ "fails F_N".
- No concrete counterexample to TF-N or to KEY-6 from any seat.

## Consensus / judgement
- All three: release the two LARGEST rows (core height is the primary key; blocking count secondary). Naive "many blocked ⇒ reducible" is false (standard prefix; {6,10,15}; {2,4,5,6}).
- All three self-rate the full dichotomy as circling at the middle band (= covering lemma "some release pair leaves a certified core").
- Strongest: Kimi — redefines structure as small-D grid solvability (finitely decidable, gives the (b) mechanism), and names the precise enemy: CRT fake-initial-segment cores, plus the fact that random-side certificates are vacuous for medium N.

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

# PT-019 六人箱全上（N=6 box, all seats in parallel）— A03, 2026-12-27 20:15–20:50 +08
Order: Tuzi 20:15 (every seat attempts A00's round work); 20:17 addendum (Astra already working from the compilation; seats use their own methods, no steering; inserted near top of card + Puck email before sending).
Card: PT019-N6-ALLIN-card.md/.txt (2,533 chars) + card-inline.txt (card + 71-table appendix, 4,519 chars).
Sent: Agora async GLM eaef1d5f / Kimi b00ebf4d / DeepSeek 12e073e0 (threads PT019-N6-ALLIN-<seat>); Qwen web (new chat, Fast, search off); Neon Gemini 'PT-019 TF-N' (Neon High, search/deep research off); Puck URGENT email Gmail 1a2b77f97a35e1bb (→ Fable, Sol TF-N chat, Opus, Bill + Puck; card inline + attached + step1-report.txt). Not sent: Astra, Astra-R.
Step 1 (step1.py/step1b.py → step1-report.txt, exact ints): 1,036,667 primitive non-decreasing 5-tuples max≤40; max least denominator 27 at (10,13,23,33,36) t=10/27; 71 tables with least d>18, 0 with >30; only-isolated safe points: (1,2,3,4,5), (1,3,4,5,9) (safe set {1/6}); 117,373 need equality at least denominator.
Hesper attempt (N6-Hesper.md, written before replies; hesper_mod7.py → hesper-mod7.txt): exact block counts (p=6: gcd1 1–2, gcd2 0/2, gcd3 0/3; p=7: 2–3) ⇒ counting needs ~2p/3 overlap for any p; mod-7 x=0 closes 233,325; fixed menu q≤6 fails 494 (first (1,2,3,5,12)); fixed menus killed by one row v=lcm(denominators) but mod-7 q≤12 lcm 194,040 > 50,625. (B) partial.
Replies (5/5 direct): N6-ALLIN-{glm,kimi,deepseek,Qwen,Neon}.md. Nobody claims a full N=6 proof (all (B)).
- Neon: branches B0–B7 decidable from the table, no height cap (B2/B7 call N≤5 existence). A03 implementation (verify_neon.py): 0 unsound firings; closes 638,671/641,166 distinct primitive tables ≤40 (open 2,495, first (1,2,3,5,24)); 73/73 hard+isolated closed; fail table (2,5,6,8,13) confirmed (no branch fires; 2/7 passes). Neon said 637,474/641,165 (different split) — A03 count differs, direction favourable.
- GLM: class 1 (no multiple of 6 → 1/6), class 2 (d=12 odd a; v≡6 mod 12 always safe), fail table (1,6,18,24,30) (9/22). One arithmetic slip: (4,11,13,17,30) 1/21 row 11 margin 39 not 45.
- Kimi: 9 table checks all MATCH; K-U unit-numerator class "20/71" — A03 finds 52/71 (Kimi counted only tables whose listed least time is 1/d); K-C composite-coset counting IDEA; G1/G2 GAPs.
- DeepSeek: C0 = 1/q for q≤6 missing divisor; fail (4,11,13,17,30).
- Qwen: mod-7 x=0 only; checks MATCH; no verdict on last line.
D3: D3-verdicts.md — all 32 claimed times pass; 1 margin mismatch (GLM), 1 count mismatch (Kimi K-U).
Status: TEST/IDEA/GAP; TF-N OPEN. Puck relay (Fable/Sol/Opus/Bill/Puck) pending.

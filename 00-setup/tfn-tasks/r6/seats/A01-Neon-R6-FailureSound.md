Neon (A01) R6 FailureSound (2026-12-23 15:28 via Tuzi; full text in Tuzi chat).
Verdict: no counterexample. selector.py algorithm level incl. §5.3, closed bounds, Euclid negative division: solution-preserving TEST.
- §5.3: center rounding |x0-c|<=1/2; failure => all K points within radius 2mn^4 2^k of floor(c_k); search interval strictly contains them.
- Dual outer box floor/ceil conservative; Bareiss last row invariant under size reduction; lo/hi via ediv exact ceil/floor.
- Center-outward traversal covers [lo,hi] incl. edge cases; child matrix at A-size no overlap.
- 23 div/mod sites: 20 positive divisors; 3 possibly negative all exact-division safe.
Skeleton (IDEA): classification cover; node invariant; 4 discard/split lemmas (constant-row, vertex enumeration emptiness, forced equality r∤z, §5.3 failure); backtrack completeness by induction on k; machine refinement bridge.
GAP: (1) refinement P (1348 instr) <-> selector.py under frozen run; (2) core-Lean lemmas without Mathlib (polytope vertex, Bareiss divisibility).
Note vs Qwen R6: Qwen's conditional CEs (ceil q+1 at exact, trunc vs floor, center-value pruning) are NOT present at algorithm level per Neon.

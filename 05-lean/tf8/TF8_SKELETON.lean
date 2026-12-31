/-
PT-019 TF-N · eight-person case (N = 8) · Lean skeleton v0
A03 Hesper · 2026-12-22 (+08) · Status: statements only (sorry). TEST/OPEN.
Source: R65 A00 FINAL v2 (d73cad75) §1.1 (descent), §2.1 (L0), §3 (8p fixed grid), §3.2 (assembly).
Plan (milestones):
  M1 this file: definitions + top statement + lemma statements, compiles with sorry.
  M2 `grid8Check p` (Bool) + soundness `grid8Check_sound`; run by native_decide per prime
     (adds axiom Lean.ofReduceBool — to be reported as such).
  M3 invariance lemmas (sign, permutation, unit scaling, duplicates, gcd).
  M4 prime assignment (pure arithmetic, `decide`/norm_num on the 23 primes).
  M5 descent (pigeonhole in N-2 dims + rational reconstruction).
  M6 L0 checks for N = 3..7 + strong induction assembly.
-/
import Mathlib.Data.Int.GCD
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.NormNum

namespace TFN.TF8

/-- folded residue `[x]_D = min(x mod D, D - x mod D)` (for `D > 0`). -/
def fold (x : ℤ) (D : ℕ) : ℤ := min (x % (D : ℤ)) ((D : ℤ) - x % (D : ℤ))

/-- `a/D` is a common safe time for threshold `1/N` on the speed list `v`. -/
def SafeAt (N : ℕ) (v : List ℤ) (a D : ℕ) : Prop :=
  0 < a ∧ a < D ∧ ∀ x ∈ v, (D : ℤ) ≤ (N : ℤ) * fold ((a : ℤ) * x) D

/-- `E N`: every list of at most `N-1` nonzero integer speeds has a safe time at threshold `1/N`. -/
def E (N : ℕ) : Prop :=
  ∀ v : List ℤ, v.length + 1 ≤ N → (∀ x ∈ v, x ≠ 0) → ∃ a D : ℕ, SafeAt N v a D

/-- The 23 seed primes of §3.1. -/
def seedPrimes : List ℕ :=
  [131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251]

/-- §3.1 fixed-grid proposition (target of M2): anchor-odd 7-lists avoiding `p`. -/
theorem grid8 (p : ℕ) (hp : p ∈ seedPrimes) (v : List ℤ) (hl : v.length = 7)
    (hodd : ∃ x ∈ v, x % 2 = 1 ∨ x % 2 = -1) (hnd : ∀ x ∈ v, ¬ (p : ℤ) ∣ x) :
    ∃ a : ℕ, 1 ≤ a ∧ a ≤ 4 * p ∧ ∀ x ∈ v, (p : ℤ) ≤ fold ((a : ℤ) * x) (8 * p) := by
  sorry

/-- `B_N = (N(N-1)/2)^(N-2)`. -/
def B (N : ℕ) : ℕ := (N * (N - 1) / 2) ^ (N - 2)

example : B 8 = 481890304 := by decide

/-- §1.1 prime assignment (target of M4): if every seed prime divides some speed,
    some speed exceeds `B 8`. -/
theorem prime_assignment (v : List ℕ) (hl : v.length = 7) (hpos : ∀ x ∈ v, 0 < x)
    (hall : ∀ p ∈ seedPrimes, ∃ x ∈ v, p ∣ x) : ∃ x ∈ v, B 8 < x := by
  sorry

/-- §1.1 descent (target of M5): large maximum speed reduces to fewer distinct speeds. -/
theorem descent (N : ℕ) (hN : 3 ≤ N) (hE : E (N - 1)) (v : List ℤ) (hl : v.length + 1 = N)
    (hnz : ∀ x ∈ v, x ≠ 0) (hbig : ∃ x ∈ v, (B N : ℤ) < |x|) :
    ∃ a D : ℕ, SafeAt N v a D := by
  sorry

/-- Target: the eight-person case of TF-N (and all smaller N). -/
theorem E_le_8 : ∀ N, 2 ≤ N → N ≤ 8 → E N := by
  sorry

theorem TF8 : E 8 := E_le_8 8 (by norm_num) le_rfl

end TFN.TF8

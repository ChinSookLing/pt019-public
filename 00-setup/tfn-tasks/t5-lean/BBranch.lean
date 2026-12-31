/- PT019 T5.1 B 分支正确性（单行算术）。Lean 4 core，无 Mathlib。A03 Hesper 2026-12-23。TEST -/
namespace PT019.T5B

/-- 一行：q ≤ n，q 不整除 u，则 t = 1/q 时该行余数 r = u mod q 满足 n·min(r, q−r) ≥ q。 -/
theorem row_safe (n q u : Nat) (hq : 2 ≤ q) (hqn : q ≤ n) (hnd : u % q ≠ 0) :
    q ≤ n * min (u % q) (q - u % q) := by
  have hlt : u % q < q := Nat.mod_lt _ (by omega)
  have h1 : 1 ≤ min (u % q) (q - u % q) := by
    simp only [Nat.le_min]; omega
  calc q ≤ n := hqn
    _ = n * 1 := (Nat.mul_one n).symm
    _ ≤ n * min (u % q) (q - u % q) := Nat.mul_le_mul_left n h1

/-- 全列：若 q ≤ n 不整除任何一行，则 t = 1/q 对全列安全。 -/
theorem branchB (n q : Nat) (U : List Nat) (hq : 2 ≤ q) (hqn : q ≤ n)
    (hnd : ∀ u ∈ U, u % q ≠ 0) :
    ∀ u ∈ U, q ≤ n * min (u % q) (q - u % q) :=
  fun u hu => row_safe n q u hq hqn (hnd u hu)

end PT019.T5B
#print axioms PT019.T5B.row_safe
#print axioms PT019.T5B.branchB

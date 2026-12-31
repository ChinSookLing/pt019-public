/-! PT-019 KEY-79 A03 · WG (top-row reduction) arithmetic core. Lean 4.16.0, core only. -/
namespace PT019WG

/-- fold numerator: distance of r/q to the nearest integer, times q -/
def fold (q r : Nat) : Nat := min (r % q) (q - r % q)

/-- residues of a*M and a*j are negatives mod q = M + j -/
theorem neg_res (a M j : Nat) :
    (a * M % (M + j) + a * j % (M + j)) % (M + j) = 0 := by
  rw [← Nat.add_mod, ← Nat.mul_add, Nat.mul_mod_left]

/-- equal folds: row M at a/(M+j) behaves exactly as row j -/
theorem fold_shift (a M j : Nat) (hq : 0 < M + j) :
    fold (M + j) (a * M) = fold (M + j) (a * j) := by
  unfold fold
  have h := neg_res a M j
  have h1 := Nat.mod_lt (a * M) hq
  have h2 := Nat.mod_lt (a * j) hq
  generalize a * M % (M + j) = r at *
  generalize a * j % (M + j) = s at *
  have hrs : r + s = 0 ∨ r + s = M + j := by
    rcases Nat.lt_or_ge (r + s) (M + j) with hl | hl
    · left; rw [Nat.mod_eq_of_lt hl] at h; exact h
    · right
      have : r + s - (M + j) < M + j := by omega
      have e : (r + s) % (M + j) = r + s - (M + j) := by
        rw [Nat.mod_eq_sub_mod hl, Nat.mod_eq_of_lt this]
      omega
  rcases hrs with h0 | h0 <;> omega

/-- a grid point in a wide integer-scaled interval:
    if (w - u) * q ≥ D and u ≤ w then some a has u*q ≤ a*D ≤ w*q -/
theorem grid_point (u w q D : Nat) (hD : 0 < D) (hw : D ≤ (w - u) * q) (huw : u ≤ w) :
    ∃ a, u * q ≤ a * D ∧ a * D ≤ w * q := by
  refine ⟨(u * q + D - 1) / D, ?_, ?_⟩
  · have := Nat.div_add_mod (u * q + D - 1) D
    have hm := Nat.mod_lt (u * q + D - 1) hD
    have e : (u * q + D - 1) / D * D = D * ((u * q + D - 1) / D) := Nat.mul_comm _ _
    omega
  · have := Nat.div_mul_le_self (u * q + D - 1) D
    have hw' : w * q = u * q + (w - u) * q := by
      rw [← Nat.add_mul, Nat.add_sub_cancel' huw]
    omega

/-- WG combined (integer form): if every row v of V' is safe on the whole grid
    interval [u/D, w/D] (hypothesis `safe`), the interval is wide enough for
    q = M + j, and j ∈ V', then some a/q makes all of V' ∪ {M} safe. -/
theorem wg (N M j u w D : Nat) (V : List Nat) (hj : j ∈ V) (hq : 0 < M + j) (hD : 0 < D)
    (huw : u ≤ w) (hw : D ≤ (w - u) * (M + j))
    (safe : ∀ a, u * (M + j) ≤ a * D → a * D ≤ w * (M + j) →
              ∀ v ∈ V, M + j ≤ N * fold (M + j) (a * v)) :
    ∃ a, (∀ v ∈ V, M + j ≤ N * fold (M + j) (a * v)) ∧ M + j ≤ N * fold (M + j) (a * M) := by
  obtain ⟨a, h1, h2⟩ := grid_point u w (M + j) D hD hw huw
  refine ⟨a, safe a h1 h2, ?_⟩
  rw [fold_shift a M j hq]
  exact safe a h1 h2 j hj

end PT019WG

#print axioms PT019WG.fold_shift
#print axioms PT019WG.grid_point
#print axioms PT019WG.wg

/- A00: for odd k, move the extra label by one step, adding the r=k test. -/
import D1
namespace PT019.Double2
open PT019.Double
set_option maxHeartbeats 2000000
def zMove (τ σ : Int) (k : Nat) (v : Int) (j : Nat) : Int :=
  if j < k then v * (τ + (j : Int) * σ) else v * (2 * τ + (k : Int) * σ)

theorem zMove_lt {τ σ v : Int} {k j : Nat} (h : j < k) :
    zMove τ σ k v j = v * (τ + (j : Int) * σ) := by
  unfold zMove; rw [if_pos h]

theorem zMove_ge {τ σ v : Int} {k j : Nat} (h : ¬ j < k) :
    zMove τ σ k v j = v * (2 * τ + (k : Int) * σ) := by
  unfold zMove; rw [if_neg h]

theorem zMove_diff {τ σ v : Int} {k i j : Nat} (hi : i < k) (hj : j < k) :
    zMove τ σ k v j - zMove τ σ k v i = ((j : Int) - (i : Int)) * (v * σ) := by
  rw [zMove_lt hi, zMove_lt hj, ← Int.mul_sub, show τ + (j:Int)*σ-(τ+(i:Int)*σ) = ((j:Int)-i)*σ by rw [Int.sub_mul]; omega, Int.mul_left_comm]

theorem zMove_star {τ σ v : Int} {k i : Nat} (hi : i < k) :
    zMove τ σ k v k - 2 * zMove τ σ k v i = ((k : Int) - 2 * (i : Int)) * (v * σ) := by
  rw [zMove_lt hi, zMove_ge (Nat.lt_irrefl k), ← Int.mul_left_comm v 2, ← Int.mul_sub,
      show 2*τ+(k:Int)*σ-2*(τ+(i:Int)*σ) = ((k:Int)-2*i)*σ by
        rw [Int.sub_mul _ (2*(i:Int)), Int.mul_assoc 2]; omega, Int.mul_left_comm]

/-- **D1Odd（闭版，取等合法）。** -/
theorem D1Odd {n D τ σ : Int} {k : Nat} (rows keep : List Int)
    (hkodd : k % 2 = 1) (count : rows.length ≤ k)
    (hB : ∀ v ∈ rows, ∀ r : Int, 1 ≤ r → r ≤ (k : Int) →
      Good n D (2 * D) (r * (v * σ)) ∧ (r % 2 = 1 → Good n D (3 * D) (r * (v * σ))))
    (hC : ∀ v ∈ keep, (∀ j : Nat, j < k → Good n D D (v * (τ + (j : Int) * σ))) ∧
      Good n D D (v * (2 * τ + (k : Int) * σ))) :
    (∃ j : Nat, j < k ∧ ∀ v ∈ rows ++ keep, Good n D D (v * (τ + (j : Int) * σ))) ∨
    (∀ v ∈ rows ++ keep, Good n D D (v * (2 * τ + (k : Int) * σ))) := by
  have hk : ∀ v ∈ keep, ∀ j : Nat, j ≤ k → Good n D D (zMove τ σ k v j) := by
    intro v hv j _
    by_cases hjk : j < k
    · rw [zMove_lt hjk]; exact (hC v hv).1 j hjk
    · rw [zMove_ge hjk]; exact (hC v hv).2
  have h1 : ∀ v ∈ rows, ∀ i j : Nat, i < k → j < k → i ≠ j →
      Good n D (2 * D) (zMove τ σ k v j - zMove τ σ k v i) := by
    intro v hv i j hi hj hij
    rw [zMove_diff hi hj]
    by_cases hl : (j : Int) - (i : Int) < 0
    · have h0 := (hB v hv ((i : Int) - (j : Int)) (by omega) (by omega)).1
      have e : ((j : Int) - (i : Int)) * (v * σ) = -(((i : Int) - (j : Int)) * (v * σ)) := by
        rw [← Int.neg_mul]; congr 1; omega
      rw [e]; exact good_neg h0
    · exact (hB v hv ((j : Int) - (i : Int)) (by omega) (by omega)).1
  have h2 : ∀ v ∈ rows, ∀ i : Nat, i < k →
      Good n D (3 * D) (zMove τ σ k v k - 2 * zMove τ σ k v i) := by
    intro v hv i hi
    rw [zMove_star hi]
    by_cases hpos : 1 ≤ (k : Int) - 2 * (i : Int)
    · exact (hB v hv _ hpos (by omega)).2 (by omega)
    · have h0 := (hB v hv (2 * (i : Int) - (k : Int)) (by omega) (by omega)).2 (by omega)
      have e : ((k : Int) - 2 * (i : Int)) * (v * σ) =
          -((2 * (i : Int) - (k : Int)) * (v * σ)) := by
        rw [← Int.neg_mul]; congr 1; omega
      rw [e]; exact good_neg h0
  obtain ⟨j, hj, h⟩ := escape (n := n) (D := D) rows keep (zMove τ σ k) k count hk h1 h2
  by_cases hjk : j < k
  · left
    refine ⟨j, hjk, fun v hv => ?_⟩
    have := h v hv
    rwa [zMove_lt hjk] at this
  · right
    intro v hv
    have := h v hv
    rwa [zMove_ge hjk] at this

/-- **D1OddS（严格版）。** 被挡指折距 ≤ 1/N；结论是严格安全。 -/
theorem D1OddS {n D τ σ : Int} {k : Nat} (rows keep : List Int)
    (hkodd : k % 2 = 1) (count : rows.length ≤ k)
    (hB : ∀ v ∈ rows, ∀ r : Int, 1 ≤ r → r ≤ (k : Int) →
      SGood n D (2 * D) (r * (v * σ)) ∧ (r % 2 = 1 → SGood n D (3 * D) (r * (v * σ))))
    (hC : ∀ v ∈ keep, (∀ j : Nat, j < k → SGood n D D (v * (τ + (j : Int) * σ))) ∧
      SGood n D D (v * (2 * τ + (k : Int) * σ))) :
    (∃ j : Nat, j < k ∧ ∀ v ∈ rows ++ keep, SGood n D D (v * (τ + (j : Int) * σ))) ∨
    (∀ v ∈ rows ++ keep, SGood n D D (v * (2 * τ + (k : Int) * σ))) := by
  have hk : ∀ v ∈ keep, ∀ j : Nat, j ≤ k → SGood n D D (zMove τ σ k v j) := by
    intro v hv j _
    by_cases hjk : j < k
    · rw [zMove_lt hjk]; exact (hC v hv).1 j hjk
    · rw [zMove_ge hjk]; exact (hC v hv).2
  have h1 : ∀ v ∈ rows, ∀ i j : Nat, i < k → j < k → i ≠ j →
      SGood n D (2 * D) (zMove τ σ k v j - zMove τ σ k v i) := by
    intro v hv i j hi hj hij
    rw [zMove_diff hi hj]
    by_cases hl : (j : Int) - (i : Int) < 0
    · have h0 := (hB v hv ((i : Int) - (j : Int)) (by omega) (by omega)).1
      have e : ((j : Int) - (i : Int)) * (v * σ) = -(((i : Int) - (j : Int)) * (v * σ)) := by
        rw [← Int.neg_mul]; congr 1; omega
      rw [e]; exact sgood_neg h0
    · exact (hB v hv ((j : Int) - (i : Int)) (by omega) (by omega)).1
  have h2 : ∀ v ∈ rows, ∀ i : Nat, i < k →
      SGood n D (3 * D) (zMove τ σ k v k - 2 * zMove τ σ k v i) := by
    intro v hv i hi
    rw [zMove_star hi]
    by_cases hpos : 1 ≤ (k : Int) - 2 * (i : Int)
    · exact (hB v hv _ hpos (by omega)).2 (by omega)
    · have h0 := (hB v hv (2 * (i : Int) - (k : Int)) (by omega) (by omega)).2 (by omega)
      have e : ((k : Int) - 2 * (i : Int)) * (v * σ) =
          -((2 * (i : Int) - (k : Int)) * (v * σ)) := by
        rw [← Int.neg_mul]; congr 1; omega
      rw [e]; exact sgood_neg h0
  obtain ⟨j, hj, h⟩ := escapeS (n := n) (D := D) rows keep (zMove τ σ k) k count hk h1 h2
  by_cases hjk : j < k
  · left
    refine ⟨j, hjk, fun v hv => ?_⟩
    have := h v hv
    rwa [zMove_lt hjk] at this
  · right
    intro v hv
    have := h v hv
    rwa [zMove_ge hjk] at this



#print axioms D1Odd
#print axioms D1OddS
end PT019.Double2

/- Core translation of A02 DOUBLE, D1/D1S statement text preserved. -/
import Double

namespace PT019.Double2
open PT019.Double

set_option maxHeartbeats 2000000

/-! ## 0 小工具 -/

theorem good_neg {n D w x : Int} (h : Good n D w x) : Good n D w (-x) := by
  intro a
  have e : n * (-x - D * a) = -(n * (x - D * (-a))) := by
    rw [Int.mul_neg, show -x - D*a = -(x- -(D*a)) by omega, Int.mul_neg]
  rcases h (-a) with h1 | h1
  · right; rw [e]; omega
  · left; rw [e]; omega

/-- 严格安全：N‖x/D‖ > w/D。 -/
def SGood (n D w x : Int) : Prop :=
  ∀ a : Int, w < n * (x - D * a) ∨ n * (x - D * a) < -w

/-- 闭遮挡：N‖x/D‖ ≤ 1。 -/
def HitC (n D x : Int) : Prop :=
  ∃ a : Int, -D ≤ n * (x - D * a) ∧ n * (x - D * a) ≤ D

theorem sgood_neg {n D w x : Int} (h : SGood n D w x) : SGood n D w (-x) := by
  intro a
  have e : n * (-x - D * a) = -(n * (x - D * (-a))) := by
    rw [Int.mul_neg, show -x - D*a = -(x- -(D*a)) by omega, Int.mul_neg]
  rcases h (-a) with h1 | h1
  · right; rw [e]; omega
  · left; rw [e]; omega

theorem readS {n D x : Int} (h : ¬ HitC n D x) : SGood n D D x := by
  intro a
  have hh : ¬ (-D ≤ n*(x-D*a) ∧ n*(x-D*a) ≤ D) := fun h1 => h ⟨a,h1⟩
  omega

theorem singleS {n D x y : Int} (a : HitC n D x) (b : HitC n D y)
    (h : SGood n D (2 * D) (y - x)) : False := by
  obtain ⟨i, hi1, hi2⟩ := a
  obtain ⟨j, hj1, hj2⟩ := b
  have e : n * (y - x - D * (j - i)) = n * (y - D * j) - n * (x - D * i) := by
    rw [Int.mul_sub D j i, show y-x-(D*j-D*i) = y-D*j-(x-D*i) by omega, Int.mul_sub n]
  rcases h (j - i) with q | q <;> rw [e] at q <;> omega

theorem doubleS {n D x y : Int} (a : HitC n D x) (b : HitC n D y)
    (h : SGood n D (3 * D) (y - 2 * x)) : False := by
  obtain ⟨i, hi1, hi2⟩ := a
  obtain ⟨j, hj1, hj2⟩ := b
  have e : n * (y - 2 * x - D * (j - 2 * i)) = n * (y - D * j) - 2 * (n * (x - D * i)) := by
    rw [Int.mul_sub D j _, Int.mul_left_comm D 2 i,
      show y-2*x-(D*j-2*(D*i)) = y-D*j-2*(x-D*i) by omega,
      Int.mul_sub n, Int.mul_left_comm n 2 _]
  rcases h (j - 2 * i) with q | q <;> rw [e] at q <;> omega

theorem escapeS {n D : Int} (rows keep : List Int) (z : Int → Nat → Int)
    (k : Nat) (count : rows.length ≤ k)
    (hk : ∀ v ∈ keep, ∀ j : Nat, j ≤ k → SGood n D D (z v j))
    (h1 : ∀ v ∈ rows, ∀ i j : Nat, i < k → j < k → i ≠ j →
      SGood n D (2 * D) (z v j - z v i))
    (h2 : ∀ v ∈ rows, ∀ i : Nat, i < k →
      SGood n D (3 * D) (z v k - 2 * z v i)) :
    ∃ j : Nat, j ≤ k ∧ ∀ v ∈ rows ++ keep, SGood n D D (z v j) := by
  have step : ∀ v ∈ rows, ∀ i ∈ List.range (k + 1), ∀ j ∈ List.range (k + 1),
      HitC n D (z v i) → HitC n D (z v j) → i = j := by
    intro v hv i hi j hj a b
    have l := List.mem_range.mp hi
    have r := List.mem_range.mp hj
    by_cases p : i = j
    · exact p
    by_cases e : j = k
    · subst j
      exact False.elim (doubleS a b (h2 v hv i (by omega)))
    by_cases f : i = k
    · subst i
      exact False.elim (doubleS b a (h2 v hv j (by omega)))
    exact False.elim (singleS a b (h1 v hv i j (by omega) (by omega) p))
  obtain ⟨j, hj, h⟩ := pick rows (List.range (k + 1)) (fun v i => HitC n D (z v i))
    (List.nodup_range _) (by simpa only [List.length_range] using Nat.lt_succ_of_le count) step
  have hj' : j ≤ k := Nat.le_of_lt_succ (List.mem_range.mp hj)
  refine ⟨j, hj', ?_⟩
  intro v hv
  rcases List.mem_append.mp hv with b | b
  · exact readS (h v b)
  · exact hk v b j hj'

/-! ## 1 D1 -/

/-- 相位分子：j < k 是前排 T_j，j = k 是新增的 T_*。 -/
def zD1 (τ σ : Int) (k : Nat) (v : Int) (j : Nat) : Int :=
  if j < k then v * (τ + (j : Int) * σ) else v * (2 * τ + ((k : Int) - 1) * σ)

theorem zD1_lt {τ σ v : Int} {k j : Nat} (h : j < k) :
    zD1 τ σ k v j = v * (τ + (j : Int) * σ) := by
  unfold zD1; rw [if_pos h]

theorem zD1_ge {τ σ v : Int} {k j : Nat} (h : ¬ j < k) :
    zD1 τ σ k v j = v * (2 * τ + ((k : Int) - 1) * σ) := by
  unfold zD1; rw [if_neg h]

theorem zD1_diff {τ σ v : Int} {k i j : Nat} (hi : i < k) (hj : j < k) :
    zD1 τ σ k v j - zD1 τ σ k v i = ((j : Int) - (i : Int)) * (v * σ) := by
  rw [zD1_lt hi, zD1_lt hj, ← Int.mul_sub, show τ + (j:Int)*σ-(τ+(i:Int)*σ) = ((j:Int)-i)*σ by rw [Int.sub_mul]; omega, Int.mul_left_comm]

theorem zD1_star {τ σ v : Int} {k i : Nat} (hi : i < k) :
    zD1 τ σ k v k - 2 * zD1 τ σ k v i = ((k : Int) - 1 - 2 * (i : Int)) * (v * σ) := by
  rw [zD1_lt hi, zD1_ge (Nat.lt_irrefl k), ← Int.mul_left_comm v 2, ← Int.mul_sub,
      show 2*τ+((k:Int)-1)*σ-2*(τ+(i:Int)*σ) = ((k:Int)-1-2*i)*σ by
        rw [Int.sub_mul _ (2*(i:Int)), Int.mul_assoc 2]; omega, Int.mul_left_comm]

/-- **D1（闭版，取等合法）。** -/
theorem D1 {n D τ σ : Int} {k : Nat} (rows keep : List Int)
    (hkeven : k % 2 = 0) (count : rows.length ≤ k)
    (hB : ∀ v ∈ rows, ∀ r : Int, 1 ≤ r → r < (k : Int) →
      Good n D (2 * D) (r * (v * σ)) ∧ (r % 2 = 1 → Good n D (3 * D) (r * (v * σ))))
    (hC : ∀ v ∈ keep, (∀ j : Nat, j < k → Good n D D (v * (τ + (j : Int) * σ))) ∧
      Good n D D (v * (2 * τ + ((k : Int) - 1) * σ))) :
    (∃ j : Nat, j < k ∧ ∀ v ∈ rows ++ keep, Good n D D (v * (τ + (j : Int) * σ))) ∨
    (∀ v ∈ rows ++ keep, Good n D D (v * (2 * τ + ((k : Int) - 1) * σ))) := by
  have hk : ∀ v ∈ keep, ∀ j : Nat, j ≤ k → Good n D D (zD1 τ σ k v j) := by
    intro v hv j _
    by_cases hjk : j < k
    · rw [zD1_lt hjk]; exact (hC v hv).1 j hjk
    · rw [zD1_ge hjk]; exact (hC v hv).2
  have h1 : ∀ v ∈ rows, ∀ i j : Nat, i < k → j < k → i ≠ j →
      Good n D (2 * D) (zD1 τ σ k v j - zD1 τ σ k v i) := by
    intro v hv i j hi hj hij
    rw [zD1_diff hi hj]
    by_cases hl : (j : Int) - (i : Int) < 0
    · have h0 := (hB v hv ((i : Int) - (j : Int)) (by omega) (by omega)).1
      have e : ((j : Int) - (i : Int)) * (v * σ) = -(((i : Int) - (j : Int)) * (v * σ)) := by
        rw [← Int.neg_mul]; congr 1; omega
      rw [e]; exact good_neg h0
    · exact (hB v hv ((j : Int) - (i : Int)) (by omega) (by omega)).1
  have h2 : ∀ v ∈ rows, ∀ i : Nat, i < k →
      Good n D (3 * D) (zD1 τ σ k v k - 2 * zD1 τ σ k v i) := by
    intro v hv i hi
    rw [zD1_star hi]
    by_cases hpos : 1 ≤ (k : Int) - 1 - 2 * (i : Int)
    · exact (hB v hv _ hpos (by omega)).2 (by omega)
    · have h0 := (hB v hv (2 * (i : Int) + 1 - (k : Int)) (by omega) (by omega)).2 (by omega)
      have e : ((k : Int) - 1 - 2 * (i : Int)) * (v * σ) =
          -((2 * (i : Int) + 1 - (k : Int)) * (v * σ)) := by
        rw [← Int.neg_mul]; congr 1; omega
      rw [e]; exact good_neg h0
  obtain ⟨j, hj, h⟩ := escape (n := n) (D := D) rows keep (zD1 τ σ k) k count hk h1 h2
  by_cases hjk : j < k
  · left
    refine ⟨j, hjk, fun v hv => ?_⟩
    have := h v hv
    rwa [zD1_lt hjk] at this
  · right
    intro v hv
    have := h v hv
    rwa [zD1_ge hjk] at this

/-- **D1S（严格版）。** 被挡指折距 ≤ 1/N；结论是严格安全。 -/
theorem D1S {n D τ σ : Int} {k : Nat} (rows keep : List Int)
    (hkeven : k % 2 = 0) (count : rows.length ≤ k)
    (hB : ∀ v ∈ rows, ∀ r : Int, 1 ≤ r → r < (k : Int) →
      SGood n D (2 * D) (r * (v * σ)) ∧ (r % 2 = 1 → SGood n D (3 * D) (r * (v * σ))))
    (hC : ∀ v ∈ keep, (∀ j : Nat, j < k → SGood n D D (v * (τ + (j : Int) * σ))) ∧
      SGood n D D (v * (2 * τ + ((k : Int) - 1) * σ))) :
    (∃ j : Nat, j < k ∧ ∀ v ∈ rows ++ keep, SGood n D D (v * (τ + (j : Int) * σ))) ∨
    (∀ v ∈ rows ++ keep, SGood n D D (v * (2 * τ + ((k : Int) - 1) * σ))) := by
  have hk : ∀ v ∈ keep, ∀ j : Nat, j ≤ k → SGood n D D (zD1 τ σ k v j) := by
    intro v hv j _
    by_cases hjk : j < k
    · rw [zD1_lt hjk]; exact (hC v hv).1 j hjk
    · rw [zD1_ge hjk]; exact (hC v hv).2
  have h1 : ∀ v ∈ rows, ∀ i j : Nat, i < k → j < k → i ≠ j →
      SGood n D (2 * D) (zD1 τ σ k v j - zD1 τ σ k v i) := by
    intro v hv i j hi hj hij
    rw [zD1_diff hi hj]
    by_cases hl : (j : Int) - (i : Int) < 0
    · have h0 := (hB v hv ((i : Int) - (j : Int)) (by omega) (by omega)).1
      have e : ((j : Int) - (i : Int)) * (v * σ) = -(((i : Int) - (j : Int)) * (v * σ)) := by
        rw [← Int.neg_mul]; congr 1; omega
      rw [e]; exact sgood_neg h0
    · exact (hB v hv ((j : Int) - (i : Int)) (by omega) (by omega)).1
  have h2 : ∀ v ∈ rows, ∀ i : Nat, i < k →
      SGood n D (3 * D) (zD1 τ σ k v k - 2 * zD1 τ σ k v i) := by
    intro v hv i hi
    rw [zD1_star hi]
    by_cases hpos : 1 ≤ (k : Int) - 1 - 2 * (i : Int)
    · exact (hB v hv _ hpos (by omega)).2 (by omega)
    · have h0 := (hB v hv (2 * (i : Int) + 1 - (k : Int)) (by omega) (by omega)).2 (by omega)
      have e : ((k : Int) - 1 - 2 * (i : Int)) * (v * σ) =
          -((2 * (i : Int) + 1 - (k : Int)) * (v * σ)) := by
        rw [← Int.neg_mul]; congr 1; omega
      rw [e]; exact sgood_neg h0
  obtain ⟨j, hj, h⟩ := escapeS (n := n) (D := D) rows keep (zD1 τ σ k) k count hk h1 h2
  by_cases hjk : j < k
  · left
    refine ⟨j, hjk, fun v hv => ?_⟩
    have := h v hv
    rwa [zD1_lt hjk] at this
  · right
    intro v hv
    have := h v hv
    rwa [zD1_ge hjk] at this


#print axioms D1
#print axioms D1S
end PT019.Double2

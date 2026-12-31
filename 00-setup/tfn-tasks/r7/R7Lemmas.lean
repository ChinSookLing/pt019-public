namespace PT019R7

/-- 行向量与坐标向量用函数表示，dot 只看前 d 个坐标。 -/
def dot (r z : Nat → Int) : Nat → Int
  | 0 => 0
  | d + 1 => dot r z d + r d * z d

/-- 单点更新。 -/
def upd (f : Nat → Int) (j : Nat) (a : Int) : Nat → Int := fun i => if i = j then a else f i

theorem dot_upd_left (r z : Nat → Int) (j : Nat) (a : Int) :
    ∀ d, j < d → dot (upd r j a) z d = dot r z d + (a - r j) * z j := by
  intro d
  induction d with
  | zero => intro h; omega
  | succ d ih =>
    intro h
    simp only [dot]
    by_cases hj : j = d
    · subst hj
      have e : dot (upd r j a) z j = dot r z j := by
        clear ih h
        have : ∀ m, m ≤ j → dot (upd r j a) z m = dot r z m := by
          intro m; induction m with
          | zero => intro _; rfl
          | succ m ihm => intro hm; simp only [dot, upd]; rw [ihm (by omega)]; simp [show m ≠ j by omega]
        exact this j (Nat.le_refl _)
      rw [e]; simp only [upd, ite_true]; rw [Int.sub_mul]; omega
    · rw [ih (by omega)]; simp only [upd, show d ≠ j from fun e => hj e.symm, ite_false]; omega

theorem dot_upd_right (r z : Nat → Int) (j : Nat) (a : Int) :
    ∀ d, j < d → dot r (upd z j a) d = dot r z d + r j * (a - z j) := by
  intro d
  induction d with
  | zero => intro h; omega
  | succ d ih =>
    intro h
    simp only [dot]
    by_cases hj : j = d
    · subst hj
      have e : dot r (upd z j a) j = dot r z j := by
        clear ih h
        have : ∀ m, m ≤ j → dot r (upd z j a) m = dot r z m := by
          intro m; induction m with
          | zero => intro _; rfl
          | succ m ihm => intro hm; simp only [dot, upd]; rw [ihm (by omega)]; simp [show m ≠ j by omega]
        exact this j (Nat.le_refl _)
      rw [e]; simp only [upd, ite_true]; rw [Int.mul_sub]; omega
    · rw [ih (by omega)]; simp only [upd, show d ≠ j from fun e => hj e.symm, ite_false]; omega

/-- L1 列加减保解：列 j 减去 q 倍列 k（B' = B·E，E = I − q·e_k e_jᵀ），
    等价于坐标 k 减去 q·z_j（即 z' = E·z）。 -/
theorem L1_colop (c : Int) (r z : Nat → Int) (j k d : Nat) (q : Int)
    (hj : j < d) (hk : k < d) (_hjk : j ≠ k) :
    c + dot (upd r j (r j - q * r k)) z d = c + dot r (upd z k (z k - q * z j)) d := by
  rw [dot_upd_left r z j _ d hj, dot_upd_right r z k _ d hk]
  have h1 : r j - q * r k - r j = -(q * r k) := by omega
  have h2 : z k - q * z j - z k = -(q * z j) := by omega
  rw [h1, h2, Int.neg_mul, Int.mul_neg, Int.mul_comm q (r k), Int.mul_assoc]

/-- L2 列交换保解：交换列 j、k，同时交换坐标 j、k，行值不变。 -/
theorem L2_swap (c : Int) (r z : Nat → Int) (j k d : Nat)
    (hj : j < d) (hk : k < d) (hjk : j ≠ k) :
    c + dot (upd (upd r j (r k)) k (r j)) (upd (upd z j (z k)) k (z j)) d = c + dot r z d := by
  rw [dot_upd_left _ _ k _ d hk, dot_upd_right _ _ k _ d hk,
      dot_upd_left _ _ j _ d hj, dot_upd_right _ _ j _ d hj]
  simp only [upd, ite_true, show k ≠ j from fun e => hjk e.symm]
  simp only [ite_false]
  rw [Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.sub_mul]
  omega

/-- L3 固定末坐标：c + B·(y,k) = (c + k·b) + B₋·y（末坐标 d 固定为 k）。 -/
theorem L3_fix (c : Int) (r y : Nat → Int) (d : Nat) (k : Int) (hy : y d = k) :
    c + dot r y (d + 1) = (c + k * r d) + dot r y d := by
  simp only [dot]; rw [hy, Int.mul_comm k]; omega

/-- L4 闭区间验收：逐行 Bool 检查全真 ⇒ 每行 0 ≤ val ≤ U。 -/
theorem L4_check (rows : List (Int × Int))
    (h : rows.all (fun p => decide (0 ≤ p.1) && decide (p.1 ≤ p.2)) = true) :
    ∀ p ∈ rows, 0 ≤ p.1 ∧ p.1 ≤ p.2 := by
  intro p hp
  have := List.all_eq_true.mp h p hp
  simp only [Bool.and_eq_true, decide_eq_true_eq] at this
  exact this

/-- L5 欧氏取整：H>0 时 z=(2s+H)/(2H) 满足 2H·z ≤ 2s+H < 2H·(z+1)。 -/
theorem L5_round (s H : Int) (hH : 0 < H) :
    2 * H * ((2 * s + H) / (2 * H)) ≤ 2 * s + H ∧
    2 * s + H < 2 * H * ((2 * s + H) / (2 * H) + 1) := by
  have h2 : 0 < 2 * H := by omega
  have e := Int.ediv_add_emod (2 * s + H) (2 * H)
  have l := Int.emod_nonneg (2 * s + H) (Int.ne_of_gt h2)
  have u := Int.emod_lt_of_pos (2 * s + H) h2
  constructor
  · omega
  · rw [Int.mul_add, Int.mul_one]; omega

end PT019R7

#print axioms PT019R7.L1_colop
#print axioms PT019R7.L2_swap
#print axioms PT019R7.L3_fix
#print axioms PT019R7.L4_check
#print axioms PT019R7.L5_round

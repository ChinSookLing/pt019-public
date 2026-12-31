/-
PT-019 · DOUBLE · A02 Opus · Double2.lean（A03 Hesper DOUBLE Lean 卡，D1 与 D2）
  依赖：Double.lean（A00 原件，逐字节未动：pick、Good、Hit、read、single、doubleHit、escape）。
  D1（§1 从时间公式到 escape 的前提）
    固定公分母 D：t = τ/D，s = σ/D。前排 T_j = t + js（j < k），新增 T_* = 2t + (k−1)s。
    `D1`  闭版：B 行满足 (1)（N‖rvs‖ ≥ 2，r 奇时 ≥ 3，1 ≤ r < k），C 行在 k+1 格闭安全，k 偶
          ⇒ 某一格对全列闭安全（取等合法）。
    `D1S` 严格版：所有不等式严格（被挡 = 折距 ≤ 1/N）。
  D2（§4 跨层计数）q = p^a，u = μ/E，标签 T_{r,j} = (p^r u + j)/q（r ≤ e，j < q，r = 0 或 p ∤ j）。
    `same`      (i)  同层两格都挡 ⇒ q ∣ v(j′ − j)；只需 2q ≤ N（卡上写 2q < N，更弱也够）。
    `row_count` (i)+(ii) 一行挡住的标签数 ≤ gcd(v, q)。
    `cross`     (ii) 跨层各挡一格 ⇒ q ∣ v（与 q ∤ v 矛盾）。
    `card_S`、`phi_pp`  标签数 = q + e·φ(q) = q + e(q − q/p) = H。
    `D2`        (iii) R = Σ_{v∈B} gcd(v, q) < H ⇒ 有标签对全列闭安全。
                “较小子题给出 u”写成显式前提 hC：C 行 v = q·w₀，且每层 r ≤ e 有 N‖p^r w₀ u‖ ≥ 1。
2026-12-24 (+08) · 未编译，请 A03 编译。无 sorry、无自设公理、无 native_decide。
-/
import Double
import Mathlib.Data.Nat.Totient
import Mathlib.Data.Int.GCD
import Mathlib.Data.Int.ModEq
import Mathlib.Data.Nat.Prime.Int
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.RingTheory.Int.Basic
import Mathlib.Data.Int.Interval
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace PT019.Double2
open PT019.Double

set_option maxHeartbeats 2000000

/-! ## 0 小工具 -/

theorem good_neg {n D w x : Int} (h : Good n D w x) : Good n D w (-x) := by
  intro a
  have e : n * (-x - D * a) = -(n * (x - D * (-a))) := by ring
  rcases h (-a) with h1 | h1
  · right; rw [e]; linarith
  · left; rw [e]; linarith

/-- 严格安全：N‖x/D‖ > w/D。 -/
def SGood (n D w x : Int) : Prop :=
  ∀ a : Int, w < n * (x - D * a) ∨ n * (x - D * a) < -w

/-- 闭遮挡：N‖x/D‖ ≤ 1。 -/
def HitC (n D x : Int) : Prop :=
  ∃ a : Int, -D ≤ n * (x - D * a) ∧ n * (x - D * a) ≤ D

theorem sgood_neg {n D w x : Int} (h : SGood n D w x) : SGood n D w (-x) := by
  intro a
  have e : n * (-x - D * a) = -(n * (x - D * (-a))) := by ring
  rcases h (-a) with h1 | h1
  · right; rw [e]; linarith
  · left; rw [e]; linarith

theorem readS {n D x : Int} (h : ¬ HitC n D x) : SGood n D D x := by
  intro a
  by_contra hc
  push_neg at hc
  exact h ⟨a, by linarith [hc.2], hc.1⟩

theorem singleS {n D x y : Int} (a : HitC n D x) (b : HitC n D y)
    (h : SGood n D (2 * D) (y - x)) : False := by
  obtain ⟨i, hi1, hi2⟩ := a
  obtain ⟨j, hj1, hj2⟩ := b
  have e : n * (y - x - D * (j - i)) = n * (y - D * j) - n * (x - D * i) := by ring
  rcases h (j - i) with q | q <;> rw [e] at q <;> linarith

theorem doubleS {n D x y : Int} (a : HitC n D x) (b : HitC n D y)
    (h : SGood n D (3 * D) (y - 2 * x)) : False := by
  obtain ⟨i, hi1, hi2⟩ := a
  obtain ⟨j, hj1, hj2⟩ := b
  have e : n * (y - 2 * x - D * (j - 2 * i)) = n * (y - D * j) - 2 * (n * (x - D * i)) := by ring
  rcases h (j - 2 * i) with q | q <;> rw [e] at q <;> linarith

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
  rw [zD1_lt hi, zD1_lt hj]; ring

theorem zD1_star {τ σ v : Int} {k i : Nat} (hi : i < k) :
    zD1 τ σ k v k - 2 * zD1 τ σ k v i = ((k : Int) - 1 - 2 * (i : Int)) * (v * σ) := by
  rw [zD1_lt hi, zD1_ge (lt_irrefl k)]; ring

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
      have e : ((j : Int) - (i : Int)) * (v * σ) = -(((i : Int) - (j : Int)) * (v * σ)) := by ring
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
          -((2 * (i : Int) + 1 - (k : Int)) * (v * σ)) := by ring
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
      have e : ((j : Int) - (i : Int)) * (v * σ) = -(((i : Int) - (j : Int)) * (v * σ)) := by ring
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
          -((2 * (i : Int) + 1 - (k : Int)) * (v * σ)) := by ring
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

/-! ## 2 D2 -/

/-- 层 r ≥ 1 用的分子 j：0 ≤ j < q 且 p ∤ j。 -/
def U (p q : ℕ) : Finset ℕ := (Finset.range q).filter (fun j => ¬ p ∣ j)

/-- 全部标签 (r, j)：r = 0 时 j < q 任意；1 ≤ r ≤ e 时 j ∈ U。 -/
def S (p q e : ℕ) : Finset (ℕ × ℕ) :=
  (Finset.range q).image (Prod.mk 0) ∪ (Finset.Icc 1 e) ×ˢ U p q

/-- 标签 (r, j) 处、行 v 的相位分子；公分母 q·E（u = μ/E）。 -/
def ph (p : ℕ) (μ E v : Int) (l : ℕ × ℕ) : Int :=
  v * ((p : Int) ^ l.1 * μ + (l.2 : Int) * E)

theorem mem_S {p q e : ℕ} {l : ℕ × ℕ} (h : l ∈ S p q e) :
    l.1 ≤ e ∧ l.2 < q ∧ (1 ≤ l.1 → ¬ p ∣ l.2) := by
  unfold S at h
  rcases Finset.mem_union.mp h with h | h
  · obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp h
    exact ⟨Nat.zero_le _, Finset.mem_range.mp hj, fun h1 => by simp at h1⟩
  · obtain ⟨h1, h2⟩ := Finset.mem_product.mp h
    obtain ⟨_, h4⟩ := Finset.mem_Icc.mp h1
    unfold U at h2
    obtain ⟨h5, h6⟩ := Finset.mem_filter.mp h2
    exact ⟨h4, Finset.mem_range.mp h5, fun _ => h6⟩

theorem U_card {p a : ℕ} (hp : p.Prime) (ha : 1 ≤ a) :
    (U p (p ^ a)).card = Nat.totient (p ^ a) := by
  rw [Nat.totient_eq_card_coprime]
  unfold U
  exact congrArg Finset.card (Finset.filter_congr (fun j _ => by
    rw [Nat.coprime_pow_left_iff (by omega) p j, hp.coprime_iff_not_dvd]))

theorem card_S {p a e : ℕ} (hp : p.Prime) (ha : 1 ≤ a) :
    (S p (p ^ a) e).card = p ^ a + e * Nat.totient (p ^ a) := by
  unfold S
  have hdisj : (Finset.range (p ^ a)).image (Prod.mk 0) ∩ (Finset.Icc 1 e) ×ˢ U p (p ^ a) = ∅ := by
    apply Finset.eq_empty_of_forall_not_mem
    intro l hl
    obtain ⟨hA, hB⟩ := Finset.mem_inter.mp hl
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hA
    have h1 := (Finset.mem_Icc.mp (Finset.mem_product.mp hB).1).1
    simp at h1
  have h := Finset.card_union_add_card_inter ((Finset.range (p ^ a)).image (Prod.mk 0))
    ((Finset.Icc 1 e) ×ˢ U p (p ^ a))
  rw [hdisj, Finset.card_empty, add_zero, Finset.card_image_of_injective _ (Prod.mk.inj_left 0),
    Finset.card_range, Finset.card_product, Nat.card_Icc, U_card hp ha] at h
  rw [h]
  simp

/-- H 的两种写法一致：q − q/p = φ(q)。 -/
theorem phi_pp {p a : ℕ} (hp : p.Prime) (ha : 1 ≤ a) :
    p ^ a - p ^ a / p = Nat.totient (p ^ a) := by
  obtain ⟨b, rfl⟩ : ∃ b, a = b + 1 := ⟨a - 1, by omega⟩
  have hpow : p ^ (b + 1) = p * p ^ b := by ring
  rw [Nat.totient_prime_pow hp (by omega), Nat.add_sub_cancel, hpow,
    Nat.mul_div_cancel_left _ hp.pos]
  first
    | rw [Nat.mul_sub_one, Nat.mul_comm (p ^ b) p]
    | rw [Nat.mul_sub, Nat.mul_one, Nat.mul_comm (p ^ b) p]
    | (rw [mul_tsub, mul_one, Nat.mul_comm (p ^ b) p])

/-- (i) 同层两格都被挡 ⇒ q ∣ v(j′ − j)。 -/
theorem same {p a : ℕ} {n E μ v : Int} {l l' : ℕ × ℕ} (hp : p.Prime) (hE : 0 < E)
    (hn : 2 * (p : Int) ^ a ≤ n) (hr : l'.1 = l.1)
    (h1 : Hit n ((p : Int) ^ a * E) (ph p μ E v l))
    (h2 : Hit n ((p : Int) ^ a * E) (ph p μ E v l')) :
    (p : Int) ^ a ∣ v * ((l'.2 : Int) - l.2) := by
  obtain ⟨c, hc1, hc2⟩ := h1
  obtain ⟨c', hc1', hc2'⟩ := h2
  have hp0 : (0 : Int) < p := by exact_mod_cast hp.pos
  have hQ : (0 : Int) < (p : Int) ^ a := pow_pos hp0 a
  have hn0 : 0 < n := by linarith
  have hnE : 0 < n * E := mul_pos hn0 hE
  have hb : 2 * (p : Int) ^ a * E ≤ n * E := mul_le_mul_of_nonneg_right hn hE.le
  obtain ⟨Y, hY⟩ : ∃ Y : Int, Y = v * ((l'.2 : Int) - l.2) - (p : Int) ^ a * (c' - c) := ⟨_, rfl⟩
  have key : n * (ph p μ E v l' - (p : Int) ^ a * E * c') - n * (ph p μ E v l - (p : Int) ^ a * E * c)
      = n * E * Y := by
    rw [hY]; simp only [ph]; rw [hr]; ring
  have hY0 : Y = 0 := by
    rcases lt_trichotomy Y 0 with h | h | h
    · exfalso
      have h' : Y ≤ -1 := by omega
      have := mul_le_mul_of_nonneg_left h' hnE.le
      linarith
    · exact h
    · exfalso
      have h' : 1 ≤ Y := by omega
      have := mul_le_mul_of_nonneg_left h' hnE.le
      linarith
  exact ⟨c' - c, by linear_combination hY0 - hY⟩

/-- 若 p ∤ j′、d ≥ 1，则 j′ − p^d·j 与 p^a 互素。 -/
theorem cop_shift {p a d j j' : ℕ} (hp : p.Prime) (hd : 1 ≤ d) (hj' : ¬ p ∣ j') :
    IsCoprime ((p : Int) ^ a) ((j' : Int) - (p : Int) ^ d * j) := by
  have hnd : ¬ (p : Int) ∣ ((j' : Int) - (p : Int) ^ d * j) := by
    intro h
    have h3 : (p : Int) ∣ (p : Int) ^ d * j :=
      Dvd.dvd.mul_right (dvd_pow_self (p : Int) (by omega : d ≠ 0)) _
    have h4 : (p : Int) ∣ (j' : Int) := by
      have := dvd_add h h3
      simpa using this
    exact hj' (by exact_mod_cast h4)
  have hpr : Prime (p : Int) := Nat.prime_iff_prime_int.mp hp
  have hc : IsCoprime (p : Int) ((j' : Int) - (p : Int) ^ d * j) := by
    first
      | exact hpr.irreducible.coprime_iff_not_dvd.mpr hnd
      | exact (Irreducible.coprime_iff_not_dvd hpr.irreducible).mpr hnd
      | exact (Prime.coprime_iff_not_dvd hpr).mpr hnd
  exact hc.pow_left

/-- (ii) 一行在 r < r′ = r + d 两层各挡一格 ⇒ q ∣ v。 -/
theorem cross {p a d : ℕ} {n E μ v : Int} {l l' : ℕ × ℕ} (hp : p.Prime) (hE : 0 < E)
    (hd : 1 ≤ d) (hdl : l'.1 = l.1 + d)
    (hn : (1 + (p : Int) ^ d) * (p : Int) ^ a ≤ n) (hj' : ¬ p ∣ l'.2)
    (h1 : Hit n ((p : Int) ^ a * E) (ph p μ E v l))
    (h2 : Hit n ((p : Int) ^ a * E) (ph p μ E v l')) : (p : Int) ^ a ∣ v := by
  obtain ⟨c, hc1, hc2⟩ := h1
  obtain ⟨c', hc1', hc2'⟩ := h2
  have hp0 : (0 : Int) < p := by exact_mod_cast hp.pos
  have hQ : (0 : Int) < (p : Int) ^ a := pow_pos hp0 a
  have hpd : (0 : Int) < (p : Int) ^ d := pow_pos hp0 d
  have hpos : (0 : Int) < (1 + (p : Int) ^ d) * (p : Int) ^ a := by positivity
  have hn0 : 0 < n := by linarith
  have hnE : 0 < n * E := mul_pos hn0 hE
  have hb : (1 + (p : Int) ^ d) * (p : Int) ^ a * E ≤ n * E := mul_le_mul_of_nonneg_right hn hE.le
  have t1 := mul_lt_mul_of_pos_left hc2 hpd
  have t2 := mul_lt_mul_of_pos_left hc1 hpd
  obtain ⟨Y, hY⟩ : ∃ Y : Int,
      Y = v * ((l'.2 : Int) - (p : Int) ^ d * l.2) - (p : Int) ^ a * (c' - (p : Int) ^ d * c) :=
    ⟨_, rfl⟩
  have key : n * (ph p μ E v l' - (p : Int) ^ a * E * c') -
      (p : Int) ^ d * (n * (ph p μ E v l - (p : Int) ^ a * E * c)) = n * E * Y := by
    rw [hY]; simp only [ph]; rw [hdl, pow_add]; ring
  have hY0 : Y = 0 := by
    rcases lt_trichotomy Y 0 with h | h | h
    · exfalso
      have h' : Y ≤ -1 := by omega
      have := mul_le_mul_of_nonneg_left h' hnE.le
      first | linarith | nlinarith
    · exact h
    · exfalso
      have h' : 1 ≤ Y := by omega
      have := mul_le_mul_of_nonneg_left h' hnE.le
      first | linarith | nlinarith
  have hdv : (p : Int) ^ a ∣ v * ((l'.2 : Int) - (p : Int) ^ d * l.2) :=
    ⟨c' - (p : Int) ^ d * c, by linear_combination hY0 - hY⟩
  exact (cop_shift (a := a) hp hd hj').dvd_of_dvd_mul_right hdv

/-- q ∣ v·X ⇒ (q / gcd(v, q)) ∣ X。 -/
theorem div_gcd_dvd {Q v X : Int} (hQ : 0 < Q) (h : Q ∣ v * X) :
    Q / (Int.gcd v Q : Int) ∣ X := by
  have hG : 0 < Int.gcd v Q := by
    first
      | exact Int.gcd_pos_of_ne_zero_right v hQ.ne'
      | exact Int.gcd_pos_iff.mpr (Or.inr hQ.ne')
  have hG' : (0 : Int) < (Int.gcd v Q : Int) := by exact_mod_cast hG
  have hdl : (Int.gcd v Q : Int) ∣ v := by
    first | exact Int.gcd_dvd_left | exact Int.gcd_dvd_left _ _
  have hdr : (Int.gcd v Q : Int) ∣ Q := by
    first | exact Int.gcd_dvd_right | exact Int.gcd_dvd_right _ _
  have hcop : IsCoprime (Q / (Int.gcd v Q : Int)) (v / (Int.gcd v Q : Int)) :=
    (Int.isCoprime_iff_gcd_eq_one.mpr (Int.gcd_div_gcd_div_gcd hG)).symm
  have e1 := Int.mul_ediv_cancel' hdl
  have e2 := Int.mul_ediv_cancel' hdr
  have h' : (Int.gcd v Q : Int) * (Q / (Int.gcd v Q : Int)) ∣
      (Int.gcd v Q : Int) * ((v / (Int.gcd v Q : Int)) * X) := by
    rw [e2, ← mul_assoc, e1]; exact h
  exact hcop.dvd_of_dvd_mul_left ((mul_dvd_mul_iff_left hG'.ne').mp h')

open Classical in
/-- (i)+(ii)：一行（q ∤ v）挡住的标签数 ≤ gcd(v, q)。 -/
theorem row_count {p a e : ℕ} {n E μ v : Int} (hp : p.Prime)
    (hn : ((p : Int) ^ e + 1) * (p : Int) ^ a ≤ n) (hE : 0 < E) (hv : ¬ (p : Int) ^ a ∣ v) :
    ((S p (p ^ a) e).filter (fun l => Hit n ((p : Int) ^ a * E) (ph p μ E v l))).card ≤
      Int.gcd v ((p : Int) ^ a) := by
  obtain ⟨F, hF⟩ : ∃ F : Finset (ℕ × ℕ),
      F = (S p (p ^ a) e).filter (fun l => Hit n ((p : Int) ^ a * E) (ph p μ E v l)) := ⟨_, rfl⟩
  rw [← hF]
  have memF : ∀ l ∈ F, l ∈ S p (p ^ a) e ∧ Hit n ((p : Int) ^ a * E) (ph p μ E v l) := by
    intro l hl; rw [hF] at hl; exact Finset.mem_filter.mp hl
  have hp0 : (0 : Int) < p := by exact_mod_cast hp.pos
  have hQ : (0 : Int) < (p : Int) ^ a := pow_pos hp0 a
  have hmono : ∀ d, d ≤ e → (1 + (p : Int) ^ d) * (p : Int) ^ a ≤ n := by
    intro d hd
    have h1 : (p : Int) ^ d ≤ (p : Int) ^ e := by
      have := Nat.pow_le_pow_right hp.pos hd
      exact_mod_cast this
    have := mul_le_mul_of_nonneg_right (by linarith : 1 + (p : Int) ^ d ≤ (p : Int) ^ e + 1) hQ.le
    linarith
  have h2Q : 2 * (p : Int) ^ a ≤ n := by
    have := hmono 0 (Nat.zero_le e)
    rw [pow_zero] at this
    linarith
  rcases F.eq_empty_or_nonempty with h | ⟨l0, hl0⟩
  · rw [h, Finset.card_empty]; exact Nat.zero_le _
  obtain ⟨hl0S, hl0H⟩ := memF l0 hl0
  obtain ⟨_, _, j0p⟩ := mem_S hl0S
  -- 全部被挡标签在同一层
  have key1 : ∀ l ∈ F, l.1 = l0.1 := by
    intro l hl
    obtain ⟨hlS, hlH⟩ := memF l hl
    obtain ⟨re, _, jp⟩ := mem_S hlS
    have r0e := (mem_S hl0S).1
    rcases lt_trichotomy l.1 l0.1 with h | h | h
    · exact absurd (cross (d := l0.1 - l.1) hp hE (by omega) (by omega)
        (hmono _ (by omega)) (j0p (by omega)) hlH hl0H) hv
    · exact h
    · exact absurd (cross (d := l.1 - l0.1) hp hE (by omega) (by omega)
        (hmono _ (by omega)) (jp (by omega)) hl0H hlH) hv
  -- 同层的分子落在同一个模 M 的类
  obtain ⟨G, hGdef⟩ : ∃ G : Int, G = (Int.gcd v ((p : Int) ^ a) : Int) := ⟨_, rfl⟩
  obtain ⟨M, hMdef⟩ : ∃ M : Int, M = (p : Int) ^ a / G := ⟨_, rfl⟩
  have key2 : ∀ l ∈ F, M ∣ ((l.2 : Int) - l0.2) := by
    intro l hl
    have hs := same (l := l0) (l' := l) hp hE h2Q (key1 l hl) hl0H (memF l hl).2
    rw [hMdef, hGdef]
    exact div_gcd_dvd hQ hs
  have hdr : G ∣ (p : Int) ^ a := by
    rw [hGdef]
    first | exact Int.gcd_dvd_right | exact Int.gcd_dvd_right _ _
  have hGM : (p : Int) ^ a = G * M := by
    rw [hMdef]; exact (Int.mul_ediv_cancel' hdr).symm
  have hG0 : 0 ≤ G := by rw [hGdef]; positivity
  have hM : 0 < M := by
    by_contra hM
    push_neg at hM
    have := mul_le_mul_of_nonneg_left hM hG0
    linarith
  have hsub : F.image (fun l => (l.2 : Int) / M) ⊆ Finset.Ico 0 G := by
    intro x hx
    obtain ⟨l, hl, rfl⟩ := Finset.mem_image.mp hx
    have hlq := (mem_S (memF l hl).1).2.1
    have hlq' : (l.2 : Int) < G * M := by rw [← hGM]; exact_mod_cast hlq
    exact Finset.mem_Ico.mpr ⟨Int.ediv_nonneg (by positivity) hM.le,
      Int.ediv_lt_of_lt_mul hM hlq'⟩
  have hinj : Set.InjOn (fun l : ℕ × ℕ => (l.2 : Int) / M) (F : Set (ℕ × ℕ)) := by
    intro x hx y hy hxy
    have hx' : x ∈ F := Finset.mem_coe.mp hx
    have hy' : y ∈ F := Finset.mem_coe.mp hy
    have hdx := key2 x hx'
    have hdy := key2 y hy'
    have hmod : (x.2 : Int) % M = (y.2 : Int) % M := by
      have hd : M ∣ (y.2 : Int) - x.2 := by
        have := dvd_sub hdy hdx
        have e : (y.2 : Int) - l0.2 - ((x.2 : Int) - l0.2) = (y.2 : Int) - x.2 := by ring
        rwa [e] at this
      first
        | exact Int.modEq_iff_dvd.mpr hd
        | exact Int.ModEq.eq (Int.modEq_iff_dvd.mpr hd)
    have ex := Int.ediv_add_emod (x.2 : Int) M
    have ey := Int.ediv_add_emod (y.2 : Int) M
    have hq : (x.2 : Int) / M = (y.2 : Int) / M := hxy
    have h2 : (x.2 : Int) = (y.2 : Int) :=
      calc (x.2 : Int) = M * ((x.2 : Int) / M) + (x.2 : Int) % M := ex.symm
        _ = M * ((y.2 : Int) / M) + (y.2 : Int) % M := by rw [hq, hmod]
        _ = (y.2 : Int) := ey
    have h2' : x.2 = y.2 := by exact_mod_cast h2
    exact Prod.ext ((key1 x hx').trans (key1 y hy').symm) h2'
  calc F.card = (F.image (fun l => (l.2 : Int) / M)).card := (Finset.card_image_of_injOn hinj).symm
    _ ≤ (Finset.Ico 0 G).card := Finset.card_le_card hsub
    _ = Int.gcd v ((p : Int) ^ a) := by rw [Int.card_Ico, hGdef]; simp

open Classical in
/-- 并集界：各行挡住的标签数之和 < 标签数 ⇒ 有一个标签没有行挡。 -/
theorem cover_le {α : Type} (S : Finset α) (bad : Int → α → Prop) (c : Int → ℕ) :
    ∀ B : List Int, (∀ v ∈ B, (S.filter (bad v)).card ≤ c v) →
      (S.filter (fun l => ∃ v ∈ B, bad v l)).card ≤ (B.map c).sum := by
  intro B
  induction B with
  | nil => intro _; simp
  | cons v B ih =>
    intro h
    have h1 := h v (List.mem_cons_self _ _)
    have h2 := ih (fun w hw => h w (List.mem_cons_of_mem _ hw))
    have hsub : S.filter (fun l => ∃ w ∈ v :: B, bad w l) ⊆
        S.filter (bad v) ∪ S.filter (fun l => ∃ w ∈ B, bad w l) := by
      intro l hl
      obtain ⟨hlS, w, hw, hb⟩ := Finset.mem_filter.mp hl
      rcases List.mem_cons.mp hw with rfl | hw
      · exact Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hlS, hb⟩)
      · exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hlS, w, hw, hb⟩)
    calc (S.filter (fun l => ∃ w ∈ v :: B, bad w l)).card
        ≤ (S.filter (bad v) ∪ S.filter (fun l => ∃ w ∈ B, bad w l)).card := Finset.card_le_card hsub
      _ ≤ (S.filter (bad v)).card + (S.filter (fun l => ∃ w ∈ B, bad w l)).card :=
          Finset.card_union_le _ _
      _ ≤ c v + (B.map c).sum := Nat.add_le_add h1 h2
      _ = ((v :: B).map c).sum := by simp

open Classical in
theorem exists_free {α : Type} (S : Finset α) (B : List Int) (bad : Int → α → Prop) (c : Int → ℕ)
    (hc : ∀ v ∈ B, (S.filter (bad v)).card ≤ c v) (hlt : (B.map c).sum < S.card) :
    ∃ l ∈ S, ∀ v ∈ B, ¬ bad v l := by
  by_contra hno
  push_neg at hno
  have hall : S.filter (fun l => ∃ v ∈ B, bad v l) = S := Finset.filter_true_of_mem hno
  have := cover_le S bad c B hc
  rw [hall] at this
  omega

/-- C 行（v = q·w₀）：较小子题在 u 处的安全，搬到每个标签。 -/
theorem C_good {p a e : ℕ} {n E μ v w0 : Int} {l : ℕ × ℕ} (hl : l.1 ≤ e)
    (hv : v = (p : Int) ^ a * w0) (hw : ∀ r : ℕ, r ≤ e → Good n E E (w0 * ((p : Int) ^ r * μ))) :
    Good n ((p : Int) ^ a * E) ((p : Int) ^ a * E) (ph p μ E v l) := by
  intro c
  have hQ : (0 : Int) ≤ (p : Int) ^ a := by positivity
  have e : n * (ph p μ E v l - (p : Int) ^ a * E * c) =
      (p : Int) ^ a * (n * (w0 * ((p : Int) ^ l.1 * μ) - E * (c - w0 * (l.2 : Int)))) := by
    simp only [ph]; rw [hv]; ring
  rw [e]
  rcases hw l.1 hl (c - w0 * (l.2 : Int)) with h | h
  · left
    have := mul_le_mul_of_nonneg_left h hQ
    linarith
  · right
    have := mul_le_mul_of_nonneg_left h hQ
    linarith

open Classical in
/-- **D2（§4 跨层计数）。** R = Σ_{v∈B} gcd(v, q) < H = q + e(q − q/p) ⇒ 某个标签对全列闭安全。 -/
theorem D2 {p a e : ℕ} {n E μ : Int} (hp : p.Prime) (ha : 1 ≤ a)
    (hn : ((p : Int) ^ e + 1) * (p : Int) ^ a ≤ n) (hE : 0 < E)
    (B C : List Int)
    (hB : ∀ v ∈ B, ¬ (p : Int) ^ a ∣ v)
    (hC : ∀ v ∈ C, ∃ w0 : Int, v = (p : Int) ^ a * w0 ∧
      ∀ r : ℕ, r ≤ e → Good n E E (w0 * ((p : Int) ^ r * μ)))
    (hR : (B.map (fun v => Int.gcd v ((p : Int) ^ a))).sum < p ^ a + e * (p ^ a - p ^ a / p)) :
    ∃ l ∈ S p (p ^ a) e,
      ∀ v ∈ B ++ C, Good n ((p : Int) ^ a * E) ((p : Int) ^ a * E) (ph p μ E v l) := by
  have hS : (S p (p ^ a) e).card = p ^ a + e * (p ^ a - p ^ a / p) := by
    rw [card_S hp ha, phi_pp hp ha]
  obtain ⟨l, hl, hfree⟩ := exists_free (S p (p ^ a) e) B
    (fun v l => Hit n ((p : Int) ^ a * E) (ph p μ E v l)) (fun v => Int.gcd v ((p : Int) ^ a))
    (fun v hv => row_count hp hn hE (hB v hv)) (by rw [hS]; exact hR)
  refine ⟨l, hl, fun v hv => ?_⟩
  rcases List.mem_append.mp hv with hv | hv
  · exact read (hfree v hv)
  · obtain ⟨w0, hw0, hw⟩ := hC v hv
    exact C_good (mem_S hl).1 hw0 hw

#print axioms D1
#print axioms D1S
#print axioms same
#print axioms cross
#print axioms row_count
#print axioms card_S
#print axioms phi_pp
#print axioms D2

end PT019.Double2

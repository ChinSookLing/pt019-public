-- PT-019 拼圖 p3 R1/R2：最小反例的兩條基本整數事實（Lean 4.16.0 core，無 import）
-- R2：若 2 ≤ q ≤ N 且沒有速度被 q 整除，則 t = 1/q 對所有行閉安全：N·min(v mod q, q − v mod q) ≥ q。
theorem r2_one_row (N q v : Nat) (h2 : 2 ≤ q) (hq : q ≤ N) (hv : v % q ≠ 0) :
    N * min (v % q) (q - v % q) ≥ q := by
  have hpos : 0 < q := by omega
  have hlt : v % q < q := Nat.mod_lt v hpos
  have h1 : 1 ≤ min (v % q) (q - v % q) := by
    apply Nat.le_min.mpr; constructor <;> omega
  calc q ≤ N := hq
    _ = N * 1 := (Nat.mul_one N).symm
    _ ≤ N * min (v % q) (q - v % q) := Nat.mul_le_mul_left N h1

theorem r2_all (N q : Nat) (vs : List Nat) (h2 : 2 ≤ q) (hq : q ≤ N) (h : ∀ v ∈ vs, v % q ≠ 0) :
    ∀ v ∈ vs, N * min (v % q) (q - v % q) ≥ q :=
  fun v hv => r2_one_row N q v h2 hq (h v hv)

-- R1（約去公因數）：時間 a/D 對速度 g·v 的餘數，等於時間 a/(D) 對 v 在分母 D 上乘 g；
-- 具體地，若 g ∣ 每行，速度 v=g·w，則在時間 a/(g·D) 上 (a·v) mod (g·D) = g·((a·w) mod D)，折距比例不變。
theorem r1_scale (a w g D : Nat) :
    (a * (g * w)) % (g * D) = g * ((a * w) % D) := by
  rw [show a * (g * w) = g * (a * w) by rw [← Nat.mul_assoc, Nat.mul_comm a g, Nat.mul_assoc]]
  exact Nat.mul_mod_mul_left g (a * w) D

#print axioms r2_one_row
#print axioms r2_all
#print axioms r1_scale

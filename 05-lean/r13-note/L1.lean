import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic

/-!
PT-019 · M6 · R13 补记 · L1 互质余数选择（Astra §2 情形二 / §3）
For 5 ≤ h, h ≠ 6 and the "other" residue c (h divides one of x, y),
the chosen r is coprime to h, and r*c mod h avoids ±1.
-/

namespace PT019

/-- Astra's r: default 1; if c ≡ ±1 (mod h) then 2 / h/2-1 / h/2-2. -/
def rspec (h : ℕ) : ℕ :=
  if h % 2 = 1 then 2 else if h % 4 = 0 then h / 2 - 1 else h / 2 - 2

def rsel (h c : ℕ) : ℕ :=
  if c % h = 1 ∨ c % h = h - 1 then rspec h else 1

lemma rspec_bounds (h : ℕ) (h5 : 5 ≤ h) (h6 : h ≠ 6) :
    2 ≤ rspec h ∧ rspec h + 2 ≤ h := by
  unfold rspec
  split_ifs <;> omega

lemma rspec_coprime (h : ℕ) (h5 : 5 ≤ h) (h6 : h ≠ 6) :
    Nat.Coprime (rspec h) h := by
  unfold rspec
  split_ifs with ho h4
  · -- h odd, r = 2
    obtain ⟨k, rfl⟩ : ∃ k, h = 2 * k + 1 := ⟨h / 2, by omega⟩
    rw [Nat.coprime_comm, Nat.Coprime, show 2 * k + 1 = 1 + 2 * k by ring,
      Nat.gcd_comm, Nat.gcd_add_mul_left_right]
    norm_num
  · -- h = 4k, r = 2k - 1, h = 2r + 2
    obtain ⟨r, hr, hh⟩ : ∃ r, r % 2 = 1 ∧ h = 2 + r * 2 := ⟨h / 2 - 1, by omega, by omega⟩
    subst hh
    rw [show (2 + r * 2) / 2 - 1 = r by omega, Nat.Coprime, Nat.gcd_add_mul_left_right,
      Nat.gcd_comm, ← Nat.Coprime]
    exact (by show Nat.gcd 2 r = 1; rw [Nat.gcd_rec, hr]; rfl)
  · -- h = 4k + 2, r = 2k - 1, h = 2r + 4
    obtain ⟨r, hr, hh⟩ : ∃ r, r % 2 = 1 ∧ h = 4 + r * 2 := ⟨h / 2 - 2, by omega, by omega⟩
    subst hh
    rw [show (4 + r * 2) / 2 - 2 = r by omega, Nat.Coprime, Nat.gcd_add_mul_left_right,
      Nat.gcd_comm, ← Nat.Coprime]
    have h2 : Nat.Coprime 2 r := (by show Nat.gcd 2 r = 1; rw [Nat.gcd_rec, hr]; rfl)
    simpa using Nat.Coprime.pow_left 2 h2

theorem L1_coprime (h c : ℕ) (h5 : 5 ≤ h) (h6 : h ≠ 6) :
    Nat.Coprime (rsel h c) h := by
  unfold rsel
  by_cases hc : c % h = 1 ∨ c % h = h - 1
  · rw [if_pos hc]; exact rspec_coprime h h5 h6
  · rw [if_neg hc]; exact Nat.coprime_one_left h

theorem L1_avoid (h c : ℕ) (h5 : 5 ≤ h) (h6 : h ≠ 6) :
    (rsel h c * c) % h ≠ 1 ∧ (rsel h c * c) % h ≠ h - 1 := by
  have hb := rspec_bounds h h5 h6
  have hcl : c % h < h := Nat.mod_lt _ (by omega)
  unfold rsel
  by_cases hc : c % h = 1 ∨ c % h = h - 1
  · rw [if_pos hc]
    set r := rspec h with hrdef
    rw [Nat.mul_mod]
    rcases hc with hc | hc
    · rw [hc, Nat.mul_one, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]
      omega
    · rw [hc]
      have key : r * (h - 1) = (r - 1) * h + (h - r) := by
        have h1 : 1 ≤ h := by omega
        have h2 : 1 ≤ r := by omega
        have h3 : r ≤ h := by omega
        zify [h1, h2, h3]
        ring
      have hr' : r % h = r := Nat.mod_eq_of_lt (by omega)
      rw [hr', key, Nat.mul_comm (r - 1) h, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]
      omega
  · rw [if_neg hc, Nat.one_mul]
    push_neg at hc
    exact hc

end PT019

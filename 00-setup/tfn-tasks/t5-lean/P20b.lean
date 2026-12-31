/- PT019 T5.1 命题 20b（含 Qwen 指出的 g·n∣b 一步）。Lean 4 core，无 Mathlib。A03 Hesper 2026-12-23。TEST -/
namespace PT019.T5B
theorem gn_dvd (g n b : Nat) (hg : g ∣ b) (hn : n ∣ b) (hc : Nat.gcd g n = 1) : g * n ∣ b := by
  have h1 : Nat.lcm g n ∣ b := Nat.lcm_dvd hg hn
  have h2 : Nat.gcd g n * Nat.lcm g n = g * n := Nat.gcd_mul_lcm g n
  rw [hc, Nat.one_mul] at h2
  rw [← h2]; exact h1

theorem gcd_gcd_coprime (a b n : Nat) (hcop : Nat.gcd a n = 1) : Nat.gcd (Nat.gcd a b) n = 1 := by
  have : Nat.gcd (Nat.gcd a b) n ∣ Nat.gcd a n :=
    Nat.dvd_gcd (Nat.dvd_trans (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left a b)) (Nat.gcd_dvd_right _ _)
  rw [hcop] at this; exact Nat.dvd_one.mp this

/-- 20b：0<b，gcd(a,n)=1，a+b ≤ n·gcd(a,b)（即 (a+b)/g ≤ n）时，n ∤ b。 -/
theorem p20b (a b n : Nat) (ha : 0 < a) (hb : 0 < b) (hcop : Nat.gcd a n = 1)
    (hent : a + b ≤ n * Nat.gcd a b) : ¬ n ∣ b := by
  intro hn
  have hd : Nat.gcd a b * n ∣ b :=
    gn_dvd _ _ _ (Nat.gcd_dvd_right a b) hn (gcd_gcd_coprime a b n hcop)
  have hle : Nat.gcd a b * n ≤ b := Nat.le_of_dvd hb hd
  rw [Nat.mul_comm] at hle; omega
end PT019.T5B
#print axioms PT019.T5B.p20b

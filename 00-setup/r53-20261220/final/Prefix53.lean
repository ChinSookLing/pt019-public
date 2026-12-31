import Init

/- R53 第③步。只處理量詞。尚未在本機編譯。
   X n 是第 n 層的本原相異列類型，n < 5 時取空型。
   bad 在 n < 5 依 H3 及 FR_at 的定義，在其餘層依 FR_at 的否定。
   nec 由 R49 取得，merge 和 inc 是 R53 式 (1) 的兩個方向。
   本檔不假設 Earlier FR n 對任何指定 n 成立。 -/
namespace PT019.R53

def Earlier (FR : Nat → Prop) (n : Nat) : Prop :=
  ∀ k : Nat, k < n → FR k

variable {X : Nat → Type} {FR : Nat → Prop}
variable {D C Fail : (n : Nat) → X n → Prop}

theorem earlier_or_failure
    (bad : ∀ n, ¬ FR n → ∃ v : X n, Fail n v)
    (nec : ∀ n (v : X n), Fail n v → D n v)
    (merge : ∀ n (v : X n), Earlier FR n → D n v → C n v)
    (n : Nat) :
    Earlier FR n ∨
      ∃ k, k < n ∧ Earlier FR k ∧ ∃ u : X k, C k u ∧ Fail k u := by
  induction n with
  | zero =>
    exact Or.inl (fun k hk => False.elim (Nat.not_lt_zero k hk))
  | succ n ih =>
    cases ih with
    | inr found =>
      cases found with
      | intro k h =>
        exact Or.inr ⟨k, Nat.lt_succ_of_lt h.1, h.2⟩
    | inl pre =>
      cases Classical.em (FR n) with
      | inl hn =>
        apply Or.inl
        intro k hk
        cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hk) with
        | inl h => exact pre k h
        | inr h => exact h.symm ▸ hn
      | inr hn =>
        cases bad n hn with
        | intro v hv =>
          exact Or.inr ⟨n, Nat.lt_succ_self n, pre, v, merge n v pre (nec n v hv), hv⟩

/-- 同一上限內的存在等價。若同列不適用，回傳的較小層見證一定真全敗。 -/
theorem prefix_iff
    (bad : ∀ n, ¬ FR n → ∃ v : X n, Fail n v)
    (nec : ∀ n (v : X n), Fail n v → D n v)
    (merge : ∀ n (v : X n), Earlier FR n → D n v → C n v)
    (inc : ∀ n (v : X n), C n v → D n v)
    (M : Nat) :
    (∃ n, n ≤ M ∧ ∃ v : X n, D n v) ↔
    (∃ n, n ≤ M ∧ Earlier FR n ∧ ∃ v : X n, C n v) := by
  constructor
  · intro h
    cases h with
    | intro n h =>
      cases earlier_or_failure bad nec merge n with
      | inl pre =>
        cases h.2 with
        | intro v hv =>
          exact ⟨n, h.1, pre, v, merge n v pre hv⟩
      | inr smaller =>
        cases smaller with
        | intro k hk =>
          cases hk.2.2 with
          | intro u hu =>
            exact ⟨k, Nat.le_trans (Nat.le_of_lt hk.1) h.1, hk.2.1, u, hu.1⟩
  · intro h
    cases h with
    | intro n h =>
      cases h.2.2 with
      | intro v hv => exact ⟨n, h.1, v, inc n v hv⟩

#print axioms PT019.R53.prefix_iff
end PT019.R53

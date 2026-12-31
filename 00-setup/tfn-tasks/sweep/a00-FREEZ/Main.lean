import Small
namespace Rise
open Chain Cross ZBridge
variable {N m : Nat} {V : Fin m → Nat}

-- This statement makes no primality assumption and does not use the number of rows.
theorem interval_win (pn : 44≤N) (pv : Pos V) (cap : ∀ i, 7*V i≤15*N)
    (missing : ¬Has V N)
    (sep : ∀ b, N/6≤b → b<N → Has V (N+1+b) → ¬Has V b) : Found N V := by
  apply Classical.byContradiction
  intro bad
  have clear := descend (by omega : 4≤N) pv cap missing
    (fun b lb bn => sep b (by omega) bn) bad
  let d := 3*N/7
  let x := 3*d-(N+1)
  have ld : 2≤d := by unfold d; omega
  have dn : 2*d≤N := by unfold d; omega
  have lx : 2≤x ∧ N/6≤x ∧ x<N := by unfold x d; omega
  have t : d≤2*x ∧ 2*x≤N := by unfold x d; omega
  have c : ∀ i, V i+4*d≤4*N := by
    intro i
    have := cap i
    unfold d; omega
  have b : ∀ i, V i+3*x≤3*N := by
    intro i
    have := cap i
    unfold x d; omega
  have no1 := clear d (Nat.le_refl _) (by omega)
  have no2 := clear (2*d) (by change d≤2*d; omega) dn
  have no3 := clear (2*x) t.1 t.2
  obtain ⟨r,pr,upper,has⟩ := small_mult (by omega : 2≤N) ld (by omega)
    (Or.inr rfl : 4=3 ∨ 4=4) pv c bad
  have triple : Has V (3*d) := by
    have h : r=1 ∨ r=2 ∨ r=3 := by omega
    rcases h with rfl|rfl|rfl
    · rw [Nat.one_mul] at has; exact False.elim (no1 has)
    · exact False.elim (no2 has)
    · exact has
  have nx : ¬Has V x := sep x lx.2.1 lx.2.2 (by
    rw [show N+1+x=3*d by unfold x d; omega]; exact triple)
  obtain ⟨s,ps,up,h⟩ := small_mult (by omega : 2≤N) lx.1 (by omega)
    (Or.inl rfl : 3=3 ∨ 3=4) pv b bad
  have w : s=1 ∨ s=2 := by omega
  rcases w with rfl|rfl
  · rw [Nat.one_mul] at h; exact nx h
  · exact no3 h

theorem prime_win (pn : 44≤N) (len : m<N) (pv : Pos V)
    (cap : ∀ i, 7*V i≤15*N) (p : Prime (N+1)) (none : ∀ i, ¬(N+1)∣V i) :
    Found N V := by
  apply Classical.byContradiction
  intro bad
  have pack := forced p pv (fun i => by have := cap i; omega) none bad
  exact bad (interval_win pn pv cap (top_missing (by omega) len pack)
    (fun _ _ _ => paired (by omega) len pack))

theorem prime_zero {i : Fin m} {k P G} (pn : 44≤N) (len : m<N)
    (p : Prime (N+1)) (word : Word N i k P G)
    (cut : ∀ v, Sol G i (2*k) v →
      (∀ j, (∃ b, Back G i (2*k) j b) →
        Back G i (2*k) j (v j) ∧ ∀ b, Back G i (2*k) j b → v j ≤ b) →
      (∀ b, 7*v b≤15*N) ∧ (∀ b, ¬(N+1)∣v b)) :
    ∃ x, Back G i (2*k) x 0 := by
  apply Classical.byContradiction
  intro no
  obtain ⟨v,sol,reach⟩ := assemble (by omega) word (fun x h => no ⟨x,h⟩)
  obtain ⟨cap,none⟩ := cut v sol reach
  exact sol_no_win word sol (found_win (prime_win pn len sol.1 cap p none))
end Rise
#print axioms Rise.interval_win
#print axioms Rise.prime_win
#print axioms Rise.prime_zero

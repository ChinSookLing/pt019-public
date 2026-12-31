import Route
namespace Direct
open ZBridge Chain
variable {m N p c : Nat}

-- The only arithmetic property of the denominator needed is that a nonzero
-- shift cannot return to 0 after fewer than p steps. Holds for any prime p.
def Free (p : Nat) : Prop :=
  ∀ j u, 0<j → j<p → 0<u → p ∣ j*u → p≤u

theorem free_two : Free 2 := by
  intro j u a b g d
  rw [show j=1 by omega,Nat.one_mul] at d
  exact Nat.le_of_dvd g d

theorem free_three : Free 3 := by
  intro j u a b g d
  rcases show j=1 ∨ j=2 by omega with h|h <;> rw [h] at d <;> omega

theorem gcd_pos {u : Nat} (hp : 0<p) : 1≤Nat.gcd p u := by
  have h := Nat.gcd_dvd_left p u
  by_cases z : Nat.gcd p u=0
  · rw [z] at h; simp at h; omega
  · omega

theorem high_turn {v k : Nat} (hp : 2≤p) (_hn : 2*p≤N) (hc : c<N)
    (late : (N*p-p*c)*v < (N*k+1)*(p*p))
    (fast : N*p*Nat.gcd p v < p*c*v + p*p) :
    N < p*c*k + p + c := by
  have f : N < c*v+p := by
    have z := Nat.mul_le_mul_left (N*p) (gcd_pos (u:=v) (show 0<p by omega))
    rw [Nat.mul_one] at z
    have l := Nat.lt_of_le_of_lt z fast
    rw [Nat.mul_comm N p,Nat.mul_assoc p c v, ← Nat.mul_add] at l
    exact Nat.lt_of_mul_lt_mul_left l
  have a : (N-c)*v < (N*k+1)*p := by
    rw [Nat.mul_comm p c,← Nat.mul_sub_right_distrib,← Nat.mul_assoc (N*k+1) p p] at late
    rw [Nat.mul_right_comm (N-c) p v] at late
    exact Nat.lt_of_mul_lt_mul_right late
  have z := Nat.mul_lt_mul_of_pos_left f (show 0<N-c by omega)
  have t := Nat.mul_le_mul_left c (Nat.le_of_lt a)
  rw [Nat.mul_add (N-c), Nat.mul_left_comm (N-c) c] at z
  have u := Nat.lt_of_lt_of_le z (Nat.add_le_add_right t _)
  have h : c*((N*k+1)*p)+(N-c)*p = N*(p*c*k+p) := by
    rw [Nat.add_mul,Nat.one_mul,Nat.mul_add,Nat.mul_sub_right_distrib]
    rw [Nat.add_assoc, Nat.add_sub_of_le (Nat.mul_le_mul_right p (by omega : c≤N)),Nat.mul_add N]
    simp only [Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm]
  rw [h,Nat.mul_comm (N-c) N] at u
  have := Nat.lt_of_mul_lt_mul_left u
  omega

-- This is a word-only result: no speed, time or candidate solution in the statement.
theorem high_to_zero {i : Fin m} {k P E}
    (word : Word N i k P E) (hp : 2≤p) (hn : 2*p≤N) (fp : Free p)
    (pc : 2≤c) (hc : c<N)
    (active : List (Fin m))
    (all : ∀ z b, P z b → N<p*c*b+p+c → z∈active)
    (few : active.length*(2*p*c) ≤ (c-1)*D N p) :
    ∃ x, Back E i (2*k) x 0 := by
  apply Classical.byContradiction
  intro no
  obtain ⟨v,sol,_⟩ := assemble (by omega) word (fun z h => no ⟨z,h⟩)
  have ps : p<p*c := by have := Nat.mul_lt_mul_of_pos_left (show 1<c by omega) (show 0<p by omega); omega
  have sn : p*c<N*p := by rw [Nat.mul_comm p c]; exact Nat.mul_lt_mul_of_pos_right hc (by omega)
  have z := force_labels word sol hp hn (M:=p) (by omega) ps sn
    (fun x j a b d => fp j (v x) a b (sol.1 x) d) active (by
      rintro x ⟨b,hb,late⟩ fast
      exact all x b hb (high_turn hp hn hc late fast))
  have q := Nat.mul_le_mul_left ((p-1)*p) few
  have l : (p-1)*(p*c-p)*D N p = ((p-1)*p)*((c-1)*D N p) := by
    rw [← Nat.mul_assoc ((p-1)*p),Nat.mul_assoc (p-1) p,Nat.mul_sub_left_distrib p c 1,Nat.mul_one]
  have r : active.length*(A p*(p*c)) = ((p-1)*p)*(active.length*(2*p*c)) := by
    unfold A
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  rw [l,r] at z
  omega
end Direct
#print axioms Direct.free_two
#print axioms Direct.free_three
#print axioms Direct.gcd_pos
#print axioms Direct.high_turn
#print axioms Direct.high_to_zero

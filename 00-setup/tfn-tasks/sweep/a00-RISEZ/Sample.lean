import Residue
namespace Rise
open ZBridge Cross
variable {N m : Nat} {V : Fin m → Nat}

inductive Sample (N : Nat) : Nat → Nat → Prop where
  | shift (k j : Nat) : 2≤k → k≤N → j<k → k ∣ (N+1)*j+1 → Sample N (N*j+1) (N*k)
  | unit (d : Nat) : 2≤d → d≤N → Sample N 1 d
  | plus (r d : Nat) : (r=2 ∨ r=4) → 2≤d → d≤N → Sample N (r*N+1) (r*N*d)
  | minus (r d : Nat) : (r=3 ∨ r=4) → 2≤d → d≤N → Sample N (r*N-1) (r*N*d)

def Found (N : Nat) (V : Fin m → Nat) : Prop :=
  ∃ a D, Sample N a D ∧ 0<a ∧ a<D ∧ ∀ i, ok N (V i) a D

theorem found_win (f : Found N V) : Win N V := by
  obtain ⟨a,D,_,h⟩ := f
  exact ⟨a,D,h⟩

theorem blocked (bad : ¬Found N V) {a D} (q : Sample N a D) (pa : 0<a) (ad : a<D) :
    ∃ i l, True ∧ Arc N (V i) l a D := by
  apply Classical.byContradiction
  intro no
  apply bad
  refine ⟨a,D,q,pa,ad,fun i => (ok_iff_outside (by omega)).mpr ?_⟩
  intro k
  have h : ¬Arc N (V i) k a D := fun s => no ⟨i,k,trivial,s⟩
  unfold Arc at h
  rw [Nat.add_mul,Nat.one_mul]
  omega

theorem den_bound {a D : Nat} (pn : 2≤N) (s : Sample N a D) :
    D≤4*N*N := by
  cases s with
  | shift k j _ hn _ _ =>
    have := Nat.mul_le_mul_left N hn
    rw [Nat.mul_assoc]; omega
  | unit d _ hn =>
    have := Nat.mul_le_mul_left N pn
    rw [Nat.mul_assoc]; omega
  | plus r d hr _ hn | minus r d hr _ hn =>
    exact Nat.mul_le_mul (Nat.mul_le_mul_right N (by omega)) hn
end Rise
#print axioms Rise.found_win
#print axioms Rise.blocked
#print axioms Rise.den_bound

import Witness
namespace Last
open ZBridge
variable {N D a w v z : Nat}

def need (N D a w : Nat) : Nat :=
  let r := a*w%D
  if N*r < D then D-N*r else N*D+D-N*r

def holds (N D a w v : Nat) : Prop :=
  N*(D-a*v%D)*w < D*w+need N D a w*v

instance (N D a w v : Nat) : Decidable (holds N D a w v) := by
  unfold holds; infer_instance

theorem residue_ok (_pd : 0<D) :
    ok N v a D ↔ D ≤ N*(a*v%D) ∧ D ≤ N*(D-a*v%D) := by
  unfold ok
  by_cases h : a*v%D≤D-a*v%D
  · rw [Nat.min_eq_left h]
    have := Nat.mul_le_mul_left N h
    omega
  · rw [Nat.min_eq_right (by omega : D-a*v%D ≤ a*v%D)]
    have := Nat.mul_le_mul_left N (by omega : D-a*v%D ≤ a*v%D)
    omega

theorem split (N D a w v : Nat) :
    N*w*a*v=N*w*D*(a*v/D)+N*(a*v%D)*w := by
  have h := congrArg (fun x => N*w*x) (Nat.div_add_mod (a*v) D)
  dsimp only at h
  rw [Nat.mul_add,← Nat.mul_assoc (N*w) D,← Nat.mul_assoc (N*w) a,
      Nat.mul_right_comm N w (a*v%D)] at h
  exact h.symm

theorem edge (q k p : Nat) (pn : 2≤N) (pq : 0<q)
    (eq : p*w=q*k+q/N) (dv : N*(q/N)=q) : ok N w p q := by
  have e : q/N<q := by
    have := Nat.mul_le_mul_right (q/N) pn;omega
  rw [residue_ok pq,eq,Nat.mul_add_mod_self_left,Nat.mod_eq_of_lt e,Nat.mul_sub_left_distrib]
  have := Nat.mul_le_mul_right q pn
  omega

theorem released (pn : 2≤N) (pd : 0<D) (pw : 0<w) (a : Nat) :
    ok N w (N*w*a+need N D a w) (N*w*D) := by
  have p : 0<N := by omega
  have pq := Nat.mul_pos (Nat.mul_pos p pw) pd
  have div : N*w*D/N=D*w := by
    rw [Nat.mul_assoc,Nat.mul_div_cancel_left _ p,Nat.mul_comm]
  have dv : N*(N*w*D/N)=N*w*D := by rw [div,Nat.mul_comm D w,Nat.mul_assoc]
  have step : N*(a*w%D)+need N D a w=D ∨ N*(a*w%D)+need N D a w=N*D+D := by
    unfold need
    dsimp only
    have := Nat.mul_le_mul_left N (Nat.le_of_lt (Nat.mod_lt (a*w) pd))
    split <;> omega
  rcases step with h|h
  · apply edge _ (a*w/D) _ pn pq _ dv
    rw [Nat.add_mul,split,div,Nat.add_assoc,← Nat.add_mul _ _ w,h]
  · apply edge _ (a*w/D+1) _ pn pq _ dv
    rw [Nat.add_mul,split,div,Nat.add_assoc,← Nat.add_mul _ _ w,h,
      Nat.add_mul,Nat.mul_succ,Nat.mul_right_comm N D w]
    omega

theorem preserve (pn : 2≤N) (pd : 0<D) (pw : 0<w) (h : ok N v a D)
    (go : ¬holds N D a w v) :
    ok N v (N*w*a+need N D a w) (N*w*D) := by
  have pq := Nat.mul_pos (Nat.mul_pos (by omega : 0<N) pw) pd
  have hh := Nat.mul_le_mul_right w ((residue_ok pd).mp h).1
  unfold holds at go
  have eq : N*(D-a*v%D)*w + N*(a*v%D)*w = N*w*D := by
    rw [← Nat.add_mul,← Nat.mul_add,Nat.sub_add_cancel (Nat.le_of_lt (Nat.mod_lt _ pd)),Nat.mul_right_comm]
  rw [residue_ok pq,Nat.add_mul,split,Nat.add_assoc,Nat.mul_add_mod_self_left,
      Nat.mod_eq_of_lt (by have := Nat.mul_pos pd pw; omega)]
  have lo := Nat.mul_le_mul_left N (show D*w ≤ N*(a*v%D)*w + need N D a w*v by omega)
  have hi := Nat.mul_le_mul_left N (show D*w ≤ N*w*D-(N*(a*v%D)*w+need N D a w*v) by omega)
  rw [Nat.mul_comm D w,← Nat.mul_assoc] at lo hi
  exact ⟨lo,hi⟩
end Last
#print axioms Last.residue_ok
#print axioms Last.split
#print axioms Last.edge
#print axioms Last.released
#print axioms Last.preserve

import Quota
namespace Last
open ZBridge
variable {N q H A w m : Nat} {V : Fin m → Nat}

theorem minor (_pq : 3≤q) (_ph : 0<H) (pn : q≤2*N)
    (small : N*H+A*w<q*H) : (left N q H A w).length=2 := by
  have u := Nat.mul_le_mul_right H pn
  rw [Nat.mul_assoc] at u
  have z : A*w<N*H := by omega
  have e : slot q (N*H) A w 0=0 := by simp [slot,Nat.div_eq_of_lt z]
  unfold left tokens
  rw [e,Nat.mod_eq_of_lt z]
  dsimp only
  rw [if_pos small]
  rfl

def low (N q H A w : Nat) : Bool := decide (N*H+A*w<q*H)
def high (N q H A w : Nat) : Bool := decide (2*(N*H)<q*H+A*w)

theorem group (pq : 3≤q) (ph : 0<H) (gap : N<q) (range : 2*q≤3*N)
    (V : Fin m → Nat) (s : List (Fin m)) :
    (s.map fun i => (left N q H A (V i)).length).sum ≤ s.length +
      (s.filter fun i => low N q H A (V i)).length +
      2*(s.filter fun i => high N q H A (V i)).length := by
  induction s with
  | nil => simp
  | cons i s ih =>
    simp only [List.map_cons,List.sum_cons,List.length_cons,List.filter_cons]
    by_cases x : N*H+A*V i<q*H
    · have v := minor pq ph (by omega) x
      have lo : low N q H A (V i)=true := by simp [low,x]
      rw [if_pos lo,List.length_cons]
      split <;> try simp only [List.length_cons]
      all_goals omega
    have lo : ¬low N q H A (V i)=true := by simp [low,x]
    rw [if_neg lo]
    by_cases y : 2*(N*H)<q*H+A*V i
    · have v := max_three N q H A (V i)
      have hi : high N q H A (V i)=true := by simp [high,y]
      rw [if_pos hi,List.length_cons];omega
    · have v := one_slot pq (by omega : q*H≤N*H+A*V i)
        (by omega) gap ph
      have hi : ¬high N q H A (V i)=true := by simp [high,y]
      rw [if_neg hi];omega

def fits (N q H A : Nat) (V : Fin m → Nat) :=
  m+((List.finRange m).filter fun i => low N q H A (V i)).length +
    2*((List.finRange m).filter fun i => high N q H A (V i)).length < q-1

theorem cluster (pq : 3≤q) (ph : 0<H) (gap : N<q) (range : 2*q≤3*N)
    (ps : A<N*H) (units : ∀ i, Nat.gcd q (V i)=1) (fit : fits N q H A V) :
    ∃ a, 0<a ∧ a<q ∧ 0<N*H*a+A ∧ N*H*a+A<N*H*q ∧
      ∀ i, ok N (V i) (N*H*a+A) (N*H*q) := by
  have b := group (A:=A) pq ph gap range V (List.finRange m)
  rw [List.length_finRange] at b
  exact quota pq range ph ps units (Nat.lt_of_le_of_lt b fit)

theorem D3 (pq : 3≤q) (ph : 0<H) (gap : N<q) (range : 2*q≤3*N)
    (units : ∀ i, Nat.gcd q (V i)=1) (fit : fits N q H (q-N) V) : Win N V := by
  have v := Nat.mul_le_mul_left N (show 1≤H by omega)
  rw [Nat.mul_one] at v
  obtain ⟨a,_,_,p,h,all⟩ := cluster pq ph gap range (by omega : q-N<N*H) units fit
  exact ⟨_,_,p,h,all⟩
end Last
#print axioms Last.minor
#print axioms Last.group
#print axioms Last.cluster
#print axioms Last.D3

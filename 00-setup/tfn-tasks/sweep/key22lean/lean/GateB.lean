import SelectB
import ReturnB
namespace GateB
set_option maxHeartbeats 2600000
variable {Q M m a d : Nat} {W C : List Nat}

def Step.answer (S : Step Q M W C) (a d : Nat) :=
  residue (numer M a d S.dir.b S.P S.R) (M*d)

def Strong (n Q : Nat) (W : List Nat) (a d : Nat) :=
  Safe n W a d ∧ ∀ v∈W, 2*Q*d < (n-1)*(2*Q*fold (a*v) d+d)

theorem estimate (S : Step Q M W C) (pM : 0<M) (pm : 0<m)
    (sol : Safe m C a d) (v : Nat) (hv : v∈W) :
    2*Q*(M*d) < m*(2*Q*fold (S.answer a d*v) (M*d)+M*d) := by
  obtain ⟨pa,ad,h⟩:=sol
  obtain ⟨s,e⟩:=S.dir.phase v hv
  have t:=Nat.mul_le_mul_left M (h _ (S.covers v hv))
  rw [Nat.mul_left_comm] at t
  exact transfer pm t (deviation (a:=a) pM (by omega) (S.dir.small v hv) e)

theorem return_any (S : Step Q M W C) (pM : 0<M) (pm : 0<m) (mem : M∈W)
    (pq : m*(m+1)≤2*Q) (sol : Safe m C a d) :
    Strong (m+1) Q W (S.answer a d) (M*d) := by
  have f:=estimate S pM pm sol
  have h:∀ v∈W,M*d<(m+1)*fold (S.answer a d*v) (M*d):=fun v hv=>strict pq (f v hv)
  have pd:0<d:=Nat.lt_trans sol.1 sol.2.1
  have pd':=Nat.mul_pos pM pd
  have l:S.answer a d<M*d:=residue_lt _ pd'
  have u:0<S.answer a d:=by
    have e:=h M mem
    by_cases z:S.answer a d=0
    · simp [z,fold] at e
    · omega
  exact ⟨⟨u,l,fun v hv=>Nat.le_of_lt (h v hv)⟩,f⟩

theorem uniform (S : Step (m*(m+1)) M W C) (pM : 0<M) (pm : 0<m)
    (sol : Safe m C a d) (v : Nat) (hv : v∈W) :
    (2*m+1)*(M*d)<2*(m*(m+1))*fold (S.answer a d*v) (M*d) := by
  have f:=estimate S pM pm sol v hv
  rw [show 2*(m*(m+1))*(M*d)=m*(2*(m+1)*(M*d)) by ac_rfl] at f
  have e:=Nat.lt_of_mul_lt_mul_left f
  rw [Nat.mul_add 2 m 1,Nat.mul_one,Nat.add_mul] at e
  rw [Nat.add_mul,Nat.one_mul]
  omega

def Cap (B : Nat) (W : List Nat) := ∀ v∈W,v≤B

-- Choose C and a return formula first. No prescribed child denominator.
theorem height_gate (pm : 0<m) (pq : m*(m+1)≤2*Q)
    (len : W.length=m) (pos : Pos W) (pr : Primitive W) :
    Cap (Q^(m-1)) W ∨
      ∃ M∈W, ∃ C : List Nat, C.length+1=m ∧ Pos C ∧
        ∃ S : Step Q M W C, ∀ a d, Safe m C a d →
          Strong (m+1) Q W (S.answer a d) (M*d) := by
  by_cases h:∃ M∈W,Q^(m-1)<M
  · obtain ⟨x,hx,u⟩:=h
    have pp:0<m*(m+1):=Nat.mul_pos pm (by omega)
    obtain ⟨C,⟨s⟩⟩:=select (Q:=Q) (by omega) pos pr hx (by rwa [len])
    exact .inr ⟨x,hx,C,s.shorter.trans len,s.pos,s,
      fun _ _ sol=>return_any s (pos _ hx) pm hx pq sol⟩
  · exact .inl (fun v hv=>Nat.le_of_not_gt (fun u=>h ⟨v,hv,u⟩))

def half (m : Nat) := (m*(m+1)+1)/2

theorem small_gate (pm : 0<m) (len : W.length=m) (pos : Pos W) (pr : Primitive W) :
    Cap ((half m)^(m-1)) W ∨
      ∃ M∈W, ∃ C : List Nat, C.length+1=m ∧ Pos C ∧
        ∃ S : Step (half m) M W C, ∀ a d, Safe m C a d →
          Strong (m+1) (half m) W (S.answer a d) (M*d) :=
  height_gate pm (by unfold half;omega) len pos pr

theorem numbers :
    (half 3)^2=36 ∧ (half 4)^3=1000 ∧ (half 5)^4=50625 ∧
    (half 6)^5=4084101 ∧ (half 7)^6=481890304 := by decide +kernel

#print axioms GateB.estimate
#print axioms GateB.return_any
#print axioms GateB.uniform
#print axioms GateB.height_gate
#print axioms GateB.small_gate
#print axioms GateB.numbers
end GateB

import Readout
namespace Free
open ZBridge
variable {N G D a b w Q x : Nat}

theorem strip (_pn : 0<N) (pd : 0<D) {k : Nat}
    (lo : N*(D*k)+D≤N*(a*w)) (hi : N*(b*w)+D≤N*(D*(k+1)))
    (ax : a≤x) (xb : x≤b) : ok N w x D := by
  apply (ok_iff_outside pd).mpr
  intro j
  rw [Nat.add_mul,Nat.one_mul,Nat.mul_assoc N x,Nat.mul_right_comm N j D,Nat.mul_assoc N D]
  by_cases l : j≤k
  · left
    have v := Nat.mul_le_mul_left N (Nat.mul_le_mul_left D l)
    have e := Nat.mul_le_mul_left N (Nat.mul_le_mul_right w ax)
    omega
  · right
    have v := Nat.mul_le_mul_left N (Nat.mul_le_mul_left D (show k+1≤j by omega))
    have e := Nat.mul_le_mul_left N (Nat.mul_le_mul_right w xb)
    omega

theorem strip2 (pn : 0<N) (pq : 0<Q) {k : Nat}
    (lo : N*Q*k+Q≤a*w) (hi : b*w+Q≤N*Q*(k+1))
    (ax : a≤x) (xb : x≤b) : ok N w x (N*Q) := by
  apply strip pn (Nat.mul_pos pn pq) (k:=k) _ _ ax xb
  · rw [← Nat.mul_add];exact Nat.mul_le_mul_left N lo
  · rw [← Nat.mul_add];exact Nat.mul_le_mul_left N hi

def Band (N G w : Nat) : Prop :=
  (w%2=0 ∧ G≤w ∧ w+G≤N*G) ∨
  (w%2=1 ∧ (2*w+2*G≤N*G ∨ (N*G+2*G≤2*w ∧ 2*w+2*G≤3*(N*G))))

theorem even_odd (pn : 4≤N) (pg : 0<G) (band : Band N G w) :
    ok N w (N*G+2) (N*(2*G)) := by
  have ng : 4*G≤N*G := Nat.mul_le_mul_right G pn
  have s : N*(2*G)=2*(N*G) := by rw [Nat.mul_left_comm]
  have q : N*(2*G)*(w/2)+N*G*(w%2)=N*G*w := by
    rw [s,Nat.mul_comm 2 (N*G),Nat.mul_assoc,← Nat.mul_add,Nat.div_add_mod]
  have e : (N*G+2)*w=N*G*w+2*w := Nat.add_mul _ _ _
  rcases band with ⟨ev,_,_⟩|⟨od,h⟩
  · rw [ev,Nat.mul_zero] at q
    apply strip2 (by omega) (by omega) (a:=N*G+2) (b:=N*G+2)
      (k:=w/2) _ _ (Nat.le_refl _) (Nat.le_refl _)
    · omega
    · rw [Nat.mul_succ]; omega
  · rw [od,Nat.mul_one] at q
    rcases h with l|⟨l,r⟩
    · apply strip2 (by omega) (by omega) (a:=N*G+2) (b:=N*G+2)
        (k:=w/2) _ _ (Nat.le_refl _) (Nat.le_refl _)
      · omega
      · rw [Nat.mul_succ]; omega
    · apply strip2 (by omega) (by omega) (a:=N*G+2) (b:=N*G+2)
        (k:=w/2+1) _ _ (Nat.le_refl _) (Nat.le_refl _)
      · rw [Nat.mul_succ]; omega
      · rw [Nat.mul_succ,Nat.mul_succ]; omega

theorem folded {I : Type} {V : I → Nat} (pn : 4≤N) (pg : 0<G)
    (hyp : ∀ i, ∃ u, Band N G u ∧
        (V i%(N*(2*G))=u%(N*(2*G)) ∨ (V i+u)%(N*(2*G))=0)) :
    Win N V := by
  have ng := Nat.mul_le_mul_right G pn
  have s : N*(2*G)=2*(N*G) := by rw [Nat.mul_left_comm]
  have sm : N*G+2<N*(2*G) := by omega
  refine ⟨N*G+2,N*(2*G),by omega,sm,?_⟩
  intro i
  obtain ⟨u,bu,con⟩ := hyp i
  have f := Rise.transfer (w:=V i) (c:=1) sm (even_odd pn pg bu) (by simpa using con)
  rw [Nat.mul_one,Nat.mod_eq_of_lt sm] at f
  exact f

theorem direct {I : Type} {V : I → Nat} (pn : 4≤N) (pg : 0<G)
    (hyp : ∀ i, Band N G (V i)) : Win N V :=
  folded pn pg (fun i => ⟨_,hyp i,Or.inl rfl⟩)

theorem rescue {I : Type} {V : I → Nat} (pn : 4≤N) (pg : 0<G)
    (hyp : ∀ i, V i=1 ∨ (V i%2=0 ∧ G≤V i ∧ V i+G≤N*G)) : Win N V := by
  apply direct pn pg
  intro i
  rcases hyp i with h|h
  · have := Nat.mul_le_mul_right G pn
    rw [h];exact Or.inr ⟨rfl,Or.inl (by omega)⟩
  · exact Or.inl h
end Free
#print axioms Free.strip
#print axioms Free.strip2
#print axioms Free.even_odd
#print axioms Free.folded
#print axioms Free.direct
#print axioms Free.rescue

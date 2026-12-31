import Margin
namespace Free
open ZBridge Rise Chain
variable {n N D L w a d g m : Nat}

theorem inside (pn : 0<n) (_pN : 0<N) (pd : 0<d) (pg : 0<g)
    (v : ok n w a d)
    (cost : n*(d*g+N*(L*w))≤N*(d*g)) : L<a*g := by
  have nz := Nat.mul_pos pn (Nat.mul_pos pd pg)
  have low : d ≤ n*(a*w) := Nat.le_trans v
    (Nat.mul_le_mul_left n (Nat.le_trans (Nat.min_le_left _ _) (Nat.mod_le _ _)))
  have big := Nat.mul_le_mul_left N (Nat.mul_le_mul_right g low)
  rw [Nat.mul_assoc n, Nat.mul_right_comm a w, Nat.mul_left_comm N n] at big
  rw [Nat.mul_add n] at cost
  apply Classical.byContradiction
  intro neg
  have small := Nat.mul_le_mul_left n (Nat.mul_le_mul_left N
    (Nat.mul_le_mul_right w (show a*g≤L by omega)))
  omega

theorem interior (pn : 0<n) (pN : 0<N) (pa : 0<a) (ad : a<d) (pg : 0<g)
    (v : ok n w a d)
    (cost : n*(d*g+N*(L*w))≤N*(d*g)) : L<a*g ∧ a*g+L<d*g := by
  have h := inside pn pN (by omega) pg (mirror (by omega) (by omega) v) cost
  rw [Nat.mul_sub_right_distrib] at h
  exact ⟨inside pn pN (by omega) pg v cost,by omega⟩

def Spread (N n D L : Nat) {I : Type} (V : I → Nat) (us : List Line) :=
  (∀ i, n*(D+N*(L*V i))≤N*D) ∧ Valid N D us ∧
  2*(2*L+1)*us.length + 2*(N*load us) < N*(2*L+1)

theorem attach {I J : Type} {V : I → Nat} {W : J → Nat} {us : List Line}
    (pn : 0<n) (pN : 2≤N) (i : I) (pa : 0<a) (ad : a<d) (pd : 0<D) (div : d∣D)
    (core : ∀ i, ok n (V i) a d) (span : Spread N n D L V us)
    (all : ∀ j, collect V us (W j)) : Win N W := by
  obtain ⟨g,rfl⟩ := div
  have pg : 0<g := by
    by_cases z : g=0
    · rw [z,Nat.mul_zero] at pd;omega
    · omega
  obtain ⟨l,r⟩ := interior pn (by omega) pa ad pg (core i) (span.1 i)
  exact widen pn pN pa ad pg core span.1 l r span.2.1 span.2.2 all

theorem rise {J : Type} {V : Fin m → Nat} {W : J → Nat} {us : List Line}
    (pn : 44≤n) (pN : n<N) (pm : 0<m) (fit : Fits n V) (pd : 0<D)
    (units : ∀ a d, Sample n a d → d∣D)
    (span : Spread N n D L V us) (all : ∀ j, collect V us (W j)) : Win N W := by
  obtain ⟨a,d,s,p,l,_,okv⟩ := D3 pn fit.1 fit.2.1 fit.2.2
  exact attach (by omega) (by omega) ⟨0,pm⟩ p l pd (units a d s) okv span all

theorem word_zero {i : Fin m} {k P G} (pn : 2≤N) (word : Word N i k P G)
    (cut : ∀ v, Sol G i (2*k) v →
      (∀ j, (∃ b, Back G i (2*k) j b) →
        Back G i (2*k) j (v j) ∧ ∀ b, Back G i (2*k) j b → v j ≤ b) →
      Nonempty (Plan N v) ∨ ∃ g, 4≤N ∧ 0<g ∧ ∀ j, Band N g (v j)) :
    ∃ x, Back G i (2*k) x 0 := by
  apply Classical.byContradiction
  intro no
  obtain ⟨v,sol,reach⟩ := assemble pn word (fun x h => no ⟨x,h⟩)
  apply sol_no_win word sol
  rcases cut v sol reach with pk|⟨g,n,pos,h⟩
  · obtain ⟨p⟩ := pk
    exact close pn p
  · exact direct n pos h
end Free
#print axioms Free.inside
#print axioms Free.interior
#print axioms Free.attach
#print axioms Free.rise
#print axioms Free.word_zero

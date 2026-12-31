import Exit
namespace Last
open ZBridge
variable {N D a w : Nat} {I : Type} {V : I → Nat} {i : I}

theorem mono (_pd : 0<D) (le : a≤N) {x : Nat} (h : ok a w x D) :
    ok N w x D := by
  exact Nat.le_trans h (Nat.mul_le_mul_right _ le)

theorem trim {b : Nat} (pd : 0<D) (i : I) (h : ∀ j, ok N (V j) b D) : Win N V := by
  have g (j) : ok N (V j) (b%D) D := by
    unfold ok;rw [Nat.mod_mul_mod]; exact h j
  have r : 0<b%D := by
    by_cases z : b%D=0
    · have e := g i
      simp [ok,z] at e;omega
    · omega
  exact ⟨b%D,D,r,Nat.mod_lt _ pd,g⟩

def Guard (N D : Nat) (V : I → Nat) (i : I) (a : Nat) :=
  ∃ j, ok (N-1) (V j) a D ∧ holds N D a (V i) (V j)

def Trap (N D : Nat) (V : I → Nat) (i : I) (a : Nat) :=
  ¬ok N (V i) a D ∧ Guard N D V i a ∧ Guard N D V i (D-a)

theorem shift (pn : 2≤N) (pd : 0<D) (pw : 0<V i)
    (base : ∀ j, j≠i → ok (N-1) (V j) a D)
    (hole : ¬Guard N D V i a) : Win N V := by
  have pq := Nat.mul_pos (Nat.mul_pos (by omega : 0<N) pw) pd
  apply trim (b:=N*V i*a+need N D a (V i)) pq i
  intro j
  by_cases h : j=i
  · subst j;exact released pn pd pw a
  · have s := base j h
    exact preserve pn pd pw (mono pd (by omega) s) (fun z => hole ⟨j,s,z⟩)

theorem two_sides (pn : 2≤N) (pd : 0<D) (pa : a≤D) (pw : 0<V i)
    (base : ∀ j, j≠i → ok (N-1) (V j) a D)
    (no : ¬Win N V) : Trap N D V i a := by
  refine ⟨?_,Classical.byContradiction (fun t => no (shift pn pd pw base t)),?_⟩
  · intro h
    apply no
    apply trim pd i (b:=a)
    intro j
    by_cases e : j=i
    · subst j; exact h
    · exact mono pd (by omega) (base _ e)
  · exact Classical.byContradiction (fun t => no (shift pn pd pw
      (fun j e => mirror pa pd (base j e)) t))

theorem fast (pn : 2≤N) (pd : 0<D) {v : Nat}
    (safe : ok (N-1) v a D) (h : holds N D a w v) :
    D*w < (N-1)*need N D a w*v := by
  unfold holds at h
  have z := Nat.mul_le_mul_right w ((residue_ok pd).mp safe).2
  have b := Nat.mul_lt_mul_of_pos_left h (by omega : 0<N-1)
  rw [Nat.mul_add,← Nat.mul_assoc (N-1) (need _ _ _ _),
    ← Nat.mul_assoc (N-1) (N*_), ← Nat.mul_assoc (N-1) N] at b
  have c := Nat.mul_le_mul_left N z
  rw [← Nat.mul_assoc N ((N-1)*_),← Nat.mul_assoc N (N-1), Nat.mul_comm N (N-1)] at c
  have sub : N*(D*w)=(N-1)*(D*w)+D*w := by
    rw [← Nat.succ_mul, show (N-1).succ=N by omega]
  omega
end Last
#print axioms Last.mono
#print axioms Last.trim
#print axioms Last.shift
#print axioms Last.two_sides
#print axioms Last.fast

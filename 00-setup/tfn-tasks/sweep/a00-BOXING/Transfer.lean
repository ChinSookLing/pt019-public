import Cuts
namespace MatrixCut
open ZBridge Chain
variable {I : Type} {N : Nat}

-- Allow every strict overlap in the forward comparison.
def Full (N : Nat) (v : I → Nat) : Rule I :=
  fun i j k s => i ≠ j ∧ (N*(s+1)-1)*v i < (N*k+1)*v j

theorem full_mono (N : Nat) (v : I → Nat) : Mono (Full N v) := by
  rintro i j r s r' s' ⟨ne,e⟩ u w
  have le := Nat.mul_le_mul_right (v i) (Nat.sub_le_sub_right
    (Nat.mul_le_mul_left N (Nat.add_le_add_right w 1)) 1)
  have ge := Nat.mul_le_mul_right (v j) (Nat.add_le_add_right (Nat.mul_le_mul_left N u) 1)
  exact ⟨ne,by omega⟩

theorem word_hit {i : I} {k P E} (p : Word N i k P E)
    {v : I → Nat} (he : Edges E v) : Hit (Full N v) i k := by
  induction p with
  | start i => exact .init _
  | @more i k P E j l w ne pos _ ih =>
    have a := he i j (N*l-1) (N*k+1) (Or.inr ⟨rfl,rfl,rfl,rfl⟩)
    have b := ih (fun _ _ _ _ t => he _ _ _ _ (Or.inl t))
    cases l with
    | zero => omega
    | succ l => exact .step ⟨ne,a⟩ b

theorem win_iff_stop {m : Nat} (hn : 2 ≤ N) (v : Fin (m+1) → Nat) (pv : Pos v) :
    Win N v ↔ ∃ c, Stop v (Full N v) c := by
  rw [stop_iff (full_mono N v)]
  constructor
  · exact fun h t => finish_no_win (N:=N) (fun _ _ _ _ e => e.2) t h
  · intro no
    apply Classical.byContradiction
    intro bad
    obtain ⟨i,k,P,E,p,s⟩ := (realized_iff hn v pv).mpr bad
    exact no ⟨i,k,word_hit p s.2.1,s.2.2⟩

-- Under a componentwise minimal failure, reducing a table and then
-- reducing the speeds is constrained by the same set of reachable turns.
def Minimal (N : Nat) (v : I → Nat) : Prop :=
  ¬ Win N v ∧ ∀ w : I → Nat, Pos w → (∀ i, w i ≤ v i) → w ≠ v → Win N w

theorem keep_cut {v c w : I → Nat} {S : Rule I}
    (min : Minimal N v) (stop : Stop v S c) (hits : ∀ i, Hit S i (c i))
    (pw : Pos w) (le : ∀ i, w i ≤ v i) (legal : Legal N w S) :
    ∀ i, 2*c i < w i := by
  intro i
  by_cases h : w = v
  · subst w
    exact stop.1 i
  · apply Nat.lt_of_not_ge
    intro bad
    exact finish_no_win legal ⟨i,c i,hits i,bad⟩ (min.2 w pw le h)

-- A strict ratio can be replaced by a weak comparison on one pair
-- if that pair's equality transitions have been suppressed.
theorem lower_legal (v : I → Nat) (p q : I → I → Nat) (a b : I) (pv : Pos v)
    (fit : ∀ i j, i ≠ j → p i j * v i ≤ q i j * v j)
    (other : ∀ i j, i ≠ j → ¬ (i=a ∧ j=b) → p i j * v i < q i j * v j) :
    Legal N v (Lower N p q a b) := by
  rintro i j k s ⟨⟨ne,e⟩,t⟩
  have r : (N*(s+1)-1)*q i j*v i < (N*k+1)*q i j*v j := by
    by_cases b0 : i=a ∧ j=b
    · have u := Nat.mul_lt_mul_of_pos_right (t b0) (pv i)
      have w := Nat.mul_le_mul_left (N*k+1) (fit i j ne)
      rw [← Nat.mul_assoc, ← Nat.mul_assoc] at w
      exact Nat.lt_of_lt_of_le u w
    · have u := Nat.mul_le_mul_right (v i) e
      have w := Nat.mul_lt_mul_of_pos_left (other i j ne b0) (Nat.succ_pos (N*k))
      rw [← Nat.mul_assoc, ← Nat.mul_assoc] at w
      exact Nat.lt_of_le_of_lt u w
  rw [Nat.mul_right_comm (N*(s+1)-1), Nat.mul_right_comm (N*k+1) (q i j)] at r
  exact Nat.lt_of_mul_lt_mul_right r

theorem critical_floor {v c w : I → Nat} {p q : I → I → Nat} {a b : I}
    (min : Minimal N v) (e : Critical N v p q a b c)
    (pw : Pos w) (le : ∀ i, w i ≤ v i)
    (fit : ∀ i j, i ≠ j → p i j * w i ≤ q i j * w j)
    (other : ∀ i j, i ≠ j → ¬ (i=a ∧ j=b) → p i j * w i < q i j * w j) :
    ∀ i, 2*c i < w i :=
  keep_cut min e.stop e.hits pw le (lower_legal w p q a b pw fit other)

theorem critical_change {v w : I → Nat} {p q : I → I → Nat} {a b : I}
    (min : Minimal N v) (win : Finish v (Table N p q))
    (pw : Pos w) (le : ∀ i, w i ≤ v i) (diff : w ≠ v)
    (fit : ∀ i j, i ≠ j → p i j * w i ≤ q i j * w j)
    (other : ∀ i j, i ≠ j → ¬ (i=a ∧ j=b) → p i j * w i < q i j * w j)
    (ne : a ≠ b) : p a b * w a = q a b * w b := by
  apply Nat.le_antisymm (fit a b ne)
  apply Nat.le_of_not_gt
  intro t
  have f : ∀ i j, i ≠ j → p i j * w i < q i j * w j := by
    intro i j ij
    by_cases h : i=a ∧ j=b
    · obtain ⟨rfl,rfl⟩ := h
      exact t
    · exact other i j ij h
  obtain ⟨i,k,g,u⟩ := win
  exact finish_no_win (table_legal N w p q f) ⟨i,k,g,Nat.le_trans (le i) u⟩ (min.2 w pw le diff)

theorem critical_growth {v : I → Nat} {p q : I → I → Nat} {c d : I → Nat} {a b x y : I}
    (u : Critical N v p q a b c) (w : Critical N v p q x y d)
    (diff : ¬ (a=x ∧ b=y)) (le : ∀ i, c i ≤ d i) :
    c b < d b ∧ c x < d x := by
  constructor
  · apply Nat.lt_of_not_ge
    intro h
    have e := table_mono N p q _ _ _ _ _ _ u.edge (le a) h
    obtain ⟨g,r,_⟩ := w.pin _ _ _ _ e (Nat.le_refl _) (Nat.le_refl _)
    exact diff ⟨g,r⟩
  · apply Nat.lt_of_not_ge
    intro h
    have e := table_mono N p q _ _ _ _ _ _ w.edge h (le y)
    obtain ⟨g,r,_⟩ := u.pin _ _ _ _ e (Nat.le_refl _) (Nat.le_refl _)
    exact diff ⟨g.symm,r.symm⟩

end MatrixCut
#print axioms MatrixCut.full_mono
#print axioms MatrixCut.word_hit
#print axioms MatrixCut.win_iff_stop
#print axioms MatrixCut.keep_cut
#print axioms MatrixCut.lower_legal
#print axioms MatrixCut.critical_floor
#print axioms MatrixCut.critical_change
#print axioms MatrixCut.critical_growth

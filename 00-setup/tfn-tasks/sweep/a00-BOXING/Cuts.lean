import Z
namespace MatrixCut
open ZBridge Chain
variable {I : Type} {N : Nat}

-- i,j,r,s encode k=r and l=s+1. Nonnegative, always a positive new turn.
abbrev Rule (I : Type) := I → I → Nat → Nat → Prop
def Mono (R : Rule I) : Prop :=
  ∀ i j r s r' s', R i j r s → r ≤ r' → s' ≤ s → R i j r' s'
def Legal (N : Nat) (v : I → Nat) (R : Rule I) : Prop :=
  ∀ i j k s, R i j k s → (N*(s+1)-1)*v i < (N*k+1)*v j

inductive Hit (R : Rule I) : I → Nat → Prop where
  | init (i : I) : Hit R i 0
  | step {i j k s} : R i j k s → Hit R i k → Hit R j (s+1)

def Finish (v : I → Nat) (R : Rule I) : Prop :=
  ∃ i k, Hit R i k ∧ v i ≤ 2*k

def Stop (v : I → Nat) (R : Rule I) (c : I → Nat) : Prop :=
  (∀ i, 2*c i < v i) ∧ (∀ i j, ¬ R i j (c i) (c j))

theorem limits {R : Rule I} (m : Mono R) {v c : I → Nat} (hc : Stop v R c)
    {i k} (p : Hit R i k) : k ≤ c i := by
  induction p with
  | init => omega
  | @step i j k s h _ ih =>
    apply Nat.le_of_not_gt
    intro bad
    exact hc.2 i j (m _ _ _ _ _ _ h ih (by omega))

private theorem greatest (P : Nat → Prop) (start : P 0) (a : Nat)
    (bound : ∀ n, P n → n ≤ a) : ∃ n, P n ∧ ∀ b, P b → b ≤ n := by
  induction a with
  | zero => exact ⟨0,start,bound⟩
  | succ a ih =>
    by_cases b : P (a+1)
    · exact ⟨a+1,b,bound⟩
    · apply ih
      intro k hk
      have h := bound k hk
      have g : k ≠ a+1 := fun t => b (t ▸ hk)
      omega

-- The least stop is constructed from reachable turns, with no chosen time.
theorem canonical {v : I → Nat} {R : Rule I} (m : Mono R) (no : ¬ Finish v R) :
    ∃ c, Stop v R c ∧ (∀ i, Hit R i (c i)) ∧
      ∀ d, Stop v R d → ∀ i, c i ≤ d i := by
  have b (i : I) (k : Nat) (h : Hit R i k) : 2*k < v i :=
    Nat.lt_of_not_ge (fun z => no ⟨i,k,h,z⟩)
  have f := fun i => greatest (Hit R i) (.init i) (v i)
    (fun k h => by have := b i k h; omega)
  let c := fun i => Classical.choose (f i)
  have hc (i) : Hit R i (c i) ∧ ∀ w, Hit R i w → w ≤ c i :=
    Classical.choose_spec (f i)
  refine ⟨c,⟨fun i => b _ _ (hc i).1,?_⟩,fun i => (hc i).1,
    fun _ hd i => limits m hd (hc i).1⟩
  intro i j e
  have := (hc j).2 _ (.step e (hc i).1)
  omega

theorem stop_iff {v : I → Nat} {R : Rule I} (m : Mono R) :
    (∃ c, Stop v R c) ↔ ¬ Finish v R := by
  constructor
  · rintro ⟨c,h⟩ ⟨i,k,b,e⟩
    have := limits m h b
    have := h.1 i
    omega
  · intro h
    obtain ⟨c,hc,_⟩ := canonical m h
    exact ⟨c,hc⟩

theorem finish_no_win {v : I → Nat} {R : Rule I}
    (legal : Legal N v R) (f : Finish v R) : ¬ Win N v := by
  intro win
  obtain ⟨a,d,ha,hd,s⟩ := half win
  have pd : 0 < d := by omega
  have e : ∀ i k, Hit R i k → (N*k+1)*d ≤ N*a*v i := by
    intro i k p
    induction p with
    | init i =>
      have z := s i 0
      simp at z
      omega
    | @step i j k l h _ ih =>
      have r := legal _ _ _ _ h
      rcases s j (l+1) with z | z
      · exact z
      have h' : N*a*v j ≤ (N*(l+1)-1)*d := by
        rw [Nat.sub_one_mul]
        exact Nat.le_sub_of_add_le z
      have g := Nat.mul_lt_mul_of_pos_right r pd
      rw [Nat.mul_right_comm (N*(l+1)-1), Nat.mul_right_comm (N*k+1)] at g
      have l1 := Nat.mul_le_mul_right (v i) h'
      have r1 := Nat.mul_le_mul_right (v j) ih
      rw [Nat.mul_right_comm (N*a) (v j)] at l1
      omega
  obtain ⟨i,k,g,z⟩ := f
  have t := e i k g
  rw [Nat.add_mul,Nat.one_mul] at t
  have b := Nat.mul_le_mul_left (N*a) z
  have r := Nat.mul_le_mul_left (N*k) hd
  have y : N*a*(2*k) = N*k*(2*a) := by
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  omega

-- A dictionary of directed rational thresholds. Numerator zero disables
-- a directed pair for N>=2 and positive denominators.
def Table (N : Nat) (p q : I → I → Nat) : Rule I :=
  fun i j k s => i ≠ j ∧ (N*(s+1)-1)*q i j ≤ (N*k+1)*p i j

theorem table_mono (N : Nat) (p q : I → I → Nat) : Mono (Table N p q) := by
  rintro i j r s r' s' ⟨ne,e⟩ a b
  have u := Nat.mul_le_mul_left N a
  have t := Nat.mul_le_mul_left N (show s'+1 ≤ s+1 by omega)
  have l := Nat.mul_le_mul_right (q i j)
    (show N*(s'+1)-1 ≤ N*(s+1)-1 by omega)
  have h := Nat.mul_le_mul_right (p i j) (show N*r+1 ≤ N*r'+1 by omega)
  exact ⟨ne,by omega⟩

theorem table_legal (N : Nat) (v : I → Nat) (p q : I → I → Nat)
    (fit : ∀ i j, i ≠ j → p i j * v i < q i j * v j) :
    Legal N v (Table N p q) := by
  rintro i j k s ⟨ne,e⟩
  have f := fit i j ne
  have u := Nat.mul_le_mul_right (v i) e
  have l := Nat.mul_lt_mul_of_pos_left f (Nat.succ_pos (N*k))
  rw [← Nat.mul_assoc, ← Nat.mul_assoc] at l
  have r := Nat.lt_of_le_of_lt u l
  rw [Nat.mul_right_comm (N*(s+1)-1),Nat.mul_right_comm (N*k+1) (q i j)] at r
  exact Nat.lt_of_mul_lt_mul_right r

-- If all transitions except a specific one are blocked by c, a path that
-- crosses c for the first time has to use that transition.
theorem first_cross {R : Rule I} {c : I → Nat} {j b}
    (p : Hit R j b) (outside : c j < b) :
    ∃ x y k s, Hit R x k ∧ R x y k s ∧ k ≤ c x ∧ c y ≤ s := by
  induction p with
  | init => omega
  | @step i j k s h g ih =>
    by_cases t : c i < k
    · exact ih t
    · exact ⟨i,j,k,s,g,h,by omega,by omega⟩

-- State a local necessary condition even for a specific crossing.
def Pin (R : Rule I) (c : I → Nat) (a b : I) : Prop :=
  ∀ x y k s, R x y k s → k ≤ c x → c y ≤ s →
    x=a ∧ y=b ∧ k=c a ∧ s=c b

theorem forced {v c : I → Nat} {R : Rule I} (f : Finish v R)
    (small : ∀ x, 2*c x < v x) {a b : I} (pin : Pin R c a b) :
    Hit R a (c a) ∧ R a b (c a) (c b) := by
  obtain ⟨i,k,h,e⟩ := f
  have s := small i
  obtain ⟨x,y,r,t,g,step,lt,rt⟩ := first_cross (c:=c) h (by omega)
  obtain ⟨rfl,rfl,rfl,rfl⟩ := pin x y r t step lt rt
  exact ⟨g,step⟩

-- At a critical ratio the only edge that exits this lower region is exact.
theorem ratio_pin {p q : I → I → Nat} (hn : 2 ≤ N)
    {c : I → Nat} {a b : I} (pp : 0 < p a b) (qq : 0 < q a b)
    (only : ∀ i j, Table N p q i j (c i) (c j) → i = a ∧ j = b)
    (eq : (N*(c b+1)-1)*q a b = (N*c a+1)*p a b) :
    Pin (Table N p q) c a b := by
  intro x y k s e le ge
  have z := table_mono N p q _ _ _ _ _ _ e le ge
  obtain ⟨rfl,rfl⟩ := only x y z
  have left := e.2
  have right := Nat.mul_le_mul_right (p x y) (Nat.add_le_add_right (Nat.mul_le_mul_left N le) 1)
  have right' := Nat.mul_le_mul_right (q x y)
    (Nat.sub_le_sub_right (Nat.mul_le_mul_left N (Nat.add_le_add_right ge 1)) 1)
  have u : (N*k+1)*p x y = (N*c x+1)*p x y := by omega
  have w : (N*(s+1)-1)*q x y = (N*(c y+1)-1)*q x y := by omega
  have ke := Nat.eq_of_mul_eq_mul_right pp u
  have se := Nat.eq_of_mul_eq_mul_right qq w
  have pn : 0 < N := by omega
  have hk := Nat.eq_of_mul_eq_mul_left pn (show N*k = N*c x by omega)
  have lo := Nat.mul_le_mul_left N (show 1 ≤ c y+1 by omega)
  rw [Nat.mul_one] at lo
  have hs := Nat.eq_of_mul_eq_mul_left pn (show N*(s+1)=N*(c y+1) by omega)
  exact ⟨rfl,rfl,hk,by omega⟩

def Except (R : Rule I) (c : I → Nat) (a b : I) : Prop :=
  ∀ i j, R i j (c i) (c j) → i=a ∧ j=b

-- If both tails are dominated by the other cut, the join is a stop.
theorem join_obstruction {v : I → Nat} {R : Rule I} (mon : Mono R)
    (win : Finish v R) {c d : I → Nat} {a b x y : I}
    (p : Except R c a b) (q : Except R d x y)
    (hc : ∀ i, 2*c i < v i) (hd : ∀ i, 2*d i < v i)
    (diff : ¬ (a=x ∧ b=y)) : d a < c a ∨ c x < d x := by
  apply Classical.byContradiction
  intro bad
  have g : c a ≤ d a := by omega
  have h : d x ≤ c x := by omega
  let z := fun i => max (c i) (d i)
  apply (stop_iff mon).mp _ win
  refine ⟨z, ?_, ?_⟩
  · intro i
    have := hc i
    have := hd i
    unfold z
    omega
  · intro i j e
    have t1 : c j ≤ z j := Nat.le_max_left _ _
    have t2 : d j ≤ z j := Nat.le_max_right _ _
    have l : i=a ∧ j=b ∨ i=x ∧ j=y := by
      by_cases b0 : d i ≤ c i
      · exact Or.inl (p i j (mon i j _ _ _ _ e (by unfold z; omega) t1))
      · exact Or.inr (q i j (mon i j _ _ _ _ e (by unfold z; omega) t2))
    rcases l with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
    · exact diff (q i j (mon i j _ _ _ _ e (by unfold z; omega) t2))
    · obtain ⟨u,w⟩ := p i j (mon i j _ _ _ _ e (by unfold z; omega) t1)
      exact diff ⟨u.symm,w.symm⟩


-- Close just the equality case of a single entry, retaining weaker transitions.
def Lower (N : Nat) (p q : I → I → Nat) (a b : I) : Rule I := fun i j k s =>
  Table N p q i j k s ∧
    ((i=a ∧ j=b) → (N*(s+1)-1)*q i j < (N*k+1)*p i j)

theorem lower_mono (N : Nat) (p q : I → I → Nat) (a b : I) :
    Mono (Lower N p q a b) := by
  rintro i j r s r' s' ⟨e,t⟩ u w
  refine ⟨table_mono N p q i j _ _ _ _ e u w,?_⟩
  intro eq
  have le := Nat.mul_le_mul_right (q i j) (Nat.sub_le_sub_right
    (Nat.mul_le_mul_left N (Nat.add_le_add_right w 1)) 1)
  have ge := Nat.mul_le_mul_right (p i j) (Nat.add_le_add_right (Nat.mul_le_mul_left N u) 1)
  have := t eq
  omega

-- Reach is all we need from the second cut. Every node of d must be
-- attainable via the smaller table, in which d is an actual stop.
theorem reach_nested {v c d : I → Nat} {R S : Rule I}
    {a b : I} (p : Pin R c a b) (s : Mono S) (sub : ∀ i j k t, S i j k t → R i j k t)
    (stop : Stop v S d) (hits : ∀ i, Hit S i (d i))
    (before : d a < c a) : ∀ i, d i ≤ c i := by
  have z : ∀ i k, Hit S i k → k ≤ c i := by
    intro i k h
    induction h with
    | init => omega
    | @step i j k t e old ih =>
      by_cases g : c j ≤ t
      · obtain ⟨rfl,_,u,_⟩ := p i j _ _ (sub i j k t e) ih g
        have := limits s stop old
        omega
      · omega
  exact fun i => z _ _ (hits i)

structure Critical (N : Nat) (v : I → Nat) (p q : I → I → Nat) (a b : I)
    (c : I → Nat) : Prop where
  stop : Stop v (Lower N p q a b) c
  hits : ∀ i, Hit (Lower N p q a b) i (c i)
  pin : Pin (Table N p q) c a b
  edge : Table N p q a b (c a) (c b)
  eq : (N*(c b+1)-1)*q a b = (N*c a+1)*p a b

theorem make_critical {p q : I → I → Nat} {v : I → Nat} {a b : I} (hn : 2 ≤ N)
    (pp : 0 < p a b) (qq : 0 < q a b) (win : Finish v (Table N p q))
    (dead : ¬ Finish v (Lower N p q a b)) :
    ∃ c, Critical N v p q a b c := by
  obtain ⟨c,stop,hits,_⟩ := canonical (lower_mono N p q a b) dead
  have only : Except (Table N p q) c a b := by
    intro i j e
    apply Classical.byContradiction
    intro g
    exact stop.2 i j ⟨e,fun u => False.elim (g u)⟩
  have edge : Table N p q a b (c a) (c b) := by
    apply Classical.byContradiction
    intro no
    apply (stop_iff (table_mono N p q)).mp _ win
    refine ⟨c,stop.1,?_⟩
    intro i j e
    obtain ⟨rfl,rfl⟩ := only i j e
    exact no e
  have eq : (N*(c b+1)-1)*q a b = (N*c a+1)*p a b := by
    apply Nat.le_antisymm edge.2
    apply Nat.le_of_not_gt
    intro r
    exact stop.2 a b ⟨edge,fun _ => r⟩
  exact ⟨c,stop,hits,ratio_pin hn pp qq only eq,edge,eq⟩

theorem critical_order {v : I → Nat} {p q : I → I → Nat} {c d : I → Nat} {a b x y : I}
    (win : Finish v (Table N p q))
    (u : Critical N v p q a b c) (w : Critical N v p q x y d)
    (diff : ¬ (a=x ∧ b=y)) :
    ((∀ i, d i ≤ c i) ∧ d a < c a) ∨ ((∀ i, c i ≤ d i) ∧ c x < d x) := by
  have ce : Except (Table N p q) c a b := by
    intro i j e
    obtain ⟨g,h,_⟩ := u.pin _ _ _ _ e (Nat.le_refl _) (Nat.le_refl _)
    exact ⟨g,h⟩
  have de : Except (Table N p q) d x y := by
    intro i j e
    obtain ⟨g,h,_⟩ := w.pin _ _ _ _ e (Nat.le_refl _) (Nat.le_refl _)
    exact ⟨g,h⟩
  rcases join_obstruction (table_mono N p q) win ce de u.stop.1 w.stop.1 diff with t|t
  · exact Or.inl ⟨reach_nested u.pin (lower_mono N p q x y)
      (fun _ _ _ _ e => e.1) w.stop w.hits t,t⟩
  · exact Or.inr ⟨reach_nested w.pin (lower_mono N p q a b)
      (fun _ _ _ _ e => e.1) u.stop u.hits t,t⟩

end MatrixCut
#print axioms MatrixCut.limits
#print axioms MatrixCut.canonical
#print axioms MatrixCut.stop_iff
#print axioms MatrixCut.finish_no_win
#print axioms MatrixCut.table_mono
#print axioms MatrixCut.table_legal
#print axioms MatrixCut.first_cross
#print axioms MatrixCut.forced
#print axioms MatrixCut.ratio_pin
#print axioms MatrixCut.join_obstruction
#print axioms MatrixCut.lower_mono
#print axioms MatrixCut.reach_nested
#print axioms MatrixCut.make_critical
#print axioms MatrixCut.critical_order

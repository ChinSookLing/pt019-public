import Std

namespace A00K44

/-- A and D may be any integral representative with D > 0.
    Unsafe means strict failure for some winding. -/
def Hit (N D w A : Int) : Prop :=
  ∃ k : Int, -D < N*(w*A-k*D) ∧ N*(w*A-k*D) < D

def Good (N D A : Int) (W : List Int) : Prop :=
  0 < A ∧ A < D ∧ ∀ v ∈ W, ¬ Hit N D v A

def Far (N D z : Int) : Prop :=
  ∀ k : Int, N*(z-k*D) ≤ -(2*D) ∨ 2*D ≤ N*(z-k*D)

def Separate (N D b A C : Int) : Prop :=
  Far N D (b*(A+C)) ∨ Far N D (b*(A-C))

theorem incompatible {N D b A C : Int}
    (s : Separate N D b A C) (a : Hit N D b A) (c : Hit N D b C) : False := by
  obtain ⟨j,hj,gj⟩ := a
  obtain ⟨k,hk,gk⟩ := c
  rcases s with p|p
  · have z := p (j+k)
    rw [Int.mul_add,Int.add_mul,show b*A+b*C-(j*D+k*D)=b*A-j*D+(b*C-k*D) by omega,
        Int.mul_add] at z
    omega
  · have z := p (j-k)
    rw [Int.mul_sub b A C,Int.sub_mul,show b*A-b*C-(j*D-k*D)=b*A-j*D-(b*C-k*D) by omega,
        Int.mul_sub N] at z
    omega

theorem widen {N D A : Int} {F : List Int} (hn : 2 ≤ N) (x : Good (N-1) D A F) :
    Good N D A F := by
  obtain ⟨a,d,s⟩ := x
  refine ⟨a,d,?_⟩
  intro v hv h
  obtain ⟨k,l,r⟩ := h
  apply s v hv
  refine ⟨k,?_⟩
  rw [Int.sub_mul,Int.one_mul]
  by_cases t : 0 ≤ v*A-k*D
  · have m := Int.mul_nonneg (show 0 ≤ N-1 by omega) t
    rw [Int.sub_mul,Int.one_mul] at m
    omega
  · have m := Int.mul_nonneg (show 0 ≤ N-1 by omega) (show 0 ≤ -(v*A-k*D) by omega)
    rw [Int.mul_neg,Int.sub_mul,Int.one_mul] at m
    omega

theorem far_window (N D z j : Int) (hn : 0 < N) (hd : 0 < D)
    (l : 2*D ≤ N*(z-j*D)) (r : N*(z-(j+1)*D) ≤ -(2*D)) :
    Far N D z := by
  intro k
  by_cases m : k ≤ j
  · have a := Int.mul_le_mul_of_nonneg_right m (Int.le_of_lt hd)
    exact Or.inr (Int.le_trans l (Int.mul_le_mul_of_nonneg_left (by omega) (Int.le_of_lt hn)))
  · have a := Int.mul_le_mul_of_nonneg_right (show j+1 ≤ k by omega) (Int.le_of_lt hd)
    exact Or.inl (Int.le_trans (Int.mul_le_mul_of_nonneg_left (by omega) (Int.le_of_lt hn)) r)

theorem interior (N D z j : Int) (hn : 0 < N) (hd : 0 < D)
    (l : D ≤ N*(z-j*D)) (r : N*(z-(j+1)*D) ≤ -D) :
    ∀ k : Int, ¬ (-D < N*(z-k*D) ∧ N*(z-k*D) < D) := by
  intro k hk
  by_cases m : k ≤ j
  · have a := Int.mul_le_mul_of_nonneg_right m (Int.le_of_lt hd)
    have p := Int.mul_le_mul_of_nonneg_left
      (show z-j*D ≤ z-k*D by omega) (Int.le_of_lt hn)
    omega
  · have a := Int.mul_le_mul_of_nonneg_right (show j+1 ≤ k by omega) (Int.le_of_lt hd)
    have p := Int.mul_le_mul_of_nonneg_left
      (show z-k*D ≤ z-(j+1)*D by omega) (Int.le_of_lt hn)
    omega

def row (N D A v : Int) : Bool :=
  let j := v*A/D
  decide (D ≤ N*(v*A-j*D) ∧ N*(v*A-(j+1)*D) ≤ -D)

theorem row_sound {N D A : Int} {F : List Int} (hn : 0 < N)
    (pa : 0 < A) (ad : A < D) (r : F.all (row N D A) = true) : Good N D A F := by
  refine ⟨pa,ad,?_⟩
  intro v hv h
  obtain ⟨j,hj⟩ := h
  have g := (List.all_eq_true.mp r) v hv
  unfold row at g
  have u := of_decide_eq_true g
  exact interior N D (v*A) (v*A/D) hn (by omega) u.1 u.2 j hj


-- Shared arithmetic from KEY-43, reproduced so the package builds alone.
#print axioms incompatible
#print axioms widen
#print axioms far_window
#print axioms interior
#print axioms row_sound

def edge (N D : Int) (B : List Int) (a c : Int) : Prop :=
  ∀ b ∈ B, Separate N D b a c

theorem debit {N D : Int} (ts B : List Int)
    (conf : ts.Pairwise (edge N D B)) (paid : ∀ a ∈ ts, ∃ b ∈ B, Hit N D b a) :
    ts.length ≤ B.length := by
  induction ts generalizing B with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨ex,tail⟩ := List.pairwise_cons.mp conf
    obtain ⟨v,hv,hit⟩ := paid x (by simp)
    have left : xs.Pairwise (edge N D (B.erase v)) := by
      apply tail.imp
      intro a c h b hb
      exact h b (List.mem_of_mem_erase hb)
    have rem : ∀ a ∈ xs, ∃ b ∈ B.erase v, Hit N D b a := by
      intro a ha
      obtain ⟨w,hw,bad⟩ := paid a (List.mem_cons_of_mem _ ha)
      have ne : w ≠ v := by
        intro h
        subst w
        exact incompatible (ex a ha v hv) hit bad
      exact ⟨w,(List.mem_erase_of_ne ne).mpr hw,bad⟩
    have lim := ih (B.erase v) left rem
    rw [List.length_erase_of_mem hv] at lim
    have pos : 0 < B.length := List.length_pos_of_mem hv
    rw [List.length_cons]
    omega

theorem charge {N D a : Int} {B F : List Int}
    (core : Good N D a F) (fail : ¬Good N D a (B ++ F)) :
    ∃ b ∈ B, Hit N D b a := by
  apply Classical.byContradiction
  intro h
  apply fail
  refine ⟨core.1,core.2.1,?_⟩
  intro b hb bad
  rcases List.mem_append.mp hb with b1|b2
  · exact h ⟨b,b1,bad⟩
  · exact core.2.2 b b2 bad

theorem countExit {N D : Int} (ts B F : List Int)
    (size : (B ++ F).length + 1 = N.toNat)
    (core : ∀ a ∈ ts, Good N D a F)
    (conf : ts.Pairwise (edge N D B))
    (supply : N.toNat ≤ ts.length + F.length) :
    ∃ a ∈ ts, Good N D a (B ++ F) := by
  apply Classical.byContradiction
  intro none
  have paid : ∀ a ∈ ts, ∃ b ∈ B, Hit N D b a := by
    intro a ha
    exact charge (core a ha) (fun f => none ⟨a,ha,f⟩)
  have p := debit ts B conf paid
  rw [List.length_append] at size
  omega

/-- A walk of incompatibilities forces alternating labels under a failed table. -/
inductive Walk (R : Int → Int → Prop) : Int → Int → Bool → Prop
  | point (x : Int) : Walk R x x false
  | extend {x y z : Int} {par : Bool} :
     Walk R x y par → R y z → Walk R x z (!par)

theorem alternate {R : Int → Int → Prop} (label : Int → Bool)
    (flip : ∀ a c, R a c → label a ≠ label c)
    {a c : Int} {par : Bool} (path : Walk R a c par) :
    label c = if par then !(label a) else label a := by
  induction path with
  | point => simp
  | @extend y z sign _ e ih =>
    have t := flip _ _ e
    cases sign <;> cases k : label a <;> cases m : label y <;> cases n : label z <;>
      simp_all

def validEdge (N D b c : Int) (F : List Int) (x y : Int) :=
  Good N D x F ∧ Good N D y F ∧ Separate N D b x y ∧ Separate N D c x y

theorem oddExit {N D b c A : Int} {F : List Int}
    (cy : Walk (validEdge N D b c F) A A true) :
    ∃ x, Good N D x (b::c::F) := by
  classical
  apply Classical.byContradiction
  intro none
  let label (x : Int) := decide (Hit N D b x)
  have needs (x : Int) (f : Good N D x F) (nb : ¬Hit N D b x) : Hit N D c x := by
    have g := charge (B:=[b,c]) f (fun t => none ⟨x,t⟩)
    obtain ⟨v,h,p⟩ := g
    simp only [List.mem_cons,List.not_mem_nil,or_false] at h
    rcases h with h|h
    · subst v; contradiction
    · subst v; exact p
  have flip : ∀ a d, validEdge N D b c F a d → label a ≠ label d := by
    rintro a d ⟨u,v,e,g⟩ eq
    by_cases j : Hit N D b a
    · have l : Hit N D b d := of_decide_eq_true (eq.symm.trans (decide_eq_true j))
      exact incompatible e j l
    · have l : ¬Hit N D b d := by
        intro r
        exact j (of_decide_eq_true (eq.trans (decide_eq_true r)))
      exact incompatible g (needs a u j) (needs d v l)
  have z := alternate label flip cy
  cases w : label A <;> simp [w] at z

#print axioms debit
#print axioms charge
#print axioms countExit
#print axioms alternate
#print axioms oddExit

def K : List Int := [13,45,48,56,72]

def farBool (N D z : Int) : Bool :=
  let j := z/D
  decide (2*D ≤ N*(z-j*D) ∧ N*(z-(j+1)*D) ≤ -(2*D))

theorem farBool_sound {N D z : Int} (hn : 0 < N) (hd : 0 < D)
    (h : farBool N D z = true) : Far N D z := by
  unfold farBool at h
  have s := of_decide_eq_true h
  exact far_window N D z (z/D) hn hd s.1 s.2

def two (b x y : Int) := farBool 8 4320 (b*(x+y)) || farBool 8 4320 (b*(x-y))

theorem sepK {b x y : Int} (e : two b x y = true) : Separate 8 4320 b x y := by
  rcases Bool.or_eq_true_iff.mp e with u|u
  · exact Or.inl (farBool_sound (by decide) (by decide) u)
  · exact Or.inr (farBool_sound (by decide) (by decide) u)

def sample (x : Int) := decide (0 < x ∧ x < 4320) && K.all (row 6 4320 x)

theorem goodK {x : Int} (s : sample x = true) : Good 8 4320 x K := by
  obtain ⟨p,r⟩ := Bool.and_eq_true_iff.mp s
  have b := of_decide_eq_true p
  have h : Good 6 4320 x K := row_sound (by decide) b.1 b.2 r
  exact widen (by decide) (widen (N:=7) (by decide) h)

theorem linkK (x y : Int) (s : sample x = true) (t : sample y = true)
    (a : two 1 x y = true) (b : two 11 x y = true) : validEdge 8 4320 1 11 K x y :=
  ⟨goodK s,goodK t,sepK a,sepK b⟩

theorem tri : Walk (validEdge 8 4320 1 11 K) 496 496 true := by
  have l := linkK 496 735 (by decide) (by decide) (by decide) (by decide)
  have m := linkK 735 880 (by decide) (by decide) (by decide) (by decide)
  have r := linkK 880 496 (by decide) (by decide) (by decide) (by decide)
  have w := Walk.extend (Walk.point 496) l
  exact Walk.extend (Walk.extend w m) r

theorem kimi : ∃ x, Good 8 4320 x (1::11::K) := oddExit tri

#print axioms farBool_sound
#print axioms sepK
#print axioms goodK
#print axioms linkK
#print axioms tri
#print axioms kimi
end A00K44

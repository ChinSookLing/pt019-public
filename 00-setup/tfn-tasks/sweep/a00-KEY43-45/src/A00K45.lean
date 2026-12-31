import Std

namespace A00K45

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

#print axioms incompatible
#print axioms widen
#print axioms far_window
#print axioms interior
#print axioms row_sound

def Weak (N D w A : Int) : Prop :=
  ∃ k : Int, -D ≤ N*(w*A-k*D) ∧ N*(w*A-k*D) ≤ D

theorem margin {N D b A C : Int}
    (s : Separate N D b A C) (a : Hit N D b A) (c : Weak N D b C) : False := by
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

def Arm (N D : Int) (W : List Int) (b x a : Int) :=
  Good N D x (W.erase b) ∧ Separate N D b x a

theorem restore {N D b x : Int} {W : List Int}
    (g : Good N D x (W.erase b)) (p : ¬Hit N D b x) : Good N D x W := by
  refine ⟨g.1,g.2.1,?_⟩
  intro v hv
  by_cases e : v = b
  · subst v; exact p
  · exact g.2.2 v ((List.mem_erase_of_ne e).mpr hv)

/-- One fixed central time; the deleted-row anchors are allowed to differ. -/
theorem star {N D a : Int} {W B F : List Int}
    (cover : ∀ b ∈ W, b ∈ B ∨ b ∈ F)
    (core : Good N D a F)
    (arms : ∀ b ∈ B, ∃ x, Arm N D W b x a) :
    (Good N D a W ∧ ∀ b ∈ B, ¬ Weak N D b a) ∨
    ∃ b ∈ B, ∃ x, Arm N D W b x a ∧ Good N D x W := by
  classical
  by_cases no : ∃ b ∈ B, ∃ x, Arm N D W b x a ∧ Good N D x W
  · exact Or.inr no
  apply Or.inl
  have m : ∀ b ∈ B, ¬ Weak N D b a := by
    intro b hb
    obtain ⟨x,h⟩ := arms b hb
    have hit : Hit N D b x := by
      apply Classical.byContradiction; intro s
      exact no ⟨b,hb,x,h,restore h.1 s⟩
    exact margin h.2 hit
  refine ⟨⟨core.1,core.2.1,?_⟩,m⟩
  intro v hv
  rcases cover v hv with q|q
  · rintro ⟨k,p,t⟩
    exact m v q ⟨k,Int.le_of_lt p,Int.le_of_lt t⟩
  · exact core.2.2 v q

theorem directStar {N D a : Int} {W B F : List Int}
    (cover : ∀ b ∈ W, b ∈ B ∨ b ∈ F)
    (core : Good N D a F)
    (arms : ∀ b ∈ B, ∃ x, Hit N D b x ∧ Separate N D b x a) :
    Good N D a W ∧ ∀ b ∈ B, ¬Weak N D b a := by
  have m : ∀ b ∈ B, ¬Weak N D b a := by
    intro b hb
    obtain ⟨x,u,t⟩ := arms b hb
    exact margin t u
  refine ⟨⟨core.1,core.2.1,?_⟩,m⟩
  intro v hv
  rcases cover v hv with q|q
  · rintro ⟨k,p,t⟩
    exact m v q ⟨k,Int.le_of_lt p,Int.le_of_lt t⟩
  · exact core.2.2 v q

theorem blockedStar {N D a : Int} {W B F : List Int}
    (cover : ∀ b ∈ W, b ∈ B ∨ b ∈ F)
    (core : Good N D a F)
    (arms : ∀ b ∈ B, ∃ x, Arm N D W b x a ∧ Hit N D b x) :
    Good N D a W ∧ ∀ b ∈ B, ¬Weak N D b a := by
  refine directStar cover core ?_
  intro b hb
  obtain ⟨x,u,t⟩ := arms b hb
  exact ⟨x,t,u.2⟩

theorem threshold {N D x y : Int} (h : 6 ≤ N) (d : 0 < D)
    (bad : N*x < D) (top : 2*y ≤ D) :
    (2*D ≤ N*(x+y) ∧ N*(x+y) ≤ N*D-2*D) ↔ 2*D ≤ N*(x+y) := by
  have p := Int.mul_le_mul_of_nonneg_right h (Int.le_of_lt d)
  have q := Int.mul_le_mul_of_nonneg_left top (show 0 ≤ N by omega)
  rw [Int.mul_left_comm] at q
  rw [Int.mul_add]
  omega

#print axioms margin
#print axioms restore
#print axioms star
#print axioms directStar
#print axioms blockedStar
#print axioms threshold


def V : List Int := [1,5,6,11,16,17]
def U : List Int := [6,16,17]
def C : List Int := [1,5,11]

theorem short6 : Good 6 17952 8624 (V.erase 6) :=
  row_sound (by decide) (by decide) (by decide) (by decide)
theorem short16 : Good 6 17952 5456 (V.erase 16) :=
  row_sound (by decide) (by decide) (by decide) (by decide)
theorem short17 : Good 6 17952 5423 (V.erase 17) :=
  row_sound (by decide) (by decide) (by decide) (by decide)
theorem shortCore : Good 4 17952 5440 C :=
  row_sound (by decide) (by decide) (by decide) (by decide)

theorem arm6 : Arm 7 17952 V 6 8624 5440 ∧ Hit 7 17952 6 8624 :=
  ⟨⟨widen (by decide) short6,Or.inl
    (far_window _ _ _ 4 (by decide) (by decide) (by decide) (by decide))⟩,⟨3,by decide⟩⟩
theorem arm16 : Arm 7 17952 V 16 5456 5440 ∧ Hit 7 17952 16 5456 :=
  ⟨⟨widen (by decide) short16,Or.inl
    (far_window _ _ _ 9 (by decide) (by decide) (by decide) (by decide))⟩,⟨5,by decide⟩⟩
theorem arm17 : Arm 7 17952 V 17 5423 5440 ∧ Hit 7 17952 17 5423 :=
  ⟨⟨widen (by decide) short17,Or.inl
    (far_window _ _ _ 10 (by decide) (by decide) (by decide) (by decide))⟩,⟨5,by decide⟩⟩

theorem seven : Good 7 17952 5440 V ∧ ∀ b ∈ U, ¬Weak 7 17952 b 5440 := by
  have c : Good 7 17952 5440 C :=
    widen (by decide) (widen (N:=6) (by decide) (widen (N:=5) (by decide) shortCore))
  refine blockedStar ?_ c ?_
  · intro b hb
    simp [V] at hb
    rcases hb with h|h|h|h|h|h <;> subst b <;> simp [U,C]
  · intro b hb
    simp [U] at hb
    rcases hb with h|h|h
    · subst b; exact ⟨8624,arm6⟩
    · subst b; exact ⟨5456,arm16⟩
    · subst b; exact ⟨5423,arm17⟩

def W : List Int := [1,2,3,4,5,7,24]
def B : List Int := [1,5]
def F : List Int := [2,3,4,7,24]

theorem arm1 : Arm 8 1008 W 1 90 175 := by
  have x : Good 7 1008 90 (W.erase 1) := row_sound (by decide) (by decide) (by decide) (by decide)
  exact ⟨widen (by decide) x,Or.inl
    (far_window _ _ _ 0 (by decide) (by decide) (by decide) (by decide))⟩

theorem arm5 : Arm 8 1008 W 5 174 175 := by
  have x : Good 7 1008 174 (W.erase 5) := row_sound (by decide) (by decide) (by decide) (by decide)
  exact ⟨widen (by decide) x,Or.inl
    (far_window _ _ _ 1 (by decide) (by decide) (by decide) (by decide))⟩

theorem eight : (Good 8 1008 175 W ∧ ∀ b ∈ B, ¬ Weak 8 1008 b 175) ∨
    ∃ b ∈ B, ∃ x, Arm 8 1008 W b x 175 ∧ Good 8 1008 x W := by
  have x : Good 6 1008 175 F := row_sound (by decide) (by decide) (by decide) (by decide)
  have c : Good 8 1008 175 F := widen (by decide) (widen (N:=7) (by decide) x)
  refine star ?_ c ?_
  · intro b hb
    simp [W] at hb
    rcases hb with h|h|h|h|h|h|h <;> subst b <;> simp [B,F]
  · intro b hb
    simp [B] at hb
    rcases hb with h|h
    · subst b; exact ⟨90,arm1⟩
    · subst b; exact ⟨174,arm5⟩

theorem direct5 : Good 8 1008 174 W := row_sound (by decide) (by decide) (by decide) (by decide)
theorem central8 : Good 8 1008 175 W := row_sound (by decide) (by decide) (by decide) (by decide)

#print axioms short6
#print axioms short16
#print axioms short17
#print axioms shortCore
#print axioms arm6
#print axioms arm16
#print axioms arm17
#print axioms seven
#print axioms arm1
#print axioms arm5
#print axioms eight
#print axioms direct5
#print axioms central8

/-- Abstract deletion rule at a fixed time. Need r lists all mandatory
    deletions if exactly r rows are omitted. Permit b is arm availability. -/
def Legal (W : List Int) (Need : Nat → List Int) (Permit : Int → Prop) (L : List Int) :=
  L.Nodup ∧ L ⊆ W ∧ 1 ≤ L.length ∧ L.length < W.length ∧
  Need L.length ⊆ L ∧ ∀ b ∈ L, Permit b

inductive Climb (Need : Nat → List Int) : Nat → Prop
  | start : Climb Need 1
  | step {r : Nat} : Climb Need r → r < (Need r).length → Climb Need (Need r).length

theorem size_subset {A B : List Int} (nd : A.Nodup) (sub : A ⊆ B) :
    A.length ≤ B.length := by
  induction A generalizing B with
  | nil => simp
  | cons b A ih =>
    obtain ⟨ne,tail⟩ := List.nodup_cons.mp nd
    have mem : b ∈ B := sub (by simp)
    have s : A ⊆ B.erase b := by
      intro v hv
      have diff : v ≠ b := by intro e; subst v; exact ne hv
      exact (List.mem_erase_of_ne diff).mpr (sub (List.mem_cons_of_mem _ hv))
    have h := ih tail s
    rw [List.length_erase_of_mem mem] at h
    have p := List.length_pos_of_mem mem
    rw [List.length_cons]
    omega

theorem forced {W L : List Int} {Need : Nat → List Int} {Permit : Int → Prop}
    (mono : ∀ i j, i ≤ j → Need i ⊆ Need j)
    (nd : ∀ i, (Need i).Nodup) (ok : Legal W Need Permit L)
    {r : Nat} (p : Climb Need r) : r ≤ L.length ∧ Need r ⊆ L := by
  have f : ∀ j, j ≤ L.length → Need j ⊆ L :=
    fun j h => List.Subset.trans (mono j _ h) ok.2.2.2.2.1
  induction p with
  | start => exact ⟨ok.2.2.1,f _ ok.2.2.1⟩
  | @step i _ _ ih =>
    have k := size_subset (nd i) ih.2
    exact ⟨k,f _ k⟩

theorem least_iff {W : List Int} {Need : Nat → List Int} {Permit : Int → Prop}
    (mono : ∀ i j, i ≤ j → Need i ⊆ Need j)
    (nd : ∀ i, (Need i).Nodup) {r : Nat} (p : Climb Need r)
    (fixed : (Need r).length = r) :
    (∃ L, Legal W Need Permit L) ↔ Legal W Need Permit (Need r) := by
  constructor
  · rintro ⟨L,ok⟩
    obtain ⟨le,sub⟩ := forced mono nd ok p
    have pos : 1 ≤ r := by cases p with
      | start => decide
      | step _ h => omega
    refine ⟨nd r,List.Subset.trans sub ok.2.1,by omega,?_,?_,?_⟩
    · rw [fixed]; exact Nat.lt_of_le_of_lt le ok.2.2.2.1
    · rw [fixed]; exact fun _ h => h
    · exact fun b hb => ok.2.2.2.2.2 b (sub hb)
  · exact fun h => ⟨_,h⟩

theorem overrun {W : List Int} {Need : Nat → List Int} {Permit : Int → Prop}
    (mono : ∀ i j, i ≤ j → Need i ⊆ Need j)
    (nd : ∀ i, (Need i).Nodup) {r : Nat} (p : Climb Need r)
    (ex : W.length ≤ r) : ¬∃ L, Legal W Need Permit L := by
  rintro ⟨L,ok⟩
  exact Nat.not_le_of_gt ok.2.2.2.1 (Nat.le_trans ex (forced mono nd ok p).1)

def rho (D a b : Int) : Int := min ((a*b)%D) ((-(a*b))%D)
def mandatory (W : List Int) (D a : Int) (r : Nat) : List Int :=
  W.filter fun b => decide (((W.length+1-r : Nat) : Int)*rho D a b < D)

theorem mandatory_mono (W : List Int) (D a : Int) (hd : 0 < D) (i j : Nat) (h : i ≤ j) :
    mandatory W D a i ⊆ mandatory W D a j := by
  intro b hb
  obtain ⟨mem,test⟩ := List.mem_filter.mp hb
  have s := of_decide_eq_true test
  have q : 0 ≤ rho D a b := by
    unfold rho
    have u := Int.emod_nonneg (a*b) (Int.ne_of_gt hd)
    have v := Int.emod_nonneg (-(a*b)) (Int.ne_of_gt hd)
    omega
  have t := Int.mul_le_mul_of_nonneg_right
    (show ((W.length+1-j : Nat) : Int) ≤ ((W.length+1-i : Nat) : Int) by omega) q
  exact List.mem_filter.mpr ⟨mem,decide_eq_true (Int.lt_of_le_of_lt t s)⟩

theorem mandatory_nd {W : List Int} (nd : W.Nodup) (D a : Int) (i : Nat) :
    (mandatory W D a i).Nodup := by
  unfold mandatory
  exact List.Pairwise.sublist (List.filter_sublist _) nd

theorem climb7 : Climb (mandatory V 33 10) 3 := by
  have a : Climb (mandatory V 33 10) 1 := .start
  have b := Climb.step a (by decide)
  have c := Climb.step b (by decide)
  exact c

theorem chosen7 (Permit : Int → Prop) :
    (∃ L, Legal V (mandatory V 33 10) Permit L) ↔
    Legal V (mandatory V 33 10) Permit [6,16,17] :=
  least_iff (mandatory_mono V 33 10 (by decide))
    (mandatory_nd (W:=V) (by decide) 33 10) climb7 (by decide)

#print axioms size_subset
#print axioms forced
#print axioms least_iff
#print axioms overrun
#print axioms mandatory_mono
#print axioms mandatory_nd
#print axioms climb7
#print axioms chosen7

/-- An ordinary residue is no larger than any nonnegative representative. -/
theorem lower (z D k : Int) (hd : 0 < D) (pos : 0 ≤ z-k*D) :
    z%D ≤ z-k*D := by
  have p := Int.mul_nonneg (Int.le_of_lt hd) (Int.ediv_nonneg pos (Int.le_of_lt hd))
  have u := Int.emod_add_ediv (z-k*D) D
  rw [Int.sub_emod,Int.mul_emod_left,Int.sub_zero,Int.emod_emod] at u
  omega

theorem hit_iff {N D a b : Int} (hn : 0 < N) (hd : 0 < D) :
    Hit N D b a ↔ N*rho D a b < D := by
  unfold rho
  constructor
  · rintro ⟨k,l,r⟩
    rw [Int.mul_comm b a] at l r
    by_cases pos : 0 ≤ a*b-k*D
    · have x := Int.le_trans (Int.min_le_left _ ((-(a*b))%D)) (lower _ _ _ hd pos)
      exact Int.lt_of_le_of_lt (Int.mul_le_mul_of_nonneg_left x (Int.le_of_lt hn)) r
    · have e : -(a*b)-(-k)*D = -(a*b-k*D) := by rw [Int.neg_mul]; omega
      have x := lower (-(a*b)) D (-k) hd (by rw [e]; omega)
      rw [e] at x
      have t := Int.mul_le_mul_of_nonneg_left
        (Int.le_trans (Int.min_le_right ((a*b)%D) _) x) (Int.le_of_lt hn)
      rw [Int.mul_neg] at t
      omega
  · intro p
    by_cases l : (a*b)%D ≤ (-(a*b))%D
    · rw [Int.min_eq_left l] at p
      have u := Int.mul_nonneg (Int.le_of_lt hn) (Int.emod_nonneg (a*b) (Int.ne_of_gt hd))
      refine ⟨(a*b)/D,?_⟩
      rw [Int.mul_comm b a,Int.mul_comm ((a*b)/D) D,← Int.emod_def]
      omega
    · rw [Int.min_eq_right (by omega)] at p
      have u := Int.mul_nonneg (Int.le_of_lt hn) (Int.emod_nonneg (-(a*b)) (Int.ne_of_gt hd))
      refine ⟨-((-(a*b))/D),?_⟩
      have e : b*a-(-((-(a*b))/D))*D = -((-(a*b))%D) := by
        rw [Int.mul_comm b a,Int.neg_mul,Int.emod_def,Int.mul_comm ((-(a*b))/D) D]
        omega
      rw [e,Int.mul_neg]
      omega

def canUse (W : List Int) (D a b : Int) :=
  ∃ x, Arm (W.length+1 : Nat) D W b x a ∧ Hit (W.length+1 : Nat) D b x

/-- A stable admissible set supplies all rows at a common time. -/
theorem legal_sound {W L : List Int} {D a : Int} (pa : 0 < a) (ad : a < D)
    (ok : Legal W (mandatory W D a) (canUse W D a) L) :
    Good (W.length+1 : Nat) D a W := by
  refine ⟨pa,ad,?_⟩
  intro b hb fail
  have q := (hit_iff (N:=((W.length+1 : Nat) : Int)) (by omega) (by omega)).mp fail
  have p : 0 ≤ rho D a b := Int.le_min.mpr
    ⟨Int.emod_nonneg _ (by omega),Int.emod_nonneg _ (by omega)⟩
  have f : b ∈ mandatory W D a L.length := by
    apply List.mem_filter.mpr
    refine ⟨hb,decide_eq_true ?_⟩
    have m := Int.mul_le_mul_of_nonneg_right
      (show ((W.length+1-L.length : Nat) : Int) ≤ ((W.length+1 : Nat) : Int) by omega) p
    exact Int.lt_of_le_of_lt m q
  have mb : b ∈ L := ok.2.2.2.2.1 f
  obtain ⟨x,arm,bad⟩ := ok.2.2.2.2.2 b mb
  exact incompatible arm.2 bad fail

theorem fixed_sound {W : List Int} {D a : Int} {r : Nat} (pa : 0 < a) (ad : a < D)
    (nd : W.Nodup) (p : Climb (mandatory W D a) r)
    (fixed : (mandatory W D a r).length = r)
    (ok : ∀ b ∈ mandatory W D a r, canUse W D a b) :
    Good (W.length+1 : Nat) D a W := by
  have hd : 0 < D := by omega
  have pos : 1 ≤ r := by cases p with
    | start => decide
    | step _ h => omega
  -- The size cap for the genuine subproblem is handled by Legal.
  by_cases lim : r < W.length
  · apply legal_sound (L:=mandatory W D a r) pa ad
    refine ⟨mandatory_nd nd D a r,?_,by omega,by omega,?_,ok⟩
    · exact fun _ h => (List.mem_filter.mp h).1
    · rw [fixed]; exact fun _ h => h
  · refine ⟨pa,ad,?_⟩
    intro b hb bad
    have f : b ∈ mandatory W D a r := by
      apply List.mem_filter.mpr
      refine ⟨hb,decide_eq_true ?_⟩
      have q := (hit_iff (N:=((W.length+1 : Nat) : Int)) (by omega) hd).mp bad
      exact Int.lt_of_le_of_lt (Int.mul_le_mul_of_nonneg_right
        (show ((W.length+1-r : Nat) : Int) ≤ ((W.length+1 : Nat) : Int) by omega)
        (show 0 ≤ rho D a b from Int.le_min.mpr
          ⟨Int.emod_nonneg _ (by omega),Int.emod_nonneg _ (by omega)⟩)) q
    obtain ⟨x,arm,h⟩ := ok b f
    exact incompatible arm.2 h bad

theorem fixed_seven : Good 7 17952 5440 V := by
  have p : Climb (mandatory V 17952 5440) 1 := .start
  have q := Climb.step p (by decide)
  have z := Climb.step q (by decide)
  apply fixed_sound (W:=V) (r:=3) (by decide) (by decide) (by decide) z (by decide)
  intro b hb
  change b ∈ [6,16,17] at hb
  simp at hb
  rcases hb with e|e|e
  · subst b; exact ⟨8624,arm6⟩
  · subst b; exact ⟨5456,arm16⟩
  · subst b; exact ⟨5423,arm17⟩

#print axioms lower
#print axioms hit_iff
#print axioms legal_sound
#print axioms fixed_sound
#print axioms fixed_seven
end A00K45

import Std

namespace A00K46

/-- All phase distances are in integer ticks of a common period D. -/
def Band (D R w x : Int) : Prop :=
  ∃ j : Int, R ≤ w*x-j*D ∧ w*x-j*D ≤ D-R
def Core (D R x : Int) (F : List Int) : Prop :=
  ∀ w ∈ F, Band D R w x
def Period (D P : Int) (F : List Int) : Prop :=
  ∀ w ∈ F, ∃ j : Int, w*P=j*D
def Bound (M : Int) (F : List Int) : Prop :=
  ∀ w ∈ F, 0 ≤ w ∧ w ≤ M
def Accepted (N D t : Int) (F : List Int) : Prop :=
  0 < t ∧ t < D ∧ ∀ w ∈ F,
    D ≤ N*((w*t)%D) ∧ D ≤ N*(D-(w*t)%D)

theorem move {D R S w M r x u : Int} (b : Band D S w x)
    (hw : 0 ≤ w) (hm : w ≤ M) (hr : 0 ≤ r)
    (h : -r ≤ u ∧ u ≤ r) (pay : R+M*r ≤ S) : Band D R w (x+u) := by
  obtain ⟨k,l,p⟩ := b
  refine ⟨k,?_⟩
  have a := Int.mul_le_mul_of_nonneg_left h.1 hw
  have c := Int.mul_le_mul_of_nonneg_left h.2 hw
  have m := Int.mul_le_mul_of_nonneg_right hm hr
  rw [Int.mul_neg] at a
  rw [Int.mul_add]
  omega

theorem translate {D R w x P j : Int} (b : Band D R w x)
    (p : w*P=j*D) (m : Int) : Band D R w (x+m*P) := by
  obtain ⟨k,l,u⟩ := b
  refine ⟨k+m*j,?_⟩
  rw [Int.mul_add,Int.add_mul,Int.mul_left_comm w m P,p,Int.mul_assoc m j D]
  omega

theorem adjust {D R S M r x u P : Int} {F : List Int} (m : Int)
    (s : Core D S x F) (bd : Bound M F) (per : Period D P F)
    (hr : 0 ≤ r) (h : -r ≤ u ∧ u ≤ r) (pay : R+M*r ≤ S) :
    Core D R (x+m*P+u) F := by
  intro w hw
  obtain ⟨j,e⟩ := per w hw
  exact move (translate (s w hw) e m) (bd w hw).1 (bd w hw).2 hr h pay

theorem nearest (z L : Int) (p : 0 < L) :
    ∃ m, -L ≤ 2*(z-m*L) ∧ 2*(z-m*L) ≤ L := by
  have a := Int.emod_add_ediv z L
  have b := Int.emod_nonneg z (Int.ne_of_gt p)
  have c := Int.emod_lt_of_pos z p
  rw [Int.mul_comm L] at a
  by_cases small : 2*(z%L) ≤ L
  · exact ⟨z/L,by omega⟩
  · refine ⟨z/L+1,?_⟩
    rw [Int.add_mul,Int.one_mul]
    omega

theorem split_gap {a b z : Int} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : -(a+b) ≤ z ∧ z ≤ a+b) :
    ∃ u v, (-a ≤ u ∧ u ≤ a) ∧ (-b ≤ v ∧ v ≤ b) ∧ u-v=z := by
  exact ⟨max (-a) (z-b),max (-a) (z-b)-z,by omega⟩

theorem align {x y P Q a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (step : 0 < P-Q) (room : P-Q ≤ 2*(a+b)) :
    ∃ m u v, (-a ≤ u ∧ u ≤ a) ∧ (-b ≤ v ∧ v ≤ b) ∧ x+m*P+u=y+m*Q+v := by
  obtain ⟨m,h⟩ := nearest (y-x) (P-Q) step
  obtain ⟨u,v,s,t,uv⟩ := split_gap (z:=y-x-m*(P-Q)) ha hb (by omega)
  rw [Int.mul_sub] at uv
  exact ⟨m,u,v,s,t,by omega⟩

theorem merge {D R S T M H a b P Q x y : Int} {F G : List Int}
    (sx : Core D S x F) (sy : Core D T y G)
    (mf : Bound M F) (mg : Bound H G)
    (pf : Period D P F) (pg : Period D Q G)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (payA : R+M*a ≤ S) (payB : R+H*b ≤ T)
    (step : 0 < P-Q) (room : P-Q ≤ 2*(a+b)) :
    ∃ t, Core D R t (F++G) := by
  obtain ⟨m,u,v,h,k,eq⟩ := align (x:=x) (y:=y) ha hb step room
  refine ⟨x+m*P+u,?_⟩
  intro w hw
  rcases List.mem_append.mp hw with f|g
  · exact adjust m sx mf pf ha h payA w f
  · rw [eq]
    exact adjust m sy mg pg hb k payB w g

/-- A finite tree. An internal node supplies numerical conditions only. -/
inductive Build (D : Int) : List Int → Int → Prop
  | leaf (w t R : Int) (half : 2*(w*t) = D) (cost : 2*R ≤ D) : Build D [w] R
  | join {F G : List Int} {R S T M H a b P Q : Int}
      (left : Build D F S) (right : Build D G T)
      (mf : Bound M F) (mg : Bound H G)
      (pf : Period D P F) (pg : Period D Q G)
      (ha : 0 ≤ a) (hb : 0 ≤ b)
      (payA : R+M*a ≤ S) (payB : R+H*b ≤ T)
      (step : 0 < P-Q) (room : P-Q ≤ 2*(a+b)) :
      Build D (F++G) R

theorem build_sound {D R : Int} {F : List Int} (p : Build D F R) :
    ∃ t, Core D R t F := by
  induction p with
  | leaf w t R h q =>
    refine ⟨t,?_⟩
    intro v hv
    simp only [List.mem_singleton] at hv
    subst v
    exact ⟨0, by rw [Int.zero_mul]; omega⟩
  | join _ _ mf mg pf pg ha hb pa pb step room ih ig =>
    obtain ⟨x,s⟩ := ih
    obtain ⟨y,t⟩ := ig
    exact merge s t mf mg pf pg ha hb pa pb step room

theorem residue {w D x R : Int} (r : 0 < R) (h : Band D R w x) :
    R ≤ (w*(x%D))%D ∧ (w*(x%D))%D ≤ D-R := by
  obtain ⟨k,l,u⟩ := h
  have p := Int.emod_eq_of_lt (show 0 ≤ w*x-k*D by omega)
    (show w*x-k*D < D by omega)
  rw [Int.sub_emod,Int.mul_emod_left,Int.sub_zero,Int.emod_emod] at p
  have q : (w*(x%D))%D = (w*x)%D := by
    rw [Int.emod_def x D,Int.mul_sub,Int.sub_emod,← Int.mul_assoc,
        Int.mul_comm w D,Int.mul_assoc,Int.mul_emod_right,Int.sub_zero,Int.emod_emod]
  rw [q,p]
  exact ⟨l,u⟩

theorem certify {D N R x : Int} {F : List Int} (ne : F ≠ [])
    (hd : 0 < D) (hn : 0 < N) (hr : 0 < R) (goal : D ≤ N*R)
    (g : Core D R x F) : Accepted N D (x%D) F := by
  have pos : 0 < x%D := by
    have h := Int.emod_nonneg x (Int.ne_of_gt hd)
    cases F with
    | nil => contradiction
    | cons v vs =>
      have p := (residue hr (g v (by simp))).1
      by_cases e : x%D = 0
      · rw [e,Int.mul_zero,Int.zero_emod] at p; omega
      · omega
  refine ⟨pos,Int.emod_lt_of_pos x hd,?_⟩
  intro w hw
  have z := residue hr (g w hw)
  exact ⟨Int.le_trans goal (Int.mul_le_mul_of_nonneg_left z.1 (by omega)),
    Int.le_trans goal (Int.mul_le_mul_of_nonneg_left (by omega) (by omega))⟩

theorem build_exit {N D R : Int} {F : List Int} (p : Build D F R) (ne : F ≠ [])
    (hd : 0 < D) (hn : 0 < N) (hr : 0 < R) (goal : D ≤ N*R) :
    ∃ t, Accepted N D t F := by
  obtain ⟨x,h⟩ := build_sound p
  exact ⟨_,certify ne hd hn hr goal h⟩


/-- The two large gaps available when two blocks are scaled copies. -/
theorem solLeft : Build 3360 [1,3] 1260 := by
  refine Build.join (F:=[1]) (G:=[3]) (M:=1) (H:=3) (a:=420) (b:=140) (P:=0) (Q:=-1120)
    (.leaf 1 1680 1680 (by decide) (by decide))
    (.leaf 3 560 1680 (by decide) (by decide)) ?_ ?_ ?_ ?_
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  · simp [Bound]
  · simp [Bound]
  · intro v hv; simp at hv; subst v; exact ⟨0,by decide⟩
  · intro v hv; simp at hv; subst v; exact ⟨-1,by decide⟩

theorem solRight : Build 3360 [20,60] 1260 := by
  refine Build.join (F:=[20]) (G:=[60]) (M:=20) (H:=60) (a:=21) (b:=7) (P:=0) (Q:=-56)
    (.leaf 20 84 1680 (by decide) (by decide))
    (.leaf 60 28 1680 (by decide) (by decide)) ?_ ?_ ?_ ?_
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  · simp [Bound]
  · simp [Bound]
  · intro v hv; simp at hv; subst v; exact ⟨0,by decide⟩
  · intro v hv; simp at hv; subst v; exact ⟨-1,by decide⟩

theorem solTree : Build 3360 [1,3,20,60] 1020 := by
  refine Build.join (M:=3) (H:=60) (a:=80) (b:=4) (P:=0) (Q:=-168)
    solLeft solRight ?_ ?_ ?_ ?_
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  · simp [Bound]
  · simp [Bound]
  · intro v _; exact ⟨0,by simp⟩
  · intro v hv
    simp at hv
    rcases hv with h|h
    · subst v; exact ⟨-1,by decide⟩
    · subst v; exact ⟨-3,by decide⟩

theorem sol : ∃ t, Accepted 5 3360 t [1,3,20,60] :=
  build_exit solTree (by decide) (by decide) (by decide) (by decide) (by decide)

/-- In the arbitrary-basis version, a normalized direction has an
    integral numerator p_i with |p_i| ≤ q. A rounded step has size
    |z| ≤ D/2. The displacements are cleared to a common scale. -/
theorem charge {p q z D : Int} (hz : -D ≤ 2*z ∧ 2*z ≤ D)
    (hp : -q ≤ p ∧ p ≤ q) : -(D*q) ≤ 2*z*p ∧ 2*z*p ≤ D*q := by
  by_cases h : 0 ≤ 2*z
  · have s := Int.mul_le_mul_of_nonneg_left hp.1 h
    have t := Int.mul_le_mul_of_nonneg_left hp.2 h
    have u := Int.mul_le_mul_of_nonneg_right hz.2 (show 0 ≤ q by omega)
    rw [Int.mul_neg] at s
    omega
  · have h1 : 0 ≤ -(2*z) := by omega
    have s := Int.mul_le_mul_of_nonneg_left hp.1 h1
    have t := Int.mul_le_mul_of_nonneg_left hp.2 h1
    have u := Int.mul_le_mul_of_nonneg_right (show -(2*z) ≤ D by omega) (show 0 ≤ q by omega)
    simp only [Int.mul_neg,Int.neg_mul,Int.neg_neg] at s t u
    omega

theorem total {B : Int} (steps : List (Int × Int))
    (pay : ∀ p ∈ steps, -p.2 ≤ p.1 ∧ p.1 ≤ p.2)
    (budget : (steps.map Prod.snd).sum ≤ B) :
    -B ≤ (steps.map Prod.fst).sum ∧ (steps.map Prod.fst).sum ≤ B := by
  induction steps generalizing B with
  | nil => simp at *; omega
  | cons p rest ih =>
    have h := pay p (by simp)
    simp only [List.map_cons,List.sum_cons] at budget ⊢
    have p1 := ih (B:=B-p.2) (fun x hx => pay x (List.mem_cons_of_mem _ hx)) (by omega)
    omega


/- A certificate for arbitrary ordered integral relations, independent
of the tree constructor.  Linear forms are functions of the coordinates.
All steps clear denominators by increasing D. -/
abbrev Vec (I : Type) := I → Int
abbrev Form (I : Type) := Vec I → Int
def Lin {I : Type} (h : Form I) : Prop :=
  ∀ (x y : Vec I) (a b : Int), h (fun i => a*x i+b*y i)=a*h x+b*h y

theorem coord {I : Type} (i : I) : Lin (fun x => x i) := by
  intro x y a b;rfl

theorem combine {I : Type} {f g : Form I} (hf : Lin f) (hg : Lin g) (p q : Int) :
    Lin (fun x => p*f x + q*g x) := by
  intro x y a b
  dsimp
  rw [hf x y a b,hg x y a b, Int.mul_add, Int.mul_add q,Int.mul_add a,Int.mul_add b]
  rw [Int.mul_left_comm p a,Int.mul_left_comm p b,Int.mul_left_comm q a,Int.mul_left_comm q b]
  omega

inductive Span {I : Type} (H : List (Form I)) : Form I → Prop
  | gen {h} (mem : h ∈ H) : Span H h
  | add {f g} (p q : Int) (a : Span H f) (b : Span H g) :
      Span H (fun x => p*f x+q*g x)
  | zero : Span H (fun _ => 0)

def Holds {I : Type} (H : List (Form I)) (D : Int) (x : Vec I) : Prop :=
  ∀ h ∈ H, ∃ j, h x=j*D

theorem span_holds {I : Type} {H : List (Form I)} {D : Int} {x : Vec I}
    (ok : Holds H D x) {h : Form I} (s : Span H h) : ∃ j, h x=j*D := by
  induction s with
  | gen mem => exact ok _ mem
  | add p q _ _ a b =>
    obtain ⟨j,u⟩ := a
    obtain ⟨k,v⟩ := b
    exact ⟨p*j+q*k,by dsimp;rw [u,v,Int.add_mul,Int.mul_assoc,Int.mul_assoc]⟩
  | zero => exact ⟨0,by simp⟩

inductive Ladder (I : Type) : List (Form I) → Int → Int → Prop
  | start : Ladder I [] 2 0
  | step {H D U} (p : Ladder I H D U)
      (h : Form I) (u : Vec I) (B k : Int)
      (lh : Lin h) (orth : ∀ g ∈ H, g u=0)
      (up : h u=k) (kp : 0<k) (bound : ∀ i, -B≤u i ∧ u i≤B) :
      Ladder I (h::H) (k*D) (k*U+D*B)

theorem ladder_sound {I : Type} {H : List (Form I)} {D U : Int}
    (p : Ladder I H D U) : 0<D ∧ (∀ h ∈ H, Lin h) ∧
    ∃ x, Holds H D x ∧ ∀ i, -U≤2*x i-D ∧ 2*x i-D≤U := by
  induction p with
  | start => exact ⟨by decide,by simp,fun _ => 1,by simp [Holds],by intro;dsimp;omega⟩
  | @step F d a _ h u B k lh orth up kp bound ih =>
    obtain ⟨hd,lin,x,ok,bal⟩ := ih
    obtain ⟨m,zp⟩ := nearest (h x) d hd
    let z := m*d-h x
    have hz : -d ≤ 2*z ∧ 2*z ≤ d := by unfold z;omega
    refine ⟨Int.mul_pos kp hd,?_,fun i => k*x i+z*u i,?_,?_⟩
    · intro g e
      rcases List.mem_cons.mp e with r|r
      · rw [r];exact lh
      · exact lin g r
    · intro f e
      rcases List.mem_cons.mp e with r|r
      · subst f
        refine ⟨m,?_⟩
        rw [lh x u k z,up,Int.mul_comm z k,←Int.mul_add]
        have eq : h x+z=m*d := by unfold z;omega
        rw [eq,Int.mul_left_comm k m]
      · obtain ⟨j,p⟩ := ok f r
        refine ⟨j,?_⟩
        rw [lin f r x u k z,p,orth f r,Int.mul_zero,Int.add_zero,Int.mul_left_comm k j]
    · intro i
      have c := charge hz (bound i)
      have l := Int.mul_le_mul_of_nonneg_left (bal i).1 (Int.le_of_lt kp)
      have r := Int.mul_le_mul_of_nonneg_left (bal i).2 (Int.le_of_lt kp)
      rw [Int.mul_neg,Int.mul_sub,Int.mul_left_comm k 2] at l
      rw [Int.mul_sub,Int.mul_left_comm k 2] at r
      rw [Int.mul_add,←Int.mul_assoc 2 z]
      omega

/-- No time is supplied. The decoder is a fixed integral functional.
The span obligations use only W, the decoder and the relation list. -/
theorem ladder_exit {I : Type} {H : List (Form I)} {D U N : Int}
    (p : Ladder I H D U) (W : I → Int) (c : Form I) (i₀ : I)
    (decode : ∀ i, Span H (fun x => x i - W i*c x))
    (hn : 0<N) (budget : 2*D ≤ N*(D-U)) :
    ∃ t, 0<t ∧ t<D ∧ ∀ i, D≤N*((W i*t)%D) ∧ D≤N*(D-(W i*t)%D) := by
  obtain ⟨hd,_,x,ok,bal⟩ := ladder_sound p
  have small : U<D := by
    by_cases e : U<D
    · exact e
    · have g := Int.mul_le_mul_of_nonneg_left (show D-U≤0 by omega) (Int.le_of_lt hn)
      rw [Int.mul_zero] at g;omega
  have row (i : I) : D≤N*((W i*(c x%D))%D) ∧ D≤N*(D-(W i*(c x%D))%D) := by
    obtain ⟨j,g⟩ := span_holds ok (decode i)
    have b := bal i
    have eq : (W i*(c x%D))%D=x i := by
      have a : (W i*(c x%D))%D=(W i*c x)%D := by
        rw [Int.mul_emod (W i),Int.emod_emod,←Int.mul_emod]
      rw [a]
      have jx : W i*c x=x i-j*D := by omega
      rw [jx,Int.sub_emod,Int.mul_emod_left,Int.sub_zero,Int.emod_emod,
          Int.emod_eq_of_lt (by omega) (by omega)]
    rw [eq]
    have l := Int.mul_le_mul_of_nonneg_left (show D-U≤2*x i by omega) (Int.le_of_lt hn)
    have r := Int.mul_le_mul_of_nonneg_left (show D-U≤2*(D-x i) by omega) (Int.le_of_lt hn)
    rw [Int.mul_left_comm N 2] at l r;omega
  refine ⟨c x%D,?_,Int.emod_lt_of_pos _ hd,row⟩
  have h := Int.emod_nonneg (c x) (Int.ne_of_gt hd)
  by_cases z : c x%D=0
  · have v := (row i₀).1
    rw [z,Int.mul_zero,Int.zero_emod,Int.mul_zero] at v;omega
  · omega

#print axioms move
#print axioms translate
#print axioms adjust
#print axioms nearest
#print axioms split_gap
#print axioms align
#print axioms merge
#print axioms build_sound
#print axioms residue
#print axioms certify
#print axioms build_exit
#print axioms solLeft
#print axioms solRight
#print axioms solTree
#print axioms sol
#print axioms charge
#print axioms total
#print axioms coord
#print axioms combine
#print axioms span_holds
#print axioms ladder_sound
#print axioms ladder_exit

end A00K46

import Std

namespace A00K42

/-- All open bad intervals, at a rational clock A / D. -/
def Hit (N b A D k : Int) := -D < N*(b*A-k*D) ∧ N*(b*A-k*D) < D
def Safe (N : Int) (W : List Int) (A D : Int) :=
  0 < A ∧ A < D ∧ ∀ b ∈ W, ∀ k : Int, ¬ Hit N b A D k
theorem balance (N b y A D l k : Int) :
    N*b*(y*A-l*D) = y*(N*(b*A-k*D))+N*(y*k-b*l)*D := by
  rw [Int.mul_sub, Int.mul_sub N, Int.mul_sub y, Int.mul_sub N, Int.sub_mul]
  have e : N*b*(y*A) = y*(N*(b*A)) := by ac_rfl
  have f : N*b*(l*D) = N*(b*l)*D := by ac_rfl
  have g : y*(N*(k*D)) = N*(y*k)*D := by ac_rfl
  rw [e,f,g]
  omega

theorem lattice_band (P H Z : Int) (hp : 0 < P)
    (l : -H < Z) (r : Z < P+H) :
    (∀ j : Int, ¬ (-H < Z-P*j ∧ Z-P*j < H)) ↔ H ≤ Z ∧ Z ≤ P-H := by
  constructor
  · intro h
    have a := h 0
    have b := h 1
    rw [Int.mul_zero] at a
    rw [Int.mul_one] at b
    omega
  · intro h j
    by_cases u : j ≤ 0
    · have a := Int.mul_le_mul_of_nonneg_left u (Int.le_of_lt hp)
      rw [Int.mul_zero] at a
      omega
    · have b := Int.mul_le_mul_of_nonneg_left (show 1 ≤ j by omega) (Int.le_of_lt hp)
      rw [Int.mul_one] at b
      omega

theorem walls (N b v D X z : Int) (hn : 0 < N) (hb : 0 < b)
    (hv : 0 < v) (vb : v ≤ b) (hd : 0 < D)
    (lo : -D < X) (hi : X < D) (hz : 0 ≤ z) (zb : z < b) :
    (∀ j : Int, ¬ (-(b*D) < v*X+N*z*D-N*b*D*j ∧ v*X+N*z*D-N*b*D*j < b*D)) ↔
    b*D ≤ v*X+N*z*D ∧ v*X+N*z*D ≤ N*b*D-b*D := by
  have pos := Int.mul_pos (Int.mul_pos hn hb) hd
  have u := Int.mul_lt_mul_of_pos_left lo hv
  rw [Int.mul_neg] at u
  have w := Int.mul_lt_mul_of_pos_left hi hv
  have a := Int.mul_le_mul_of_nonneg_right vb (Int.le_of_lt hd)
  have f := Int.mul_le_mul_of_nonneg_right
    (Int.mul_le_mul_of_nonneg_left (Int.le_of_lt zb) (Int.le_of_lt hn)) (Int.le_of_lt hd)
  have t := Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt hn) hz) (Int.le_of_lt hd)
  exact lattice_band _ _ _ pos (by omega) (by omega)

theorem row_window (N b v A D k : Int) (hn : 0 < N) (hb : 0 < b)
    (hv : 0 < v) (vb : v ≤ b) (hd : 0 < D) (hit : Hit N b A D k) :
    (∀ l, ¬ Hit N v A D l) ↔
    let Z := v*(N*(b*A-k*D))+N*(v*k%b)*D
    b*D ≤ Z ∧ Z ≤ N*b*D-b*D := by
  let l0 := v*k/b
  let z := v*k%b
  let Z := v*(N*(b*A-k*D))+N*z*D
  have eq : v*k-b*l0=z := by
    have t := Int.ediv_add_emod (v*k) b
    unfold l0 z
    omega
  have bal := balance N b v A D l0 k
  rw [eq] at bal
  have shift (j : Int) : b*(N*(v*A-(l0+j)*D)) = Z-N*b*D*j := by
    rw [Int.mul_left_comm b N,←Int.mul_assoc N b,Int.add_mul l0,
        ←Int.sub_sub,Int.mul_sub (N*b),bal]
    have p : N*b*(j*D) = N*b*D*j := by ac_rfl
    rw [p]
  have equiv (j : Int) : Hit N v A D (l0+j) ↔
      -(b*D) < Z-N*b*D*j ∧ Z-N*b*D*j < b*D := by
    rw [←shift,←Int.mul_neg]
    constructor
    · rintro ⟨a,c⟩
      exact ⟨Int.mul_lt_mul_of_pos_left a hb,Int.mul_lt_mul_of_pos_left c hb⟩
    · rintro ⟨a,c⟩
      exact ⟨Int.lt_of_mul_lt_mul_left a (by omega),Int.lt_of_mul_lt_mul_left c (by omega)⟩
  have band := walls N b v D (N*(b*A-k*D)) z hn hb hv vb hd hit.1 hit.2
    (Int.emod_nonneg _ (by omega : b ≠ 0)) (Int.emod_lt_of_pos _ hb)
  constructor
  · intro clear
    apply band.mp
    exact fun j x => clear _ ((equiv j).mpr x)
  · intro h l hl
    have t := band.mpr h (l-l0)
    apply t
    apply (equiv _).mp
    rw [show l0+(l-l0)=l by omega]
    exact hl


-- The preceding four lemmas (including their integer conventions) are from KEY-40.
#print axioms balance
#print axioms lattice_band
#print axioms walls
#print axioms row_window

def gain (N b v z : Int) : Int :=
  let e := b+v-N*z
  if 0 < e then 1 + (↑((e-1).toNat % (N*(Int.gcd v b : Int)).toNat) : Int) else 0

theorem gain_bound (N b v z : Int) (h : 0 < b+v-N*z) :
    gain N b v z ≤ b+v-N*z := by
  have x := Nat.mod_le (b+v-N*z-1).toNat (N*(Int.gcd v b : Int)).toNat
  simp only [gain, if_pos h]
  omega

/-- Recover the untrimmed open-window constraint with strict inequality. -/
theorem bare (N b D X y r : Int) (hd : 0 < D) (hy : 0 < y)
    (x : X < D) (l : b*D ≤ y*X+N*r*D) : b < N*r+y := by
  have h := Int.mul_lt_mul_of_pos_left x hy
  apply Int.lt_of_mul_lt_mul_right (a := D) _ (Int.le_of_lt hd)
  rw [Int.add_mul]
  omega

/-- Charge an actual overlap on one side to the opposite requirement. -/
theorem side (N b D X y r v z : Int) (hd : 0 < D) (hy : 0 < y) (hv : 0 < v)
    (x : X < D) (l : b*D ≤ y*X+N*r*D) (u : v*X ≤ (N*z-b)*D) :
    b*v ≤ N*r*v + y*(v-gain N b v z) := by
  have p : v*X ≤ (v-gain N b v z)*D := by
    by_cases hp : 0 < b+v-N*z
    · have c := gain_bound _ _ _ _ hp
      exact Int.le_trans u (Int.mul_le_mul_of_nonneg_right (by omega) (Int.le_of_lt hd))
    · simp only [gain,if_neg hp,Int.sub_zero]
      exact Int.le_of_lt (Int.mul_lt_mul_of_pos_left x hv)
  have a := Int.mul_le_mul_of_nonneg_left l (Int.le_of_lt hv)
  have c := Int.mul_le_mul_of_nonneg_left p (Int.le_of_lt hy)
  rw [Int.mul_add,Int.mul_left_comm v y] at a
  apply Int.le_of_mul_le_mul_right _ hd
  rw [Int.add_mul]
  rw [show v*(b*D) = b*v*D by ac_rfl,
      show v*(N*r*D) = N*r*v*D by ac_rfl] at a
  rw [←Int.mul_assoc y (v-gain N b v z) D] at c
  omega

def pairOK (N b y v k : Int) : Bool :=
  let r := y*k%b
  let z := v*k%b
  decide (b < N*z+v ∧ b < N*(b-z)+v ∧
          b < N*r+y ∧ b < N*(b-r)+y ∧
          b*v ≤ N*r*v + y*(v-gain N b v (b-z)) ∧
          b*v ≤ N*(b-r)*v + y*(v-gain N b v z))

theorem right_side (N b D X v z : Int) (u : v*X+N*z*D ≤ N*b*D-b*D) :
    v*X ≤ (N*(b-z)-b)*D ∧ b*D ≤ v*(-X)+N*(b-z)*D := by
  rw [Int.mul_sub,Int.sub_mul,Int.sub_mul,Int.mul_neg]
  omega

theorem pair_needed (N b D X y r v z : Int) (hd : 0 < D) (hy : 0 < y) (hv : 0 < v)
    (bounds : -D < X ∧ X < D)
    (a : b*D ≤ y*X+N*r*D ∧ y*X+N*r*D ≤ N*b*D-b*D)
    (c : b*D ≤ v*X+N*z*D ∧ v*X+N*z*D ≤ N*b*D-b*D) :
    b < N*z+v ∧ b < N*(b-z)+v ∧
    b < N*r+y ∧ b < N*(b-r)+y ∧
    b*v ≤ N*r*v + y*(v-gain N b v (b-z)) ∧
    b*v ≤ N*(b-r)*v + y*(v-gain N b v z) := by
  have hn : -X < D := by omega
  have f := right_side _ _ _ _ _ _ a.2
  have g := right_side _ _ _ _ _ _ c.2
  exact ⟨bare _ _ _ _ _ _ hd hv bounds.2 c.1, bare _ _ _ _ _ _ hd hv hn g.2,
         bare _ _ _ _ _ _ hd hy bounds.2 a.1, bare _ _ _ _ _ _ hd hy hn f.2,
         side _ _ _ _ _ _ _ _ hd hy hv bounds.2 a.1 g.1,
         side _ _ _ _ _ _ _ _ hd hy hv hn f.2 (by rw [Int.mul_neg,Int.sub_mul]; omega)⟩

theorem reduce_center (v k b : Int) : v*(k%b)%b = v*k%b := by
  rw [Int.mul_emod,Int.emod_emod,←Int.mul_emod]

def removed (N b y : Int) (F : List Int) (k : Nat) : Bool :=
  F.any fun v => decide (0 < v ∧ v ≤ b) && !pairOK N b y v k

def coverTest (N b y : Int) (F : List Int) :=
  (List.range b.toNat).all (removed N b y F)

theorem transfer (N b y A D : Int) (F : List Int)
    (hn : 0 < N) (hb : 0 < b) (hy : 0 < y) (sm : y < b)
    (test : coverTest N b y F = true)
    (sub : Safe N (y::F) A D) : Safe N (b::F) A D := by
  obtain ⟨pa,ad,ok⟩ := sub
  have hd : 0 < D := by omega
  refine ⟨pa,ad,?_⟩
  intro v hv k hit
  rcases List.mem_cons.mp hv with h|h
  · subst v
    let j := (k%b).toNat
    have r := Int.emod_nonneg k (by omega : b ≠ 0)
    have t := Int.emod_lt_of_pos k hb
    have eq : (j : Int) = k%b := Int.toNat_of_nonneg r
    have mem : j ∈ List.range b.toNat := List.mem_range.mpr (by omega)
    have d := (List.all_eq_true.mp test) j mem
    obtain ⟨w,hw,hh⟩ := List.any_eq_true.mp d
    obtain ⟨wp,miss⟩ := Bool.and_eq_true _ _ |>.mp hh
    have wb : 0 < w ∧ w ≤ b := of_decide_eq_true wp
    have a := (row_window N b y A D k hn hb hy (Int.le_of_lt sm) hd hit).mp (ok _ (by simp))
    have c := (row_window N b w A D k hn hb wb.1 wb.2 hd hit).mp (ok _ (by simp [hw]))
    have need := pair_needed N b D (N*(b*A-k*D)) y (y*k%b) w (w*k%b) hd hy wb.1 hit a c
    have valid : pairOK N b y w j = true := by
      unfold pairOK
      rw [eq,reduce_center,reduce_center]
      exact decide_eq_true need
    simp [valid] at miss
  · exact ok v (by simp [h]) k hit

def F28 : List Int := [1,3,4,5,7,24]

theorem fee28 : coverTest 8 28 17 F28 = true := by decide

theorem every28 (A D : Int) (h : Safe 8 (17::F28) A D) : Safe 8 (28::F28) A D :=
  transfer 8 28 17 A D F28 (by decide) (by decide) (by decide) (by decide) fee28 h

#print axioms gain_bound
#print axioms bare
#print axioms side
#print axioms right_side
#print axioms pair_needed
#print axioms reduce_center
#print axioms transfer
#print axioms fee28
#print axioms every28


/-- Intervals (p*k-h,p*k+h) are open and disjoint. -/
def inside (p h k z : Int) : Prop := p*k-h < z ∧ z < p*k+h

theorem step_bound (p h i j : Int) (sep : 2*h ≤ p) (hh : 0 < h) (w : i < j) :
    p*i+h ≤ p*j-h := by
  have e := Int.mul_le_mul_of_nonneg_left (show i+1 ≤ j by omega) (show 0 ≤ p by omega)
  rw [Int.mul_add,Int.mul_one] at e
  omega

theorem end_clear (p h k : Int) (sep : 2*h ≤ p) (hh : 0 < h) :
    ∀ j, ¬ inside p h j (p*k+h) := by
  intro j inp
  unfold inside at inp
  by_cases u : k < j
  · have a := step_bound _ _ _ _ sep hh u
    omega
  · have a := Int.mul_le_mul_of_nonneg_left (show j ≤ k by omega) (show 0 ≤ p by omega)
    omega

/-- In the single-row application the untrimmed contribution is at the left edge. -/
def bill (p h x y : Int) : Int :=
  let k := (x+h)/p
  if p*k-h < x ∧ x < p*k+h then min y (p*k+h)-x else 0

theorem shortage_iff (p h x y : Int) (sep : 2*h ≤ p) (hh : 0 < h) (xy : x < y) :
    bill p h x y < y-x ↔ ∃ z : Int, x ≤ z ∧ z < y ∧ ∀ j, ¬ inside p h j z := by
  let k := (x+h)/p
  have r := Int.emod_nonneg (x+h) (by omega : p ≠ 0)
  have t := Int.emod_lt_of_pos (x+h) (by omega : 0 < p)
  have a : (x+h)%p+p*k=x+h := Int.emod_add_ediv _ _
  change (if p*k-h < x ∧ x < p*k+h then min y (p*k+h)-x else 0) < y-x ↔ _
  split
  next hx =>
    constructor
    · intro hs
      have z : p*k+h < y := by
        by_cases t : y ≤ p*k+h
        · rw [Int.min_eq_left t] at hs
          omega
        · omega
      exact ⟨p*k+h,by omega,z,end_clear _ _ _ sep hh⟩
    · rintro ⟨z,xz,zy,cl⟩
      have bad := cl k
      unfold inside at bad
      omega
  next hx =>
    constructor
    · intro _
      refine ⟨x,by omega,xy,?_⟩
      intro j hit
      unfold inside at hit
      by_cases cmp : j < k
      · have e := step_bound _ _ _ _ sep hh cmp
        omega
      · by_cases q : j = k
        · subst j
          omega
        · have e := Int.mul_le_mul_of_nonneg_left (show k+1 ≤ j by omega) (show 0 ≤ p by omega)
          rw [Int.mul_add,Int.mul_one] at e
          omega
    · intro _
      omega

theorem reflected (p h z : Int) : (∀ j, ¬ inside p h j (-z)) ↔ (∀ j, ¬ inside p h j z) := by
  constructor
  · intro ok j hit
    have c := ok (-j)
    unfold inside at *
    rw [Int.mul_neg] at c
    omega
  · intro ok j hit
    have c := ok (-j)
    unfold inside at *
    rw [Int.mul_neg] at c
    omega

theorem two_sides (p h x y : Int) (sep : 2*h ≤ p) (hh : 0 < h) (xy : x < y) :
    (bill p h x y < y-x ∨ bill p h (-y) (-x) < (-x)-(-y)) ↔
    ∃ z : Int, x ≤ z ∧ z ≤ y ∧ ∀ j, ¬ inside p h j z := by
  rw [shortage_iff _ _ _ _ sep hh xy,shortage_iff _ _ _ _ sep hh (by omega)]
  constructor
  · rintro (⟨z,l,r,ok⟩|⟨z,l,r,ok⟩)
    · exact ⟨z,l,by omega,ok⟩
    · exact ⟨-z,by omega,by omega,(reflected _ _ _).mpr ok⟩
  · rintro ⟨z,l,r,ok⟩
    by_cases t : z < y
    · exact Or.inl ⟨z,l,t,ok⟩
    · exact Or.inr ⟨-z,by omega,by omega,(reflected _ _ _).mpr ok⟩

#print axioms step_bound
#print axioms end_clear
#print axioms shortage_iff
#print axioms reflected
#print axioms two_sides


/-- Signed equality at the anchor, at one of the two thresholds. -/
def pin (N A D side : Int) (W : List Int) : Prop :=
  ∃ v ∈ W, ∃ j : Int, N*(v*A-j*D) = side

/-- u is the signed displacement N*b*(D*t-A). The inequalities hold
    throughout [l,r] in u, including both endpoints. -/
def band (N b A D l r : Int) (W : List Int) : Prop :=
  l ≤ 0 ∧ 0 ≤ r ∧
    ∀ v ∈ W, ∀ j : Int,
      0 ≤ b*(N*(v*A-j*D)-D)+v*l ∨ b*(N*(v*A-j*D)+D)+v*r ≤ 0

theorem room (N b A D : Int) (W : List Int) (hb : 0 < b)
    (size : ∀ w ∈ W, 0 < w ∧ w ≤ b) (ok : Safe N W A D) :
    (pin N A D D W ∧ pin N A D (-D) W) ∨
    band N b A D (-1) 0 W ∨ band N b A D 0 1 W := by
  by_cases plus : pin N A D D W
  · by_cases minus : pin N A D (-D) W
    · exact Or.inl ⟨plus,minus⟩
    right; right
    refine ⟨by omega,by omega,?_⟩
    intro v hv j
    have hit := ok.2.2 v hv j
    have ne : N*(v*A-j*D) ≠ -D := fun h => minus ⟨v,hv,j,h⟩
    unfold Hit at hit
    have sz := size v hv
    by_cases c : D ≤ N*(v*A-j*D)
    · left
      rw [Int.mul_zero,Int.add_zero]
      exact Int.mul_nonneg (by omega) (by omega)
    · right
      have u := Int.mul_le_mul_of_nonneg_left
        (show N*(v*A-j*D)+D ≤ -1 by omega) (Int.le_of_lt hb)
      rw [Int.mul_neg,Int.mul_one] at u
      rw [Int.mul_one]
      omega
  · right; left
    refine ⟨by omega,by omega,?_⟩
    intro v hv j
    have hit := ok.2.2 v hv j
    have ne : N*(v*A-j*D) ≠ D := fun h => plus ⟨v,hv,j,h⟩
    unfold Hit at hit
    have sz := size v hv
    by_cases c : N*(v*A-j*D) ≤ -D
    · right
      have u := Int.mul_le_mul_of_nonneg_left
        (show N*(v*A-j*D)+D ≤ 0 by omega) (Int.le_of_lt hb)
      rw [Int.mul_zero] at u
      rw [Int.mul_zero]
      omega
    · left
      have u := Int.mul_le_mul_of_nonneg_left
        (show 1 ≤ N*(v*A-j*D)-D by omega) (Int.le_of_lt hb)
      rw [Int.mul_one] at u
      rw [Int.mul_neg,Int.mul_one]
      omega

/-- This quantifies over all positive grid intervals containing the same
    anchor. In applications clear the maximal core endpoints as well. -/
def shortAround (N b A D : Int) : Prop :=
  ∀ x y : Int, x ≤ N*(b*A) → N*(b*A) ≤ y → x < y →
   bill (N*D) D x y < y-x ∨ bill (N*D) D (-y) (-x) < (-x)-(-y)

theorem anchor (N b A D : Int) (F : List Int)
    (hn : 2 ≤ N) (ok : Safe N (b::F) A D) : shortAround N b A D := by
  intro x y l r z
  have hd : 0 < D := Int.lt_trans ok.1 ok.2.1
  have sep := Int.mul_le_mul_of_nonneg_right hn (Int.le_of_lt hd)
  apply (two_sides _ _ _ _ sep hd z).mpr
  refine ⟨N*(b*A),l,r,?_⟩
  intro j hit
  apply ok.2.2 b (by simp) j
  unfold inside at hit
  unfold Hit
  rw [Int.mul_sub,show N*(j*D) = N*D*j by ac_rfl]
  omega

theorem bridge (N b y A D : Int) (F : List Int)
    (hn : 3 ≤ N) (hb : 0 < b) (hy : 0 < y) (sm : y < b)
    (size : ∀ w ∈ b::F, 0 < w ∧ w ≤ b)
    (test : coverTest N b y F = true) (sub : Safe N (y::F) A D) :
    Safe N (b::F) A D ∧
    ((pin N A D D (b::F) ∧ pin N A D (-D) (b::F)) ∨
     ((band N b A D (-1) 0 (b::F) ∨ band N b A D 0 1 (b::F)) ∧
       shortAround N b A D)) := by
  have ok := transfer N b y A D F (by omega) hb hy sm test sub
  refine ⟨ok,?_⟩
  rcases room N b A D (b::F) hb size ok with pins | openSide
  · exact Or.inl pins
  · exact Or.inr ⟨openSide,anchor _ _ _ _ _ (by omega) ok⟩

#print axioms room
#print axioms anchor
#print axioms bridge


-- K37 with exact prefix overlaps, after clipping, sorting and scaling.
abbrev Seg := Nat × Nat

def ordered (d l : Nat) : List Seg → Prop
| [] => True
| (x,y)::xs => l ≤ x ∧ x ≤ y ∧ y ≤ d ∧ ordered d x xs

def fresh (h : Nat) : List Seg → Nat
| [] => 0
| (x,y)::xs => y - max x h + fresh (max h y) xs

def holes (d h : Nat) : List Seg → Nat
| [] => d-h
| (x,y)::xs => x-h + holes d (max h y) xs

def filled (d h : Nat) (xs : List Seg) :=
  ∀ p, h ≤ p → p < d → ∃ a ∈ xs, a.1 ≤ p ∧ p < a.2

theorem starts (d l : Nat) (xs : List Seg) (ord : ordered d l xs) :
    ∀ a ∈ xs, l ≤ a.1 := by
  induction xs generalizing l with
  | nil => simp
  | cons a xs ih =>
    rcases a with ⟨x,y⟩
    obtain ⟨e,_,_,tail⟩ := ord
    intro b hb
    rcases List.mem_cons.mp hb with eq|mem
    · subst b; exact e
    · exact Nat.le_trans e (ih x tail b mem)

theorem ledger (d h l : Nat) (xs : List Seg) (ord : ordered d l xs) (hd : h ≤ d) :
    fresh h xs + holes d h xs = d-h := by
  induction xs generalizing h l with
  | nil => simp [fresh,holes]
  | cons a xs ih =>
    rcases a with ⟨x,y⟩
    obtain ⟨_,xy,yd,tail⟩ := ord
    have rem := ih (max h y) x tail (by omega)
    rw [fresh,holes]
    omega

theorem gapless (d h l : Nat) (xs : List Seg) (ord : ordered d l xs) (hd : h ≤ d) :
    holes d h xs = 0 ↔ filled d h xs := by
  induction xs generalizing h l with
  | nil =>
    rw [holes]
    constructor
    · intro v p hp pd
      omega
    · intro w
      by_cases b : h < d
      · obtain ⟨a,mem,_⟩ := w h (by omega) b
        simp at mem
      · omega
  | cons a xs ih =>
    rcases a with ⟨x,y⟩
    obtain ⟨_,xy,yd,tail⟩ := ord
    have rem := ih (max h y) x tail (by omega)
    rw [holes]
    constructor
    · intro n p hp pd
      by_cases b : p < y
      · exact ⟨(x,y),List.mem_cons_self _ _,by show x ≤ p; omega,b⟩
      · obtain ⟨a,t,u⟩ := rem.mp (by omega) p (by omega) pd
        exact ⟨a,List.mem_cons_of_mem _ t,u⟩
    · intro w
      have c : x ≤ h := by
        by_cases f : h < d
        · obtain ⟨a,t,u,_⟩ := w h (by omega) f
          rcases List.mem_cons.mp t with eq|mem
          · subst a; exact u
          · exact Nat.le_trans (starts _ _ _ tail a mem) u
        · omega
      have n : holes d (max h y) xs = 0 := by
        apply rem.mpr
        intro p hp pd
        obtain ⟨a,t,u,v⟩ := w p (by omega) pd
        rcases List.mem_cons.mp t with eq|mem
        · subst a; change p < y at v; omega
        · exact ⟨a,mem,u,v⟩
      omega

theorem exact_fee (d : Nat) (xs : List Seg) (ord : ordered d 0 xs) :
    fresh 0 xs < d ↔ ¬ filled d 0 xs := by
  have a := ledger d 0 0 xs ord (Nat.zero_le d)
  rw [← gapless d 0 0 xs ord (Nat.zero_le d)]
  omega

#print axioms starts
#print axioms ledger
#print axioms gapless
#print axioms exact_fee


/-- Required circular separation in a positive contact. g/d is the
    guaranteed two-sided charge, u the chosen integral width. -/
theorem separation (N b d g y H u r : Int) (yn : y ≤ H) (gd : g ≤ d)
    (scale : 0 ≤ N*d)
    (reach : b*d ≤ N*d*r + y*(d-g))
    (width : N*d*(u-1) + H*(d-g) < b*d) : u ≤ r := by
  by_cases ok : u ≤ r
  · exact ok
  · have m := Int.mul_le_mul_of_nonneg_left (show r ≤ u-1 by omega) scale
    have n := Int.mul_le_mul_of_nonneg_right yn (show 0 ≤ d-g by omega)
    omega

/-- A collision of two offsets of width u forbids such separation.
    A congruent difference bounds the folded distance by its absolute value. -/
theorem offsets (u r i j : Int)
    (hi : 0 ≤ i ∧ i < u) (hj : 0 ≤ j ∧ j < u)
    (near : r ≤ i-j ∨ r ≤ j-i) (gap : u ≤ r) : False := by
  omega

#print axioms separation
#print axioms offsets
end A00K42

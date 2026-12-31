import Std

namespace A00K40

/-- All open bad intervals, at a rational clock A / D. -/
def Hit (N b A D k : Int) := -D < N*(b*A-k*D) ∧ N*(b*A-k*D) < D
def Safe (N : Int) (W : List Int) (A D : Int) :=
  0 < A ∧ A < D ∧ ∀ b ∈ W, ∀ k : Int, ¬ Hit N b A D k
def Fits (N m b k y l : Int) :=
  ∃ e : Int, -e ≤ y*k-b*l ∧ y*k-b*l ≤ e ∧ m*(y+N*e) ≤ N*b
def Cover (N m : Int) (W Y : List Int) :=
  ∀ b ∈ W, ∀ k : Int, ∃ y ∈ Y, ∃ l : Int, Fits N m b k y l

theorem balance (N b y A D l k : Int) :
    N*b*(y*A-l*D) = y*(N*(b*A-k*D))+N*(y*k-b*l)*D := by
  rw [Int.mul_sub, Int.mul_sub N, Int.mul_sub y, Int.mul_sub N, Int.sub_mul]
  have e : N*b*(y*A) = y*(N*(b*A)) := by ac_rfl
  have f : N*b*(l*D) = N*(b*l)*D := by ac_rfl
  have g : y*(N*(k*D)) = N*(y*k)*D := by ac_rfl
  rw [e,f,g]
  omega

theorem bound (N m b y D e z v : Int)
    (hn : 0 < N) (hm : 0 < m) (hy : 0 < y) (hd : 0 < D)
    (hv : v ≤ e) (hz : z < D) (cost : m*(y+N*e) ≤ N*b) :
    m*(y*z+N*v*D) < N*b*D := by
  have x := Int.mul_lt_mul_of_pos_left hz hy
  have t := Int.mul_le_mul_of_nonneg_right
    (Int.mul_le_mul_of_nonneg_left hv (Int.le_of_lt hn)) (Int.le_of_lt hd)
  have u : y*z+N*v*D < (y+N*e)*D := by rw [Int.add_mul]; omega
  have w := Int.mul_lt_mul_of_pos_left u hm
  have r := Int.mul_le_mul_of_nonneg_right cost (Int.le_of_lt hd)
  rw [←Int.mul_assoc m] at w
  omega

theorem carries (N m b k y l A D : Int)
    (hn : 0 < N) (hm : 0 < m) (hb : 0 < b) (hy : 0 < y) (hd : 0 < D)
    (f : Fits N m b k y l) (h : Hit N b A D k) : Hit m y A D l := by
  obtain ⟨e,el,eu,cost⟩ := f
  obtain ⟨hl,hu⟩ := h
  have u := bound _ _ _ _ _ _ _ _ hn hm hy hd eu hu cost
  have t := bound N m b y D e (-(N*(b*A-k*D))) (-(y*k-b*l))
    hn hm hy hd (by omega) (by omega) cost
  rw [Int.mul_neg y,Int.mul_neg N,Int.neg_mul,← Int.neg_add, Int.mul_neg] at t
  have z : N*b*(m*(y*A-l*D)) = m*(y*(N*(b*A-k*D))+N*(y*k-b*l)*D) := by
    rw [Int.mul_left_comm (N*b) m,balance]
  rw [←z] at u t
  have pos := Int.mul_pos hn hb
  constructor
  · apply Int.lt_of_mul_lt_mul_left (a:=N*b) _ (Int.le_of_lt pos)
    rw [Int.mul_neg]
    omega
  · exact Int.lt_of_mul_lt_mul_left u (Int.le_of_lt pos)

def Valid (N : Int) (W : List Int) :=
  2 ≤ N ∧ (W.length : Int) + 1 = N ∧ ∀ b ∈ W, 0 < b

def Smaller (m : Int) (Y : List Int) (N : Int) (W : List Int) :=
  m < N ∨ (m = N ∧ Y.sum < W.sum)

def Minimal (N : Int) (W : List Int) :=
  Valid N W ∧ (¬ ∃ A D, Safe N W A D) ∧
  ∀ m Y, Valid m Y → Smaller m Y N W → ∃ A D, Safe m Y A D


-- The first three arithmetic lemmas and the definitions above come from KEY-39.
#print axioms balance
#print axioms bound
#print axioms carries

def Touch (N b k : Int) (F : List Int) :=
  ∃ A D, Safe N F A D ∧ Hit N b A D k

theorem actual (N b y : Int) (F : List Int) (h : Minimal N (b::F))
    (hy : 0 < y) (small : y < b) :
    ∃ A D k, Safe N F A D ∧ Hit N b A D k ∧
      (∀ l, ¬ Hit N y A D l) ∧
      (∀ v ∈ y::F, ∀ l, ¬ Fits N N b k v l) := by
  obtain ⟨⟨hn,len,all⟩,no,ih⟩ := h
  have pos : ∀ v ∈ y::F, 0 < v := by
    intro v hv
    rcases List.mem_cons.mp hv with rfl|hv
    · exact hy
    · exact all v (by simp [hv])
  have valid : Valid N (y::F) := ⟨hn,by simpa using len,pos⟩
  have smaller : Smaller N (y::F) N (b::F) := Or.inr ⟨rfl,by simp only [List.sum_cons]; omega⟩
  obtain ⟨A,D,pa,ad,ok⟩ := ih _ _ valid smaller
  have core : Safe N F A D := ⟨pa,ad,fun v hv => ok v (by simp [hv])⟩
  have bad : ∃ k, Hit N b A D k := by
    apply Classical.byContradiction
    intro miss
    refine no ⟨A,D,pa,ad,?_⟩
    intro v hv k hk
    rcases List.mem_cons.mp hv with rfl|hv
    · exact miss ⟨k,hk⟩
    · exact core.2.2 v hv k hk
  obtain ⟨k,hk⟩ := bad
  refine ⟨A,D,k,core,hk,ok y (by simp),?_⟩
  intro v hv l fit
  exact ok v hv l (carries N N b k v l A D (by omega) (by omega)
    (by omega) (pos v hv) (by omega) fit hk)

theorem touches_outside (N b y : Int) (F : List Int) (h : Minimal N (b::F))
    (hy : 0 < y) (small : y < b) :
    ∃ k, Touch N b k F ∧ ∀ l, ¬ Fits N N b k y l := by
  obtain ⟨A,D,k,c,hk,_,res⟩ := actual N b y F h hy small
  exact ⟨k,⟨A,D,c,hk⟩,res y (by simp)⟩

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

theorem one_window (x y p h i j : Int) (hp : 2*h ≤ p) (hh : 0 < h)
    (ix : p*i-h < x ∧ x < p*i+h) (jy : p*j-h < y ∧ y < p*j+h)
    (xy : x ≤ y) (full : ∀ z, x ≤ z → z ≤ y → ∃ k : Int, p*k-h < z ∧ z < p*k+h) :
    i = j := by
  have h0 : 0 < p := by omega
  have next (u v : Int) (w : u < v) : p*u+2*h ≤ p*v := by
    have e := Int.mul_le_mul_of_nonneg_left (show u+1 ≤ v by omega) (Int.le_of_lt h0)
    rw [Int.mul_add,Int.mul_one] at e
    omega
  by_cases b : i < j
  · have f := next _ _ b
    obtain ⟨k,z⟩ := full (p*i+h) (by omega) (by omega)
    by_cases r : i < k
    · have t := next _ _ r
      omega
    · have t := Int.mul_le_mul_of_nonneg_left (show k ≤ i by omega) (Int.le_of_lt h0)
      omega
  · by_cases c : j < i
    · have t := next _ _ c
      omega
    · omega

#print axioms actual
#print axioms touches_outside
#print axioms lattice_band
#print axioms walls
#print axioms row_window
#print axioms one_window

theorem local_transfer (N b y A D : Int) (F : List Int)
    (hn : 0 < N) (hb : 0 < b) (hy : 0 < y)
    (fit : ∀ k, Touch N b k F → ∃ l, Fits N N b k y l)
    (h : Safe N (y::F) A D) : Safe N (b::F) A D := by
  obtain ⟨pa,ad,ok⟩ := h
  have c : Safe N F A D := ⟨pa,ad,fun v hv => ok v (by simp [hv])⟩
  refine ⟨pa,ad,?_⟩
  intro v hv k h
  rcases List.mem_cons.mp hv with hv|hv
  · subst v
    obtain ⟨l,f⟩ := fit k ⟨A,D,c,h⟩
    exact ok y (by simp) l (carries N N b k y l A D hn hn hb hy (by omega) f h)
  · exact c.2.2 v hv k h

#print axioms local_transfer
end A00K40

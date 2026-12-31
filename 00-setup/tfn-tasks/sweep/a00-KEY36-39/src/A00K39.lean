import Std

namespace A00K39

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

theorem lift (N m : Int) (W Y : List Int) (A D : Int)
    (hn : 0 < N) (hm : 0 < m) (hw : ∀ b ∈ W, 0 < b)
    (hy : ∀ y ∈ Y, 0 < y) (f : Cover N m W Y)
    (h : Safe m Y A D) : Safe N W A D := by
  obtain ⟨pa,ad,ok⟩ := h
  refine ⟨pa,ad,?_⟩
  intro b hb k hit
  obtain ⟨y,mem,l,c⟩ := f b hb k
  exact ok y mem l (carries N m b k y l A D hn hm (hw b hb) (hy _ mem) (by omega) c hit)

theorem translate (N m b k y l z : Int) (f : Fits N m b k y l) :
    Fits N m b (k+b*z) y (l+y*z) := by
  obtain ⟨e,lo,hi,cost⟩ := f
  refine ⟨e,?_⟩
  rw [Int.mul_add,Int.mul_add b,Int.mul_left_comm y b z]
  omega

theorem reflect (N m b k y l : Int) (f : Fits N m b k y l) :
    Fits N m b (-k) y (-l) := by
  obtain ⟨e,lo,hi,cost⟩ := f
  refine ⟨e,?_⟩
  rw [Int.mul_neg,Int.mul_neg]
  omega

theorem finite_cover (N m : Int) (W Y : List Int)
    (hw : ∀ b ∈ W, 0 < b)
    (f : ∀ b ∈ W, ∀ k : Int, 0 ≤ k → 2*k ≤ b →
      ∃ y ∈ Y, ∃ l : Int, Fits N m b k y l) : Cover N m W Y := by
  intro b hb k
  have eu := Int.ediv_add_emod k b
  have e := Int.emod_nonneg k (Int.ne_of_gt (hw b hb))
  have v := Int.emod_lt_of_pos k (hw b hb)
  by_cases t : 2*(k%b) ≤ b
  · obtain ⟨y,hy,l,c⟩ := f b hb (k%b) e t
    have q := translate _ _ _ _ _ _ (k/b) c
    rw [show k%b+b*(k/b) = k by omega] at q
    exact ⟨y,hy,_,q⟩
  · obtain ⟨y,hy,l,c⟩ := f b hb (b-k%b) (by omega) (by omega)
    have q := translate _ _ _ _ _ _ (k/b+1) (reflect _ _ _ _ _ _ c)
    rw [Int.mul_add b,Int.mul_one,show -(b-k%b)+(b*(k/b)+b) = k by omega] at q
    exact ⟨y,hy,_,q⟩

#print axioms balance
#print axioms bound
#print axioms carries
#print axioms lift
#print axioms translate
#print axioms reflect
#print axioms finite_cover
def Valid (N : Int) (W : List Int) :=
  2 ≤ N ∧ (W.length : Int) + 1 = N ∧ ∀ b ∈ W, 0 < b

def Smaller (m : Int) (Y : List Int) (N : Int) (W : List Int) :=
  m < N ∨ (m = N ∧ Y.sum < W.sum)

def Minimal (N : Int) (W : List Int) :=
  Valid N W ∧ (¬ ∃ A D, Safe N W A D) ∧
  ∀ m Y, Valid m Y → Smaller m Y N W → ∃ A D, Safe m Y A D

theorem misses (N m : Int) (W Y : List Int) (h : Minimal N W)
    (v : Valid m Y) (s : Smaller m Y N W) :
    ∃ b ∈ W, ∃ k : Int, 0 ≤ k ∧ 2*k ≤ b ∧
      ∀ y ∈ Y, ∀ l : Int, ¬ Fits N m b k y l := by
  obtain ⟨⟨hn,_,hw⟩,no,ih⟩ := h
  obtain ⟨A,D,good⟩ := ih m Y v s
  obtain ⟨hm,_,hy⟩ := v
  apply Classical.byContradiction
  intro fail
  apply no
  refine ⟨A,D,lift N m W Y A D (by omega) (by omega) hw hy (finite_cover N m W Y hw ?_) good⟩
  intro b hb k hk hk'
  apply Classical.byContradiction
  intro miss
  exact fail ⟨b,hb,k,hk,hk',fun y mem l f => miss ⟨y,mem,l,f⟩⟩

theorem same (N b k : Int) : Fits N N b k b k := by
  exact ⟨0,by simp⟩

def original : List Int := [26,1,2,3,5,7,24]
def replacement : List Int := [4,1,2,3,5,7,24]

theorem smaller8 : Smaller 8 replacement 8 original := by
  unfold Smaller original replacement
  decide

theorem cover8 : Cover 8 8 original replacement := by
  apply finite_cover _ _ _ _ (by simp [original])
  intro b hb k hk hk'
  rcases List.mem_cons.mp hb with h|h
  · subst b
    have cases : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 ∨ k = 5 ∨ k = 6 ∨
        k = 7 ∨ k = 8 ∨ k = 9 ∨ k = 10 ∨ k = 11 ∨ k = 12 ∨ k = 13 := by omega
    rcases cases with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
    · exact ⟨1,by decide,0,0,by decide⟩
    · exact ⟨1,by decide,0,1,by decide⟩
    · exact ⟨1,by decide,0,2,by decide⟩
    · exact ⟨1,by decide,0,3,by decide⟩
    · exact ⟨7,by decide,1,2,by decide⟩
    · exact ⟨5,by decide,1,1,by decide⟩
    · exact ⟨4,by decide,1,2,by decide⟩
    · exact ⟨4,by decide,1,2,by decide⟩
    · exact ⟨3,by decide,1,2,by decide⟩
    · exact ⟨3,by decide,1,1,by decide⟩
    · exact ⟨5,by decide,2,2,by decide⟩
    · exact ⟨7,by decide,3,1,by decide⟩
    · exact ⟨2,by decide,1,2,by decide⟩
    · exact ⟨2,by decide,1,0,by decide⟩
  · exact ⟨b,List.mem_cons.mpr (Or.inr h),k,same _ _ _⟩

theorem example8 : Safe 8 original 4 23 := by
  apply lift _ _ _ _ _ _ (by decide) (by decide) (by simp [original])
    (by simp [replacement]) cover8
  refine ⟨by decide,by decide,?_⟩
  intro v hv k
  simp [replacement] at hv
  unfold Hit
  rcases hv with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> omega

#print axioms misses
#print axioms same
#print axioms smaller8
#print axioms cover8
#print axioms example8

theorem one_residue (N b k y l : Int) (hn : 0 < N) (hb : 2*N ≤ b)
    (hy : 2*y ≤ b) (h : y*k-b*l = 1 ∨ y*k-b*l = -1) : Fits N N b k y l := by
  refine ⟨1,by omega,by omega,?_⟩
  apply Int.mul_le_mul_of_nonneg_left _ (Int.le_of_lt hn)
  rw [Int.mul_one]
  omega

theorem zero_residue (N b k y l : Int) (hn : 0 < N) (hy : y ≤ b)
    (h : y*k = b*l) : Fits N N b k y l := by
  refine ⟨0,by omega,by omega,?_⟩
  simpa using Int.mul_le_mul_of_nonneg_left hy (Int.le_of_lt hn)

#print axioms one_residue
#print axioms zero_residue
end A00K39

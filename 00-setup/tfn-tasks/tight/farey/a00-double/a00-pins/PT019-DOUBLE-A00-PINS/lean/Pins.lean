/- PT-019. Lean 4.16.0 core. All phases are represented by integer numerators.
   A row z is tested by Away m D z at threshold 1/m, denominator D.
   Window tests the other rows at t = label/(N*B).
   The deleted row B itself has phase plus or minus 1/N at the two output labels. -/
namespace PT019.Pins
set_option maxHeartbeats 2000000

def Away (m D z : Int) : Prop :=
  ∀ a : Int, D ≤ m * (z - D*a) ∨ m * (z - D*a) ≤ -D
def Window (rows : List Int) (N B label : Int) : Prop :=
  ∀ v ∈ rows, ∀ a : Int, B ≤ v*label - N*B*a ∨ v*label - N*B*a ≤ -B
def Possible (N B v w : Int) : Prop :=
  ∃ c : Int, (↑(Int.gcd v w) : Int) ∣ c ∧
    v+w ≤ (N-1)*c ∧ B*(N*c-(v+w)) + (v+w) ≤ 2*v*w

private theorem orient {N D z : Int} (h : -D < N*z)
    (h' : D ≤ (N-1)*z ∨ (N-1)*z ≤ -D)
    (hN : 2 ≤ N) (hd : 0 < D) : D ≤ (N-1)*z := by
  by_cases hz : 0 ≤ z
  · have hn := Int.mul_nonneg (show 0 ≤ N-1 by omega) hz
    omega
  · rw [Int.sub_mul, Int.one_mul] at h' ⊢
    omega

private theorem dvdDet {v w : Int} (a b : Int) :
    (↑(Int.gcd v w) : Int) ∣ v*b-w*a := by
  apply Int.dvd_sub
  · obtain ⟨k,h⟩ := Int.gcd_dvd_left (a:=v) (b:=w)
    exact ⟨k*b, by conv => lhs; rw [h,Int.mul_assoc]⟩
  · obtain ⟨k,h⟩ := Int.gcd_dvd_right (a:=v) (b:=w)
    exact ⟨k*a, by conv => lhs; rw [h,Int.mul_assoc]⟩

private theorem detAux {N B D X k v w a b : Int} (hN : 2 ≤ N) (hB : 0 < B)
    (hd : 0 < D) (hv : 0 < v) (hw : 0 < w)
    (lo : D*(N*k-1) ≤ N*B*X) (hi : N*B*X ≤ D*(N*k+1))
    (sv : Away (N-1) D (v*X)) (sw : Away (N-1) D (w*X))
    (l : -B < v*(N*k-1)-N*B*a ∧ v*(N*k-1)-N*B*a < B)
    (r : -B < w*(N*k+1)-N*B*b ∧ w*(N*k+1)-N*B*b < B) :
    D ≤ (N-1)*(v*X-D*a) ∧ D ≤ (N-1)*(D*b-w*X) ∧
    v+w ≤ (N-1)*(v*b-w*a) ∧ B*(N*(v*b-w*a)-(v+w)) + (v+w) ≤ 2*v*w := by
  have f := Int.mul_le_mul_of_nonneg_left lo (show 0 ≤ v by omega)
  have g := Int.mul_le_mul_of_nonneg_left hi (show 0 ≤ w by omega)
  have L : -D < N*(v*X-D*a) := by
    apply Int.lt_of_mul_lt_mul_left (a:=B) _ (by omega)
    have u := Int.mul_lt_mul_of_pos_left l.1 hd
    simp only [Int.mul_add, Int.mul_sub, Int.mul_neg, Int.mul_one, Int.mul_assoc,
      Int.mul_comm, Int.mul_left_comm] at f u ⊢
    omega
  have R : -D < N*(D*b-w*X) := by
    apply Int.lt_of_mul_lt_mul_left (a:=B) _ (by omega)
    have u := Int.mul_lt_mul_of_pos_left r.2 hd
    simp only [Int.mul_add, Int.mul_sub, Int.mul_neg, Int.mul_one, Int.mul_assoc,
      Int.mul_comm, Int.mul_left_comm] at g u ⊢
    omega
  have A := orient L (sv a) hN hd
  have C := orient R (by
    have u := sw b
    rw [Int.mul_sub] at u ⊢
    omega) hN hd
  refine ⟨A, C, ?_, ?_⟩
  · apply Int.le_of_mul_le_mul_left _ hd
    have H := Int.add_le_add
      (Int.mul_le_mul_of_nonneg_left A (show 0 ≤ w by omega))
      (Int.mul_le_mul_of_nonneg_left C (show 0 ≤ v by omega))
    simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul,
      Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at H ⊢
    omega
  · rw [show 2*v=v+v by omega, Int.add_mul]
    have H := Int.add_le_add
      (Int.mul_le_mul_of_nonneg_left
        (show v*(N*k-1)-N*B*a ≤ B-1 by omega) (show 0 ≤ w by omega))
      (Int.mul_le_mul_of_nonneg_left
        (show -(w*(N*k+1)-N*B*b) ≤ B-1 by omega) (show 0 ≤ v by omega))
    simp only [Int.mul_add, Int.mul_sub, Int.mul_neg, Int.mul_one, Int.one_mul,
      Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at H ⊢
    omega


theorem detBound {N B D X k v w a b : Int} (hN : 2 ≤ N) (hB : 0 < B)
    (hd : 0 < D) (hv : 0 < v) (hw : 0 < w)
    (lo : D*(N*k-1) ≤ N*B*X) (hi : N*B*X ≤ D*(N*k+1))
    (sv : Away (N-1) D (v*X)) (sw : Away (N-1) D (w*X))
    (l : -B < v*(N*k-1)-N*B*a ∧ v*(N*k-1)-N*B*a < B)
    (r : -B < w*(N*k+1)-N*B*b ∧ w*(N*k+1)-N*B*b < B) :
    Possible N B v w := by
  have u := detAux hN hB hd hv hw lo hi sv sw l r
  exact ⟨v*b-w*a, dvdDet a b, u.2.2⟩

def PossibleS (N B v w : Int) : Prop :=
  ∃ c : Int, (↑(Int.gcd v w) : Int) ∣ c ∧
    v+w < (N-1)*c ∧ B*(N*c-(v+w)) + (v+w) ≤ 2*v*w

theorem contact {N B D X k v w a b : Int} (hN : 2 ≤ N) (hB : 0 < B)
    (hd : 0 < D) (hv : 0 < v) (hw : 0 < w)
    (lo : D*(N*k-1) ≤ N*B*X) (hi : N*B*X ≤ D*(N*k+1))
    (sv : Away (N-1) D (v*X)) (sw : Away (N-1) D (w*X))
    (l : -B < v*(N*k-1)-N*B*a ∧ v*(N*k-1)-N*B*a < B)
    (r : -B < w*(N*k+1)-N*B*b ∧ w*(N*k+1)-N*B*b < B)
    (exclude : ¬PossibleS N B v w) :
    (N-1)*(v*X-D*a) = D ∧ (N-1)*(D*b-w*X) = D := by
  obtain ⟨A,C,lower,upper⟩ := detAux hN hB hd hv hw lo hi sv sw l r
  have eq : (N-1)*(v*b-w*a) = v+w := by
    by_cases h : v+w < (N-1)*(v*b-w*a)
    · exact False.elim (exclude ⟨v*b-w*a, dvdDet a b, h, upper⟩)
    omega
  have e : w*((N-1)*(v*X-D*a)) + v*((N-1)*(D*b-w*X)) = w*D+v*D := by
    have t := congrArg (fun z : Int => D*z) eq
    dsimp at t
    simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul,
      Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at t ⊢
    omega
  have U := Int.mul_le_mul_of_nonneg_left A (Int.le_of_lt hw)
  have V := Int.mul_le_mul_of_nonneg_left C (Int.le_of_lt hv)
  constructor
  · have h : w*((N-1)*(v*X-D*a)) ≤ w*D := by omega
    have j := Int.le_of_mul_le_mul_left h hw
    omega
  · have h : v*((N-1)*(D*b-w*X)) ≤ v*D := by omega
    have j := Int.le_of_mul_le_mul_left h hv
    omega

#print axioms contact

theorem edgeRead {N B D X k : Int} (rows : List Int)
    (hN : 2 ≤ N) (hB : 0 < B) (hd : 0 < D)
    (lo : D*(N*k-1) ≤ N*B*X) (hi : N*B*X ≤ D*(N*k+1))
    (pos : ∀ v ∈ rows, 0 < v)
    (child : ∀ v ∈ rows, Away (N-1) D (v*X))
    (exclude : ∀ v ∈ rows, ∀ w ∈ rows, ¬Possible N B v w) :
    Window rows N B (N*k-1) ∨ Window rows N B (N*k+1) := by
  classical
  by_cases h : Window rows N B (N*k-1)
  · exact Or.inl h
  right
  intro w hw b
  apply Classical.byContradiction
  intro hr
  apply h
  intro v hv a
  apply Classical.byContradiction
  intro hl
  exact exclude v hv w hw (detBound (k:=k) (a:=a) (b:=b) hN hB hd
    (pos v hv) (pos w hw) lo hi (child v hv) (child w hw) (by omega) (by omega))

#print axioms detBound
#print axioms edgeRead

theorem edgeSelf {N B k : Int} (hN : 2 ≤ N) (hB : 0 < B) :
    Window [B] N B (N*k-1) ∧ Window [B] N B (N*k+1) := by
  have nn (a : Int) : N * (k-a) = 0 ∨ N * (k-a) ≥ 2 ∨ N * (k-a) ≤ -2 := by
    by_cases ha : k=a
    · simp [ha]
    by_cases h : k>a
    · have u := Int.mul_le_mul_of_nonneg_left (show 1 ≤ k-a by omega) (show 0 ≤ N by omega)
      rw [Int.mul_one] at u
      omega
    · have u := Int.mul_le_mul_of_nonneg_left (show k-a ≤ -1 by omega) (show 0 ≤ N by omega)
      rw [Int.mul_neg,Int.mul_one] at u
      omega
  have sign (t : Int) (h : 1 ≤ t ∨ t ≤ -1) : B ≤ B*t ∨ B*t ≤ -B := by
    rcases h with h|h
    · left
      simpa only [Int.mul_one] using Int.mul_le_mul_of_nonneg_left h (show 0 ≤ B by omega)
    · right
      simpa only [Int.mul_neg,Int.mul_one] using Int.mul_le_mul_of_nonneg_left h (show 0 ≤ B by omega)
  constructor
  · intro v hv a
    have e : v=B := by simpa using hv
    subst v
    have u := sign (N*(k-a)-1) (by have := nn a; omega)
    simp only [Int.mul_sub, Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at u ⊢
    omega
  · intro v hv a
    have e : v=B := by simpa using hv
    subst v
    have u := sign (N*(k-a)+1) (by have := nn a; omega)
    simp only [Int.mul_add, Int.mul_sub, Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at u ⊢
    omega

theorem edgeAll {N B D X k : Int} (rows : List Int)
    (hN : 2 ≤ N) (hB : 0 < B) (hd : 0 < D)
    (lo : D*(N*k-1) ≤ N*B*X) (hi : N*B*X ≤ D*(N*k+1))
    (pos : ∀ v ∈ rows, 0 < v)
    (child : ∀ v ∈ rows, Away (N-1) D (v*X))
    (exclude : ∀ v ∈ rows, ∀ w ∈ rows, ¬Possible N B v w) :
    Window (B::rows) N B (N*k-1) ∨ Window (B::rows) N B (N*k+1) := by
  have self := edgeSelf (k:=k) hN hB
  rcases edgeRead rows hN hB hd lo hi pos child exclude with l|r
  · left; intro v hv
    rcases List.mem_cons.mp hv with h|h
    · exact self.1 v (by simp [h])
    · exact l v h
  · right; intro v hv
    rcases List.mem_cons.mp hv with h|h
    · exact self.2 v (by simp [h])
    · exact r v h

-- q0 = ceil((v+w)/((N-1)*g)). The two integer comparisons
-- below use the upper edge of the preceding multiple and the new lower bound.
theorem screen {N B v w q0 : Int} (hN : 2 ≤ N) (hB : 0 < B)
    (hg : 0 < (↑(Int.gcd v w) : Int))
    (prev : (N-1)*(↑(Int.gcd v w)*(q0-1)) < v+w)
    (cap : 2*v*w < B*(N*(↑(Int.gcd v w)*q0)-(v+w)) + (v+w)) :
    ¬Possible N B v w := by
  rintro ⟨c,⟨k,hk⟩,h1,h2⟩
  subst c
  have hq : q0 ≤ k := by
    by_cases hh : q0 ≤ k
    · exact hh
    have u := Int.mul_le_mul_of_nonneg_left
      (Int.mul_le_mul_of_nonneg_left (show k ≤ q0-1 by omega) (Int.le_of_lt hg))
      (show 0 ≤ N-1 by omega)
    omega
  have h0 := Int.mul_le_mul_of_nonneg_left
    (Int.mul_le_mul_of_nonneg_left hq (Int.le_of_lt hg)) (show 0 ≤ N by omega)
  have h3 := Int.mul_le_mul_of_nonneg_left
    (show N*(↑(Int.gcd v w)*q0)-(v+w) ≤ N*(↑(Int.gcd v w)*k)-(v+w) by omega)
    (Int.le_of_lt hB)
  omega

theorem screenS {N B v w q0 : Int} (hN : 2 ≤ N) (hB : 0 < B)
    (hg : 0 < (↑(Int.gcd v w) : Int))
    (prev : (N-1)*(↑(Int.gcd v w)*(q0-1)) ≤ v+w)
    (cap : 2*v*w < B*(N*(↑(Int.gcd v w)*q0)-(v+w)) + (v+w)) :
    ¬PossibleS N B v w := by
  rintro ⟨c,⟨k,hk⟩,h1,h2⟩
  subst c
  have hq : q0 ≤ k := by
    by_cases hh : q0 ≤ k
    · exact hh
    have u := Int.mul_le_mul_of_nonneg_left
      (Int.mul_le_mul_of_nonneg_left (show k ≤ q0-1 by omega) (Int.le_of_lt hg))
      (show 0 ≤ N-1 by omega)
    omega
  have h0 := Int.mul_le_mul_of_nonneg_left
    (Int.mul_le_mul_of_nonneg_left hq (Int.le_of_lt hg)) (show 0 ≤ N by omega)
  have h3 := Int.mul_le_mul_of_nonneg_left
    (show N*(↑(Int.gcd v w)*q0)-(v+w) ≤ N*(↑(Int.gcd v w)*k)-(v+w) by omega)
    (Int.le_of_lt hB)
  omega

#print axioms screenS
#print axioms edgeSelf
#print axioms edgeAll
#print axioms screen
end PT019.Pins

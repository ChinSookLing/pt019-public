-- PT-019 BREAK. Lean 4.16.0 core. Local integer statements.
namespace BreakCap

-- P = k*N, u = k*s. r is the least nonnegative residue of j*v mod s.
theorem nonzeroResidue (P u s r v : Int) (hp : 0<P)
    (hr : 1≤r ∧ r<s) (hu : 0<u ∧ u≤P) (hv : 0<v ∧ v≤P)
    (hit : P*r-v<u ∨ P*s-u<P*r-v) :
    r=1 ∧ P-u<v := by
  have h := Int.mul_le_mul_of_nonneg_left (show r+1 ≤ s by omega) (show 0≤P by omega)
  rw [Int.mul_add, Int.mul_one] at h
  by_cases c : 2≤r
  · have t := Int.mul_le_mul_of_nonneg_left c (show 0≤P by omega)
    omega
  · have e : r=1 := by omega
    rw [e, Int.mul_one] at hit h
    omega

theorem zeroResidue (P u s v : Int) (hp : 0<P) (hs : 2≤s)
    (h : 0<u ∧ u≤v ∧ v≤P) : u≤P*s-v ∧ P*s-v≤P*s-u := by
  have k := Int.mul_le_mul_of_nonneg_left hs (show 0≤P by omega)
  omega

theorem smallMultiplier (N s : Int) :
    (3*s≤N → 2*N≤3*N-3*s) ∧ (2*s≤N → 2*N≤4*N-4*s) := by omega

theorem twoChoices (s x v P : Int) (hs : 0<s) (hx : P-2*s<x ∧ x≤P-s)
    (hv : P-2*s<v ∧ v≤P) (hd : s ∣ v-x) : v=x ∨ v=x+s := by
  obtain ⟨k,hk⟩ := hd
  by_cases hl : k≤-1
  · have t := Int.mul_le_mul_of_nonneg_left hl (show 0≤s by omega)
    rw [Int.mul_neg, Int.mul_one] at t
    omega
  by_cases hh : 2≤k
  · have t := Int.mul_le_mul_of_nonneg_left hh (show 0≤s by omega)
    omega
  have : k=0 ∨ k=1 := by omega
  rcases this with h|h
  · rw [h, Int.mul_zero] at hk
    omega
  · rw [h, Int.mul_one] at hk
    omega

-- If a high denominator q is missing, classify the two possible signs.
theorem plusClass (N q s v : Int) (hq : N<q) (hs : 0<s ∧ s<q)
    (hv : 0<v ∧ v≤2*N) (hd : q ∣ v-s) : v=s ∨ v=q+s := by
  rw [Int.add_comm q s]
  exact twoChoices q s v (2*q) (by omega) (by omega) (by omega) hd

theorem minusClass (N q s v : Int) (hs : 0<s ∧ s<q)
    (hv : 0<v ∧ v≤2*N) (hd : q ∣ v+s) (hw : 2*N<2*q-s) : v=q-s := by
  have t := Int.le_of_dvd (show 0<v+s by omega) hd
  by_cases he : v+s=q
  · omega
  have hd' : q ∣ (v+s)-q := Int.dvd_sub hd (Int.dvd_refl _)
  have := Int.le_of_dvd (show 0<(v+s)-q by omega) hd'
  omega

theorem outsideNeighbours (N b d s : Int) (hb : N<b) (hd : d=b+s)
    (hs : 0<s) (h : 3*N<b+d) (hcap : d+s≤2*N) :
    3*s<N ∧ 2*N<2*b-s ∧ 2*N<2*d-s := by omega

theorem mediantRange (N b d s : Int) (hb : N<b) (hd : d=b+s)
    (hs : 0<s) (hcap : d≤2*N) :
    2*N<b+d ∧ 2*N<2*b ∧ (b+d)-2*b=s ∧ 0<s ∧ s<b := by omega

theorem gapStarts (N b s : Int) (hs : 0<s ∧ 2*s≤N)
    (hb : 2*N-s<2*b ∧ 2*b≤2*N+s) :
    s<b ∧ 2*N<2*b+s ∧ 2*b+s≤3*N := by omega

-- First three edges in a path of length n=3k, k>=2, N/s>n.
theorem earlyEdges (N b s : Int) (h : 6*s<N)
    (hb : 2*b≤2*N+s) (hs : 0<s) :
    2*b+s≤3*N ∧ 2*(b+s)+s≤3*N ∧ 2*(b+2*s)+s≤3*N := by omega

-- If n<=3r, with equality excluded for n>=6 when n*s<N, then 3r*s>=N
-- outside the n=3 exceptional strip. Introduce z=3*r*s and y=n*s.
theorem pathEstimate (N s y z : Int)
    (hfloor : 2*N-s<2*y) (hy : y≤z)
    (hn : y=z ∨ y+s≤z)
    (heq : y=z → 3*s=y ∨ 6*s≤y)
    (h6 : 6*s≤y → y<N → y≠z) :
    N≤z ∨ (2*N<7*s ∧ 3*s<N ∧ 6*N≤7*z) := by omega

-- Doubling all holes in the middle interval preserves injectivity if adjacent
-- dyadic holes are prohibited.
def compress (N s : Int) := if N<8*s ∧ 4*s≤N then 2*s else s

theorem compressInj (N a b : Int) (hab : 2*a=b → N<3*a)
    (hba : 2*b=a → N<3*b) (h : compress N a=compress N b) : a=b := by
  unfold compress at h
  split at h <;> split at h <;> omega

theorem compressRange (N s : Int) (h : 0<s ∧ 2*s≤N) :
    (0<compress N s ∧ 8*compress N s≤N) ∨
    (N<4*compress N s ∧ 2*compress N s≤N) := by
  unfold compress
  split <;> omega

def used (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | j+1 => used f j + f (j+1)

theorem extend (f : Nat → Nat) (n a k : Nat) (ha : a≤n)
    (start : a+k+f a ≤ 3*used f a+f (a+1))
    (cover : ∀ j, a≤j → j<n → 1≤f j+f (j+1)+f (j+2)) :
    n+k+f n ≤ 3*used f n+f (n+1) := by
  induction n with
  | zero =>
      have h : a=0 := by omega
      subst a
      exact start
  | succ n ih =>
      by_cases b : a=n+1
      · subst a
        exact start
      have h := ih (by omega) (fun j x y => cover j x (by omega))
      have t := cover n (by omega) (by omega)
      rw [used, show n+1+1=n+2 from rfl]
      omega

theorem coverageCount (f : Nat → Nat) (n : Nat)
    (left : f 0=0) (right : f (n+1)=0)
    (cover : ∀ j, j<n → 1≤f j+f (j+1)+f (j+2)) : n≤3*used f n := by
  have h := extend f n 0 0 (by omega) (by simp [used,left]) (fun j _ k => cover j k)
  omega

theorem coverageStrict (f : Nat → Nat) (n : Nat) (hn : 4≤n)
    (right : f (n+1)=0)
    (cover : ∀ j, j<n → 1≤f j+f (j+1)+f (j+2))
    (e : 1≤f 1+f 2) (e' : 1≤f 3+f 4) : n<3*used f n := by
  have init : 3+1+f 3≤3*used f 3+f 4 := by
    simp only [used, Nat.reduceAdd]
    omega
  have h := extend f n 3 1 (by omega) init (fun j _ k => cover j k)
  omega

end BreakCap
#print axioms BreakCap.nonzeroResidue
#print axioms BreakCap.zeroResidue
#print axioms BreakCap.smallMultiplier
#print axioms BreakCap.twoChoices
#print axioms BreakCap.plusClass
#print axioms BreakCap.minusClass
#print axioms BreakCap.outsideNeighbours
#print axioms BreakCap.mediantRange
#print axioms BreakCap.gapStarts
#print axioms BreakCap.earlyEdges
#print axioms BreakCap.pathEstimate
#print axioms BreakCap.compressInj
#print axioms BreakCap.compressRange
#print axioms BreakCap.extend
#print axioms BreakCap.coverageCount
#print axioms BreakCap.coverageStrict

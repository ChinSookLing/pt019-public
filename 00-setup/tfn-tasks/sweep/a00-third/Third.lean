-- PT-019 THIRD, Lean 4.16.0 core. Local integer statements only.
namespace Third

theorem small_factor (s z e : Int) (p : 0 < s) (nz : e ≠ 0)
    (lo : -2 ≤ e) (hi : e ≤ 2) (h : e = s*z) : s=1 ∨ s=2 := by
  have nn : z ≠ 0 := by
    intro eq
    rw [eq,Int.mul_zero] at h
    omega
  by_cases a : 1 ≤ z
  · have f := Int.mul_le_mul_of_nonneg_left a (Int.le_of_lt p)
    rw [Int.mul_one] at f
    omega
  · have g : z ≤ -1 := by omega
    have f := Int.mul_le_mul_of_nonneg_left g (Int.le_of_lt p)
    simp only [Int.mul_neg,Int.mul_one] at f
    omega

-- s*h + d*e = 0 and a Bezout certificate u*s+v*d = 1.
theorem only_two (s d e h u v : Int) (p : 0<s) (nz : e ≠ 0)
    (lo : -2 ≤ e) (hi : e ≤ 2) (collision : s*h+d*e=0)
    (bez : u*s+v*d=1) : s=1 ∨ s=2 := by
  apply small_factor s (u*e-v*h) e p nz lo hi
  have b := congrArg (fun i : Int => i*e) bez
  have t := congrArg (fun i : Int => v*i) collision
  change (u*s+v*d)*e=1*e at b
  change v*(s*h+d*e)=v*0 at t
  rw [Int.add_mul,Int.one_mul,Int.mul_assoc,Int.mul_assoc v d] at b
  rw [Int.mul_add,Int.mul_zero] at t
  rw [Int.mul_sub,Int.mul_left_comm s u,Int.mul_left_comm s v]
  omega

theorem carry_bound (v a : Int) (lo : 3*a ≤ v+1) (hi : v+1<3*(a+1)) :
    -1 ≤ 3*a-v ∧ 3*a-v ≤ 1 := by omega

theorem minor (v w a b : Int) :
    v*(3*b-w)-w*(3*a-v) = 3*(v*b-w*a) := by
  simp only [Int.mul_sub]
  rw [Int.mul_left_comm v 3,Int.mul_left_comm w 3,Int.mul_comm v w]
  omega

theorem decomposition (v a c d : Int) :
    3*(c*v+d*a)=(3*c+d)*v+d*(3*a-v) := by
  rw [Int.add_mul,Int.mul_sub,Int.mul_add,Int.mul_assoc,Int.mul_left_comm d 3]
  omega

theorem tag (g j r i u e n q : Int) (hq : q=2*g*j-(2*r+1)*i)
    (hn : n=u*i+2*e*j) :
    n-u*q = 2*(u*i+u*(r*i)-u*(g*j)+e*j) := by
  rw [hn,hq,Int.add_mul,Int.one_mul,Int.mul_assoc 2,Int.mul_assoc 2,
    Int.mul_assoc 2,Int.mul_sub u,Int.mul_add u,Int.mul_left_comm u 2,
    Int.mul_left_comm u 2]
  omega

-- A collision pair with reduced slope (-d,c) fixes a line in the plane.
theorem move (c d w x z a b : Int)
    (onLine : d*x-c*z=w) (translate : d*a-c*b=w) :
    d*(x-a)=c*(z-b) := by
  rw [Int.mul_sub,Int.mul_sub]
  omega

theorem support_gap (m j L : Int) (lo : L ≤ (m+1)*j) (hi : m*j < L) :
    0 < j ∧ m*j < L ∧ L ≤ (m+1)*j := by
  rw [Int.add_mul,Int.one_mul] at lo ⊢
  omega

-- V=(1,3,4,7), W=(1,1,2,3), clearing denominators.
theorem first_child (p q n : Int) (hq : 0 < q) (a : q ≤ 4*p) (b : 4*p ≤ 3*q)
    (c : q ≤ 4*(3*p-n*q)) (d : 4*(3*p-n*q) ≤ 3*q) (e : 8*p ≤ 3*q) :
    n=0 ∧ 4*p=q := by
  by_cases pos : 1 ≤ n
  · have h := Int.mul_le_mul_of_nonneg_right pos (Int.le_of_lt hq)
    rw [Int.one_mul] at h
    omega
  · by_cases neg : n ≤ -1
    · have h := Int.mul_le_mul_of_nonneg_right neg (Int.le_of_lt hq)
      simp only [Int.neg_mul, Int.one_mul] at h
      omega
    · have z : n = 0 := by omega
      rw [z,Int.zero_mul] at d
      omega

theorem child_halves (p q k : Int) (hq : 0 < q)
    (c : q ≤ 4*(2*p-k*q)) (d : 4*(2*p-k*q) ≤ 3*q) :
    8*p ≤ 3*q ∨ 5*q ≤ 8*p := by
  by_cases pos : 1 ≤ k
  · have h := Int.mul_le_mul_of_nonneg_right pos (Int.le_of_lt hq)
    rw [Int.one_mul] at h
    omega
  · have ne : k ≤ 0 := by omega
    have h := Int.mul_le_mul_of_nonneg_right ne (Int.le_of_lt hq)
    rw [Int.zero_mul] at h
    omega

theorem only_minus (p q b n : Int) (hq : 0 < q)
    (cases : n=0 ∨ n=2*q)
    (a : q ≤ 5*p) (aa : 5*p ≤ 4*q)
    (c : q ≤ 5*(3*p+b*q)) (cc : 5*(3*p+b*q) ≤ 4*q)
    (d : q ≤ 5*(7*p+2*(b*q)-n)) (dd : 5*(7*p+2*(b*q)-n) ≤ 4*q) :
    b = -1 := by
  by_cases low : b ≤ -2
  · have h := Int.mul_le_mul_of_nonneg_right low (Int.le_of_lt hq)
    rw [Int.neg_mul] at h
    omega
  · by_cases high : 0 ≤ b
    · have h := Int.mul_nonneg high (Int.le_of_lt hq)
      omega
    · omega

def safe (N a D v : Nat) : Bool :=
  decide (D ≤ N*min (a*v % D) (D-(a*v % D)))

theorem guard5 : [1,3,4,7].all (safe 5 2 5) = true := by decide
theorem guard4 : [1,5,6].all (safe 4 2 7) = true := by decide
theorem child5 : [1,1,2,3].all (safe 4 1 4) = true := by decide


theorem β_two (p q k n : Int) (hq : 0 < q) (a : q ≤ 4*p) (b : 4*p ≤ 3*q)
    (r : q ≤ 4*(2*p-k*q)) (s : 4*(2*p-k*q) ≤ 3*q)
    (c : q ≤ 4*(3*p-n*q)) (d : 4*(3*p-n*q) ≤ 3*q) :
    (n=0 ∧ 4*p=q) ∨ (n=2 ∧ 4*p=3*q) := by
  rcases child_halves p q k hq r s with h|h
  · exact Or.inl (first_child p q n hq a b c d h)
  · have r' : q ≤ 4*(3*(q-p)-(2-n)*q) := by
      rw [Int.sub_mul]
      omega
    have s' : 4*(3*(q-p)-(2-n)*q) ≤ 3*q := by
      rw [Int.sub_mul]
      omega
    have r2 := first_child (q-p) q (2-n) hq (by omega) (by omega) r' s' (by omega)
    omega

theorem pico (p q k n t D b : Int) (hq : 0 < q) (a : q ≤ 4*p) (z : 4*p ≤ 3*q)
    (r : q ≤ 4*(2*p-k*q)) (s : 4*(2*p-k*q) ≤ 3*q)
    (c : q ≤ 4*(3*p-n*q)) (d : 4*(3*p-n*q) ≤ 3*q)
    (hD : 0 < D) (a1 : D ≤ 5*t) (a2 : 5*t ≤ 4*D)
    (b1 : D ≤ 5*(3*t+b*D)) (b2 : 5*(3*t+b*D) ≤ 4*D)
    (c1 : D ≤ 5*(7*t+2*(b*D)-n*D)) (c2 : 5*(7*t+2*(b*D)-n*D) ≤ 4*D) :
    b= -1 := by
  have hn : n*D=0 ∨ n*D=2*D := by
    rcases β_two p q k n hq a z r s c d with h|h
    · rw [h.1,Int.zero_mul]
      exact Or.inl rfl
    · rw [h.1]
      exact Or.inr rfl
  exact only_minus t D b (n*D) hD hn a1 a2 b1 b2 c1 c2

theorem opus : [1,2,3,3,6].all (safe 5 1 4) = true := by decide
theorem anExtra : [1,5,6,7].all (safe 4 1 4) = true := by decide

-- Sharp two-pair filter after clearing denominators.
theorem one_pair_excluded (left right s u hK : Int)
    (sum : left+right=s-hK) (lo : left ≤ u) (hi : right ≤ u)
    (room : hK < s-2*u) : False := by omega

theorem sorted_cost (a b x y lo hi : Int)
    (xl : lo ≤ x) (yl : lo ≤ y) (top : hi ≤ x ∨ hi ≤ y)
    (dx : x ≤ a) (dy : y ≤ b) :
    lo ≤ a ∧ lo ≤ b ∧ (hi ≤ a ∨ hi ≤ b) ∧ lo+hi ≤ a+b := by omega

theorem tag_partition (q h a b : Int) :
    (a-q)+(q+h-b)+(b-a)=h := by omega

theorem new_guard : [1,3,4,7,25].all (safe 6 19 42) = true := by decide

theorem row25 (i j : Int) (sub : i ≤ 8) (zero : 0 ≤ j) :
    4 < 25*(1+j)-i-8 := by omega

end Third
#print axioms Third.small_factor
#print axioms Third.only_two
#print axioms Third.carry_bound
#print axioms Third.minor
#print axioms Third.decomposition
#print axioms Third.tag
#print axioms Third.move
#print axioms Third.support_gap
#print axioms Third.first_child
#print axioms Third.child_halves
#print axioms Third.only_minus
#print axioms Third.guard5
#print axioms Third.guard4
#print axioms Third.child5
#print axioms Third.β_two
#print axioms Third.pico
#print axioms Third.opus
#print axioms Third.anExtra
#print axioms Third.one_pair_excluded
#print axioms Third.sorted_cost
#print axioms Third.tag_partition
#print axioms Third.new_guard
#print axioms Third.row25

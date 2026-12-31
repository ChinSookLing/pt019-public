-- PT-019 G2. Offline Lean 4.16.0 core. Integer statements only.
namespace TwoDirections

-- If A' = m*A + k*V, one returns the same time up to an integer.

theorem multipleLift (v a t b k m : Int) :
    v*t + (m*a+k*v)*b = v*(t+k*b)+a*(m*b) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_assoc, Int.mul_left_comm m a, Int.mul_left_comm k v]
  omega

theorem minorScale (v w a e c g : Int) :
    w*(c*v+g*a)-v*(c*w+g*e)=g*(w*a-v*e) := by
  rw [Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_left_comm w c, Int.mul_left_comm v c,
      Int.mul_comm w v, Int.mul_left_comm w g, Int.mul_left_comm v g]
  omega

theorem gridMove (v a b c g t : Int) :
    v*(g*t-c*b)+(c*v+g*a)*b=g*(v*t+a*b) := by
  rw [Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_assoc,
      Int.mul_left_comm v g, Int.mul_left_comm v c]
  omega

theorem twoAreOne (v a t b : Int) :
    v*t + (v-2*a)*b=v*(t+b)+a*(-2*b) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm a (-2)]
  omega

theorem noCommonShift (i j delta : Int) (hi : 0<i) (hj : 0<j)
    (left : i*delta<0) (right : 0<j*delta) : False := by
  by_cases h : 0 ≤ delta
  · have := Int.mul_nonneg (show 0≤i by omega) h
    omega
  · have := Int.mul_nonpos_of_nonneg_of_nonpos (show 0≤j by omega) (show delta ≤ 0 by omega)
    omega

theorem lock (x y a b c D : Int)
    (u : -D < 3*(x-a*D) ∧ 3*(x-a*D) < D)
    (v : -D < 3*(y-b*D) ∧ 3*(y-b*D) < D)
    (w : -D < 3*(x+y-c*D) ∧ 3*(x+y-c*D) < D) : c=a+b := by
  have hp : 0 < D := by omega
  rcases Int.lt_trichotomy c (a+b) with h|h|h
  · have hm := Int.mul_le_mul_of_nonneg_right (show c+1 ≤ a+b by omega) (show 0 ≤ D by omega)
    rw [Int.add_mul, Int.one_mul, Int.add_mul] at hm
    omega
  · exact h
  · have hm := Int.mul_le_mul_of_nonneg_right (show a+b+1 ≤ c by omega) (show 0 ≤ D by omega)
    rw [Int.add_mul, Int.one_mul, Int.add_mul] at hm
    omega

theorem shortX (a1 a2 a3 a5 a7 a8 a12 : Int)
    (hb : 0 ≤ a12 ∧ a12 ≤ 6)
    (_h1_12 : -26 < 5*(12*a1-1*a12) ∧ 5*(12*a1-1*a12) < 26)
    (_h2_12 : -28 < 5*(12*a2-2*a12) ∧ 5*(12*a2-2*a12) < 28)
    (_h3_12 : -30 < 5*(12*a3-3*a12) ∧ 5*(12*a3-3*a12) < 30)
    (_h5_12 : -34 < 5*(12*a5-5*a12) ∧ 5*(12*a5-5*a12) < 34)
    (_h7_12 : -38 < 5*(12*a7-7*a12) ∧ 5*(12*a7-7*a12) < 38)
    (_h8_12 : -40 < 5*(12*a8-8*a12) ∧ 5*(12*a8-8*a12) < 40)
    (_h1_8 : -18 < 5*(8*a1-1*a8) ∧ 5*(8*a1-1*a8) < 18)
    (_h2_8 : -20 < 5*(8*a2-2*a8) ∧ 5*(8*a2-2*a8) < 20)
    (_h3_8 : -22 < 5*(8*a3-3*a8) ∧ 5*(8*a3-3*a8) < 22)
    (_h5_8 : -26 < 5*(8*a5-5*a8) ∧ 5*(8*a5-5*a8) < 26)
    (_h7_8 : -30 < 5*(8*a7-7*a8) ∧ 5*(8*a7-7*a8) < 30)
    (_h1_7 : -16 < 5*(7*a1-1*a7) ∧ 5*(7*a1-1*a7) < 16)
    (_h2_7 : -18 < 5*(7*a2-2*a7) ∧ 5*(7*a2-2*a7) < 18)
    (_h3_7 : -20 < 5*(7*a3-3*a7) ∧ 5*(7*a3-3*a7) < 20)
    (_h5_7 : -24 < 5*(7*a5-5*a7) ∧ 5*(7*a5-5*a7) < 24)
    (_h1_5 : -12 < 5*(5*a1-1*a5) ∧ 5*(5*a1-1*a5) < 12)
    (_h2_5 : -14 < 5*(5*a2-2*a5) ∧ 5*(5*a2-2*a5) < 14)
    (_h3_5 : -16 < 5*(5*a3-3*a5) ∧ 5*(5*a3-3*a5) < 16)
    (_h1_3 : -8 < 5*(3*a1-1*a3) ∧ 5*(3*a1-1*a3) < 8)
    (_h2_3 : -10 < 5*(3*a2-2*a3) ∧ 5*(3*a2-2*a3) < 10)
    (_h1_2 : -6 < 5*(2*a1-1*a2) ∧ 5*(2*a1-1*a2) < 6) :
    (a1 = 0 ∧ a2 = 0 ∧ a3 = 0 ∧ a5 = 0 ∧ a7 = 0 ∧ a8 = 0 ∧ a12 = 0) ∨
    (a1 = 0 ∧ a2 = 1 ∧ a3 = 1 ∧ a5 = 2 ∧ a7 = 2 ∧ a8 = 3 ∧ a12 = 4) ∨
    (a1 = 0 ∧ a2 = 1 ∧ a3 = 1 ∧ a5 = 2 ∧ a7 = 3 ∧ a8 = 3 ∧ a12 = 5) := by
  have cut : a12=0 ∨ a12=1 ∨ a12=2 ∨ a12=3 ∨ a12=4 ∨ a12=5 ∨ a12=6 := by omega
  rcases cut with h|h|h|h|h|h|h <;> omega

theorem mergeX1 (c d : Int)
    (pos : 0 < (1*c+0*d) ∧ 0 < (2*c+1*d) ∧ 0 < (3*c+1*d) ∧ 0 < (5*c+2*d) ∧ 0 < (7*c+2*d) ∧ 0 < (8*c+3*d) ∧ 0 < (12*c+4*d))
    (dup : (1*c+0*d) = (2*c+1*d) ∨
        (1*c+0*d) = (3*c+1*d) ∨
        (1*c+0*d) = (5*c+2*d) ∨
        (1*c+0*d) = (7*c+2*d) ∨
        (1*c+0*d) = (8*c+3*d) ∨
        (1*c+0*d) = (12*c+4*d) ∨
        (2*c+1*d) = (3*c+1*d) ∨
        (2*c+1*d) = (5*c+2*d) ∨
        (2*c+1*d) = (7*c+2*d) ∨
        (2*c+1*d) = (8*c+3*d) ∨
        (2*c+1*d) = (12*c+4*d) ∨
        (3*c+1*d) = (5*c+2*d) ∨
        (3*c+1*d) = (7*c+2*d) ∨
        (3*c+1*d) = (8*c+3*d) ∨
        (3*c+1*d) = (12*c+4*d) ∨
        (5*c+2*d) = (7*c+2*d) ∨
        (5*c+2*d) = (8*c+3*d) ∨
        (5*c+2*d) = (12*c+4*d) ∨
        (7*c+2*d) = (8*c+3*d) ∨
        (7*c+2*d) = (12*c+4*d) ∨
        (8*c+3*d) = (12*c+4*d)) :
    -1*c = 1*d := by omega

theorem blockX1_1 (b : Int) (h0 : -7 ≤ (24)*b) (h1 : 1 ≤ (-24)*b) : False := by omega

theorem blockX1_2 (b : Int) (h0 : -12 ≤ (32)*b) (h1 : 3 ≤ (-32)*b) : False := by omega

theorem blockX1_3 (b : Int) (h0 : -23 ≤ (24)*b) (h1 : 1 ≤ (-32)*b) : False := by omega

theorem blockX1_4 (b : Int) (h0 : -5 ≤ (8)*b) (h1 : 2 ≤ (-8)*b) : False := by omega

theorem blockX1_5 (b : Int) (h0 : -6 ≤ (8)*b) (h1 : 3 ≤ (-8)*b) : False := by omega

theorem blockX1_6 (b : Int) (h0 : -31 ≤ (32)*b) (h1 : 1 ≤ (-24)*b) : False := by omega

theorem blockX1_7 (b : Int) (h0 : -29 ≤ (32)*b) (h1 : 20 ≤ (-32)*b) : False := by omega

theorem blockX1_8 (b : Int) (h0 : -23 ≤ (24)*b) (h1 : 17 ≤ (-24)*b) : False := by omega

theorem mergeX2 (c d : Int)
    (pos : 0 < (1*c+0*d) ∧ 0 < (2*c+1*d) ∧ 0 < (3*c+1*d) ∧ 0 < (5*c+2*d) ∧ 0 < (7*c+3*d) ∧ 0 < (8*c+3*d) ∧ 0 < (12*c+5*d))
    (dup : (1*c+0*d) = (2*c+1*d) ∨
        (1*c+0*d) = (3*c+1*d) ∨
        (1*c+0*d) = (5*c+2*d) ∨
        (1*c+0*d) = (7*c+3*d) ∨
        (1*c+0*d) = (8*c+3*d) ∨
        (1*c+0*d) = (12*c+5*d) ∨
        (2*c+1*d) = (3*c+1*d) ∨
        (2*c+1*d) = (5*c+2*d) ∨
        (2*c+1*d) = (7*c+3*d) ∨
        (2*c+1*d) = (8*c+3*d) ∨
        (2*c+1*d) = (12*c+5*d) ∨
        (3*c+1*d) = (5*c+2*d) ∨
        (3*c+1*d) = (7*c+3*d) ∨
        (3*c+1*d) = (8*c+3*d) ∨
        (3*c+1*d) = (12*c+5*d) ∨
        (5*c+2*d) = (7*c+3*d) ∨
        (5*c+2*d) = (8*c+3*d) ∨
        (5*c+2*d) = (12*c+5*d) ∨
        (7*c+3*d) = (8*c+3*d) ∨
        (7*c+3*d) = (12*c+5*d) ∨
        (8*c+3*d) = (12*c+5*d)) :
    -1*c = 1*d := by omega

theorem blockX2_1 (b : Int) (h0 : -12 ≤ (32)*b) (h1 : 1 ≤ (-24)*b) : False := by omega

theorem blockX2_2 (b : Int) (h0 : -23 ≤ (24)*b) (h1 : 10 ≤ (-16)*b) : False := by omega

theorem shortY (a2 a5 a7 a12 a17 a19 : Int)
    (hb : 0 ≤ a19 ∧ a19 ≤ 9)
    (_h2_19 : -21 < 3*(19*a2-2*a19) ∧ 3*(19*a2-2*a19) < 21)
    (_h5_19 : -24 < 3*(19*a5-5*a19) ∧ 3*(19*a5-5*a19) < 24)
    (_h7_19 : -26 < 3*(19*a7-7*a19) ∧ 3*(19*a7-7*a19) < 26)
    (_h12_19 : -31 < 3*(19*a12-12*a19) ∧ 3*(19*a12-12*a19) < 31)
    (_h17_19 : -36 < 3*(19*a17-17*a19) ∧ 3*(19*a17-17*a19) < 36)
    (_h2_17 : -19 < 3*(17*a2-2*a17) ∧ 3*(17*a2-2*a17) < 19)
    (_h5_17 : -22 < 3*(17*a5-5*a17) ∧ 3*(17*a5-5*a17) < 22)
    (_h7_17 : -24 < 3*(17*a7-7*a17) ∧ 3*(17*a7-7*a17) < 24)
    (_h12_17 : -29 < 3*(17*a12-12*a17) ∧ 3*(17*a12-12*a17) < 29)
    (_h2_12 : -14 < 3*(12*a2-2*a12) ∧ 3*(12*a2-2*a12) < 14)
    (_h5_12 : -17 < 3*(12*a5-5*a12) ∧ 3*(12*a5-5*a12) < 17)
    (_h7_12 : -19 < 3*(12*a7-7*a12) ∧ 3*(12*a7-7*a12) < 19)
    (_h2_7 : -9 < 3*(7*a2-2*a7) ∧ 3*(7*a2-2*a7) < 9)
    (_h5_7 : -12 < 3*(7*a5-5*a7) ∧ 3*(7*a5-5*a7) < 12)
    (_h2_5 : -7 < 3*(5*a2-2*a5) ∧ 3*(5*a2-2*a5) < 7) :
    (a2 = 0 ∧ a5 = 0 ∧ a7 = 0 ∧ a12 = 0 ∧ a17 = 0 ∧ a19 = 0) ∨
    (a2 = 1 ∧ a5 = 2 ∧ a7 = 3 ∧ a12 = 5 ∧ a17 = 7 ∧ a19 = 8) ∨
    (a2 = 0 ∧ a5 = 1 ∧ a7 = 1 ∧ a12 = 2 ∧ a17 = 3 ∧ a19 = 3) := by
  have cut : a19=0 ∨ a19=1 ∨ a19=2 ∨ a19=3 ∨ a19=4 ∨ a19=5 ∨ a19=6 ∨ a19=7 ∨ a19=8 ∨ a19=9 := by omega
  rcases cut with h|h|h|h|h|h|h|h|h|h <;> omega

theorem mergeY1 (c d : Int)
    (pos : 0 < (2*c+1*d) ∧ 0 < (5*c+2*d) ∧ 0 < (7*c+3*d) ∧ 0 < (12*c+5*d) ∧ 0 < (17*c+7*d) ∧ 0 < (19*c+8*d))
    (dup : (2*c+1*d) = (5*c+2*d) ∨
        (2*c+1*d) = (7*c+3*d) ∨
        (2*c+1*d) = (12*c+5*d) ∨
        (2*c+1*d) = (17*c+7*d) ∨
        (2*c+1*d) = (19*c+8*d) ∨
        (5*c+2*d) = (7*c+3*d) ∨
        (5*c+2*d) = (12*c+5*d) ∨
        (5*c+2*d) = (17*c+7*d) ∨
        (5*c+2*d) = (19*c+8*d) ∨
        (7*c+3*d) = (12*c+5*d) ∨
        (7*c+3*d) = (17*c+7*d) ∨
        (7*c+3*d) = (19*c+8*d) ∨
        (12*c+5*d) = (17*c+7*d) ∨
        (12*c+5*d) = (19*c+8*d) ∨
        (17*c+7*d) = (19*c+8*d)) :
    3*c = -1*d := by omega

theorem blockY1_1 (b : Int) (h0 : 7 ≤ (21)*b) (h1 : -11 ≤ (-14)*b) : False := by omega

theorem blockY1_2 (b : Int) (h0 : 31 ≤ (14)*b) (h1 : -56 ≤ (-21)*b) : False := by omega

theorem mergeY2 (c d : Int)
    (pos : 0 < (2*c+0*d) ∧ 0 < (5*c+1*d) ∧ 0 < (7*c+1*d) ∧ 0 < (12*c+2*d) ∧ 0 < (17*c+3*d) ∧ 0 < (19*c+3*d))
    (dup : (2*c+0*d) = (5*c+1*d) ∨
        (2*c+0*d) = (7*c+1*d) ∨
        (2*c+0*d) = (12*c+2*d) ∨
        (2*c+0*d) = (17*c+3*d) ∨
        (2*c+0*d) = (19*c+3*d) ∨
        (5*c+1*d) = (7*c+1*d) ∨
        (5*c+1*d) = (12*c+2*d) ∨
        (5*c+1*d) = (17*c+3*d) ∨
        (5*c+1*d) = (19*c+3*d) ∨
        (7*c+1*d) = (12*c+2*d) ∨
        (7*c+1*d) = (17*c+3*d) ∨
        (7*c+1*d) = (19*c+3*d) ∨
        (12*c+2*d) = (17*c+3*d) ∨
        (12*c+2*d) = (19*c+3*d) ∨
        (17*c+3*d) = (19*c+3*d)) :
    -3*c = 1*d := by omega

theorem blockY2_1 (b : Int) (h0 : -11 ≤ (28)*b) (h1 : 7 ≤ (-42)*b) : False := by omega

theorem blockY2_2 (b : Int) (h0 : -56 ≤ (42)*b) (h1 : 31 ≤ (-28)*b) : False := by omega

theorem blockY2_3 (b : Int) (h0 : -53 ≤ (28)*b) (h1 : 70 ≤ (-42)*b) : False := by omega

theorem blockY2_4 (b : Int) (h0 : -119 ≤ (42)*b) (h1 : 73 ≤ (-28)*b) : False := by omega

#print axioms multipleLift
#print axioms minorScale
#print axioms gridMove
#print axioms twoAreOne
#print axioms noCommonShift
#print axioms lock
#print axioms shortX
#print axioms mergeX1
#print axioms blockX1_1
#print axioms blockX1_2
#print axioms blockX1_3
#print axioms blockX1_4
#print axioms blockX1_5
#print axioms blockX1_6
#print axioms blockX1_7
#print axioms blockX1_8
#print axioms mergeX2
#print axioms blockX2_1
#print axioms blockX2_2
#print axioms shortY
#print axioms mergeY1
#print axioms blockY1_1
#print axioms blockY1_2
#print axioms mergeY2
#print axioms blockY2_1
#print axioms blockY2_2
#print axioms blockY2_3
#print axioms blockY2_4
end TwoDirections

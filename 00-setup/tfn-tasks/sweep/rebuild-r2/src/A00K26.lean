import Std

/- PT-019 KEY-26 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K26
set_option autoImplicit false

-- Edges carry an integer vector. p is a vector representative at each vertex.
-- Reverse edges use the negative label. The walk need not be simple.
variable {V I : Type}

def corrected (p : V → I → Int) (e : V → V → I → Int)
    (x y : V) (i : I) : Int := p x i + e x y i - p y i

def accumulation (e : V → V → I → Int) (x : V) (ys : List V) (i : I) : Int :=
  match ys with
  | [] => 0
  | y :: zs => e x y i + accumulation e y zs i

def finish (x : V) (ys : List V) : V :=
  match ys with
  | [] => x
  | y :: zs => finish y zs

theorem telescope (p : V → I → Int) (e : V → V → I → Int)
    (ys : List V) (x : V) (i : I) :
    accumulation (corrected p e) x ys i =
      p x i + accumulation e x ys i - p (finish x ys) i := by
  induction ys generalizing x with
  | nil => simp [accumulation, finish]
  | cons y zs ih =>
    simp only [accumulation, finish]
    rw [ih y]
    unfold corrected
    omega

theorem closed_sum (p : V → I → Int) (e : V → V → I → Int)
    (ys : List V) (x : V) (h : finish x ys = x) :
    accumulation (corrected p e) x ys = accumulation e x ys := by
  funext i
  rw [telescope, h]
  omega

theorem edge_bound (L a b step : Int)
    (ha : -L ≤ a ∧ a ≤ L) (hb : -L ≤ b ∧ b ≤ L)
    (hs : -1 ≤ step ∧ step ≤ 1) :
    -(2*L+1) ≤ a+step-b ∧ a+step-b ≤ 2*L+1 := by omega

theorem unique_last (M u x y : Int) (h : 0 < M)
    (hx : u + M*x = 0) (hy : u + M*y = 0) : x = y := by
  by_cases p : x < y
  · have t := Int.mul_lt_mul_of_pos_left p h
    omega
  by_cases q : y < x
  · have t := Int.mul_lt_mul_of_pos_left q h
    omega
  omega

#print axioms telescope
#print axioms closed_sum
#print axioms edge_bound
#print axioms unique_last
end A00K26

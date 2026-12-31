import Std

namespace A00K50

def price (a : Int) := a*(a-1)
def P (a k : Int) := (2-k)*((k-a)*(k-a-1))
def second (k : Int) := k*(k-1)
def third (k : Int) := second k*(k-2)

theorem consecutive (z : Int) : 0≤z*(z-1) := by
  by_cases h : z≤0
  · have e := Int.mul_nonneg (show 0≤ -z by omega) (show 0≤ -(z-1) by omega)
    rw [Int.neg_mul,Int.mul_neg,Int.neg_neg] at e
    exact e
  · exact Int.mul_nonneg (by omega) (by omega)

theorem nonpositive {k : Int} (h : 2≤k) (a : Int) : P a k≤0 := by
  have e := Int.mul_le_mul_of_nonneg_right (show 2-k≤0 by omega) (consecutive (k-a))
  rw [Int.zero_mul] at e;exact e

theorem unit_price (a : Int) : P a 1=price a := by
  unfold P price
  rw [show 2-(1:Int)=1 by decide,Int.one_mul,show 1-a-1= -a by omega,
      show 1-a= -(a-1) by omega,Int.neg_mul,Int.mul_neg,Int.neg_neg,Int.mul_comm]

theorem expand_sq (a k : Int) :
    (k-a)*(k-a-1)=second k-2*(a*k)+a*(a+1) := by
  unfold second
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_add,Int.mul_one]
  rw [Int.mul_comm k a];omega

theorem expand (a k : Int) : P a k=
    a*(a+1)*(2-k)+2*a*(second k-k)-third k := by
  unfold P third
  rw [expand_sq,Int.mul_add,Int.mul_sub,Int.mul_comm (2-k) (second k),
    Int.mul_comm (2-k) (a*(a+1)),Int.mul_left_comm (2-k) 2,
    Int.mul_left_comm (2-k) a k,Int.mul_assoc 2 a (second k-k)]
  rw [show 2-k= -(k-2) by omega,Int.mul_neg,Int.neg_mul]
  have h : (k-2)*k=second k-k := by
    unfold second
    rw [Int.sub_mul,Int.mul_sub,Int.mul_one];omega
  rw [h,Int.mul_neg];omega

structure Cell where
  mass : Int
  k : Int
  charge : Int
  extra : Int

def total (T : List Cell) (f : Cell → Int) := (T.map (fun z => z.mass*f z)).sum
def length (T : List Cell) := total T (fun _ => 1)
def first (T : List Cell) := total T Cell.k
def two (T : List Cell) := total T (fun x => second x.k)
def three (T : List Cell) := total T (fun x => third x.k)
def balanced (T : List Cell) := first T=2*length T
def credit (T : List Cell) := total T Cell.extra
def capacity (T : List Cell) := total T Cell.charge
def witness (x : Cell) := x.k=0 ∨ (x.k=1 ∧ x.charge=0)

theorem total_sub (T : List Cell) (f g : Cell → Int) :
    total T (fun x => f x-g x)=total T f-total T g := by
  unfold total
  induction T with
  | nil => simp
  | cons x T ih =>
    simp only [List.map_cons,List.sum_cons,Int.mul_sub] at ih ⊢
    omega

theorem total_add (T : List Cell) (f g : Cell → Int) :
    total T (fun x => f x+g x)=total T f+total T g := by
  unfold total
  induction T with
  | nil => simp
  | cons x T ih =>
    simp only [List.map_cons,List.sum_cons,Int.mul_add] at ih ⊢
    omega

theorem total_scale (T : List Cell) (a : Int) (f : Cell → Int) :
    total T (fun x => a*f x)=a*total T f := by
  unfold total
  induction T with
  | nil => simp
  | cons x T ih =>
    simp only [List.map_cons,List.sum_cons]
    rw [Int.mul_add a, Int.mul_left_comm x.mass a,ih]

theorem total_mono (T : List Cell) (f g : Cell → Int)
    (non : ∀ x ∈ T, 0≤x.mass) (le : ∀ x ∈ T, f x ≤ g x) :
    total T f≤total T g := by
  unfold total
  induction T with
  | nil => simp
  | cons x T ih =>
    simp only [List.map_cons,List.sum_cons]
    exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left (le x (by simp)) (non x (by simp)))
      (ih (fun v hv => non v (List.mem_cons_of_mem _ hv)) (fun v hv => le v (List.mem_cons_of_mem _ hv)))

theorem cancellation (T : List Cell) (a : Int) (bal : balanced T) :
    total T (fun x => P a x.k)=2*a*(two T-2*length T)-three T := by
  have c : total T (fun _ => 2)=2*length T := by
    unfold length
    rw [← total_scale];simp
  simp only [expand]
  rw [total_sub,total_add,total_scale,total_scale,total_sub,total_sub,c]
  unfold balanced first at bal
  rw [bal,Int.sub_self,Int.mul_zero,Int.zero_add]
  rfl

theorem weighted_exit {T : List Cell} {a : Int} (bal : balanced T)
    (non : ∀ x ∈ T, 0≤x.mass)
    (loc : ∀ x ∈ T, ¬witness x → P a x.k+x.extra ≤ price a*x.charge)
    (strict : price a*capacity T < 2*a*(two T-2*length T)-three T+credit T) :
    ∃ x ∈ T, witness x := by
  apply Classical.byContradiction
  intro h
  have b := total_mono T (fun x => P a x.k+x.extra) (fun x => price a*x.charge)
    non (fun x hx => loc x hx (fun e => h ⟨x,hx,e⟩))
  rw [total_add,total_scale,cancellation T a bal] at b
  unfold capacity credit at strict; omega

theorem raw_point {x : Cell} (a : Int) (nk : 0≤x.k) (nc : 0≤x.charge)
    (z : x.extra=0) (nohit : ¬witness x) : P a x.k+x.extra ≤ price a*x.charge := by
  unfold witness at nohit
  rw [z,Int.add_zero]
  by_cases s : x.k=1
  · rw [s,unit_price]
    have d := Int.mul_le_mul_of_nonneg_left (show 1≤x.charge by omega) (consecutive a)
    rw [Int.mul_one] at d;exact d
  · exact Int.le_trans (nonpositive (by omega) a) (Int.mul_nonneg (consecutive a) nc)

theorem raw_exit {T : List Cell} {a : Int} (bal : balanced T)
    (spec : ∀ x ∈ T, 0≤x.mass ∧ 0≤x.k ∧ 0≤x.charge ∧ x.extra=0)
    (strict : price a*capacity T < 2*a*(two T-2*length T)-three T+credit T) :
    ∃ x ∈ T, witness x :=
  weighted_exit bal (fun x hx => (spec x hx).1)
    (fun x hx => raw_point a (spec x hx).2.1 (spec x hx).2.2.1 (spec x hx).2.2.2) strict

theorem count_law (n : Int) (period : Int) (unit : Int)
    (h : n*unit=period) : n*(2*unit)=2*period := by
  rw [Int.mul_left_comm,h]


/-- A rational moment obstruction, in units of 1/2102100. -/
theorem dual_moments :
    let u : Int := 624677
    let v : Int := 1291640
    let w : Int := 118455
    let z : Int := 67328
    u+v+w+z=2102100 ∧ u+2*v+5*w+6*z=2*2102100 ∧
    v+10*w+15*z=10*348611 ∧ 10*w+20*z=10*253111 ∧
    u*14014 < 4171*2102100 := by decide

theorem dual_cap {p1 p2 p5 p6 scale : Int}
    (u : p1 ≤ scale) (v : p2 ≤ 0) (w : p5 ≤ 0) (z : p6 ≤ 0) :
    624677*p1+1291640*p2+118455*p5+67328*p6 ≤ 624677*scale := by omega

#print axioms consecutive
#print axioms nonpositive
#print axioms unit_price
#print axioms expand_sq
#print axioms expand
#print axioms total_sub
#print axioms total_add
#print axioms total_scale
#print axioms total_mono
#print axioms cancellation
#print axioms weighted_exit
#print axioms raw_point
#print axioms raw_exit
#print axioms count_law
#print axioms dual_moments
#print axioms dual_cap

end A00K50

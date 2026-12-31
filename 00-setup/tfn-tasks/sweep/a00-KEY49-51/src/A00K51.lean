import Std

namespace A00K51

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

theorem raw_point {x : Cell} (a : Int) (nk : 0≤x.k) (nc : 0≤x.charge)
    (z : x.extra=0) (nohit : ¬witness x) : P a x.k+x.extra ≤ price a*x.charge := by
  unfold witness at nohit
  rw [z,Int.add_zero]
  by_cases s : x.k=1
  · rw [s,unit_price]
    have d := Int.mul_le_mul_of_nonneg_left (show 1≤x.charge by omega) (consecutive a)
    rw [Int.mul_one] at d;exact d
  · exact Int.le_trans (nonpositive (by omega) a) (Int.mul_nonneg (consecutive a) nc)


def Hcredit (a h : Int) := if a+2≤h then (h-2)*((h-a)*(h-a-1)) else 0

theorem gain_le {a h k : Int} (a2 : 2≤a) (hk : h≤k) (k2 : 2≤k) :
    P a k + Hcredit a h ≤ 0 := by
  unfold Hcredit
  split
  next valid =>
    have d := Int.mul_le_mul_of_nonneg_right
      (show h-a≤k-a by omega) (show 0≤h-a-1 by omega)
    have e := Int.mul_le_mul_of_nonneg_left
      (show h-a-1≤k-a-1 by omega) (show 0≤k-a by omega)
    have f := Int.mul_le_mul_of_nonneg_left (Int.le_trans d e) (show 0≤h-2 by omega)
    have g := Int.mul_le_mul_of_nonneg_right (show h-2≤k-2 by omega) (consecutive (k-a))
    unfold P
    rw [show 2-k= -(k-2) by omega,Int.neg_mul]
    omega
  next => rw [Int.add_zero];exact nonpositive k2 a

theorem boosted_point {x : Cell} {a h : Int} (a2 : 2≤a) (nk : 0≤x.k) (nc : 0≤x.charge)
    (hk : h≤x.k) (eq : x.extra=Hcredit a h) (nohit : ¬witness x) :
    P a x.k+x.extra ≤ price a*x.charge := by
  by_cases j : 2≤x.k
  · rw [eq]
    exact Int.le_trans (gain_le a2 hk j) (Int.mul_nonneg (consecutive a) nc)
  · apply raw_point a nk nc _ nohit
    rw [eq,Hcredit,if_neg (by omega)]

theorem adjusted (T : List Cell) (a : Int) :
    total T (fun x => P a x.k) =
    2*a*(two T-2*length T)-three T + a*(a+3)*(2*length T-first T) := by
  have c : total T (fun _ => 2)=2*length T := by
    unfold length
    rw [← total_scale];simp
  simp only [expand]
  rw [total_sub,total_add,total_scale,total_scale,total_sub,total_sub,c]
  have s : a*(a+3)=a*(a+1)+2*a := by
    rw [Int.mul_add,Int.mul_add,Int.mul_one,Int.mul_comm a 3];omega
  unfold two three first
  rw [s,Int.add_mul,Int.mul_sub (2*a),Int.mul_sub (2*a),Int.mul_sub (2*a)];omega

theorem boosted_exit {T : List Cell} {a : Int} (a2 : 2≤a)
    (spec : ∀ x ∈ T, 0≤x.mass ∧ 0≤x.k ∧ 0≤x.charge ∧
      ∃ h, h≤x.k ∧ x.extra=Hcredit a h)
    (strict : price a*capacity T <
      2*a*(two T-2*length T)-three T+a*(a+3)*(2*length T-first T)+credit T) :
    ∃ x ∈ T, witness x := by
  apply Classical.byContradiction
  intro contra
  have step : ∀ x ∈ T, P a x.k+x.extra ≤ price a*x.charge := by
    intro x hx
    obtain ⟨_,nk,nc,h,hk,eq⟩ := spec x hx
    exact boosted_point a2 nk nc hk eq (fun e => contra ⟨x,hx,e⟩)
  have b := total_mono T (fun x => P a x.k+x.extra) (fun x => price a*x.charge)
    (fun x hx => (spec x hx).1) step
  rw [total_add,total_scale,adjusted T a] at b
  unfold capacity credit at strict;omega

theorem one_charge {k m : Int} (one : k=1) (hit : 1≤m) (inj : m≤k) :
    m=1 := by omega

theorem exact_three {k : Int} (nk : 0≤k) :
    P 3 k + Hcredit 3 k = if k=0 then 24 else if k=1 then 6 else 0 := by
  by_cases h : 5≤k
  · unfold P Hcredit
    rw [if_pos (by omega),if_neg (show ¬k=0 by omega),if_neg (show ¬k=1 by omega),
      show 2-k= -(k-2) by omega,Int.neg_mul]
    omega
  · have r : k=0 ∨ k=1 ∨ k=2 ∨ k=3 ∨ k=4 := by omega
    rcases r with r|r|r|r|r <;> subst k <;> decide

theorem tail_exact {k h n M : Int} (nk : 0≤k) (hk : h≤k)
    (bound : 4*M≤5*n) (nn : 0≤n) (fan : h<k → 5≤k → n*k<4*M) :
    P 3 k + Hcredit 3 h = if k=0 then 24 else if k=1 then 6 else 0 := by
  by_cases eq : h=k
  · subst h;exact exact_three nk
  · have lt : k<5 := by
      apply Classical.byContradiction
      intro z
      have e := Int.mul_le_mul_of_nonneg_left (show 5≤k by omega) nn
      have f := fan (by omega) (by omega)
      rw [Int.mul_comm n 5] at e
      omega
    have g := exact_three nk
    rw [Hcredit,if_neg (by omega)] at g
    rw [Hcredit,if_neg (by omega)];exact g

def stress : List Nat :=
  [1,121,241,361,481,601,721,841,961,1081,1201,1321,1441,1561,1681,1801,
    2106,2112,2520,2550,2622,2752]

theorem small_denoms :
    ((List.range 47).all fun i => stress.any fun v => v%(i+2)==0) = true := by decide
theorem at_three :
    stress.length=22 ∧
    (stress.all fun v => decide (3 ≤ (3*v)%49 ∧ (3*v)%49 ≤ 46)) = true := by decide


def denom (r : Int) := r*(r+1)
def fine (r : Int) (x : Cell) :=
  x.charge*((x.k-1-r)*(x.k-1-r-1))

theorem positive_denom (r : Int) : 0 ≤ denom r := by
  unfold denom
  rw [Int.mul_comm]
  have e := consecutive (r+1)
  rw [show r+1-1=r by omega] at e
  exact e

theorem fine_expansion (y r : Int) :
    (y-r)*(y-r-1)=denom r-2*r*y+y*(y-1) := by
  rw [expand_sq,Int.mul_assoc]
  unfold denom second;omega

theorem fine_point {x : Cell} {a h : Int} (r : Int) (a2 : 2≤a)
    (nk : 0≤x.k) (nc : 0≤x.charge) (hk : h≤x.k) (eq : x.extra=Hcredit a h)
    (nohit : ¬witness x) :
    denom r*(P a x.k+x.extra) ≤ price a*fine r x := by
  have z := positive_denom r
  by_cases u : x.k=1
  · have le := Int.mul_le_mul_of_nonneg_left (boosted_point a2 nk nc hk eq nohit) z
    have f : fine r x=denom r*x.charge := by
      unfold fine
      rw [u,Int.sub_self,fine_expansion,Int.mul_zero,Int.zero_mul,Int.sub_zero,Int.add_zero,Int.mul_comm]
    rw [f,Int.mul_left_comm (price a)]
    exact le
  · have g := Int.mul_le_mul_of_nonneg_left
      (gain_le a2 hk (show 2≤x.k by unfold witness at nohit;omega)) z
    rw [Int.mul_zero,← eq] at g
    exact Int.le_trans g (Int.mul_nonneg (consecutive a)
      (Int.mul_nonneg nc (consecutive (x.k-1-r))))

theorem fine_exit {T : List Cell} {a r : Int} (a2 : 2≤a)
    (spec : ∀ x ∈ T, 0≤x.mass ∧ 0≤x.k ∧ 0≤x.charge ∧
      ∃ h, h≤x.k ∧ x.extra=Hcredit a h)
    (strict : price a*total T (fine r) <
      denom r*(2*a*(two T-2*length T)-three T+a*(a+3)*(2*length T-first T)+credit T)) :
    ∃ x ∈ T, witness x := by
  apply Classical.byContradiction
  intro contra
  have step : ∀ x ∈ T, denom r*(P a x.k+x.extra) ≤ price a*fine r x := by
    intro x hx
    obtain ⟨_,nk,nc,h,hk,eq⟩ := spec x hx
    exact fine_point r a2 nk nc hk eq (fun e => contra ⟨x,hx,e⟩)
  have b := total_mono T (fun x => denom r*(P a x.k+x.extra))
    (fun x => price a*fine r x) (fun x hx => (spec x hx).1) step
  rw [total_scale,total_scale,total_add,adjusted T a] at b
  unfold credit at strict;omega


def progression : List Nat := (List.range 84).map fun i => 120*i+1

theorem progression_half :
    progression.length=84 ∧
      (progression.all fun v => decide (v%2=1 ∧ 84*(v%2)≥2 ∧ 84*(2-v%2)≥2)) = true :=
  by decide

/-- The comparisons are against a common period D. Values for a=10 and
    r=2 are divided by 90*D and 3*D respectively. -/
theorem strict_gap {D low cap : Int} (hd : 0<D)
    (l : 100000*low<19877*90*D) (c : 20669*3*D<100000*cap) :
    low<30*cap ∧ 792*(90*D)<100000*(30*cap-low) := by omega

#print axioms consecutive
#print axioms nonpositive
#print axioms unit_price
#print axioms expand_sq
#print axioms expand
#print axioms total_sub
#print axioms total_add
#print axioms total_scale
#print axioms total_mono
#print axioms raw_point
#print axioms gain_le
#print axioms boosted_point
#print axioms adjusted
#print axioms boosted_exit
#print axioms one_charge
#print axioms exact_three
#print axioms tail_exact
#print axioms small_denoms
#print axioms at_three
#print axioms positive_denom
#print axioms fine_expansion
#print axioms fine_point
#print axioms fine_exit
#print axioms progression_half
#print axioms strict_gap

end A00K51

import Std
namespace A00K35

/-- On layer A/D a blocker has integer centre z/x to this precision.
    d = q / gcd(w,q). The inequalities are strict. -/
def Near (N D d x A z : Int) : Prop :=
  -(d*D) < N*(x*A-z*D) ∧ N*(x*A-z*D) < d*D

theorem scale (K e b : Int) (hk : 0 < K) (he : -b < e ∧ e < b) :
    -(K*b) < K*e ∧ K*e < K*b := by
  have a := Int.mul_lt_mul_of_pos_left he.1 hk
  rw [Int.mul_neg] at a
  exact ⟨a, Int.mul_lt_mul_of_pos_left he.2 hk⟩

theorem narrow (B z : Int) (hb : 0 < B) (l : -B < z*B) (r : z*B < B) : z = 0 := by
  by_cases a : z < 0
  · have e : z*B ≤ -1*B := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    rw [Int.neg_mul,Int.one_mul] at e
    omega
  · by_cases b : z = 0
    · exact b
    · have e : 1*B ≤ z*B := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
      rw [Int.one_mul] at e
      omega

/-- h*x=k*y. t is the ratio of the layers. Only linear strict inequalities
    and a nonzero integer gap are used after clearing denominators. -/
theorem lock (N D d e x y A z w h k t : Int)
    (hn : 0 < N) (hd : 0 < D) (hh : 0 < h) (hk : 0 < k) (ht : 0 < t)
    (matchxy : h*x = k*y) (width : h*t*d + k*e ≤ N)
    (i : Near N D d x A z) (j : Near N D e y (t*A) w) :
    h*t*z = k*w := by
  have l := scale _ _ _ (Int.mul_pos hh ht) i
  have r := scale _ _ _ hk j
  have b := Int.mul_le_mul_of_nonneg_right width (show 0 ≤ D by omega)
  rw [Int.add_mul,Int.mul_assoc (h*t) d D,Int.mul_assoc k e D] at b
  have alg : (k*w-h*t*z)*(N*D) =
      h*t*(N*(x*A-z*D)) - k*(N*(y*(t*A)-w*D)) := by
    have c : h*t*(N*(x*A)) = k*(N*(y*(t*A))) := by
      calc
        _ = h*x*(t*N*A) := by ac_rfl
        _ = k*y*(t*N*A) := by rw [matchxy]
        _ = _ := by ac_rfl
    have ca : h*t*(N*(z*D)) = h*t*z*(N*D) := by ac_rfl
    have cb : k*(N*(w*D)) = k*w*(N*D) := by ac_rfl
    simp only [Int.mul_sub, Int.sub_mul, c, ca, cb]
    omega
  have m := narrow (N*D) (k*w-h*t*z) (Int.mul_pos hn hd)
    (by rw [alg]; omega) (by rw [alg]; omega)
  omega

/-- A Bezout inverse suffices, with no primality axiom. -/
theorem cancel (d x a b z p : Int) (inv : a*x = 1+d*b) (eq : x*z=d*p) :
    ∃ m : Int, z=d*m := by
  refine ⟨a*p-b*z, ?_⟩
  have t := congrArg (fun u => u*z) inv
  change a*x*z = (1+d*b)*z at t
  rw [Int.mul_assoc,eq,Int.add_mul,Int.one_mul] at t
  have e : a*(d*p) = d*(a*p) := by ac_rfl
  rw [e,Int.mul_assoc d b z] at t
  rw [Int.mul_sub]
  omega

/-- If the earlier reduced speed is a unit, two locked rows cannot
    block two different admissible layers. -/
theorem layers (d h k t z w a b v : Int)
    (eq : h*t*z = k*w) (hit : t=d*v) (inv : a*k=1+d*b)
    (forbid : ¬ ∃ m : Int, w=d*m) : False := by
  apply forbid
  apply cancel d k a b w (h*v*z) inv
  rw [← eq, hit]
  ac_rfl

/-- A single centre z0/x0. A label j0 that clears this centre mod d
    cannot have either neighbor blocked by a row in this class, when
    y*x0 has an inverse mod d. Here eps is the signed step, ±1. -/
theorem neighbor (d x0 z0 y z j0 eps a b l : Int)
    (centre : x0*z=y*z0) (anchor : z0+x0*j0=d*l)
    (inv : a*(y*x0)=1+d*b) (step : ¬ ∃ m : Int, eps=d*m) :
    ¬ ∃ m : Int, z+y*(j0+eps)=d*m := by
  intro blocked
  obtain ⟨m,hm⟩ := blocked
  apply step
  apply cancel d (y*x0) a b eps (x0*m-y*l) inv
  have e : x0*(z+y*(j0+eps))=x0*(d*m) := by rw [hm]
  have f : y*(z0+x0*j0)=y*(d*l) := by rw [anchor]
  have t : x0*(y*j0) = y*(x0*j0) := by ac_rfl
  have v : x0*(y*eps) = y*x0*eps := by ac_rfl
  have c : x0*(d*m) = d*(x0*m) := by ac_rfl
  have k : y*(d*l) = d*(y*l) := by ac_rfl
  simp only [Int.mul_add, centre, t, v, c] at e
  rw [Int.mul_add,k] at f
  rw [Int.mul_sub]
  omega

#print axioms scale
#print axioms narrow
#print axioms lock
#print axioms cancel
#print axioms layers
#print axioms neighbor

def UnitAt (q x : Int) : Prop := ∃ a b : Int, a*x = 1+q*b

theorem product_unit (q d x y : Int)
    (div : ∃ p : Int, q=d*p) (ux : UnitAt q x) (uy : UnitAt q y) :
    UnitAt d (y*x) := by
  obtain ⟨p,hp⟩ := div
  obtain ⟨a,b,ha⟩ := ux
  obtain ⟨c,f,hc⟩ := uy
  refine ⟨a*c,p*(b + a*x*f),?_⟩
  calc
    _ = a*x*(c*y) := by ac_rfl
    _ = a*x + a*x*(q*f) := by rw [hc,Int.mul_add,Int.mul_one]
    _ = a*x + q*(a*x*f) := by rw [show a*x*(q*f)=q*(a*x*f) by ac_rfl]
    _ = 1+q*(b+a*x*f) := by rw [Int.mul_add q, ← Int.add_assoc,ha]
    _ = _ := by rw [hp,Int.mul_assoc d p]

theorem anchor_exists (q x z : Int) (ux : UnitAt q x) :
    ∃ j l : Int, z+x*j=q*l := by
  obtain ⟨a,b,ha⟩ := ux
  refine ⟨-(a*z),-(b*z),?_⟩
  have e : x*(a*z)=a*x*z := by ac_rfl
  rw [Int.mul_neg,e,ha,Int.add_mul,Int.one_mul,Int.mul_neg,Int.mul_assoc q b]
  omega

theorem one_step (d eps : Int) (hd : 2 ≤ d) (he : eps = 1 ∨ eps = -1) :
    ¬ ∃ m : Int, eps=d*m := by
  rintro ⟨m,hm⟩
  rw [Int.mul_comm] at hm
  have z := narrow d m (by omega) (by omega) (by omega)
  rw [z,Int.zero_mul] at hm
  omega

def Block (N D A x d j : Int) : Prop :=
  ∃ z : Int, Near N D d x A z ∧ ∃ l : Int, z+x*j=d*l

/-- A single-shift lifting theorem, with arbitrary row predicate.
    Row x,d represents speed (q/d)*x. Sufficient even for composite q.
    All rows in this predicate are outside the divisible core. -/
theorem common_escape (N D A q : Int) (rows : Int → Int → Prop)
    (hn : 0 < N) (hd : 0 < D)
    (data : ∀ x d, rows x d → 0 < x ∧ 2 ≤ d ∧ (∃ p : Int, q=d*p) ∧ UnitAt q x)
    (width : ∀ x d y e, rows x d → rows y e → y*d+x*e ≤ N) :
    ∃ j : Int, ∀ eps : Int, (eps=1 ∨ eps= -1) →
      ∀ y e, rows y e → ¬ Block N D A y e (j+eps) := by
  by_cases active : ∃ x d z : Int, rows x d ∧ Near N D d x A z
  · obtain ⟨x,d,z,rx,ax⟩ := active
    obtain ⟨px,_,_,ux⟩ := data x d rx
    obtain ⟨j,l,hj⟩ := anchor_exists q x z ux
    refine ⟨j,?_⟩
    intro eps he y e ry
    rintro ⟨w,ay,hw⟩
    obtain ⟨py,pe,de,uy⟩ := data y e ry
    have c : y*1*z=x*w := lock N D d e x y A z w y x 1 hn hd py px (by decide)
        (Int.mul_comm _ _) (by simpa only [Int.mul_one] using width x d y e rx ry)
        ax (by simpa only [Int.one_mul] using ay)
    rw [Int.mul_one] at c
    obtain ⟨a,b,ab⟩ := product_unit q e x y de ux uy
    obtain ⟨p,hp⟩ := de
    have heq : z+x*j=e*(p*l) := by rw [hj,hp,Int.mul_assoc]
    exact neighbor e x z y w j eps a b (p*l) c.symm heq ab (one_step e eps pe he) hw
  · refine ⟨0,?_⟩
    intro eps he y e ry
    rintro ⟨w,ay,_⟩
    exact active ⟨y,e,w,ry,ay⟩

#print axioms product_unit
#print axioms anchor_exists
#print axioms one_step
#print axioms common_escape

/-- Distance from w*A/D to every integer is at least 1/N. -/
def Safe (N D A w : Int) : Prop :=
  ∀ m : Int, N*(w*A-m*D) ≤ -D ∨ D ≤ N*(w*A-m*D)

theorem assoc_sub (a b c : Int) : a-(b-c)=a+c-b := by omega

theorem lift_core (N D A q v j : Int) (hq : 0 < q) (hs : Safe N D A v) :
    Safe N (q*D) (A+j*D) (q*v) := by
  intro m
  have e : N*(q*v*(A+j*D)-m*(q*D)) = q*(N*(v*A-(m-v*j)*D)) := by
    have b : q*v*(j*D)=q*(v*j*D) := by ac_rfl
    have c : m*(q*D)=q*(m*D) := by ac_rfl
    rw [Int.mul_add,b,c,Int.mul_assoc q v A,← Int.mul_add,← Int.mul_sub,
        Int.sub_mul m,assoc_sub]
    ac_rfl
  rw [e]
  rcases hs (m-v*j) with h|h
  · left
    rw [← Int.mul_neg]
    exact Int.mul_le_mul_of_nonneg_left h (by omega)
  · exact Or.inr (Int.mul_le_mul_of_nonneg_left h (by omega))

theorem lift_row (N D A q g x d j : Int) (hg : 0 < g) (eq : q=g*d)
    (free : ¬ Block N D A x d j) :
    Safe N (q*D) (A+j*D) (g*x) := by
  intro m
  have alg : N*(g*x*(A+j*D)-m*(q*D)) =
      g*(N*(x*A-(d*m-x*j)*D)) := by
    have b : g*x*(j*D)=g*(x*j*D) := by ac_rfl
    have c : m*(q*D)=g*(d*m*D) := by rw [eq]; ac_rfl
    rw [Int.mul_add,b,c,Int.mul_assoc g x A,← Int.mul_add,← Int.mul_sub,
        Int.sub_mul (d*m),assoc_sub]
    ac_rfl
  have h : ¬ Near N D d x A (d*m-x*j) := fun e =>
    free ⟨d*m-x*j,e,m,by omega⟩
  unfold Near at h
  have t : N*(x*A-(d*m-x*j)*D) ≤ -(d*D) ∨ d*D ≤ N*(x*A-(d*m-x*j)*D) := by omega
  rw [alg,eq,Int.mul_assoc g d D]
  rcases t with a|a
  · left
    rw [← Int.mul_neg]
    exact Int.mul_le_mul_of_nonneg_left a (by omega)
  · exact Or.inr (Int.mul_le_mul_of_nonneg_left a (by omega))

/-- A common rational time for both the divisible core and every outside row.
    Integer numerator is unrestricted; the paper reduces it modulo q*D. -/
theorem lift_all (N D A q : Int) (core : Int → Prop) (rows : Int → Int → Prop)
    (hn : 0 < N) (hd : 0 < D) (hq : 0 < q)
    (base : ∀ v, core v → Safe N D A v)
    (data : ∀ x d, rows x d → 0 < x ∧ 2 ≤ d ∧ (∃ p : Int, q=d*p) ∧ UnitAt q x)
    (width : ∀ x d y e, rows x d → rows y e → y*d+x*e ≤ N) :
    ∃ j : Int, ∀ eps : Int, (eps=1 ∨ eps= -1) →
      (∀ v, core v → Safe N (q*D) (A+(j+eps)*D) (q*v)) ∧
      (∀ x d g, rows x d → 0 < g → q=g*d →
        Safe N (q*D) (A+(j+eps)*D) (g*x)) := by
  obtain ⟨j,hj⟩ := common_escape N D A q rows hn hd data width
  refine ⟨j,?_⟩
  intro eps he
  constructor
  · intro v hv
    exact lift_core N D A q v (j+eps) hq (base v hv)
  · intro x d g hr hg eq
    exact lift_row N D A q g x d (j+eps) hg eq (hj eps he x d hr)

#print axioms assoc_sub
#print axioms lift_core
#print axioms lift_row
#print axioms lift_all
end A00K35

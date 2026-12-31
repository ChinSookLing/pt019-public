import TFN_Spec_v02

/- A00. Fixed 15-person example. All denominators in noU are arbitrary.
   Uses only the Input and Accept predicates from the project. -/
namespace PT019Spec.Farey15
set_option maxHeartbeats 5000000
set_option maxRecDepth 6000

def T : Nat := 2329089562800
def I : Input :=
  ⟨15,[1,2,4,5,6,7,9,16,20,22,26,28,48,2329089562800],by decide,by decide,by
    intro v hv
    simp at hv
    omega⟩

private def good (a q : Nat) : Bool :=
  decide (0 < a ∧ a < q) && I.v.all fun v =>
    let r := ((a:Int)*v)%(q:Int)
    decide ((q:Int) < 15 * min r ((q:Int)-r))

def Strict (a q : Nat) : Prop := Accept I a q ∧
    ∀ v ∈ I.v, let r := ((a:Int)*v)%(q:Int)
               (q:Int) < 15 * min r ((q:Int)-r)

private theorem read {a q : Nat} (h : good a q = true) : Strict a q := by
  simp only [good, Bool.and_eq_true] at h
  obtain ⟨h0,h1⟩ := h
  have u := of_decide_eq_true h0
  have v := fun x hx => of_decide_eq_true (List.all_eq_true.mp h1 x hx)
  exact ⟨⟨u.1,u.2, fun x hx => Int.le_of_lt (v x hx)⟩,v⟩

theorem at37 : Strict 3 37 := read (by decide)
theorem shifted : Strict (2*T-2) (15*T) := read (by decide)

def unfilled : List Nat := (List.range 15).filter fun b =>
  decide (0 < b) && !(I.v.any fun v =>
    let m := v.natAbs / b
    decide (m*b = v.natAbs ∧ m*(15-b)<15))

theorem single : unfilled = [3] := by decide

theorem noSmall {a q : Nat} (h : Accept I a q) : 30 < q := by
  apply Nat.lt_of_not_le
  intro hq
  have tests : ((List.range 31).all fun z =>
       decide (z = 0 ∨ (T:Int) % (z:Int) = 0)) = true := by decide
  have e := of_decide_eq_true (List.all_eq_true.mp tests q (List.mem_range.mpr (by omega)))
  obtain ⟨ha,hd,hr⟩ := h
  have e0 : (T:Int) % (q:Int) = 0 := e.resolve_left (by omega)
  have az : ((a:Int)*(T:Int))%(q:Int) = 0 :=
    by rw [Int.mul_emod, e0, Int.mul_zero, Int.zero_emod]
  have t : (q:Int) ≤ 15*min (((a:Int)*(T:Int))%q) ((q:Int)-((a:Int)*(T:Int))%q) :=
    hr (T:Int) (by decide)
  rw [az] at t
  omega

private def Avoid (a D : Int) : Prop :=
  ∀ v ∈ I.v, ∀ k : Int, 15*(a*v-k*D) ≤ -D ∨ D ≤ 15*(a*v-k*D)

private theorem liftBand {a D : Int} (_pos : 0 < D)
    (test : ∀ v ∈ I.v, D ≤ 15*min (a*v % D) (D-a*v % D)) :
    Avoid a D := by
  intro v hv k
  have t := test v hv
  let z := a*v-k*D
  have eq : z % D = (a*v)%D := by
    unfold z
    rw [Int.sub_eq_add_neg, ← Int.neg_mul, Int.add_mul_emod_self]
  rw [← eq] at t
  change 15*z ≤ -D ∨ D ≤ 15*z
  by_cases hp : 0 ≤ z
  · by_cases hd : z < D
    · rw [Int.emod_eq_of_lt hp hd] at t
      omega
    · omega
  · by_cases hd : -D ≤ z
    · have er : z % D = z+D := by
        have m := Int.add_mul_emod_self (a:=z) (b:=1) (c:=D)
        rw [Int.one_mul] at m
        exact m.symm.trans (Int.emod_eq_of_lt (by omega) (by omega))
      rw [er] at t
      omega
    · omega

private theorem rightOfThirds {a D : Int} (pos : 0 < D) (s : Avoid a D) :
    (3*a < D ∨ 5*D < 14*a) ∧ (3*a < 2*D ∨ 9*D < 13*a) := by
  constructor
  · have t1 := s 6 (by decide) 2
    have t2 := s 26 (by decide) 9
    have t3 := s 20 (by decide) 7
    have t4 := s 48 (by decide) 17
    have t5 := s 28 (by decide) 10
    by_cases g : 3*a < D
    · exact .inl g
    · right
      omega
  · have t1 := s 6 (by decide) 4
    have t2 := s 28 (by decide) 19
    have t3 := s 22 (by decide) 15
    have t4 := s 16 (by decide) 11
    have t5 := s 26 (by decide) 18
    by_cases g : 3*a < 2*D
    · exact .inl g
    · right
      omega

/-- No accepted rational in [4/13,5/14] or [9/14,9/13], including the endpoints. -/
theorem noU {a D : Nat} (h : Accept I a D) :
    (13*a < 4*D ∨ 5*D < 14*a) ∧ (14*a < 9*D ∨ 9*D < 13*a) := by
  obtain ⟨ha,hd,hr⟩ := h
  have s := liftBand (a:=(a:Int)) (D:=(D:Int)) (by omega) hr
  have rev : Avoid ((D:Int)-a) D := by
    intro v hv k
    have hk := s v hv (v-k)
    rw [Int.sub_mul] at hk ⊢
    rw [Int.mul_comm (D:Int) v]
    rcases hk with u|u
    · right
      omega
    · left
      omega
  have r := rightOfThirds (by omega) s
  have l := rightOfThirds (by omega) rev
  constructor
  · by_cases g : 13*a < 4*D
    · exact .inl g
    · right
      omega
  · by_cases g : 14*a < 9*D
    · exact .inl g
    · right
      omega

theorem noFirst : ¬Accept I 31 90 ∧ ¬Accept I 61 90 := by
  constructor <;> intro h <;> have r := noU h <;> omega

#print axioms at37
#print axioms shifted
#print axioms single
#print axioms noSmall
#print axioms noU
#print axioms noFirst
end PT019Spec.Farey15

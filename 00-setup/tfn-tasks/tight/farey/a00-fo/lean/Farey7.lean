import TFN_Spec_v02

/- A00. Fixed 7-person example. All denominators in noFront are arbitrary.
   Uses only the Input and Accept predicates from the project. -/
namespace PT019Spec.Farey7
set_option maxHeartbeats 5000000
set_option maxRecDepth 6000

def T : Nat := 360360
def I : Input :=
  ⟨7,[7,9,11,13,360360,2522520],by decide,by decide,by
    intro v hv
    simp at hv
    omega⟩

private def good (a q : Nat) : Bool :=
  decide (0 < a ∧ a < q) && I.v.all fun v =>
    let r := ((a:Int)*v)%(q:Int)
    decide ((q:Int) < 7 * min r ((q:Int)-r))

def Strict (a q : Nat) : Prop := Accept I a q ∧
    ∀ v ∈ I.v, let r := ((a:Int)*v)%(q:Int)
               (q:Int) < 7 * min r ((q:Int)-r)

private theorem read {a q : Nat} (h : good a q = true) : Strict a q := by
  simp only [good, Bool.and_eq_true] at h
  obtain ⟨h0,h1⟩ := h
  have u := of_decide_eq_true h0
  have v := fun x hx => of_decide_eq_true (List.all_eq_true.mp h1 x hx)
  exact ⟨⟨u.1,u.2, fun x hx => Int.le_of_lt (v x hx)⟩,v⟩

theorem back : Strict 980983 5885880 := read (by decide)

def unfilled : List Nat := (List.range 7).filter fun b =>
  decide (0 < b) && !(I.v.any fun v =>
    let m := v.natAbs / b
    decide (m*b = v.natAbs ∧ m*(7-b)<7))

theorem holes : unfilled = [1,2,3,4,5,6] := by decide

theorem noSmall {a q : Nat} (h : Accept I a q) : 14 < q := by
  apply Nat.lt_of_not_le
  intro hq
  have tests : ((List.range 15).all fun z =>
       decide (z = 0 ∨ (T:Int) % (z:Int) = 0)) = true := by decide
  have e := of_decide_eq_true (List.all_eq_true.mp tests q (List.mem_range.mpr (by omega)))
  obtain ⟨ha,hd,hr⟩ := h
  have e0 : (T:Int) % (q:Int) = 0 := e.resolve_left (by omega)
  have az : ((a:Int)*(T:Int))%(q:Int) = 0 :=
    by rw [Int.mul_emod, e0, Int.mul_zero, Int.zero_emod]
  have t : (q:Int) ≤ 7*min (((a:Int)*(T:Int))%q) ((q:Int)-((a:Int)*(T:Int))%q) :=
    hr (T:Int) (by decide)
  rw [az] at t
  omega

private def Avoid (a D : Int) : Prop :=
  ∀ v ∈ I.v, ∀ k : Int, 7*(a*v-k*D) ≤ -D ∨ D ≤ 7*(a*v-k*D)

private theorem liftBand {a D : Int} (_pos : 0 < D)
    (test : ∀ v ∈ I.v, D ≤ 7*min (a*v % D) (D-a*v % D)) :
    Avoid a D := by
  intro v hv k
  have t := test v hv
  let z := a*v-k*D
  have eq : z % D = (a*v)%D := by
    unfold z
    rw [Int.sub_eq_add_neg, ← Int.neg_mul, Int.add_mul_emod_self]
  rw [← eq] at t
  change 7*z ≤ -D ∨ D ≤ 7*z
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


/-- Every candidate (A) for b=1,...,6 fails, even for nonunit numerators. -/
theorem endpoints {b Y j : Nat}
    (h : (b = 1 ∧ Y = 7) ∨ (b = 2 ∧ Y = T) ∨ (b = 3 ∧ Y = 9) ∨
         (b = 4 ∧ Y = T) ∨ (b = 5 ∧ Y = T) ∨ (b = 6 ∧ Y = T)) :
    ¬Accept I (7*(Y/b)*j+1) (7*Y) := by
  intro ha
  have s := liftBand (a:=((7*(Y/b)*j+1:Nat):Int)) (D:=((7*Y:Nat):Int))
    (by unfold T at h; omega) ha.2.2
  have u := s 2522520 (by decide)
  unfold T at h
  rcases h with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  all_goals
    simp at u
  · specialize u (51480 * (49*(j:Int)+1)); omega
  · specialize u (1261260 * (j:Int)+1); omega
  · specialize u (40040 * (21*(j:Int)+1)); omega
  · specialize u (630630 * (j:Int)+1); omega
  · specialize u (504504 * (j:Int)+1); omega
  · specialize u (420420 * (j:Int)+1); omega

/-- The four closed front windows, without a denominator cutoff. -/
theorem noFront {a D : Nat} (h : Accept I a D) :
    (14*a < D ∨ D < 7*a) ∧ (28*a < 15*D ∨ 4*D < 7*a) ∧
    (42*a < 29*D ∨ 5*D < 7*a) ∧ (14*a < 5*D ∨ 13*D < 35*a) := by
  have s := liftBand (a:=(a:Int)) (D:=(D:Int)) (by have := h.1; have := h.2.1; omega) h.2.2
  have pos := h.2.1
  refine ⟨?_,?_,?_,?_⟩
  · have h1 := s 7 (by decide) 1
    have h2 := s 9 (by decide) 1
    have h3 := s 11 (by decide) 1
    have h4 := s 13 (by decide) 1
    omega
  · have h1 := s 7 (by decide) 4
    have h2 := s 9 (by decide) 5
    have h3 := s 11 (by decide) 6
    have h4 := s 13 (by decide) 7
    omega
  · have h1 := s 7 (by decide) 5
    have h2 := s 13 (by decide) 9
    omega
  · have h1 := s 11 (by decide) 4
    omega

#print axioms back
#print axioms holes
#print axioms noSmall
#print axioms endpoints
#print axioms noFront
end PT019Spec.Farey7

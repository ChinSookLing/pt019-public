import TFN_Spec_v02
namespace PT019Spec.DF
set_option maxHeartbeats 17000000
set_option maxRecDepth 20000

def validRows (xs : List Int) : Bool := xs.all fun x => decide (x ≠ 0)
theorem nz {xs : List Int} (h : validRows xs = true) : ∀ x ∈ xs, x ≠ 0 :=
  fun x hx => of_decide_eq_true (List.all_eq_true.mp h x hx)

def one : Input := ⟨32, [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,120], by decide, by decide, nz (by decide)⟩
def two : Input := ⟨32, [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,31,120,2442564914441652000], by decide, by decide, nz (by decide)⟩
def a1 : Input := ⟨20, [1,21,23,25,26,27,28,29,30,31,32,34,35,37,38,39,40,66,72], by decide, by decide, nz (by decide)⟩
def a2 : Input := ⟨200, ((List.range 200).filter fun x => x≠0 && x≠186 && x≠192 && x≠198).map Int.ofNat ++ [372,396,4800], by decide, by decide, nz (by decide)⟩

def good (I : Input) (a q : Nat) : Bool :=
  decide (0<a ∧ a<q) && I.v.all fun x =>
    let r := ((a:Int)*x)%(q:Int)
    decide ((q:Int)<(I.N:Int)*min r ((q:Int)-r))

def Strong (I : Input) (a q : Nat) : Prop := Accept I a q ∧
    ∀ x ∈ I.v, let r := ((a:Int)*x)%(q:Int)
               (q:Int)<(I.N:Int)*min r ((q:Int)-r)
theorem read {I : Input} {a q : Nat} (h : good I a q = true) : Strong I a q := by
  simp only [good, Bool.and_eq_true] at h
  obtain ⟨h0,h1⟩ := h
  have u := of_decide_eq_true h0
  have v := fun x hx => of_decide_eq_true (List.all_eq_true.mp h1 x hx)
  exact ⟨⟨u.1,u.2, fun x hx => Int.le_of_lt (v x hx)⟩,v⟩

theorem readOne : Strong one 72 127 := read (by decide)
theorem readTwo : Strong two 72 127 := read (by decide)
theorem readA1 : Strong a1 32 65 := read (by decide)
theorem readA2 : Strong a2 877 4811 := read (by decide)
theorem earlyA2 : Strong a2 23 389 := read (by decide)
#print axioms readOne
#print axioms readTwo
#print axioms readA1
#print axioms readA2
#print axioms earlyA2
end PT019Spec.DF

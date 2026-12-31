/- A00 | D2. Uses the same integer threshold predicates as Double.lean. -/
import Count
namespace PT019.DoubleCore
open PT019.Double
set_option maxHeartbeats 3000000

theorem split_count {α : Type} (S : List α) (f : α → Bool) :
    (S.filter f).length + (S.filter (fun x => !(f x))).length = S.length := by
  induction S with
  | nil => rfl
  | cons x xs ih =>
    rw [List.filter_cons,List.filter_cons]
    cases h : f x <;> simp <;> omega

theorem exists_free (T : List Label) (B : List Int) (bad : Int → Label → Prop)
    (c : Int → Nat) (nd : T.Nodup)
    (hc : ∀ v ∈ B, ∀ F : List Label, F.Nodup →
      (∀ l ∈ F, l ∈ T ∧ bad v l) → F.length ≤ c v)
    (hlt : (B.map c).sum < T.length) :
    ∃ l ∈ T, ∀ v ∈ B, ¬ bad v l := by
  classical
  induction B generalizing T with
  | nil =>
    obtain ⟨l,hl⟩ := List.exists_mem_of_ne_nil T (List.ne_nil_of_length_pos hlt)
    exact ⟨l,hl,by simp⟩
  | cons v B ih =>
    let f := fun l : Label => decide (bad v l)
    let Y := T.filter (fun l => !(f l))
    have ss : Y ⊆ T := (List.filter_sublist _).subset
    have hb := hc v (List.mem_cons_self _ _) (T.filter f) ((List.filter_sublist _).nodup nd)
      (fun _ hl => ⟨(List.mem_filter.mp hl).1,of_decide_eq_true (List.mem_filter.mp hl).2⟩)
    have hy : (B.map c).sum < Y.length := by
      have e := split_count T f
      rw [List.map_cons,List.sum_cons] at hlt
      unfold Y
      omega
    obtain ⟨l,hl,hrest⟩ := ih Y ((List.filter_sublist _).nodup nd)
      (fun w hw F hn hF => hc w (List.mem_cons_of_mem v hw) F hn
        (fun t ht => ⟨ss (hF t ht).1,(hF t ht).2⟩)) hy
    refine ⟨l,ss hl,?_⟩
    intro w hw
    rcases List.mem_cons.mp hw with rfl|hh
    · have h := (List.mem_filter.mp hl).2
      simp [f] at h
      exact h
    · exact hrest _ hh

theorem C_good {p a e : Nat} {n E μ v w0 : Int} {l : Label} (hl : l.1 ≤ e)
    (hv : v = (p:Int)^a*w0) (hw : ∀ r : Nat, r ≤ e → Good n E E (w0*((p:Int)^r*μ))) :
    Good n ((p:Int)^a*E) ((p:Int)^a*E) (ph p μ E v l) := by
  intro c
  let q := (p:Int)^a
  have hq : 0 ≤ q := by unfold q; rw [← Int.natCast_pow]; omega
  have e : n * (ph p μ E v l - q*E*c) =
      q*(n*(w0*((p:Int)^l.1*μ)-E*(c-w0*l.2))) := by
    change v=q*w0 at hv
    unfold ph
    rw [hv]
    simp only [Int.mul_add, Int.mul_sub]
    rw [show n*(q*w0*((p:Int)^l.1*μ))=q*(n*(w0*((p:Int)^l.1*μ))) by ac_rfl,
        show n*(q*w0*(l.2*E))=q*(n*(E*(w0*l.2))) by ac_rfl,
        show n*(q*E*c)=q*(n*(E*c)) by ac_rfl]
    omega
  rw [e]
  rcases hw l.1 hl (c-w0*l.2) with h|h
  · exact Or.inl (Int.mul_le_mul_of_nonneg_left h hq)
  · have h' := Int.mul_le_mul_of_nonneg_left h hq
    rw [Int.mul_neg] at h'
    exact Or.inr h'

theorem D2 {p a e : Nat} {n E μ : Int} (hp : PrimeP p) (ha : 1 ≤ a)
    (hn : ((p : Int) ^ e + 1) * (p : Int) ^ a ≤ n) (hE : 0 < E)
    (B C : List Int)
    (hB : ∀ v ∈ B, ¬ (p : Int) ^ a ∣ v)
    (hC : ∀ v ∈ C, ∃ w0 : Int, v = (p : Int) ^ a * w0 ∧
      ∀ r : Nat, r ≤ e → Good n E E (w0 * ((p : Int) ^ r * μ)))
    (hR : (B.map (fun v => Int.gcd v ((p : Int) ^ a))).sum < p ^ a + e * (p ^ a - p ^ a / p)) :
    ∃ l ∈ S p (p ^ a) e,
      ∀ v ∈ B ++ C, Good n ((p : Int) ^ a * E) ((p : Int) ^ a * E) (ph p μ E v l) := by
  have hS : (S p (p ^ a) e).length = p ^ a + e * (p ^ a - p ^ a / p) := by
    rw [card_S hp ha, phi_pp hp ha]
  obtain ⟨l, hl, hfree⟩ := exists_free (S p (p ^ a) e) B
    (fun v l => Hit n ((p : Int) ^ a * E) (ph p μ E v l)) (fun v => Int.gcd v ((p : Int) ^ a))
    (ndS _ _ _) (fun v hv => row_count hp hn hE (hB v hv)) (by rw [hS]; exact hR)
  refine ⟨l, hl, fun v hv => ?_⟩
  rcases List.mem_append.mp hv with hv | hv
  · exact read (hfree v hv)
  · obtain ⟨w0, hw0, hw⟩ := hC v hv
    exact C_good (mem_S.mp hl).1 hw0 hw

#print axioms exists_free
#print axioms C_good
#print axioms D2
end PT019.DoubleCore

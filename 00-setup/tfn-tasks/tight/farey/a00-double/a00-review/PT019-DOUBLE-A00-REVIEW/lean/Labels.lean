/- A00 | exact list of layer labels and its cardinality. -/
import Arithmetic
namespace PT019.DoubleCore
set_option maxHeartbeats 3000000

abbrev Label := Nat × Nat

def U (p q : Nat) := (List.range q).filter (fun j => decide (¬ p ∣ j))
def phi (q : Nat) := ((List.range q).filter (fun j => decide (Nat.gcd j q = 1))).length

theorem U_block {p : Nat} (hp : 0 < p) (m : Nat) :
    (U p (p*m)).length = (p-1)*m := by
  have e : (U p p).length = p-1 := by
    obtain ⟨n, he⟩ : ∃ n, p = n+1 := ⟨p-1, by omega⟩
    subst p
    unfold U
    have tail : ((List.range n).map Nat.succ).filter (fun j => decide (¬ n+1 ∣ j)) =
        (List.range n).map Nat.succ := by
      apply List.filter_eq_self.mpr
      intro a h
      obtain ⟨b,hb,rfl⟩ := List.mem_map.mp h
      have := List.mem_range.mp hb
      apply decide_eq_true
      intro hbad
      have := Nat.le_of_dvd (Nat.succ_pos b) hbad
      omega
    rw [List.range_succ_eq_map n,List.filter_cons]
    rw [tail, if_neg (by simp only [decide_eq_true_eq]; exact fun hn => hn (Nat.dvd_zero _))]
    simp
  induction m with
  | zero => simp [U]
  | succ m ih =>
    unfold U at ih ⊢
    rw [Nat.mul_succ, List.range_add, List.filter_append, List.length_append, ih,
      List.filter_map,List.length_map]
    have step : ((List.range p).filter ((fun j => decide (¬p ∣ j)) ∘ (fun j => p*m+j))) = U p p := by
      apply List.filter_congr
      intro a ha
      simp only [Function.comp_apply, ← Nat.dvd_add_iff_right (Nat.dvd_mul_right p m)]
    rw [step,e,Nat.mul_succ]

theorem msub {p : Nat} (hp : 0 < p) (m : Nat) : (p-1)*m = p*m-m := by
  cases p with
  | zero => omega
  | succ r => rw [Nat.succ_sub_one, Nat.succ_mul]; omega

theorem phi_pp {p a : Nat} (hp : PrimeP p) (ha : 1 ≤ a) :
    p^a - p^a / p = phi (p^a) := by
  have hg : ((List.range (p^a)).filter (fun j => decide (Nat.gcd j (p^a) = 1))) = U p (p^a) := by
    apply List.filter_congr
    intro j _
    have eq : (Nat.gcd j (p^a) = 1) ↔ ¬p ∣ j := by
      refine ⟨?_,fun hn => gcd_pow hp hn a⟩
      intro h hj
      have hd : p ∣ p^a := by
        cases a with
        | zero => omega
        | succ b => rw [Nat.pow_succ]; exact Nat.dvd_mul_left p _
      have h' := Nat.dvd_gcd hj hd
      rw [h] at h'
      have := Nat.eq_one_of_dvd_one h'
      have := hp.1
      omega
    simp only [eq]
  have hp2 := hp.1
  have hpos : 0 < p := by omega
  unfold phi
  rw [hg]
  cases a with
  | zero => omega
  | succ b =>
    rw [Nat.pow_succ, Nat.mul_comm (p^b) p, U_block hpos, Nat.mul_div_cancel_left _ hpos,
      msub hpos]

def S (p q : Nat) : Nat → List Label
  | 0 => (List.range q).map (Prod.mk 0)
  | e+1 => S p q e ++ (U p q).map (Prod.mk (e+1))

theorem mem_S {p q e : Nat} {l : Label} :
    l ∈ S p q e ↔ l.1 ≤ e ∧ l.2 < q ∧ (1 ≤ l.1 → ¬ p ∣ l.2) := by
  obtain ⟨r,j⟩ := l
  induction e with
  | zero =>
    simp only [S,List.mem_map, List.mem_range, Prod.mk.injEq]
    constructor
    · rintro ⟨a,ha,hr,hj⟩
      subst r; subst j
      exact ⟨Nat.le_refl _,ha,fun h => by omega⟩
    · rintro ⟨h,hj,_⟩
      exact ⟨j,hj,by omega,rfl⟩
  | succ e ih =>
    rw [S,List.mem_append,ih,List.mem_map]
    simp only [U, List.mem_filter,List.mem_range,decide_eq_true_eq, Prod.mk.injEq]
    constructor
    · rintro (⟨h1,h2,h3⟩|⟨x,⟨hx,hp⟩,he,hj⟩)
      · exact ⟨by omega,h2,h3⟩
      · subst r; subst j; exact ⟨Nat.le_refl _,hx,fun _ => hp⟩
    · rintro ⟨h,hj,hn⟩
      by_cases hr : r ≤ e
      · exact Or.inl ⟨hr,hj,hn⟩
      · exact Or.inr ⟨j,⟨hj,hn (by omega)⟩,by omega,rfl⟩

theorem ndLayer (r : Nat) {T : List Nat} (ht : T.Nodup) :
    (T.map (Prod.mk r)).Nodup := by
  apply List.pairwise_map.mpr
  exact List.Pairwise.imp (fun h e => h (congrArg Prod.snd e)) ht

theorem ndS (p q e : Nat) : (S p q e).Nodup := by
  induction e with
  | zero => exact ndLayer 0 (List.nodup_range _)
  | succ e ih =>
    rw [S]
    refine List.pairwise_append.mpr ⟨ih,ndLayer _ ((List.filter_sublist _).nodup (List.nodup_range _)),?_⟩
    intro x hx y hy
    obtain ⟨j,_,rfl⟩ := List.mem_map.mp hy
    intro h
    subst x
    have h := (mem_S.mp hx).1
    simp at h; omega

theorem card_S {p a e : Nat} (hp : PrimeP p) (ha : 1 ≤ a) :
    (S p (p^a) e).length = p^a + e * phi (p^a) := by
  have hu : (U p (p^a)).length = phi (p^a) := by
    rw [← phi_pp hp ha]
    have := hp.1
    have hpos : 0 < p := by omega
    cases a with
    | zero => omega
    | succ b =>
      rw [Nat.pow_succ,Nat.mul_comm (p^b) p,U_block hpos,Nat.mul_div_cancel_left _ hpos,
        msub hpos]
  induction e with
  | zero => simp [S]
  | succ e ih => rw [S,List.length_append,List.length_map,hu,ih,Nat.succ_mul,Nat.add_assoc]
#print axioms phi_pp
#print axioms card_S
end PT019.DoubleCore

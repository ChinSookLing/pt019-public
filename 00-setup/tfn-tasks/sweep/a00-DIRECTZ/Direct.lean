import Count
namespace Direct
open ZBridge Chain
variable {I : Type} {N p C T : Nat} {V R : I → Nat} {L : Nat → Nat} {active : List I}

def Bill (N p : Nat) (V R : I → Nat) (x : Nat × Nat) (y : I × Nat) : Prop :=
    0<x.1 ∧ x.1<p ∧ ∃ r, Hit N p (V y.1) (R y.1) x.1 x.2 r ∧
      slot N p (V y.1) (R y.1) x.1 x.2 r = y.2+1

theorem one_use (hp : 0<p) (x z : Nat × Nat) (y : I × Nat)
    (f : Bill N p V R x y) (g : Bill N p V R z y) : x=z := by
  obtain ⟨h,k,r,a,b⟩ := f
  obtain ⟨m,n,s,d,e⟩ := g
  obtain ⟨u,v⟩ := slot_inj hp h k m n a d (b.trans e.symm)
  exact Prod.ext u v

-- Every hit is charged once, even if a row appears many times at many centres.
theorem count_bound {good : I → Prop} (hp : 2≤p) (hn : 2*p≤N) (pv : Pos V) (pr : Pos R)
    (scale : ∀ i, C=N*V i*R i) (_tc : T<C)
    (init : ∀ i j, 0<j → j<p → p ∣ j*V i → p*R i ≤ L j)
    (incl : ∀ i, good i → N*R i*Nat.gcd p (V i) < T+p*R i → i ∈ active)
    (hits : ∀ j t, (j,t) ∈ windows p T L → ∃ i, good i ∧ ¬ok N (V i) (j*C+t) (p*C)) :
    (windows p T L).length ≤ active.length * (A p*T / D N p) := by
  have pos : 0<p := by omega
  have den : 0<D N p := by unfold D; omega
  rw [← len_rows]
  apply tickets (nd_rows (List.nodup_range' _ _) (fun _ => List.nodup_range' _ _)) (Bill N p V R)
  · rintro ⟨j,t⟩ h
    obtain ⟨pj,jp,low,top⟩ := in_window.mp h
    obtain ⟨i,gi,fail⟩ := hits j t h
    obtain ⟨r,hit,g⟩ := bad_tick pos hn (pv i) (pr i) (scale i)
      (fun div => Nat.le_trans (init i j pj jp div) low) fail
    let s := slot N p (V i) (R i) j t r
    have ps : 0<s := Nat.lt_of_le_of_lt (Nat.zero_le _) (slot_range pos pj jp hit).1
    have lim : s ≤ A p*T / D N p := by
      apply (Nat.le_div_iff_mul_le den).mpr
      rw [Nat.mul_comm]
      exact Nat.le_trans (pay pos hn hit) (Nat.mul_le_mul_left (A p) top)
    have a := incl i gi (Nat.lt_of_lt_of_le g (Nat.add_le_add_right top _))
    refine ⟨(i,s-1),mem_rows.mpr ⟨a,List.mem_range.mpr (by omega)⟩,
      pj,jp,r,hit,?_⟩
    exact (Nat.sub_add_cancel ps).symm
  · exact one_use pos

theorem bound (hp : 2≤p) (hn : 2*p≤N) (pv : Pos V) (pr : Pos R)
    (scale : ∀ i, C=N*V i*R i) (tc : T<C)
    (init : ∀ i j, 0<j → j<p → p ∣ j*V i → p*R i ≤ L j)
    (incl : ∀ i, N*R i*Nat.gcd p (V i) < T+p*R i → i ∈ active)
    (bad : ¬ Win N V) :
    (windows p T L).length ≤ active.length * (A p*T / D N p) := by
  apply count_bound (good:=fun _ => True) hp hn pv pr scale tc init (fun i _ => incl i)
  · intro j t h
    obtain ⟨pj,jp,low,top⟩ := in_window.mp h
    have ex : ∃ i, ¬ok N (V i) (j*C+t) (p*C) := by
      apply Classical.byContradiction
      intro no
      have q := Nat.mul_pos pj (show 0<C by omega)
      have u := Nat.mul_le_mul_right C (show j+1≤p by omega)
      rw [Nat.succ_mul] at u
      exact bad ⟨j*C+t,p*C,by omega,by omega,fun i => Classical.byContradiction
        (fun z => no ⟨i,z⟩)⟩
    obtain ⟨i,fail⟩ := ex
    exact ⟨i,trivial,fail⟩

-- Including the left boundary supplies the missing tick.
theorem win_of_cut (hp : 2≤p) (hn : 2*p≤N) (pv : Pos V) (pr : Pos R)
    (scale : ∀ i, C=N*V i*R i) (tc : T<C)
    (init : ∀ i j, 0<j → j<p → p ∣ j*V i → p*R i ≤ L j)
    (incl : ∀ i, N*R i*Nat.gcd p (V i) < T+p*R i → i ∈ active)
    (small : active.length*(A p*T / D N p) < (windows p T L).length) :
    Win N V := by
  exact Classical.byContradiction (fun bad =>
    Nat.not_lt_of_le (bound hp hn pv pr scale tc init incl bad) small)

-- No threshold assumption about speeds that are not active.
theorem constant_cut {l : Nat} (hp : 2≤p) (hn : 2*p≤N) (pv : Pos V) (pr : Pos R)
    (scale : ∀ i, C=N*V i*R i) (tc : T<C)
    (init : ∀ i j, 0<j → j<p → p ∣ j*V i → p*R i ≤ l)
    (incl : ∀ i, N*R i*Nat.gcd p (V i) < T+p*R i → i ∈ active)
    (small : active.length*(A p*T / D N p) < (p-1)*(T+1-l)) :
    Win N V := by
  apply win_of_cut (L:=fun _ => l) hp hn pv pr scale tc init incl
  rw [same_windows]; exact small

def Cut (N : Nat) (V : I → Nat) : Prop :=
  ∃ (p C T : Nat) (R : I → Nat) (L : Nat → Nat) (active : List I),
    2≤p ∧ 2*p≤N ∧ Pos R ∧ (∀ i, C=N*V i*R i) ∧ T<C ∧
    (∀ i j, 0<j → j<p → p ∣ j*V i → p*R i ≤ L j) ∧
    (∀ i, N*R i*Nat.gcd p (V i) < T+p*R i → i ∈ active) ∧
    active.length*(A p*T / D N p) < (windows p T L).length

theorem no_cut (bad : ¬ Win N V) (pv : Pos V) : ¬ Cut N V := by
  rintro ⟨_,_,_,_,_,_,hp,hn,pr,sc,tc,init,incl,small⟩
  exact bad (win_of_cut hp hn pv pr sc tc init incl small)

-- For an arbitrary Word only the assembled extremal solution needs testing.
def LeastReach (E : Graph I) (i : I) (u : Nat) (V : I → Nat) :=
  ∀ x, (∃ b, Back E i u x b) →
    Back E i u x (V x) ∧ ∀ b, Back E i u x b → V x ≤ b

theorem cut_to_zero {i : I} {k P E} (hn : 2≤N) (word : Word N i k P E)
    (cover : ∀ v, Pos v → LeastReach E i (2*k) v → Cut N v) :
    ∃ x, Back E i (2*k) x 0 := by
  apply Classical.byContradiction
  intro none
  obtain ⟨v,sol,reach⟩ := assemble hn word (fun x h => none ⟨x,h⟩)
  exact no_cut (sol_no_win word sol) sol.1 (cover v sol.1 reach)
end Direct
#print axioms Direct.one_use
#print axioms Direct.count_bound
#print axioms Direct.bound
#print axioms Direct.win_of_cut
#print axioms Direct.constant_cut
#print axioms Direct.no_cut
#print axioms Direct.cut_to_zero

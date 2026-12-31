import Direct
namespace Direct
open ZBridge Chain
variable {m N p M s : Nat} {V : Fin m → Nat} {active : List (Fin m)}
private theorem common {m : Nat} (v : Fin m → Nat) (p : Pos v) :
    ∃ C : Nat, 0 < C ∧ ∀ i, ∃ q, 0 < q ∧ v i * q = C := by
  induction m with
  | zero => exact ⟨1,by decide, fun i => Fin.elim0 i⟩
  | succ m ih =>
    obtain ⟨c,pc,hc⟩ := ih (fun i => v i.succ) (fun i => p i.succ)
    refine ⟨v 0*c,Nat.mul_pos (p 0) pc,?_⟩
    intro i
    cases i using Fin.cases with
    | zero => exact ⟨c,pc,rfl⟩
    | succ i =>
      obtain ⟨q,pq,e⟩ := hc i
      exact ⟨v 0*q,Nat.mul_pos (p 0) pq,by rw [Nat.mul_left_comm, e]⟩


-- A numerical criterion with no time denominator as an assumption.
theorem data {good : Fin m → Prop} (hp : 2≤p) (_hn : 2*p≤N) (pm : 0<M) (ps : p<s) (sn : s<N*M)
    (pv : Pos V)
    (initial : ∀ i j, 0<j → j<p → p ∣ j*V i → M≤V i)
    (includeFast : ∀ i, good i → N*M*Nat.gcd p (V i) < s*V i+p*M → i ∈ active)
    (budget : active.length*(A p*s) ≤ ((p-1)*(s-p))*D N p) :
    ∃ (Q : Nat) (R : Fin m → Nat), 0<Q ∧ Pos R ∧ (∀ i, N*M*Q=N*V i*R i) ∧ s*Q<N*M*Q ∧
      (∀ i j, 0<j → j<p → p ∣ j*V i → p*R i ≤ p*Q) ∧
      (∀ i, good i → N*R i*Nat.gcd p (V i) < s*Q+p*R i → i ∈ active) ∧
      active.length*(A p*(s*Q) / D N p) < (windows p (s*Q) (fun _ => p*Q)).length := by
  obtain ⟨Q,pq,hq⟩ := common V pv
  let R := fun i => M*Classical.choose (hq i)
  have pos (i) : 0<R i := Nat.mul_pos pm (Classical.choose_spec (hq i)).1
  have fact (i) : V i * R i=M*Q := by
    unfold R
    rw [Nat.mul_left_comm, (Classical.choose_spec (hq i)).2]
  have sc (i) : N*M*Q=N*V i*R i := by
    rw [Nat.mul_assoc,Nat.mul_assoc N, fact]
  refine ⟨Q,R,pq,pos,sc,
    Nat.mul_lt_mul_of_pos_right sn pq,?_,?_,?_⟩
  · intro i j pj jp d
    apply Nat.mul_le_mul_left
    apply Nat.le_of_mul_le_mul_left _ (pv i)
    rw [fact]
    exact Nat.mul_le_mul_right Q (initial i j pj jp d)
  · intro i gi h
    apply includeFast i gi
    have a := Nat.mul_lt_mul_of_pos_left h (pv i)
    rw [Nat.mul_add] at a
    have b : V i * (N*R i*Nat.gcd p (V i))=N*M*Nat.gcd p (V i)*Q := by
      rw [← Nat.mul_assoc,← Nat.mul_assoc, Nat.mul_comm (V i) N,← sc i, Nat.mul_right_comm (N*M)]
    have c : V i*(s*Q)=s*V i*Q := by rw [Nat.mul_left_comm,Nat.mul_assoc s]
    have d : V i*(p*R i)=p*M*Q := by rw [Nat.mul_left_comm,fact,Nat.mul_assoc]
    rw [b,c,d,← Nat.add_mul] at a
    exact Nat.lt_of_mul_lt_mul_right a
  · rw [same_windows]
    have den : 0<D N p := by unfold D; omega
    let t := A p*s*Q/D N p
    have z := Nat.div_mul_le_self (A p*(s*Q)) (D N p)
    have a := Nat.mul_le_mul_left active.length z
    rw [← Nat.mul_assoc,← Nat.mul_assoc (A p),← Nat.mul_assoc active.length] at a
    have h := Nat.mul_le_mul_right Q budget
    rw [Nat.mul_right_comm _ (D N p) Q, Nat.mul_assoc (p-1), Nat.mul_sub_right_distrib s p Q] at h
    have u : active.length*t ≤ (p-1)*(s*Q-p*Q) :=
      by
        have z1 := Nat.le_trans a h
        rw [Nat.mul_comm _ (D N p), Nat.mul_comm _ (D N p)] at z1
        exact Nat.le_of_mul_le_mul_left z1 den
    have bigger := Nat.mul_lt_mul_of_pos_left
      (show s*Q-p*Q < s*Q+1-p*Q by have := Nat.mul_lt_mul_of_pos_right ps pq; omega)
      (show 0<p-1 by omega)
    rw [← Nat.mul_assoc (A p)]
    exact Nat.lt_of_le_of_lt u bigger

theorem profile (hp : 2≤p) (hn : 2*p≤N) (pm : 0<M) (ps : p<s) (sn : s<N*M)
    (pv : Pos V)
    (initial : ∀ i j, 0<j → j<p → p ∣ j*V i → M≤V i)
    (includeFast : ∀ i, N*M*Nat.gcd p (V i) < s*V i+p*M → i ∈ active)
    (budget : active.length*(A p*s) ≤ ((p-1)*(s-p))*D N p) :
    Cut N V := by
  obtain ⟨Q,R,_,pr,a,b,c,d,e⟩ := data (good:=fun _ => True) hp hn pm ps sn pv initial
    (fun i _ => includeFast i) budget
  exact ⟨p,N*M*Q,s*Q,R,(fun _ => p*Q),active,hp,hn,pr,a,b,c,(fun i => d i trivial),e⟩

theorem win_profile (hp : 2≤p) (hn : 2*p≤N) (pm : 0<M) (ps : p<s) (sn : s<N*M)
    (pv : Pos V)
    (initial : ∀ i j, 0<j → j<p → p ∣ j*V i → M≤V i)
    (includeFast : ∀ i, N*M*Nat.gcd p (V i) < s*V i+p*M → i ∈ active)
    (budget : active.length*(A p*s) ≤ ((p-1)*(s-p))*D N p) :
    Win N V := by
  exact Classical.byContradiction (fun bad => no_cut bad pv
    (profile hp hn pm ps sn pv initial includeFast budget))
end Direct
#print axioms Direct.data
#print axioms Direct.profile
#print axioms Direct.win_profile

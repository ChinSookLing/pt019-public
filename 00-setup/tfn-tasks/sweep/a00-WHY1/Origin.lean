import Pair
namespace Cross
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


theorem origin_cost {N Q M h : Nat} (pn : 0<N) (_pq : 0<Q)
    (order : N≤(N-1)*M) (cost : h*(2*((N-1)*M))≤N*((N-1)*M-N)) :
    h*(2*1*((N-1)*M*Q)/N) <
      (bands [0] (N*Q) (fun _ => (N-1)*M*Q)).length := by
  let X := (N-1)*M
  change h*(2*1*(X*Q)/N) < (bands [0] (N*Q) (fun _ => X*Q)).length
  simp only [bands,Direct.rows,List.flatMap_cons,List.flatMap_nil,List.append_nil,
    List.length_map,List.length_range',Nat.mul_one]
  have b := Nat.mul_le_mul_right Q cost
  change h*(2*X)*Q ≤ N*(X-N)*Q at b
  rw [Nat.mul_assoc h,Nat.mul_assoc 2,Nat.mul_assoc N,Nat.mul_sub_right_distrib] at b
  have z := Nat.mul_le_mul_left h (Nat.div_mul_le_self (2*(X*Q)) N)
  rw [← Nat.mul_assoc, Nat.mul_comm _ N] at z
  have c := Nat.le_of_mul_le_mul_left (Nat.le_trans z b) pn
  have a := Nat.mul_le_mul_right Q order
  change N*Q≤X*Q at a
  omega

theorem origin_data {M : Nat} (hn : 2≤N) (pm : 2≤M)
    (init : ∀ i, M≤V i) :
    ∃ Q R, 0<Q ∧ Data N 1 (N*M*Q) ((N-1)*M*Q) (N*Q) V R [0] (fun _ => N)
      (fun _ => (N-1)*M*Q) := by
  obtain ⟨Q,pq,hq⟩ := common V (fun i => by have := init i; omega)
  let R := fun i => N*M*Classical.choose (hq i)
  have diff : (N-1)*M*Q+M*Q=N*M*Q := by
    rw [← Nat.add_mul,← Nat.succ_mul,show (N-1).succ=N by omega]
  have lt := Nat.mul_pos (show 0<M by omega) pq
  have pd := Nat.mul_pos (show 0<N by omega) pq
  have z := congrArg (fun u => N*u) diff
  dsimp at z
  rw [Nat.mul_add,Nat.mul_comm N ((N-1)*M*Q),← Nat.mul_assoc N M Q] at z
  refine ⟨Q,R,pq,by decide,by omega,pd,?_,?_,by simp,?_,?_,?_⟩
  · rw [Nat.one_mul]; omega
  · have t := Nat.mul_le_mul_left (N*M*Q) (show 1≤N by omega)
    rw [Nat.mul_one,Nat.mul_comm _ N] at t
    omega
  · intro i
    unfold R
    rw [Nat.mul_left_comm,(Classical.choose_spec (hq i)).2]
  · intro j mem
    simp at mem
    subst j
    exact ⟨by decide,Nat.le_refl _,by rw [Nat.one_mul]; omega,fun _ _ q _ => q⟩
  · intro j _ i k _
    rw [Nat.one_mul,Nat.mul_right_comm]
    exact Nat.mul_le_mul_left _ (init i)

theorem origin_count {M : Nat} {P : Fin m → Nat → Prop}
    (hn : 2≤N) (pm : 2≤M) (init : ∀ i, M≤V i) (full : Full N V P)
    (keep : ∀ i k, P i k → ¬Low N (V i) k → i∈active) :
    N*((N-1)*M-N) < active.length*(2*((N-1)*M)) := by
  have order : N≤(N-1)*M := by
    have := Nat.mul_le_mul_left (N-1) pm
    omega
  obtain ⟨Q,R,pq,a⟩ := origin_data hn pm init
  have lim := count (active:=active) a full (by
    rintro i ⟨j,t,k,_,seen,hi,_⟩ _
    exact keep i k seen hi)
  exact Nat.lt_of_not_ge (fun z =>
    Nat.not_lt_of_le lim (origin_cost (by omega) pq order z))

theorem origin_win {M : Nat} (hn : 2≤N) (pm : 2≤M)
    (init : ∀ i, M≤V i) (keep : ∀ i, N<V i → i∈active)
    (cost : active.length*(2*((N-1)*M)) ≤ N*((N-1)*M-N)) : Win N V := by
  apply Classical.byContradiction
  intro bad
  exact Nat.not_lt_of_le cost (origin_count hn pm init (no_win_cover bad)
    (fun i _ _ hi => keep i (expensive hi (by have := init i; omega))))

theorem ninety (init : ∀ i, 2≤V i) (keep : ∀ i, 90<V i → i∈active)
    (cost : active.length≤22) : Win 90 V := by
  apply origin_win (by decide) (by decide : 2≤2) init keep
  omega
end Cross
#print axioms Cross.origin_cost
#print axioms Cross.origin_data
#print axioms Cross.origin_count
#print axioms Cross.origin_win
#print axioms Cross.ninety

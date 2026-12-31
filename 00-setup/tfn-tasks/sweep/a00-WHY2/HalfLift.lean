import LiftCount
namespace WhyTwo
open Chain ZBridge
variable {N g w D a k m : Nat}

private theorem common {U : Fin k → Nat} (pos : Pos U) :
    ∃ L, 0<L ∧ ∀ i, U i∣L := by
  induction k with
  | zero => exact ⟨1,by decide,fun i => Fin.elim0 i⟩
  | succ k ih =>
    obtain ⟨l,p,h⟩ := ih (U:=fun i => U i.succ) (fun i => pos i.succ)
    refine ⟨U 0*l,Nat.mul_pos (pos 0) p,?_⟩
    intro i
    cases i using Fin.cases with
    | zero => exact Nat.dvd_mul_right _ _
    | succ i => exact Nat.dvd_trans (h i) (Nat.dvd_mul_left _ _)

theorem initial (pn : 2≤N) (pg : 0<g) (pw : 0<w) (div : N*w∣g) :
    charge N 1 0 g w < 2*(g/N) := by
  obtain ⟨l,rfl⟩ := div
  have pl : 0<l := by
    by_cases e : l=0
    · simp [e] at pg
    · omega
  have hg : Nat.gcd (N*w*l) w=w := by
    rw [Nat.mul_comm N w,Nat.mul_assoc,Nat.gcd_comm,Nat.gcd_rec,Nat.mul_mod_right,Nat.gcd_zero_left]
  have e1 : N*w*l/w=N*l := by rw [Nat.mul_comm N w,Nat.mul_assoc,Nat.mul_div_cancel_left _ pw]
  have e2 : N*w*l/N=w*l := by rw [Nat.mul_assoc,Nat.mul_div_cancel_left _ (by omega)]
  have aux : (N*l-1)%N=N-1 := by
    have z : N*l-1=(N-1)+N*(l-1) := by
      rw [Nat.mul_sub_left_distrib,Nat.mul_one]
      have h := Nat.mul_le_mul_left N pl
      rw [Nat.mul_one] at h; omega
    rw [z,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt (by omega)]
  have t : width N 1 0 (N*l) (w/w) < 2*l := by
    simp only [width,shift,Nat.zero_mul,Nat.mul_zero,Nat.zero_add,Nat.mul_one,Nat.one_mul,aux]
    rw [Nat.div_lt_iff_lt_mul (by omega),Nat.mul_assoc,Nat.mul_comm l N]
    have h := Nat.mul_le_mul_left N pl
    rw [Nat.mul_one] at h
    omega
  unfold charge
  dsimp only
  rw [hg,e1,e2,Nat.mul_left_comm 2 w]
  exact Nat.mul_lt_mul_of_pos_left t pw

private theorem summed {I : Type} (s : List I) (f : I → Nat) (b : Nat)
    (cap : ∀ i, f i<b) : (s.map f).sum+s.length≤s.length*b := by
  induction s with
  | nil => simp
  | cons i s ih =>
    have := cap i
    rw [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul]
    omega

theorem half_time {U : Fin k → Nat} (pn : 2≤N) (pk : 0<k) (kn : 2*k≤N)
    (pos : Pos U) : Win N U := by
  obtain ⟨L,pl,div⟩ := common pos
  have pg := Nat.mul_pos (by omega : 0<N) pl
  have s := summed (List.finRange k) (fun i => charge N 1 0 (N*L) (U i))
    (2*((N*L)/N)) (fun i => initial pn pg (pos i) (Nat.mul_dvd_mul_left N (div i)))
  rw [List.length_finRange,Nat.mul_div_cancel_left _ (by omega : 0<N),← Nat.mul_assoc,Nat.mul_comm k 2] at s
  have h := Nat.mul_le_mul_right L kn
  have c : cost N 1 0 (N*L) U<N*L := by unfold cost;omega
  obtain ⟨j,lt,t⟩ := spare pn (by decide) pg c
  simp only [Nat.one_mul,Nat.add_zero] at t
  have p : 0<j := by
    have r := t ⟨0,pk⟩
    by_cases b : j=0
    · simp [b,ok] at r;omega
    · omega
  exact ⟨j,N*L,p,lt,t⟩

theorem unit_cost (pn : 2≤N) (pd : 0<D) (W : Fin m → Nat)
    (unit : ∀ i, Nat.gcd N (W i)=1) : cost N D a N W ≤ 2*m := by
  have s := summed (List.finRange m) (fun i => charge N D a N (W i)) 3 (by
    intro i
    simp only [charge,unit i,Nat.one_mul,Nat.div_one]
    exact Nat.lt_succ_of_le (ceiling pn pd (by omega)))
  rw [List.length_finRange,Nat.mul_comm m 3] at s
  unfold cost;omega

theorem unrestricted_half {U : Fin k → Nat} {W : Fin m → Nat} {I : Type} {V : I → Nat}
    (pn : 2≤N) (pk : 0<k) (kn : 2*k≤N) (mn : 2*m<N)
    (pos : Pos U) (unit : ∀ i, Nat.gcd N (W i)=1)
    (cover : ∀ i, (∃ j, V i=N*U j) ∨ (∃ j, V i=W j)) :
    Win N V := by
  obtain ⟨a,D,pa,ad,t⟩ := half_time pn pk kn pos
  have fee := unit_cost (a:=a) pn (by omega : 0<D) W unit
  obtain ⟨j,_,h⟩ := lift_time pn (by omega : 0<N) pa ad t cover (Nat.lt_of_le_of_lt fee mn)
  exact ⟨D*j+a,D*N,h⟩
end WhyTwo
#print axioms WhyTwo.initial
#print axioms WhyTwo.half_time
#print axioms WhyTwo.unit_cost
#print axioms WhyTwo.unrestricted_half

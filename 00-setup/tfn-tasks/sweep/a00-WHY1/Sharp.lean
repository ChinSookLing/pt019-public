import Premium
namespace WhyOne
open Chain Direct ZBridge Rise
variable {N x y a D : Nat}

private theorem separate (pd : 0<D) (xy : x<y)
    (sa : ok N (y-x) a D) :
    N*(a*x%D)/D ≠ N*(a*y%D)/D := by
  have e : (a*x%D+a*(y-x))%D=a*y%D := by
    rw [Nat.mod_add_mod,← Nat.mul_add,Nat.add_sub_of_le (by omega)]
  have f : (a*x%D+a*(y-x)%D)%D=a*y%D := by rw [Nat.add_mod_mod,e]
  have l := Nat.mod_lt (a*x) pd
  have v := Nat.mod_lt (a*(y-x)) pd
  have d1 := Nat.le_trans sa (Nat.mul_le_mul_left N (Nat.min_le_left _ _))
  have d2 := Nat.le_trans sa (Nat.mul_le_mul_left N (Nat.min_le_right _ _))
  rw [Nat.mul_sub_left_distrib] at d2
  let u := a*x%D
  let w := a*y%D
  have hu := Nat.div_add_mod (N*u) D
  have hw := Nat.div_add_mod (N*w) D
  have bu := Nat.mod_lt (N*u) pd
  have bw := Nat.mod_lt (N*w) pd
  change N*u/D ≠ N*w/D
  intro eq
  rw [eq] at hu
  have q : N*u+N*(a*(y-x)%D)=N*w ∨
      N*u+N*(a*(y-x)%D)=N*w+N*D := by
    by_cases h : a*x%D+a*(y-x)%D<D
    · rw [Nat.mod_eq_of_lt h] at f
      left
      rw [← Nat.mul_add]; exact congrArg (N*·) f
    · rw [Nat.mod_eq_sub_mod (by omega),Nat.mod_eq_of_lt (by omega)] at f
      right
      have g : u+a*(y-x)%D=w+D := by unfold u w; omega
      rw [← Nat.mul_add,← Nat.mul_add,g]
  omega

theorem sharp (pn : 2≤N) : ¬Win N (fun i : Fin N => i.val+1) := by
  rintro ⟨a,d,pa,ad,h⟩
  have pd : 0<d := by omega
  have u : ∀ x y, x<y → y≤N → N*(a*x%d)/d ≠ N*(a*y%d)/d := by
    intro x y xy yn
    apply separate pd xy
    have r := h ⟨y-x-1,by omega⟩
    dsimp at r
    rwa [show y-x-1+1=y-x by omega] at r
  have cnt : (List.range (N+1)).length ≤ (List.range N).length := by
    apply tickets (List.nodup_range _) (fun x i => x≤N ∧ N*(a*x%d)/d=i)
    · intro x hx
      have l := Nat.mod_lt (a*x) pd
      have r := Nat.mul_lt_mul_of_pos_left l (by omega : 0<N)
      have t := List.mem_range.mp hx
      exact ⟨_,List.mem_range.mpr ((Nat.div_lt_iff_lt_mul pd).mpr r),by omega,rfl⟩
    · rintro x y i ⟨lx,eq⟩ ⟨ly,eq'⟩
      rcases Nat.lt_trichotomy x y with l|l|l
      · exact False.elim (u x y l ly (eq.trans eq'.symm))
      · exact l
      · exact False.elim (u y x l lx (eq'.trans eq.symm))
  simp at cnt; omega

def Exact (N B : Nat) :=
  (∀ m, m<N → ∀ V : Fin m → Nat, Pos V → (∀ i, V i≤B) → Win N V) ∧
  (∃ V : Fin N → Nat, Pos V ∧ (∀ i, V i≤B) ∧ ¬Win N V)

theorem prime_exact {B : Nat} (pn : 2≤N) (pq : Prime x) (big : 3*N<2*x)
    (lim : x≤2*N) (lo : N≤B) (hi : B<x) : Exact N B := by
  constructor
  · intro m h V pv small
    exact below_prime pn pq big lim h pv (fun i => by have := small i; omega)
  · exact ⟨_,fun i => Nat.succ_pos _,fun i => by change i.val+1≤B; omega,sharp pn⟩
end WhyOne
#print axioms WhyOne.sharp
#print axioms WhyOne.prime_exact

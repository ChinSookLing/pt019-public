import Middle
namespace Rise
open Cross ZBridge
variable {N k j : Nat}

theorem shift_blocked (pn : 2≤N) (pk : 2≤k) (dv : k∣(N+1)*j+1) :
    ¬ok N (N+1) (N*j+1) (N*k) := by
  obtain ⟨r,h⟩ := dv
  have m : (N*j+1)*(N+1)=1+N*k*r := by
    have z := congrArg (fun u => N*u) h
    dsimp at z
    rw [Nat.mul_add,Nat.mul_one,Nat.mul_left_comm,← Nat.mul_assoc N k r] at z
    rw [Nat.add_mul,Nat.one_mul,Nat.mul_comm (N*j)]
    omega
  have g := Nat.mul_le_mul_left N pk
  rw [Nat.mul_two] at g
  unfold ok
  rw [m,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt (by omega)]
  rw [Nat.min_eq_left (by omega),Nat.mul_one]
  omega

def fails46 (a D : Nat) : Prop :=
  ¬∀ i, D≤46*min ((a*ex46 i)%D) (D-(a*ex46 i)%D)
instance (a D : Nat) : Decidable (fails46 a D) := by unfold fails46; infer_instance

set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
theorem table46 : ∀ r : Fin 45, let d := r.val+2
    fails46 1 d ∧ fails46 (2*46+1) (2*46*d) ∧ fails46 (4*46+1) (4*46*d) ∧
    fails46 (3*46-1) (3*46*d) ∧ fails46 (4*46-1) (4*46*d) := by
  decide

theorem samples_miss : ¬Found 46 ex46 := by
  have no (a D) (z : fails46 a D) (h : ∀ i, ok 46 (ex46 i) a D) : False := by
    apply z
    intro i
    exact h i
  have g (d : Nat) (pd : 2≤d) (hd : d≤46) :
      fails46 1 d ∧ fails46 (2*46+1) (2*46*d) ∧ fails46 (4*46+1) (4*46*d) ∧
      fails46 (3*46-1) (3*46*d) ∧ fails46 (4*46-1) (4*46*d) := by
    have t := table46 ⟨d-2,by omega⟩
    dsimp only at t
    rw [Nat.sub_add_cancel pd] at t
    exact t
  rintro ⟨a,D,s,_,_,okall⟩
  cases s with
  | shift k j pk _ _ dv =>
    have e : ex46 ⟨34,by decide⟩=46+1 := by decide
    have v := okall ⟨34,by decide⟩
    rw [e] at v
    exact shift_blocked (by decide) pk dv v
  | unit d pd hd => exact no _ _ (g _ pd hd).1 okall
  | plus r d hr pd hd =>
    rcases hr with rfl|rfl
    · exact no _ _ (g d pd hd).2.1 okall
    · exact no _ _ (g d pd hd).2.2.1 okall
  | minus r d hr pd hd =>
    rcases hr with rfl|rfl
    · exact no _ _ (g d pd hd).2.2.2.1 okall
    · exact no _ _ (g d pd hd).2.2.2.2 okall
end Rise
#print axioms Rise.shift_blocked
#print axioms Rise.table46
#print axioms Rise.samples_miss

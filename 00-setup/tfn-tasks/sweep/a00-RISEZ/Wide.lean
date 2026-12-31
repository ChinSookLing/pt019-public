import Triple
namespace Rise
open Chain Cross ZBridge
variable {N m : Nat} {V : Fin m → Nat}

theorem grow (pn : 44≤N) (pv : Pos V) (cap : ∀ i, 4*V i+120≤9*N)
    (sep : ∀ b, N/6≤b → b<N → Has V (N+1+b) → ¬Has V b)
    (clear : ∀ b, N≤2*b+40 → b≤N → ¬Has V b)
    (bad : ¬Found N V) {t : Nat} (pt : Pow3 t)
    (z d : Nat) (rel : 2*d+z=N+1) (pz : 0<z)
    (lo : 2*N≤5*(t*z)) (hi : 2*(t*z)≤N) (a : ¬Has V d) : False := by
  induction pt generalizing z d with
  | one =>
    rw [Nat.one_mul] at lo hi
    have b := clear (2*d) (by omega) (by omega)
    have c := clear (3*d) (by omega) (by omega)
    exact c (triple pn pv cap (by omega) (by omega) (Or.inr (by omega)) bad a b)
  | @step u pu ih =>
    obtain ⟨size,rg⟩ := region pu lo hi
    have b := clear (2*d) (by omega) (by omega)
    have c := triple pn pv cap (by omega) (by omega) (by omega) bad a b
    let y := 3*d-(N+1)
    have e : N+1+y=3*d := by unfold y; omega
    have miss : ¬Has V y := sep y (by omega) (by omega) (by rw [e]; exact c)
    have eq : u*(3*z)=3*u*z := by rw [Nat.mul_comm 3 u,Nat.mul_assoc]
    exact ih (3*z) y (by omega) (by omega) (by rw [eq]; exact lo) (by rw [eq]; exact hi) miss

theorem wide_win (pn : 60≤N) (pv : Pos V) (cap : ∀ i, 4*V i+120≤9*N)
    (missing : ¬Has V N)
    (sep : ∀ b, N/6≤b → b<N → Has V (N+1+b) → ¬Has V b) : Found N V := by
  apply Classical.byContradiction
  intro bad
  have clear := top_band (by omega : 44≤N) pv cap missing
    (fun b lb bn => sep b (by omega) bn) bad
  obtain ⟨t,z,pt,pz,zl,par,lo,hi⟩ := seed (by omega : 30≤N)
  let d := (N+1-z)/2
  have rel : 2*d+z=N+1 := by unfold d; omega
  exact grow (by omega : 44≤N) pv cap sep clear bad pt z d rel pz lo hi (clear d (by omega) (by omega))

def Limit (N : Nat) (V : Fin m → Nat) :=
  (∀ i, 7*V i≤15*N) ∨ (∀ i, 4*V i+120≤9*N)

theorem gap_solution (pn : 44≤N) (pv : Pos V) (cap : Limit N V)
    (missing : ¬Has V N)
    (sep : ∀ b, N/6≤b → b<N → Has V (N+1+b) → ¬Has V b) : Found N V := by
  rcases cap with h|h
  · exact interval_win pn pv h missing sep
  · by_cases ok : 60≤N
    · exact wide_win ok pv h missing sep
    · exact interval_win pn pv (fun i => by have := h i; omega) missing sep

theorem prime_solution (pn : 44≤N) (len : m<N) (pv : Pos V)
    (cap : Limit N V) (p : Prime (N+1)) (none : ∀ i, ¬(N+1)∣V i) :
    Found N V := by
  apply Classical.byContradiction
  intro bad
  have pack := forced p pv (by
    intro i
    rcases cap with h|h <;> have := h i <;> omega) none bad
  exact bad (gap_solution pn pv cap (top_missing (by omega) len pack)
    (fun _ _ _ => paired (by omega) len pack))

theorem D3 (pn : 44≤N) (pv : Pos V) (cap : Limit N V)
    (cases : (m<N ∧ Prime (N+1) ∧ ∀ i, ¬(N+1)∣V i) ∨
      (¬Has V N ∧ ∀ b, N/6≤b → b<N → Has V (N+1+b) → ¬Has V b)) :
    ∃ a D, Sample N a D ∧ 0<a ∧ a<D ∧ D≤4*N*N ∧ ∀ i, ok N (V i) a D := by
  have h : Found N V := by
    rcases cases with ⟨l,p,none⟩ | ⟨miss,sep⟩
    · exact prime_solution pn l pv cap p none
    · exact gap_solution pn pv cap miss sep
  obtain ⟨a,D,s,pa,ad,b⟩ := h
  exact ⟨a,D,s,pa,ad,den_bound (by omega) s,b⟩
end Rise
#print axioms Rise.grow
#print axioms Rise.wide_win
#print axioms Rise.gap_solution
#print axioms Rise.prime_solution
#print axioms Rise.D3

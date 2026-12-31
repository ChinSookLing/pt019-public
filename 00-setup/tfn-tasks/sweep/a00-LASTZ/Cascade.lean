import Steps
namespace Rise
open Chain Cross ZBridge
variable {N m : Nat} {V : Fin m → Nat}

theorem descend (pn : 4≤N) (pv : Pos V) (cap : ∀ i, 7*V i≤15*N)
    (missing : ¬Has V N)
    (sep : ∀ b, 3*N/7≤b → b<N → Has V (N+1+b) → ¬Has V b) (bad : ¬Found N V) (x : Nat)
    (lo : 3*N/7≤x) (hi : x≤N) : ¬Has V x := by
  suffices h : ∀ t : Nat, ∀ b, N-b=t → 3*N/7≤b → b≤N → ¬Has V b from h _ x rfl lo hi
  intro t
  induction t using Nat.strongRecOn with
  | ind t ih =>
    intro b eq l u
    by_cases z : b=N
    · subst b
      exact missing
    have lower : 30*N<21*(N+1+b) := by omega
    let y := (N+1+b+1)/2
    have ev : N+1+b=2*y ∨ N+1+b=2*y-1 := by unfold y; omega
    have byn : b<y ∧ y≤N := by unfold y; omega
    have sy : ¬Has V y := ih (N-y) (by omega) y rfl (by omega) (by omega)
    have v : Has V (N+1+b) := by
      rcases ev with h|h
      · rw [h]
        exact even_step (by omega) (by omega) bad pv (fun i => by have := cap i; omega) sy
      · rw [h]
        have sx : ¬Has V (y-1) :=
          ih (N-(y-1)) (by omega) (y-1) rfl (by omega) (by omega)
        exact odd_step (by omega) (by omega) bad pv (fun i => by have := cap i; omega)
          (fun i => by have := cap i; omega) sy sx
    exact sep b l (by omega) v
end Rise
#print axioms Rise.descend

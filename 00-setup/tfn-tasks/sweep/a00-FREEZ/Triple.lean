import Orbit
namespace Rise
open Chain Cross ZBridge
variable {N m : Nat} {V : Fin m → Nat}

theorem top_band (pn : 44≤N) (pv : Pos V) (cap : ∀ i, 4*V i+120≤9*N)
    (missing : ¬Has V N)
    (sep : ∀ b, N≤2*b+40 → b<N → Has V (N+1+b) → ¬Has V b) (bad : ¬Found N V) (x : Nat)
    (lo : N≤2*x+40) (hi : x≤N) : ¬Has V x := by
  suffices h : ∀ t : Nat, ∀ b, N-b=t → N≤2*b+40 → b≤N → ¬Has V b from h _ x rfl lo hi
  intro t
  induction t using Nat.strongRecOn with
  | ind t ih =>
    intro b eq l u
    by_cases z : b=N
    · subst b
      exact missing
    have lower : 9*N<6*(N+1+b)+120 := by omega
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

theorem plus_four {w l d : Nat} (_pn : 44≤N) (dn : 2*d≤N) (pw : 0<w)
    (small : 4*w≤9*N) (lim : w+1<5*d)
    (hit : Arc N w l (4*N+1) (4*N*d)) :
    w=d ∨ w=2*d ∨ w=3*d := by
  have a : N*l*(4*N*d)=N*((4*N)*(d*l)) := by
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  have b : N*(4*N+1)*w=N*(4*N*w+w) := by
    rw [Nat.mul_assoc,Nat.add_mul,Nat.one_mul]
  have c : 4*N*d=N*(4*d) := by
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  unfold Arc at hit
  rw [a,b,c,← Nat.mul_add,← Nat.mul_add] at hit
  have f := Nat.lt_of_mul_lt_mul_left hit.1
  have g := Nat.lt_of_mul_lt_mul_left hit.2
  have le : w≤d*l := by
    by_cases h : d*l<w
    · have s := Nat.mul_le_mul_left (4*N) (show d*l+1≤w by omega)
      rw [Nat.mul_add,Nat.mul_one] at s; omega
    · omega
  have low : d*l<5*d := by
    by_cases h : w+2≤d*l
    · have s := Nat.mul_le_mul_left (4*N) h
      rw [Nat.mul_add,Nat.mul_two] at s; omega
    · omega
  have v : l<5 := Nat.lt_of_mul_lt_mul_left
    (by rw [Nat.mul_comm d 5]; exact low : d*l<d*5)
  have c4 : d*l≤4*d := by
    rw [Nat.mul_comm 4 d]
    exact Nat.mul_le_mul_left d (by omega)
  have eq : w=d*l := by
    by_cases h : w<d*l
    · have s := Nat.mul_le_mul_left (4*N) (show w+1≤d*l by omega)
      rw [Nat.mul_add,Nat.mul_one] at s; omega
    · omega
  rw [← eq] at g
  have l4 : l<4 := Nat.lt_of_mul_lt_mul_left
    (by rw [← eq,Nat.mul_comm d 4]; omega : d*l<d*4)
  have z : l=0 ∨ l=1 ∨ l=2 ∨ l=3 := by omega
  rcases z with rfl|rfl|rfl|rfl <;> rw [Nat.mul_comm d] at eq <;> omega

theorem triple {d : Nat} (pn : 44≤N) (pv : Pos V) (cap : ∀ i, 4*V i+120≤9*N)
    (pd : 2≤d) (dn : 2*d≤N) (band : 18*(N+1-2*d)≤N ∨ 2*N≤15*(N+1-2*d))
    (bad : ¬Found N V) (a : ¬Has V d) (b : ¬Has V (2*d)) : Has V (3*d) := by
  rcases band with hi|lo
  · have u := Nat.mul_le_mul_left (4*N) pd
    rw [Nat.mul_two] at u
    obtain ⟨i,l,_,hit⟩ := blocked bad (.plus 4 d (Or.inr rfl) pd (by omega)) (by omega) (by omega)
    have c := cap i
    rcases plus_four pn dn (pv i) (by omega) (by omega) hit with h|h|h
    · exact False.elim (a ⟨i,h⟩)
    · exact False.elim (b ⟨i,h⟩)
    · exact ⟨i,h⟩
  · obtain ⟨r,pr,qr,z⟩ := small_mult (by omega : 2≤N) pd (by omega)
      (Or.inr rfl : 4=3 ∨ 4=4) pv (fun i => by have := cap i; omega) bad
    have w : r=1 ∨ r=2 ∨ r=3 := by omega
    rcases w with rfl|rfl|rfl
    · rw [Nat.one_mul] at z; exact False.elim (a z)
    · exact False.elim (b z)
    · exact z
end Rise
#print axioms Rise.top_band
#print axioms Rise.plus_four
#print axioms Rise.triple

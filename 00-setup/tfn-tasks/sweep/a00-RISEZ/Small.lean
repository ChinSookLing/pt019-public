import Cascade
namespace Rise
open Chain Cross ZBridge
variable {N m K d w l : Nat} {V : Fin m → Nat}

theorem low_hit (_pd : 2≤d) (_pk : 2≤K) (_kn : K*N=K*d+K*(N-d))
    (pos : 0<w) (size : w+K*d≤K*N) (hit : Arc N w l (K*N-1) (K*N*d)) :
    ∃ b, 0<b ∧ b<K ∧ w=b*d := by
  have pe : 0<K*N := by omega
  have x := congrArg (fun t => N*t*w) (show K*N-1+1=K*N by omega)
  dsimp at x
  rw [Nat.mul_add,Nat.mul_one,Nat.add_mul] at x
  have g : N*l*(K*N*d)=N*(K*N*(l*d)) := by
    simp only [Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm]
  have h : K*N*d=N*(K*d) := by
    simp only [Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm]
  unfold Arc at hit
  rw [g,h] at hit
  have r : N*(K*N*(l*d)+w)<N*(K*N*w+K*d) := by
    rw [Nat.mul_add,Nat.mul_add N (K*N*w),← Nat.mul_assoc N (K*N) w]
    omega
  have s : N*(K*N*w)<N*(K*N*(l*d)+w+K*d) := by
    rw [← Nat.mul_assoc N (K*N) w,Nat.mul_add,Nat.mul_add N (K*N*(l*d)) w]
    omega
  have a := Nat.lt_of_mul_lt_mul_left r
  have b := Nat.lt_of_mul_lt_mul_left s
  have eq : w=l*d := by
    rcases Nat.lt_trichotomy w (l*d) with u|u|u
    · have z := Nat.mul_le_mul_left (K*N) (show w+1≤l*d by omega)
      rw [Nat.mul_add,Nat.mul_one] at z; omega
    · exact u
    · have z := Nat.mul_le_mul_left (K*N) (show l*d+1≤w by omega)
      rw [Nat.mul_add,Nat.mul_one] at z; omega
  have pl : 0<l := by
    by_cases z : l=0
    · rw [z,Nat.zero_mul] at eq; omega
    · omega
  rw [← eq] at a
  have lt := Nat.lt_of_mul_lt_mul_right (show l*d<K*d by omega)
  exact ⟨l,pl,lt,eq⟩

theorem small_mult (pn : 2≤N) (pd : 2≤d) (dn : d≤N) (ks : K=3 ∨ K=4)
    (pv : Pos V) (size : ∀ i, V i+K*d≤K*N) (bad : ¬Found N V) :
    ∃ b, 0<b ∧ b<K ∧ Has V (b*d) := by
  have pk : 2≤K := by omega
  have p := Nat.mul_le_mul pk pn
  have a := Nat.mul_le_mul_left (K*N) pd
  rw [Nat.mul_two] at a
  obtain ⟨i,l,_,hit⟩ := blocked bad (.minus K d ks pd dn) (by omega) (by omega)
  have eq : K*N=K*d+K*(N-d) := by rw [← Nat.mul_add,Nat.add_sub_of_le dn]
  obtain ⟨b,u,v,z⟩ := low_hit pd pk eq (pv i) (size i) hit
  exact ⟨b,u,v,i,z⟩
end Rise
#print axioms Rise.low_hit
#print axioms Rise.small_mult

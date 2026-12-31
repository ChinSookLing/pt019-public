import Std
namespace A00K34

/-- The denominator is N*M, the numerator is M+1. "Band" checks a circle
    without division: distance to either neighboring multiple is at least M. -/
def Band (N M w : Nat) : Prop :=
  ∃ j : Nat, j*(N*M)+M ≤ w*(M+1) ∧ w*(M+1)+M ≤ (j+1)*(N*M)

theorem proper (N M : Nat) (hn : 3 ≤ N) (hm : 1 ≤ M) :
    0 < M+1 ∧ M+1 < N*M := by
  have b := Nat.mul_le_mul_right M hn
  omega

theorem ladder (N M w k : Nat) (hn : 3 ≤ N) (hk : w = k*N+1) (hw : w ≤ M) :
    Band N M w := by
  refine ⟨k, ?_, ?_⟩
  · have e : w*(M+1) = k*(N*M)+M+w := by
      rw [Nat.mul_add, Nat.mul_one, hk, Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
    omega
  · have e : w*(M+1) = k*(N*M)+M+w := by
      rw [Nat.mul_add, Nat.mul_one, hk, Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
    have b := Nat.mul_le_mul_right M hn
    rw [Nat.add_mul, Nat.one_mul]
    omega

theorem cluster (N M i k : Nat) (hk : M = k*N) (hi : i+3 ≤ N) (hb : i ≤ M) :
    Band N M (M+i) := by
  have e : (M+i)*(M+1) = k*(N*M)+i*M+M+i := by
    rw [Nat.mul_add, Nat.mul_one, Nat.add_mul, ← Nat.mul_assoc k N M, ← hk, Nat.add_assoc (M*M+i*M)]
  have b := Nat.mul_le_mul_right M hi
  rw [Nat.add_mul] at b
  refine ⟨k, by omega, ?_⟩
  rw [Nat.add_mul k 1 (N*M), Nat.one_mul]
  omega

theorem wall (M d a : Nat) (hd : d ∣ M) : (a*M)%d = 0 :=
  Nat.mod_eq_zero_of_dvd (Nat.dvd_trans hd (Nat.dvd_mul_left M a))

/-- The left margin is strict for blocking. -/
def charge (N w q a D j : Nat) : Nat :=
  let r := (w*(a*q+j*D))%(q*D)
  if N*min r (q*D-r) < q*D then 1 else 0
def load (N q a D : Nat) (ws : List Nat) : Nat :=
  (ws.map (fun w => ((List.range q).map (charge N w q a D)).sum)).sum
def exits (N q : Nat) (ws : List Nat) : Bool :=
  ws.all fun w => (List.range w).all fun k =>
    decide (q ≤ load N q (N*k+1) (N*w) ws)

def nine : List Nat := [1,2,3,4,5,7,8,9]
set_option maxRecDepth 12000
set_option maxHeartbeats 2400000
theorem mask2 : exits 9 2 nine = true := by decide
theorem mask3 : exits 9 3 nine = true := by decide
theorem large_prime_cost (p : Nat) (hp : 11 ≤ p) :
    p ≤ 8*((2*p-1)/9) := by omega

#print axioms proper
#print axioms ladder
#print axioms cluster
#print axioms wall
#print axioms mask2
#print axioms mask3
#print axioms large_prime_cost
end A00K34

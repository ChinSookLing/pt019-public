-- Lean 4.16 core. Integer bookkeeping only.
namespace Batch
theorem split (n K T S x : Nat) (hT : n=T+2*K+1) (hK : K≥S)
    (hx : T<x ∧ x<n) (hn : 12*K+10 ≤ n) :
    2*x>n ∧ n-x≤2*K ∧ 8*K<x ∧ 2*S<x := by omega

theorem removed (d T S s u : Nat) (hd : T<d) (hs : S≤s ∧ s<2*S)
    (hu : u+2*S≤2*T) : u+s<2*d := by omega

theorem cuts (n K J S x : Nat) (hj : 2*K+S+2≤J)
    (hx : 2*n<x+4*K+2+2*S) : 2*n<x+2*J+1 := by omega

theorem shortfall (n N r K Ktop x : Nat)
    (hn : N≤n+r) (hu : K≤Ktop)
    (hx : x+4*Ktop+2+2*r≤2*N) :
    x+4*K+2≤2*n := by omega

-- Z = 2^(R+1). S ≥ 1024 r² Z². Cleared lower bound
-- S/Z - Z > 2 r (S/(16 r Z) + 1).
theorem units (r Z S : Nat) (hr : r≥1) (hZ : Z≥1)
    (hs : 1024*((r*Z)*(r*Z))≤S) :
    S+8*(Z*Z)+16*(r*Z)<8*S := by
  have hh : Z≤r*Z := by
    have := Nat.mul_le_mul_right Z hr
    omega
  have h1 := Nat.mul_le_mul hh hh
  have h2 := Nat.mul_le_mul_left (r*Z) (show 1≤r*Z by omega)
  omega

-- For n ≥ S, total fractional coverage ≤ 10 r Dstar / S.
theorem shifts (r Z S : Nat) (hr : r≥1) (hZ : Z≥1)
    (hs : 1024*((r*Z)*(r*Z))≤S) : 10*r*(16*r*Z)<S := by
  have h1 := Nat.mul_le_mul_right Z hr
  have h2 := Nat.mul_le_mul_left r hZ
  rw [Nat.mul_one] at h2
  have h3 := Nat.mul_le_mul h2 (Nat.le_refl (r*Z))
  have h4 := Nat.mul_le_mul_left (r*Z) (show 1≤r*Z by omega)
  rw [Nat.mul_assoc 16, ← Nat.mul_assoc (10*r) 16, Nat.mul_comm (10*r) 16,
    ← Nat.mul_assoc 16 10 r, Nat.mul_assoc (16*10)]
  omega

#print axioms split
#print axioms removed
#print axioms cuts
#print axioms shortfall
#print axioms units
#print axioms shifts
end Batch

namespace Batch
theorem top_window (n K T b x y u : Nat)
    (_hn : n ≥ 12*K+10) (ht : n = T+2*K+1)
    (hb : 4*K ≤ b+1) (hx : b<x ∧ x≤T) (hu : b<u ∧ u≤T)
    (hy : y+u=n+T+1) (hd : x<u+2*K ∧ u<x+2*K) :
    n<y ∧ y<2*T+2 ∧ 2*T+1<x+y ∧ x+y<2*n ∧
    2*n<x+y+x ∧ 2*n<x+y+y ∧ 2*n<3*(T+1) := by omega

theorem top_count (n z h a b c t : Nat) (hn : n≥1) (ht : b≤t ∧ t≤n)
    (ha : a+z=b) (hc : c≥t-b)
    (hbudget : a+c+(n-t)+h≤n-1) : h<z := by omega

#print axioms top_window
#print axioms top_count
end Batch

-- PT-019. Local arithmetic for the two-row extension. Lean 4.16 core.
namespace Christmas

-- The smaller missing side expands strictly, unless one side is empty.
theorem opposite (k a b : Nat) (ha : a ≤ k) (hb : b ≤ k)
    (left : 0 < a → 2*a ≤ k → a+b < k)
    (right : 0 < b → 2*b ≤ k → a+b < k)
    (half : k%2=0 → k>0 → 2*a≥k → 2*b≥k → False)
    (he : k%2=0) :
    a+b ≤ k ∧ (a+b = k → a = 0 ∨ b = 0) := by
  constructor
  · by_cases h : a+b ≤ k
    · exact h
    · have p : 0 < a := by omega
      have q : 0 < b := by omega
      have u := left p
      have v := right q
      have w := half he (by omega)
      by_cases ha1 : 2*a ≤ k
      · exact False.elim (by have := u ha1; omega)
      by_cases hb1 : 2*b ≤ k
      · exact False.elim (by have := v hb1; omega)
      exact False.elim (w (by omega) (by omega))
  · intro _
    by_cases h : a=0
    · exact Or.inl h
    · have u := left (by omega)
      have v := right
      omega

-- Two full parity blocks require at least their common length in rows.
theorem rows (k a b c d x y : Nat)
    (ha : a+b ≤ k) (hc : c+d ≤ k)
    (hx : x+a+c=2*k) (hy : y+b+d=2*k) :
    x+y ≥ 2*k ∧ (x+y=2*k → a+b=k ∧ c+d=k) := by omega

theorem window (N K T x u y : Nat) (ht : T+2*K+1=N)
    (hy : y+u=N+T+1) (hu : 1≤u ∧ u≤T)
    (_hx : x≤T) (ha : x < u+2*K) (hb : u < x+2*K) :
    N < y ∧ y ≤ N+T ∧ 2*T+1 < x+y ∧ x+y < 2*N := by omega

theorem early (N K T x y : Nat) (ht : T+2*K+1=N)
    (hx : 1≤x ∧ x<2*K) (hy : 2*T+2 ≤ y ∧ y ≤ 2*T+2*K+1) :
    2*T+1 < x+y ∧ x+y < 2*N ∧ y≤N+T := by omega

-- If a row count is short, missing large entries must outnumber exceptions.
theorem deficit (N T r charged upper holes base : Nat)
    (hcount : base+r≤N-1) (hn : 0<N)
    (hlo : T≤charged) (hhi : T+upper+holes=N)
    (hsep : charged+upper≤base) : r<holes := by omega

-- Three nested choices of the cutoff. At most two speeds can be above the lowest.
theorem cuts (N K x y : Nat) (_hk : K≥1) :
    ((x+4*K+2 ≤ 2*N ∨ x+2*K+1 > 2*N) ∧
     (y+4*K+2 ≤ 2*N ∨ y+2*K+1 > 2*N)) ∨
    ((x+8*K+10 ≤ 2*N ∨ x+4*K+5 > 2*N) ∧
     (y+8*K+10 ≤ 2*N ∨ y+4*K+5 > 2*N)) ∨
    ((x+16*K+26 ≤ 2*N ∨ x+8*K+13 > 2*N) ∧
     (y+16*K+26 ≤ 2*N ∨ y+8*K+13 > 2*N)) := by omega

theorem shared (d e v : Nat) (h : d < e) (hd : d ∣ v) (he : e ∣ v) (hv : 0<v) :
    d*e ≤ v*(e-d) := by
  obtain ⟨a,ha⟩ := hd
  obtain ⟨b,hb⟩ := he
  have lt : b < a := by
    by_cases bb : b=0
    · simp [bb] at hb
      omega
    by_cases ba : b < a
    · exact ba
    · have q := Nat.mul_lt_mul_of_pos_right h (Nat.pos_of_ne_zero bb)
      have r := Nat.mul_le_mul_left d (Nat.le_of_not_gt ba)
      omega
  have z := Nat.mul_le_mul_left (d*e) (show 1+b ≤ a by omega)
  rw [Nat.mul_add, Nat.mul_one, Nat.mul_assoc d e b, ←hb,
      Nat.mul_comm d v, Nat.mul_comm d e, Nat.mul_assoc e d a, ←ha, Nat.mul_comm e v] at z
  have z2 := congrArg (fun x : Nat => v*x) (Nat.sub_add_cancel (show d ≤ e by omega))
  simp only [Nat.mul_add] at z2
  rw [Nat.mul_comm e d] at z
  omega

-- The two large-hole cases, after clearing denominators.
theorem long_step (N d e : Nat) (hd : d+3 ≤ e) (he : e≤N) :
    4*(d-1) ≤ (N-4)*(e-d+1) := by
  have h := Nat.mul_le_mul_left (N-4) (show 4 ≤ e-d+1 by omega)
  omega

theorem short_step (N d e : Nat) (hn : N≥12) (hd : d < e) (he : e < N)
    (h : e ≤ d+2) : 4*(e-d) ≤ (N-4)*(N-e) := by
  have k := Nat.mul_le_mul_left (N-4) (show 1 ≤ N-e by omega)
  omega

theorem near_end (N K T d s : Nat) (hk : K≥4) (ht : N=T+2*K+1)
    (hd : d+2≥N ∧ d<N) (hs : 6≤s ∧ s≤2*K+5) (hn : N≥4*K+8) :
    s<d ∧ 2*T < 2*d-s ∧ 4*(d-s) ≤ 7*(N-4) := by omega

#print axioms opposite
#print axioms rows
#print axioms window
#print axioms early
#print axioms deficit
#print axioms cuts
#print axioms shared
#print axioms long_step
#print axioms short_step
#print axioms near_end
end Christmas

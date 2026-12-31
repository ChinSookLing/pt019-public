import Std

/- PT-019 MC1 / Chains | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00MCChains
set_option autoImplicit false

-- A scaled coordinate c = w*x is safe relative to denominator d.
def Safe (c d : Int) : Prop :=
  ∃ k : Int, d ≤ 8*(c-d*k) ∧ 8*(c-d*k) ≤ 7*d

def Inner (c d : Int) : Prop :=
  ∃ k : Int, d ≤ 4*(c-d*k) ∧ 4*(c-d*k) ≤ 3*d

def OddSpeed (w : Int) : Prop := ∃ t : Int, w = t+t+1

theorem weaken (c d : Int) (hd : 0 < d) (h : Inner c d) : Safe c d := by
  obtain ⟨k, hk⟩ := h
  exact ⟨k, by omega⟩

-- The two children have phase numerators r and r+d in some order.
theorem phases (w x d k : Int) (hw : OddSpeed w) :
    ∃ i j : Int,
      (w*x-(d+d)*i = w*x-d*k ∧
       w*(x+d)-(d+d)*j = w*x-d*k+d) ∨
      (w*x-(d+d)*i = w*x-d*k+d ∧
       w*(x+d)-(d+d)*j = w*x-d*k) := by
  obtain ⟨t, ht⟩ := hw
  obtain ⟨z, parity⟩ : ∃ z : Int, k = z+z ∨ k = z+z+1 :=
    ⟨k/2, by omega⟩
  -- R2. Normalize only the required products. Keep the even and odd
  -- witnesses separate, with each equality proved on its own.
  have wd : w*d = (d+d)*t+d := by
    rw [ht, Int.add_mul (t+t) 1 d, Int.one_mul d, Int.add_mul t t d,
      Int.mul_comm t d, Int.add_mul d d t]
  have shift : w*(x+d) = w*x+((d+d)*t+d) := by
    rw [Int.mul_add w x d, wd]
  have twice : d*(z+z) = (d+d)*z := by
    rw [Int.mul_add d z z, Int.add_mul d d z]
  rcases parity with h | h
  · have hk : d*k = (d+d)*z := by rw [h, twice]
    have hj : (d+d)*(z+t) = (d+d)*z+(d+d)*t := Int.mul_add (d+d) z t
    refine ⟨z, z+t, Or.inl ⟨?_, ?_⟩⟩
    · rw [hk]
    · omega
  · have hk : d*k = (d+d)*z+d := by
      rw [h, Int.mul_add d (z+z) 1, twice, Int.mul_one d]
    have hj : (d+d)*(z+t+1) = (d+d)*z+(d+d)*t+(d+d) := by
      rw [Int.mul_add (d+d) (z+t) 1, Int.mul_one (d+d), Int.mul_add (d+d) z t]
    refine ⟨z, z+t+1, Or.inr ⟨?_, ?_⟩⟩
    · omega
    · omega

theorem one_inner (w x d : Int) (hw : OddSpeed w) (h : Safe (w*x) d) :
    Inner (w*x) (d+d) ∨ Inner (w*(x+d)) (d+d) := by
  obtain ⟨k, hk⟩ := h
  obtain ⟨i,j,alt⟩ := phases w x d k hw
  by_cases half : 2*(w*x-d*k) ≤ d
  · rcases alt with h₁ | h₂
    · exact Or.inr ⟨j, by omega⟩
    · exact Or.inl ⟨i, by omega⟩
  · rcases alt with h₁ | h₂
    · exact Or.inl ⟨i, by omega⟩
    · exact Or.inr ⟨j, by omega⟩

theorem both_safe (w x d : Int) (hw : OddSpeed w) (h : Inner (w*x) d) :
    Safe (w*x) (d+d) ∧ Safe (w*(x+d)) (d+d) := by
  obtain ⟨k, hk⟩ := h
  obtain ⟨i,j,alt⟩ := phases w x d k hw
  exact ⟨⟨i, by omega⟩, ⟨j, by omega⟩⟩

def State (a b x d : Int) : Prop :=
  Safe (a*x) d ∧ Safe (b*x) d ∧ (Inner (a*x) d ∨ Inner (b*x) d)

theorem step (a b x d : Int) (ha : OddSpeed a) (hb : OddSpeed b)
    (hd : 0 < d) (h : State a b x d) :
    ∃ y : Int, (y = x ∨ y = x+d) ∧ State a b y (d+d) := by
  obtain ⟨sa,sb,inside⟩ := h
  have dd : 0 < d+d := by omega
  rcases inside with ia | ib
  · have p := both_safe a x d ha ia
    rcases one_inner b x d hb sb with v | v
    · exact ⟨x, Or.inl rfl, p.1, weaken _ _ dd v, Or.inr v⟩
    · exact ⟨x+d, Or.inr rfl, p.2, weaken _ _ dd v, Or.inr v⟩
  · have p := both_safe b x d hb ib
    rcases one_inner a x d ha sa with v | v
    · exact ⟨x, Or.inl rfl, weaken _ _ dd v, p.1, Or.inl v⟩
    · exact ⟨x+d, Or.inr rfl, weaken _ _ dd v, p.2, Or.inl v⟩

def Chain (w x d : Int) : Nat → Prop
  | 0 => Safe (w*x) d
  | h+1 => Safe (w*x) d ∧ Chain (w+w) x d h

theorem carry_one (w x y d : Int) (choice : y = x ∨ y = x+d)
    (h : Safe (w*x) d) : Safe ((w+w)*y) (d+d) := by
  obtain ⟨k, hk⟩ := h
  rcases choice with c | c
  · subst y
    refine ⟨k, ?_⟩
    simp only [Int.add_mul]
    omega
  · subst y
    refine ⟨k+w, ?_⟩
    simp only [Int.add_mul, Int.mul_add, Int.mul_comm] at hk ⊢
    omega

theorem carry (w x y d : Int) (choice : y = x ∨ y = x+d) (h : Nat) :
    Chain w x d h → Chain (w+w) y (d+d) h := by
  induction h generalizing w with
  | zero => exact carry_one w x y d choice
  | succ h ih =>
    simp only [Chain]
    intro hp
    exact ⟨carry_one w x y d choice hp.1, ih (w+w) hp.2⟩

theorem start (w : Int) (hw : OddSpeed w) : Inner (w*1) 2 := by
  obtain ⟨t,h⟩ := hw
  refine ⟨t, ?_⟩
  simp only [Int.mul_one]
  omega

-- The threshold is fixed at 1/8 for both entire chains, of arbitrary length.
theorem two_chains (a b : Int) (ha : OddSpeed a) (hb : OddSpeed b) (h : Nat) :
    ∃ x d : Int, 0 < x ∧ x < d ∧ State a b x d ∧
      Chain a x d h ∧ Chain b x d h := by
  induction h with
  | zero =>
    have ia := start a ha
    have ib := start b hb
    have sa := weaken _ _ (by decide : (0:Int) < 2) ia
    have sb := weaken _ _ (by decide : (0:Int) < 2) ib
    exact ⟨1, 2, by decide, by decide, ⟨sa, sb, Or.inl ia⟩, sa, sb⟩
  | succ h ih =>
    obtain ⟨x,d,hx,hxd,state,ca,cb⟩ := ih
    obtain ⟨y,choice,st⟩ := step a b x d ha hb (by omega) state
    refine ⟨y, d+d, by omega, by omega, st, ?_, ?_⟩
    · exact ⟨st.1, carry a x y d choice h ca⟩
    · exact ⟨st.2.1, carry b x y d choice h cb⟩

#print axioms weaken
#print axioms phases
#print axioms one_inner
#print axioms both_safe
#print axioms step
#print axioms carry_one
#print axioms carry
#print axioms start
#print axioms two_chains
end A00MCChains

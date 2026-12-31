-- PT-019 | Packet I. Lean 4.16.0 core. No import.
-- All integer denominators are cleared before using these lemmas.
namespace PacketI

-- The multiplier D is the common positive denominator of real turn bounds.
theorem narrow (P Q L R D : Int) (d : 0 < D) (lo : L ≤ P*D)
    (hi : Q*D ≤ R) (h : R-L < D) : Q ≤ P := by
  by_cases a : Q ≤ P
  · exact a
  · have b : P+1 ≤ Q := by omega
    have c := Int.mul_le_mul_of_nonneg_right b (Int.le_of_lt d)
    rw [Int.add_mul, Int.one_mul] at c
    omega

theorem adjacent (P Q L R D : Int) (d : 0 < D) (lo : L ≤ P*D)
    (hi : Q*D ≤ R) (h : R-L < 2*D) : Q ≤ P+1 := by
  by_cases a : Q ≤ P+1
  · exact a
  · have b : P+2 ≤ Q := by omega
    have c := Int.mul_le_mul_of_nonneg_right b (Int.le_of_lt d)
    rw [Int.add_mul] at c
    omega

-- L,R now denote scaled child bounds, after the cross check.
theorem two_turn (P Q L R D : Int) (next : Q=P+1)
    (lo : L ≤ Q*D) (hi : P*D ≤ R) :
    (∃ k : Int, P ≤ k ∧ k ≤ Q ∧ L ≤ k*D ∧ k*D ≤ R) ↔
       L ≤ P*D ∨ Q*D ≤ R := by
  constructor
  · intro h
    obtain ⟨k,hp,hq,ha,hb⟩ := h
    have cases : k=P ∨ k=Q := by omega
    rcases cases with e|e
    · subst k; exact Or.inl ha
    · subst k; exact Or.inr hb
  · intro h
    rcases h with a|a
    · exact ⟨P,by omega,by omega,a,hi⟩
    · exact ⟨Q,by omega,by omega,lo,a⟩

theorem shear (X F G h beta unit : Int)
    (h₀ : h-unit < F) (h₁ : G < h)
    (l : F ≤ X-unit+beta) (r : X-beta ≤ G) :
    h-beta < X ∧ X < h+beta := by omega

-- H is not reduced, MH and NH are precomputed.
theorem residual (H S MH NH : Int) (succ : NH=MH+H)
    (lo : MH<S) (hi : S≤NH) : 0≤NH-S ∧ NH-S<H := by omega

theorem fable : (19*8-40+8 : Int) ≤ 3*40 ∧ (4*40 : Int) ≤ 19*9-8 ∧
    (19*8-40+8 : Int) > 2*40 ∧ (5*40 : Int) > 19*9-8 := by decide

def valid (N a D : Nat) (v : List Nat) : Bool :=
  v.all fun w => decide (D ≤ N*min (a*w%D) (D-a*w%D))
theorem R_parent : valid 10 11 50 [1,5,6,7,8,11,13,19,54] = true := by decide
theorem R_child : valid 9 2 9 [1,5,6,7,8,11,13,19,1] = true := by decide
theorem PB32_parent : valid 32 1 32 ((List.range 29).map (·+1) ++ [31,90]) = true := by decide
theorem PB32_child : valid 31 1 22 (((List.range 29).map (·+1) ++ [31,90]).map
    fun v => v - (v+1)/3) = true := by decide

-- Remaining declarations exclude integer b for each listed pair of inequalities.
-- They do not certify that the component list is exhaustive.
-- R 1 -2 u 10/27 17/45 n 0 0 0 1 0 1 1 2 6 b-projection -33/40 -37/60 no integer True
-- Speed pairs (11, 13) and (7, 54).
theorem noInt01 (b : Int) (lo : -66 ≤ 80 * b) (hi : 111 ≤ (-180) * b) : False := by omega
-- R 1 -2 u 28/45 17/27 n 0 0 1 1 1 1 3 4 11 b-projection -83/60 -47/40 no integer True
-- Speed pairs (54, 7) and (13, 11).
theorem noInt02 (b : Int) (lo : -249 ≤ 180 * b) (hi : 94 ≤ (-80) * b) : False := by omega
-- R 1 -2 u 37/45 67/81 n 0 0 1 2 1 2 4 5 14 b-projection -19/10 -277/180 no integer True
-- Speed pairs (13, 1) and (13, 54).
theorem noInt03 (b : Int) (lo : -76 ≤ 40 * b) (hi : 277 ≤ (-180) * b) : False := by omega
-- R 1 -2 u 10/63 13/81 n 0 0 0 0 0 0 0 1 2 b-projection -91/180 -43/180 no integer True
-- Speed pairs (5, 54) and (19, 54).
theorem noInt04 (b : Int) (lo : -91 ≤ 180 * b) (hi : 43 ≤ (-180) * b) : False := by omega
-- R 1 -2 u 46/63 125/162 n 0 0 1 2 1 2 3 5 13 b-projection -39/20 -21/20 no integer True
-- Speed pairs (11, 1) and (7, 5).
theorem noInt05 (b : Int) (lo : -78 ≤ 40 * b) (hi : 42 ≤ (-40) * b) : False := by omega
-- R 1 -2 u 55/63 143/162 n 0 0 1 2 1 2 4 6 15 b-projection -11/6 -67/40 no integer True
-- Speed pairs (19, 1) and (19, 5).
theorem noInt06 (b : Int) (lo : -110 ≤ 60 * b) (hi : 134 ≤ (-80) * b) : False := by omega
-- R 1 -2 u 19/162 8/63 n 0 0 0 0 0 0 0 0 2 b-projection -13/40 -1/6 no integer True
-- Speed pairs (5, 19) and (1, 19).
theorem noInt07 (b : Int) (lo : -26 ≤ 80 * b) (hi : 10 ≤ (-60) * b) : False := by omega
-- R 1 -2 u 14/81 8/45 n 0 0 0 0 0 0 0 1 3 b-projection -83/180 -1/10 no integer True
-- Speed pairs (54, 13) and (1, 13).
theorem noInt08 (b : Int) (lo : -83 ≤ 180 * b) (hi : 4 ≤ (-40) * b) : False := by omega
-- R 1 -2 u 37/162 17/63 n 0 0 0 0 0 0 1 1 4 b-projection -19/20 -1/20 no integer True
-- Speed pairs (5, 7) and (1, 11).
theorem noInt09 (b : Int) (lo : -38 ≤ 40 * b) (hi : 2 ≤ (-40) * b) : False := by omega
-- R 1 -2 u 68/81 53/63 n 0 0 1 2 1 2 4 5 15 b-projection -317/180 -269/180 no integer True
-- Speed pairs (54, 19) and (54, 5).
theorem noInt10 (b : Int) (lo : -317 ≤ 180 * b) (hi : 269 ≤ (-180) * b) : False := by omega
-- R 1 -1 u 10/27 44/117 n 0 1 1 1 1 2 3 4 13 b-projection -9/20 -11/90 no integer True
-- Speed pairs (5, 7) and (54, 8).
theorem noInt11 (b : Int) (lo : -18 ≤ 40 * b) (hi : 22 ≤ (-180) * b) : False := by omega
-- R 1 -1 u 37/45 269/324 n 0 2 3 4 4 5 7 10 29 b-projection -89/90 -121/180 no integer True
-- Speed pairs (8, 54) and (7, 54).
theorem noInt12 (b : Int) (lo : -178 ≤ 180 * b) (hi : 121 ≤ (-180) * b) : False := by omega
-- R 1 -1 u 55/63 71/81 n 0 2 3 4 4 6 7 11 31 b-projection -19/20 -1/20 no integer True
-- Speed pairs (11, 1) and (7, 5).
theorem noInt13 (b : Int) (lo : -38 ≤ 40 * b) (hi : 2 ≤ (-40) * b) : False := by omega
-- R 1 -1 u 10/81 8/63 n 0 0 0 0 0 0 1 1 4 b-projection -19/20 -1/20 no integer True
-- Speed pairs (5, 7) and (1, 11).
theorem noInt14 (b : Int) (lo : -38 ≤ 40 * b) (hi : 2 ≤ (-40) * b) : False := by omega
-- R 1 -1 u 19/117 53/324 n 0 0 0 0 0 1 1 2 5 b-projection -11/36 -13/180 no integer True
-- Speed pairs (11, 54) and (19, 54).
theorem noInt15 (b : Int) (lo : -55 ≤ 180 * b) (hi : 13 ≤ (-180) * b) : False := by omega
-- R 1 -1 u 73/117 17/27 n 0 1 2 3 3 4 5 8 22 b-projection -79/90 -11/20 no integer True
-- Speed pairs (8, 54) and (7, 5).
theorem noInt16 (b : Int) (lo : -158 ≤ 180 * b) (hi : 22 ≤ (-40) * b) : False := by omega
-- R 1 -1 u 55/324 8/45 n 0 0 0 0 0 1 1 2 6 b-projection -59/180 -1/90 no integer True
-- Speed pairs (54, 7) and (54, 8).
theorem noInt17 (b : Int) (lo : -59 ≤ 180 * b) (hi : 2 ≤ (-180) * b) : False := by omega
-- R 1 -1 u 271/324 98/117 n 0 2 3 4 4 5 7 10 30 b-projection -167/180 -25/36 no integer True
-- Speed pairs (54, 19) and (54, 11).
theorem noInt18 (b : Int) (lo : -167 ≤ 180 * b) (hi : 125 ≤ (-180) * b) : False := by omega
-- R 3 -7 u 28/45 62/99 n 1 0 2 4 1 3 6 9 22 b-projection -89/20 -371/90 no integer True
-- Speed pairs (11, 1) and (54, 8).
theorem noInt19 (b : Int) (lo : -178 ≤ 40 * b) (hi : 742 ≤ (-180) * b) : False := by omega
-- R 3 -7 u 10/63 53/324 n 0 0 0 1 0 0 1 2 5 b-projection -241/180 -181/180 no integer True
-- Speed pairs (5, 54) and (7, 54).
theorem noInt20 (b : Int) (lo : -241 ≤ 180 * b) (hi : 181 ≤ (-180) * b) : False := by omega
-- R 3 -7 u 37/99 17/45 n 1 0 1 2 1 1 4 5 13 b-projection -259/90 -51/20 no integer True
-- Speed pairs (8, 54) and (1, 11).
theorem noInt21 (b : Int) (lo : -518 ≤ 180 * b) (hi : 102 ≤ (-40) * b) : False := by omega
-- R 3 -7 u 82/99 269/324 n 2 0 3 5 2 4 9 12 29 b-projection -215/36 -1027/180 no integer True
-- Speed pairs (11, 54) and (13, 54).
theorem noInt22 (b : Int) (lo : -1075 ≤ 180 * b) (hi : 1027 ≤ (-180) * b) : False := by omega
-- R 3 -7 u 118/135 287/324 n 2 0 3 6 2 4 9 13 31 b-projection -139/20 -121/20 no integer True
-- Speed pairs (11, 1) and (7, 5).
theorem noInt23 (b : Int) (lo : -278 ≤ 40 * b) (hi : 242 ≤ (-40) * b) : False := by omega
-- R 3 -7 u 37/324 17/135 n 0 0 0 0 0 0 1 1 4 b-projection -19/20 -1/20 no integer True
-- Speed pairs (5, 7) and (1, 11).
theorem noInt24 (b : Int) (lo : -38 ≤ 40 * b) (hi : 2 ≤ (-40) * b) : False := by omega
-- R 3 -7 u 55/324 17/99 n 0 0 0 1 0 0 1 2 6 b-projection -233/180 -37/36 no integer True
-- Speed pairs (54, 13) and (54, 11).
theorem noInt25 (b : Int) (lo : -233 ≤ 180 * b) (hi : 185 ≤ (-180) * b) : False := by omega
-- R 3 -7 u 271/324 53/63 n 2 0 3 5 2 4 9 12 30 b-projection -1079/180 -1019/180 no integer True
-- Speed pairs (54, 7) and (54, 5).
theorem noInt26 (b : Int) (lo : -1079 ≤ 180 * b) (hi : 1019 ≤ (-180) * b) : False := by omega

end PacketI
#print axioms PacketI.narrow
#print axioms PacketI.adjacent
#print axioms PacketI.two_turn
#print axioms PacketI.shear
#print axioms PacketI.residual
#print axioms PacketI.fable
#print axioms PacketI.R_parent
#print axioms PacketI.R_child
#print axioms PacketI.PB32_parent
#print axioms PacketI.PB32_child
#print axioms PacketI.noInt01
#print axioms PacketI.noInt02
#print axioms PacketI.noInt03
#print axioms PacketI.noInt04
#print axioms PacketI.noInt05
#print axioms PacketI.noInt06
#print axioms PacketI.noInt07
#print axioms PacketI.noInt08
#print axioms PacketI.noInt09
#print axioms PacketI.noInt10
#print axioms PacketI.noInt11
#print axioms PacketI.noInt12
#print axioms PacketI.noInt13
#print axioms PacketI.noInt14
#print axioms PacketI.noInt15
#print axioms PacketI.noInt16
#print axioms PacketI.noInt17
#print axioms PacketI.noInt18
#print axioms PacketI.noInt19
#print axioms PacketI.noInt20
#print axioms PacketI.noInt21
#print axioms PacketI.noInt22
#print axioms PacketI.noInt23
#print axioms PacketI.noInt24
#print axioms PacketI.noInt25
#print axioms PacketI.noInt26

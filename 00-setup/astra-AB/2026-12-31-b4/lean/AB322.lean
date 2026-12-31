import Std

/- PT-019 AB322–328, Lean 4.16.0 source draft. Not compiled.
   Scope: the four-center integer obstruction, the half-integer boundary,
   and a decreasing rank certificate for the exported 64 transitions.
   The generator and extraction of all transitions are not formalized. -/
namespace PT019.AB322

theorem firstThree :
    15*2 - 28*1 = (2 : Int) ∧ 28*1 - 12*2 = (4 : Int) := by decide

theorem lastThree :
    28*7 - 12*16 = (4 : Int) ∧ 12*10 - 17*7 = (1 : Int) := by decide

theorem noFour (a b c d : Int)
    (hab : 15*b - 28*a = 2)
    (hbc : 28*c - 12*b = 4)
    (hcd : 12*d - 17*c = 1) : False := by omega

theorem halfTurn (z r : Int) (h : 2*z = 2*r+1) : False := by omega

inductive Walk (score : Nat → Nat) : Nat → Nat → Prop where
  | step {a b : Nat} (h : score b < score a) : Walk score a b
  | more {a b c : Nat} (w : Walk score a b) (h : score c < score b) : Walk score a c

theorem drops {score : Nat → Nat} {a b : Nat} (w : Walk score a b) :
    score b < score a := by
  induction w with
  | step h => exact h
  | more _ h ih => omega

theorem noReturn {score : Nat → Nat} {a : Nat} (w : Walk score a a) : False := by
  have h := drops w
  omega

-- Indices refer to rows of data/ranks.csv filtered by nine, starting at 0.
def levels : List Nat := [3, 6, 3, 6, 6, 2, 10, 10, 8, 12, 12, 8, 1, 8, 8, 8, 4, 4, 7, 7, 7, 11, 2, 1, 5, 11, 7, 7, 7, 13, 2, 5, 7, 7, 7, 5, 2, 10, 3, 9, 9, 9, 9, 9, 3]
def edges : List (Nat × Nat) := [
  (5, 23),
  (6, 39),
  (6, 40),
  (7, 41),
  (7, 42),
  (7, 43),
  (8, 18),
  (8, 19),
  (8, 20),
  (9, 21),
  (10, 25),
  (11, 26),
  (11, 27),
  (11, 28),
  (13, 18),
  (13, 19),
  (13, 20),
  (14, 26),
  (14, 27),
  (14, 28),
  (15, 32),
  (15, 33),
  (15, 34),
  (16, 38),
  (17, 44),
  (21, 7),
  (22, 12),
  (24, 16),
  (25, 37),
  (18, 0),
  (18, 1),
  (19, 2),
  (19, 3),
  (20, 4),
  (29, 9),
  (29, 10),
  (30, 12),
  (31, 16),
  (31, 17),
  (26, 0),
  (26, 1),
  (27, 2),
  (27, 3),
  (28, 4),
  (35, 16),
  (36, 23),
  (32, 0),
  (32, 1),
  (33, 2),
  (33, 3),
  (34, 4),
  (37, 42),
  (0, 22),
  (1, 24),
  (2, 30),
  (3, 31),
  (4, 35),
  (38, 5),
  (39, 8),
  (40, 11),
  (41, 13),
  (42, 14),
  (43, 15),
  (44, 36)
]
def rankAt (i : Nat) : Nat := (levels[i]?).getD 0
def ranked (e : Nat × Nat) : Bool :=
  decide (e.1 < levels.length ∧ e.2 < levels.length ∧ rankAt e.2 < rankAt e.1)

theorem sizeCheck : levels.length = 45 ∧ edges.length = 64 := by decide
set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
theorem rankCheck : edges.all ranked = true := by decide

end PT019.AB322

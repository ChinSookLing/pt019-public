import Std

/- PT-019, Scenes 301–307. Lean 4.16.0 source draft.
   Not compiled in the author's environment. Scope: V8 arithmetic and
   the abstract 5-cycle only. Real time, extraction, and WHY are not formalized. -/
namespace PT019.AB301H

def distNum (v t : Nat) : Nat :=
  min ((v*t)%1760) (1760 - (v*t)%1760)

def okA (t : Nat) : Bool :=
  [2,6,9,12,16].all (fun v => decide (1760 ≤ 8 * distNum v t))

def farB (h : Nat) : Bool :=
  [7,20].all (fun v => decide (1760 ≤ 4 * distNum v h))

def gap (a b : Nat) : Nat := a - b + (b - a)

theorem demand : [352,462,528,640,495].all okA = true := by decide

theorem edges :
    [gap 352 462, gap 462 528, gap 528 640, gap 640 495, gap 495 352].all farB = true := by
  decide

theorem oddFive (a b c d e : Bool)
    (h1 : a ≠ b) (h2 : b ≠ c) (h3 : c ≠ d) (h4 : d ≠ e) (h5 : e ≠ a) : False := by
  revert h1 h2 h3 h4 h5
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

theorem noV8Labels (color : Nat → Bool)
    (rule : ∀ x y : Nat, okA x = true → okA y = true →
      farB (gap x y) = true → color x ≠ color y) : False := by
  exact oddFive (color 352) (color 462) (color 528) (color 640) (color 495)
    (rule 352 462 (by decide) (by decide) (by decide))
    (rule 462 528 (by decide) (by decide) (by decide))
    (rule 528 640 (by decide) (by decide) (by decide))
    (rule 640 495 (by decide) (by decide) (by decide))
    (rule 495 352 (by decide) (by decide) (by decide))

end PT019.AB301H

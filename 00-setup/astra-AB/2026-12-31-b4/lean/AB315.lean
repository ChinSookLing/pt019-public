import Std

/- PT-019, Scenes 315-321. Lean 4.16.0 source draft, not compiled.
   Integer accounting after clearing denominators. No formalization of the
   real intervals, their extraction, or the general existence statement. -/
namespace PT019.AB315

theorem chainCount (visits slots used turns links : Nat)
    (a : visits = slots + turns) (b : visits = used + links)
    (c : slots ≤ used) :
    turns - links = used - slots := by omega

theorem budget (total idle overlap demand extra margin waste : Int)
    (h1 : demand + overlap ≤ total) (h2 : total + idle ≤ demand + extra)
    (h3 : margin ≤ overlap) (h4 : waste ≤ idle) :
    waste + margin ≤ extra := by omega

theorem nineClear (s : Int) (need : 2 ≤ s)
    (account : 1275 * (s - 1) + 30 * s ≤ 1292) : False := by omega

-- Denominator 43605. gamma=5/171, mu=2/2907 and L=4/135.
theorem nineFractions :
    1275 * 171 = 5 * 43605 ∧ 30 * 2907 = 2 * 43605 ∧
    1292 * 135 = 4 * 43605 ∧ 1275 + 2 * 30 = 1292 + 43 := by decide

theorem nineFree (idle : Int) (need : 1427 ≤ idle)
    (available : idle ≤ 1292) : False := by omega

-- Denominator 144. Each extra visit needs 8 units. Two slots over the break allow 9.
theorem v8Consecutive (reused : Int) (need : 2 ≤ reused)
    (available : 8 * reused ≤ 9) : False := by omega

end PT019.AB315

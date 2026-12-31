/- PT-019 N=8 Lean · M2a: folded residue lemmas (core Lean only) · A03 Hesper 2026-12-22 -/
namespace TF8

def fold (z m : Nat) : Nat := min (z % m) (m - z % m)

theorem fold_mod (z m : Nat) : fold (z % m) m = fold z m := by
  unfold fold; rw [Nat.mod_mod]

theorem fold_congr {z1 z2 m : Nat} (h : z1 % m = z2 % m) : fold z1 m = fold z2 m := by
  unfold fold; rw [h]

theorem fold_le_half (z m : Nat) : 2 * fold z m ≤ m := by
  unfold fold; omega

/-- if `z1 + z2 ≡ 0 (mod m)` then the folds agree. -/
theorem fold_neg {z1 z2 m : Nat} (hm : 0 < m) (h : (z1 + z2) % m = 0) : fold z1 m = fold z2 m := by
  have h1 := Nat.mod_lt z1 hm
  have h2 := Nat.mod_lt z2 hm
  have hs : (z1 % m + z2 % m) % m = 0 := by rw [← Nat.add_mod]; exact h
  have key : z1 % m + z2 % m = 0 ∨ z1 % m + z2 % m = m := by
    have hd := Nat.div_add_mod (z1 % m + z2 % m) m
    rw [hs, Nat.add_zero] at hd
    have hq : (z1 % m + z2 % m) / m < 2 := by
      apply Nat.div_lt_of_lt_mul; omega
    generalize (z1 % m + z2 % m) / m = q at hd hq
    rcases q with _ | _ | q
    · left; rw [← hd]; simp
    · right; rw [← hd]; simp
    · omega
  unfold fold; omega

/-- negating the argument: `fold (a * (m - x % m)) m = fold (a * x) m`. -/
theorem fold_mul_neg (a x m : Nat) (hm : 0 < m) :
    fold (a * (m - x % m)) m = fold (a * x) m := by
  apply fold_neg hm
  have hx := Nat.mod_lt x hm
  have hdx := Nat.div_add_mod x m
  generalize x % m = r at hx hdx ⊢
  generalize x / m = q at hdx
  subst hdx
  have e1 : a * (m - r) + a * r = a * m := by
    rw [← Nat.mul_add, Nat.sub_add_cancel (Nat.le_of_lt hx)]
  have e2 : a * (m - r) + a * (m * q + r) = m * (a + a * q) := by
    rw [Nat.mul_add a (m*q) r, Nat.add_comm (a * (m*q)) (a*r), ← Nat.add_assoc, e1,
      Nat.mul_add m a (a*q), Nat.mul_comm a m, Nat.mul_left_comm a m q]
  rw [e2, Nat.mul_mod_right]


theorem fold_mul_mod (a x m : Nat) : fold (a * (x % m)) m = fold (a * x) m := by
  apply fold_congr; rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]

theorem fold_mul_fold (a x m : Nat) (hm : 0 < m) : fold (a * fold x m) m = fold (a * x) m := by
  unfold fold at *
  rcases Nat.le_total (x % m) (m - x % m) with h | h
  · rw [Nat.min_eq_left h]; exact fold_mul_mod a x m
  · rw [Nat.min_eq_right h]; exact fold_mul_neg a x m hm

theorem fold_double (z m : Nat) : fold (2 * z) (2 * m) = 2 * fold z m := by
  unfold fold; rw [Nat.mul_mod_mul_left]; omega

theorem fold_zero_mod (m : Nat) : fold 0 m = 0 := by unfold fold; simp

/-- the lift alternatives: `fold x (2m) ∈ {fold x m, m - fold x m}` -/
theorem fold_lift (x m : Nat) (hm : 0 < m) :
    fold x (2 * m) = fold x m ∨ fold x (2 * m) = m - fold x m := by
  have h1 := Nat.mod_lt x hm
  have hd : x % (2 * m) % m = x % m := Nat.mod_mod_of_dvd x ⟨2, by rw [Nat.mul_comm]⟩
  have h2 : x % (2 * m) < 2 * m := Nat.mod_lt x (by omega)
  have hsplit : x % (2 * m) = x % m ∨ x % (2 * m) = x % m + m := by
    have := Nat.div_add_mod (x % (2 * m)) m
    rw [hd] at this
    have hq : x % (2 * m) / m < 2 := Nat.div_lt_of_lt_mul (by omega)
    generalize x % (2 * m) / m = q at this hq
    rcases q with _ | _ | q
    · left; omega
    · right; omega
    · omega
  unfold fold; omega

/-! ### safety predicates (anchor = 1 implicit) -/

def safeAt (m : Nat) (w : List Nat) (a : Nat) : Prop :=
  m ≤ 8 * fold a m ∧ ∀ x ∈ w, m ≤ 8 * fold (a * x) m

def fails (m : Nat) (w : List Nat) : Prop := ∀ a, ¬ safeAt m w a

theorem fails_of_fails_double {m : Nat} {w : List Nat} (h : fails (2 * m) w) : fails m w := by
  intro a ⟨h0, hw⟩
  apply h (2 * a)
  refine ⟨?_, fun x hx => ?_⟩
  · rw [fold_double]; omega
  · have := hw x hx
    rw [Nat.mul_assoc, fold_double]; omega

theorem fails_perm {m : Nat} {w w' : List Nat} (hp : w.Perm w') : fails m w ↔ fails m w' := by
  unfold fails safeAt
  constructor
  · intro h a ⟨h0, hw⟩; exact h a ⟨h0, fun x hx => hw x (hp.mem_iff.mp hx)⟩
  · intro h a ⟨h0, hw⟩; exact h a ⟨h0, fun x hx => hw x (hp.mem_iff.mpr hx)⟩

theorem fails_map_fold {m : Nat} (hm : 0 < m) (w : List Nat) :
    fails m (w.map (fold · m)) ↔ fails m w := by
  unfold fails safeAt
  constructor
  · intro h a ⟨h0, hw⟩
    exact h a ⟨h0, fun y hy => by
      obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hy
      rw [fold_mul_fold a x m hm]; exact hw x hx⟩
  · intro h a ⟨h0, hw⟩
    exact h a ⟨h0, fun x hx => by
      have := hw (fold x m) (List.mem_map.mpr ⟨x, hx, rfl⟩)
      rwa [fold_mul_fold a x m hm] at this⟩

/-! ### Bool decision of `fails` -/

def safeB (m : Nat) (w : List Nat) (a : Nat) : Bool :=
  decide (m ≤ 8 * fold a m) && w.all (fun x => decide (m ≤ 8 * fold (a * x) m))

def failsB (m : Nat) (w : List Nat) : Bool := (List.range m).all (fun a => !safeB m w a)

theorem safeB_iff (m : Nat) (w : List Nat) (a : Nat) : safeB m w a = true ↔ safeAt m w a := by
  simp [safeB, safeAt, List.all_eq_true]

theorem safeAt_mod {m : Nat} {w : List Nat} {a : Nat} (h : safeAt m w a) : safeAt m w (a % m) := by
  obtain ⟨h0, hw⟩ := h
  refine ⟨?_, fun x hx => ?_⟩
  · rw [fold_mod]; exact h0
  · have := hw x hx
    have e : fold (a % m * x) m = fold (a * x) m := by
      apply fold_congr; rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
    rw [e]; exact this

theorem fails_of_failsB {m : Nat} (hm : 0 < m) {w : List Nat} (h : failsB m w = true) : fails m w := by
  intro a ha
  have hb := safeAt_mod ha
  have := List.all_eq_true.mp h (a % m) (List.mem_range.mpr (Nat.mod_lt a hm))
  rw [(safeB_iff m w (a % m)).mpr hb] at this
  simp at this

theorem failsB_of_fails {m : Nat} {w : List Nat} (h : fails m w) : failsB m w = true := by
  apply List.all_eq_true.mpr
  intro a _
  cases hs : safeB m w a
  · rfl
  · exact absurd ((safeB_iff m w a).mp hs) (h a)

/-! ### choices (lifting by complement) and permutation transport -/

def choices (m : Nat) : List Nat → List (List Nat)
  | [] => [[]]
  | y :: ys => (choices m ys).flatMap (fun c => [y :: c, (m - y) :: c])

theorem mem_choices_cons {m y : Nat} {ys c : List Nat} :
    c ∈ choices m (y :: ys) ↔ ∃ z c', c = z :: c' ∧ (z = y ∨ z = m - y) ∧ c' ∈ choices m ys := by
  simp only [choices, List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false]
  constructor
  · rintro ⟨c', hc', rfl | rfl⟩
    · exact ⟨y, c', rfl, Or.inl rfl, hc'⟩
    · exact ⟨m - y, c', rfl, Or.inr rfl, hc'⟩
  · rintro ⟨z, c', rfl, rfl | rfl, hc'⟩
    · exact ⟨c', hc', Or.inl rfl⟩
    · exact ⟨c', hc', Or.inr rfl⟩

theorem choices_perm {m : Nat} {t s : List Nat} (hp : t.Perm s) :
    ∀ c ∈ choices m t, ∃ c' ∈ choices m s, c'.Perm c := by
  induction hp with
  | nil => intro c hc; exact ⟨c, hc, List.Perm.refl c⟩
  | cons x _ ih =>
    intro c hc
    obtain ⟨z, c1, rfl, hz, hc1⟩ := mem_choices_cons.mp hc
    obtain ⟨c2, hc2, hp2⟩ := ih c1 hc1
    exact ⟨z :: c2, mem_choices_cons.mpr ⟨z, c2, rfl, hz, hc2⟩, hp2.cons z⟩
  | swap x y l =>
    intro c hc
    obtain ⟨z1, c1, rfl, hz1, hc1⟩ := mem_choices_cons.mp hc
    obtain ⟨z2, c2, rfl, hz2, hc2⟩ := mem_choices_cons.mp hc1
    refine ⟨z2 :: z1 :: c2, ?_, List.Perm.swap z1 z2 c2⟩
    exact mem_choices_cons.mpr ⟨z2, z1 :: c2, rfl, hz2, mem_choices_cons.mpr ⟨z1, c2, rfl, hz1, hc2⟩⟩
  | trans _ _ ih1 ih2 =>
    intro c hc
    obtain ⟨c1, hc1, hp1⟩ := ih1 c hc
    obtain ⟨c2, hc2, hp2⟩ := ih2 c1 hc1
    exact ⟨c2, hc2, hp2.trans hp1⟩

theorem map_fold_double_mem_choices {m : Nat} (hm : 0 < m) (w : List Nat) :
    w.map (fold · (2 * m)) ∈ choices m (w.map (fold · m)) := by
  induction w with
  | nil => simp [choices]
  | cons x w ih =>
    simp only [List.map_cons]
    exact mem_choices_cons.mpr ⟨_, _, rfl, fold_lift x m hm, ih⟩

/-! ### one level step: from a perm-closed failing list at m to 2m -/

def memP (L : List (List Nat)) (c : List Nat) : Bool := L.any (fun t => t.isPerm c)

def levelCheck (m : Nat) (L L' : List (List Nat)) : Bool :=
  L.all (fun s => (choices m s).all (fun c => !failsB (2 * m) c || memP L' c))

def Covers (m : Nat) (Q : List Nat → Prop) (L : List (List Nat)) : Prop :=
  ∀ w : List Nat, Q w → fails m w → ∃ s ∈ L, s.Perm (w.map (fold · m))

theorem covers_double {m : Nat} (hm : 0 < m) {Q : List Nat → Prop} {L L' : List (List Nat)}
    (hc : Covers m Q L) (hl : levelCheck m L L' = true) : Covers (2 * m) Q L' := by
  intro w hq hw
  obtain ⟨s, hs, hsp⟩ := hc w hq (fails_of_fails_double hw)
  have hu := map_fold_double_mem_choices hm w
  obtain ⟨c, hcs, hcp⟩ := choices_perm hsp.symm _ hu
  have hfu : fails (2 * m) (w.map (fold · (2 * m))) := (fails_map_fold (by omega) w).mpr hw
  have hfc : fails (2 * m) c := (fails_perm hcp).mpr hfu
  have h1 := List.all_eq_true.mp hl s hs
  have h2 := List.all_eq_true.mp h1 c hcs
  rw [failsB_of_fails hfc] at h2
  simp only [Bool.not_true, Bool.false_or, memP, List.any_eq_true] at h2
  obtain ⟨t, ht, htp⟩ := h2
  exact ⟨t, ht, (List.isPerm_iff.mp htp).trans hcp⟩


/-! ### bitsets -/

def bitsOf (P : Nat → Bool) : Nat → Nat
  | 0 => 0
  | k + 1 => bitsOf P k ||| (if P (k + 1) then 2 ^ k else 0)

theorem testBit_bitsOf (P : Nat → Bool) (K i : Nat) :
    (bitsOf P K).testBit i = (decide (i < K) && P (i + 1)) := by
  induction K with
  | zero => simp [bitsOf, Nat.zero_testBit]
  | succ k ih =>
    simp only [bitsOf, Nat.testBit_or, ih]
    by_cases hp : P (k + 1) = true
    · simp only [hp, if_true, Nat.testBit_two_pow]
      by_cases hik : i = k
      · subst hik; simp [hp]
      · have : (k = i) = False := by simp; omega
        simp only [this, decide_false, Bool.or_false]
        by_cases hlt : i < k
        · simp [hlt, show i < k + 1 by omega]
        · simp [hlt, show ¬ i < k + 1 by omega]
    · simp only [Bool.not_eq_true] at hp
      simp only [hp, Bool.false_eq_true, if_false, Nat.zero_testBit, Bool.or_false]
      by_cases hik : i = k
      · subst hik; simp [hp]
      · by_cases hlt : i < k
        · simp [hlt, show i < k + 1 by omega]
        · simp [hlt, show ¬ i < k + 1 by omega]

def allowed (p x : Nat) : Nat := bitsOf (fun a => decide (p ≤ 8 * fold (a * x) p)) (p / 2)

def finalCand (al : Nat → Nat) (c : Nat) (s : List Nat) : Nat := s.foldl (fun c x => c &&& al x) c

theorem testBit_finalCand (al : Nat → Nat) (c : Nat) (s : List Nat) (i : Nat) :
    (finalCand al c s).testBit i = (c.testBit i && s.all (fun x => (al x).testBit i)) := by
  induction s generalizing c with
  | nil => simp [finalCand]
  | cons x s ih =>
    simp only [finalCand, List.foldl_cons] at *
    rw [ih, Nat.testBit_and]; simp [Bool.and_assoc]

/-! ### sorted enumeration at the base level -/

def SortedFrom : Nat → List Nat → Prop
  | _, [] => True
  | lo, x :: s => lo ≤ x ∧ SortedFrom x s

def enumC (al : Nat → Nat) (n : Nat) : Nat → Nat → List Nat → Nat → List (List Nat)
  | 0, _, pre, cand => if cand = 0 then [pre] else []
  | k + 1, lo, pre, cand =>
      (List.range' lo (n + 1 - lo)).flatMap (fun x => enumC al n k x (pre ++ [x]) (cand &&& al x))

theorem enumC_complete (al : Nat → Nat) (n : Nat) :
    ∀ (s : List Nat) (lo : Nat) (pre : List Nat) (cand : Nat),
      SortedFrom lo s → (∀ x ∈ s, x ≤ n) → finalCand al cand s = 0 →
      pre ++ s ∈ enumC al n s.length lo pre cand := by
  intro s
  induction s with
  | nil =>
    intro lo pre cand _ _ h0
    simp only [finalCand, List.foldl_nil] at h0
    simp [enumC, h0]
  | cons x s ih =>
    intro lo pre cand hs hn h0
    obtain ⟨hlo, hs'⟩ := hs
    simp only [List.length_cons, enumC, List.mem_flatMap]
    refine ⟨x, ?_, ?_⟩
    · have hx := hn x (List.mem_cons_self x s)
      exact List.mem_range'.mpr ⟨x - lo, by omega, by omega⟩
    · have := ih x (pre ++ [x]) (cand &&& al x) hs' (fun y hy => hn y (List.mem_cons_of_mem x hy))
        (by simpa [finalCand] using h0)
      simpa using this

theorem sortedFrom_of_pairwise {lo : Nat} {s : List Nat}
    (hp : s.Pairwise (fun a b => decide (a ≤ b) = true)) (hlo : ∀ x ∈ s, lo ≤ x) : SortedFrom lo s := by
  induction s generalizing lo with
  | nil => trivial
  | cons x s ih =>
    rw [List.pairwise_cons] at hp
    refine ⟨hlo x (List.mem_cons_self x s), ih hp.2 (fun y hy => ?_)⟩
    have := hp.1 y hy; simpa using this

/-! ### base level covering -/

def Qp (p : Nat) (w : List Nat) : Prop := w.length = 6 ∧ ∀ x ∈ w, x % p ≠ 0

def leB (a b : Nat) : Bool := decide (a ≤ b)

theorem covers_base {p : Nat} (hp : 2 ≤ p) (al : Nat → Nat)
    (hal : ∀ x, 1 ≤ x → x ≤ p / 2 → al x = allowed p x) :
    Covers p (Qp p) (enumC al (p / 2) 6 1 [] (al 1)) := by
  intro w hq hw
  let u := w.map (fold · p)
  let t := u.mergeSort leB
  have htp : t.Perm u := List.mergeSort_perm u leB
  have hsort := List.sorted_mergeSort (le := leB)
    (fun a b c h1 h2 => by simp [leB] at *; omega) (fun a b => by simp [leB]; omega) u
  have hrange : ∀ y ∈ t, 1 ≤ y ∧ y ≤ p / 2 := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp (htp.mem_iff.mp hy)
    have h1 := hq.2 x hx
    have h2 := fold_le_half x p
    unfold fold at *
    have := Nat.mod_lt x (by omega : 0 < p)
    constructor <;> omega
  have hft : fails p t := (fails_perm htp).mpr ((fails_map_fold (by omega) w).mpr hw)
  have hzero : finalCand al (al 1) t = 0 := by
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.zero_testBit, testBit_finalCand, hal 1 (Nat.le_refl 1) (by omega), allowed, testBit_bitsOf]
    by_cases hi : i < p / 2
    · simp only [hi, decide_true, Bool.true_and]
      cases hb : decide (p ≤ 8 * fold ((i + 1) * 1) p)
      · rfl
      · simp only [Bool.true_and]
        cases ha : t.all (fun x => (al x).testBit i)
        · rfl
        · exfalso
          apply hft (i + 1)
          refine ⟨by simpa using hb, fun x hx => ?_⟩
          have := List.all_eq_true.mp ha x hx
          rw [hal x (hrange x hx).1 (hrange x hx).2, allowed, testBit_bitsOf] at this
          simpa [hi] using this
    · simp [hi]
  have hmem := enumC_complete al (p / 2) t 1 [] (al 1)
    (sortedFrom_of_pairwise hsort (fun y hy => (hrange y hy).1)) (fun y hy => (hrange y hy).2) hzero
  have hlen : t.length = 6 := by rw [htp.length_eq]; simp [u, hq.1]
  rw [hlen, List.nil_append] at hmem
  exact ⟨t, hmem, htp⟩


/-! ### assembly for one prime -/

def nextLevel (m : Nat) (L : List (List Nat)) : List (List Nat) :=
  (((L.flatMap (choices m)).filter (failsB (2 * m))).map (fun c => c.mergeSort leB)).eraseDups

def gridCheck (p : Nat) : Bool :=
  let n := p / 2
  let arr : Array Nat := (List.range (n + 1)).toArray.map (allowed p)
  let al : Nat → Nat := fun x => arr[x]!
  let L1 := enumC al n 6 1 [] (al 1)
  let L2 := nextLevel p L1
  let L4 := nextLevel (2 * p) L2
  let L8 := nextLevel (2 * (2 * p)) L4
  decide (2 ≤ p) && (List.range' 1 n).all (fun x => al x == allowed p x)
    && levelCheck p L1 L2 && levelCheck (2 * p) L2 L4 && levelCheck (2 * (2 * p)) L4 L8 && L8.isEmpty

theorem grid_core_of_check (p : Nat) (h : gridCheck p = true) :
    ∀ w : List Nat, w.length = 6 → (∀ x ∈ w, x % p ≠ 0) → ∃ a, safeAt (2 * (2 * (2 * p))) w a := by
  simp only [gridCheck, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, beq_iff_eq,
    List.isEmpty_iff] at h
  obtain ⟨⟨⟨⟨⟨hp, hal⟩, h1⟩, h2⟩, h3⟩, h8⟩ := h
  have hal' : ∀ x, 1 ≤ x → x ≤ p / 2 → _ := fun x h1x hxn =>
    hal x (List.mem_range'.mpr ⟨x - 1, by omega, by omega⟩)
  have c1 := covers_base hp _ hal'
  have c2 := covers_double (by omega) c1 h1
  have c4 := covers_double (by omega) c2 h2
  have c8 := covers_double (by omega) c4 h3
  intro w hl hw
  apply Classical.byContradiction
  intro hne
  have hf : fails (2 * (2 * (2 * p))) w := fun a ha => hne ⟨a, ha⟩
  obtain ⟨s, hs, _⟩ := c8 w ⟨hl, hw⟩ hf
  rw [h8] at hs; simp at hs

end TF8

def main (args : List String) : IO Unit := do
  for s in args do
    let p := s.toNat!
    IO.println s!"{p} {TF8.gridCheck p}"

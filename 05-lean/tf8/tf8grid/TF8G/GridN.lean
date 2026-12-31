/- PT-019 TF-N · L0 grid checker for general N (explicit rows, anchor 1 at base, lift factors k) · A03 Hesper 2026-12-22 · TEST -/
import TF8G.Grid
namespace TF8

/-! ## General threshold `N`, explicit rows, lift factor `k` (L0 for N = 3..7) -/

def safeN (N D : Nat) (w : List Nat) (a : Nat) : Prop := ∀ x ∈ w, D ≤ N * fold (a * x) D

def failsN (N D : Nat) (w : List Nat) : Prop := ∀ a, ¬ safeN N D w a

theorem fold_mul_k (k z m : Nat) (hk : 0 < k) : fold (k * z) (k * m) = k * fold z m := by
  unfold fold; rw [Nat.mul_mod_mul_left]
  rw [show k * m - k * (z % m) = k * (m - z % m) from (Nat.mul_sub_left_distrib k m (z % m)).symm]
  rw [Nat.mul_min_mul_left]

theorem failsN_of_mul {N k d : Nat} (hk : 0 < k) {w : List Nat} (h : failsN N (k * d) w) : failsN N d w := by
  intro a ha
  apply h (k * a)
  intro x hx
  have := ha x hx
  rw [Nat.mul_assoc, fold_mul_k k _ _ hk]
  calc k * d ≤ k * (N * fold (a * x) d) := Nat.mul_le_mul_left k this
    _ = N * (k * fold (a * x) d) := by rw [Nat.mul_left_comm]

theorem failsN_perm {N D : Nat} {w w' : List Nat} (hp : w.Perm w') : failsN N D w ↔ failsN N D w' := by
  unfold failsN safeN
  constructor
  · intro h a ha; exact h a (fun x hx => ha x (hp.mem_iff.mp hx))
  · intro h a ha; exact h a (fun x hx => ha x (hp.mem_iff.mpr hx))

theorem failsN_map_fold {N D : Nat} (hD : 0 < D) (w : List Nat) :
    failsN N D (w.map (fold · D)) ↔ failsN N D w := by
  unfold failsN safeN
  constructor
  · intro h a ha
    exact h a (fun y hy => by
      obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hy
      rw [fold_mul_fold a x D hD]; exact ha x hx)
  · intro h a ha
    exact h a (fun x hx => by
      have := ha (fold x D) (List.mem_map.mpr ⟨x, hx, rfl⟩)
      rwa [fold_mul_fold a x D hD] at this)

def safeNB (N D : Nat) (w : List Nat) (a : Nat) : Bool := w.all (fun x => decide (D ≤ N * fold (a * x) D))

def failsNB (N D : Nat) (w : List Nat) : Bool := (List.range D).all (fun a => !safeNB N D w a)

theorem safeNB_iff (N D : Nat) (w : List Nat) (a : Nat) : safeNB N D w a = true ↔ safeN N D w a := by
  simp [safeNB, safeN, List.all_eq_true]

theorem safeN_mod {N D : Nat} {w : List Nat} {a : Nat} (h : safeN N D w a) : safeN N D w (a % D) := by
  intro x hx
  have := h x hx
  have e : fold (a % D * x) D = fold (a * x) D := by
    apply fold_congr; rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
  rw [e]; exact this

theorem failsNB_of_failsN {N D : Nat} {w : List Nat} (h : failsN N D w) : failsNB N D w = true := by
  apply List.all_eq_true.mpr
  intro a _
  cases hs : safeNB N D w a
  · rfl
  · exact absurd ((safeNB_iff N D w a).mp hs) (h a)

/-- lift alternatives for factor `k`. -/
def chooseK (k d y : Nat) : List Nat := (List.range k).map (fun j => fold (y + j * d) (k * d))

theorem fold_liftK (x k d : Nat) (hk : 0 < k) (hd : 0 < d) : fold x (k * d) ∈ chooseK k d (fold x d) := by
  have hkd : 0 < k * d := Nat.mul_pos hk hd
  have hr := Nat.mod_lt x hd
  have hR := Nat.mod_lt x hkd
  have hRd : x % (k * d) % d = x % d := Nat.mod_mod_of_dvd x ⟨k, by rw [Nat.mul_comm]⟩
  have hdec := Nat.div_add_mod (x % (k * d)) d
  rw [hRd] at hdec
  have hj0k : x % (k * d) / d < k := by
    apply Nat.div_lt_of_lt_mul; rw [Nat.mul_comm d k]; exact hR
  generalize x % (k * d) / d = j0 at hdec hj0k
  have hfx : fold x (k * d) = fold (x % (k * d)) (k * d) := (fold_mod x (k * d)).symm
  simp only [chooseK, List.mem_map, List.mem_range]
  have hfd : fold x d = x % d ∨ fold x d = d - x % d := by unfold fold; omega
  rcases hfd with h | h
  · rw [h]
    refine ⟨j0, hj0k, ?_⟩
    rw [hfx]; congr 1
    rw [Nat.mul_comm j0 d]; omega
  · rw [h]
    refine ⟨k - 1 - j0, by omega, ?_⟩
    have hsum : (x % (k * d) + (d - x % d + (k - 1 - j0) * d)) % (k * d) = 0 := by
      have e2 : (k - 1 - j0) * d + j0 * d + d = k * d := by
        rw [← Nat.add_mul, show (k - 1 - j0 + j0) * d + d = (k - 1 - j0 + j0 + 1) * d by
          rw [Nat.add_mul (k - 1 - j0 + j0) 1 d, Nat.one_mul]]
        congr 1; omega
      have : x % (k * d) + (d - x % d + (k - 1 - j0) * d) = k * d := by
        rw [Nat.mul_comm d j0] at hdec; omega
      rw [this, Nat.mod_self]
    rw [hfx]; exact (fold_neg hkd hsum).symm


def choicesK (k d : Nat) : List Nat → List (List Nat)
  | [] => [[]]
  | y :: ys => (choicesK k d ys).flatMap (fun c => (chooseK k d y).map (· :: c))

theorem mem_choicesK_cons {k d y : Nat} {ys c : List Nat} :
    c ∈ choicesK k d (y :: ys) ↔ ∃ z c', c = z :: c' ∧ z ∈ chooseK k d y ∧ c' ∈ choicesK k d ys := by
  simp only [choicesK, List.mem_flatMap, List.mem_map]
  constructor
  · rintro ⟨c', hc', z, hz, rfl⟩; exact ⟨z, c', rfl, hz, hc'⟩
  · rintro ⟨z, c', rfl, hz, hc'⟩; exact ⟨c', hc', z, hz, rfl⟩

theorem choicesK_perm {k d : Nat} {t s : List Nat} (hp : t.Perm s) :
    ∀ c ∈ choicesK k d t, ∃ c' ∈ choicesK k d s, c'.Perm c := by
  induction hp with
  | nil => intro c hc; exact ⟨c, hc, List.Perm.refl c⟩
  | cons x _ ih =>
    intro c hc
    obtain ⟨z, c1, rfl, hz, hc1⟩ := mem_choicesK_cons.mp hc
    obtain ⟨c2, hc2, hp2⟩ := ih c1 hc1
    exact ⟨z :: c2, mem_choicesK_cons.mpr ⟨z, c2, rfl, hz, hc2⟩, hp2.cons z⟩
  | swap x y l =>
    intro c hc
    obtain ⟨z1, c1, rfl, hz1, hc1⟩ := mem_choicesK_cons.mp hc
    obtain ⟨z2, c2, rfl, hz2, hc2⟩ := mem_choicesK_cons.mp hc1
    refine ⟨z2 :: z1 :: c2, ?_, List.Perm.swap z1 z2 c2⟩
    exact mem_choicesK_cons.mpr ⟨z2, z1 :: c2, rfl, hz2, mem_choicesK_cons.mpr ⟨z1, c2, rfl, hz1, hc2⟩⟩
  | trans _ _ ih1 ih2 =>
    intro c hc
    obtain ⟨c1, hc1, hp1⟩ := ih1 c hc
    obtain ⟨c2, hc2, hp2⟩ := ih2 c1 hc1
    exact ⟨c2, hc2, hp2.trans hp1⟩

theorem map_fold_mem_choicesK {k d : Nat} (hk : 0 < k) (hd : 0 < d) (w : List Nat) :
    w.map (fold · (k * d)) ∈ choicesK k d (w.map (fold · d)) := by
  induction w with
  | nil => simp [choicesK]
  | cons x w ih =>
    simp only [List.map_cons]
    exact mem_choicesK_cons.mpr ⟨_, _, rfl, fold_liftK x k d hk hd, ih⟩

def levelCheckN (N k d : Nat) (L L' : List (List Nat)) : Bool :=
  L.all (fun s => (choicesK k d s).all (fun c => !failsNB N (k * d) c || memP L' c))

def CoversN (N D : Nat) (Q : List Nat → Prop) (L : List (List Nat)) : Prop :=
  ∀ w : List Nat, Q w → failsN N D w → ∃ s ∈ L, s.Perm (w.map (fold · D))

theorem coversN_mul {N k d : Nat} (hk : 0 < k) (hd : 0 < d) {Q : List Nat → Prop} {L L' : List (List Nat)}
    (hc : CoversN N d Q L) (hl : levelCheckN N k d L L' = true) : CoversN N (k * d) Q L' := by
  intro w hq hw
  obtain ⟨s, hs, hsp⟩ := hc w hq (failsN_of_mul hk hw)
  have hu := map_fold_mem_choicesK hk hd w
  obtain ⟨c, hcs, hcp⟩ := choicesK_perm hsp.symm _ hu
  have hfu : failsN N (k * d) (w.map (fold · (k * d))) :=
    (failsN_map_fold (Nat.mul_pos hk hd) w).mpr hw
  have hfc : failsN N (k * d) c := (failsN_perm hcp).mpr hfu
  have h1 := List.all_eq_true.mp hl s hs
  have h2 := List.all_eq_true.mp h1 c hcs
  rw [failsNB_of_failsN hfc] at h2
  simp only [Bool.not_true, Bool.false_or, memP, List.any_eq_true] at h2
  obtain ⟨t, ht, htp⟩ := h2
  exact ⟨t, ht, (List.isPerm_iff.mp htp).trans hcp⟩

/-! base level with anchor row 1 -/

def allowedN (N p x : Nat) : Nat := bitsOf (fun a => decide (p ≤ N * fold (a * x) p)) (p / 2)

def QpN (p r : Nat) (w : List Nat) : Prop :=
  ∃ x0 rest, w = x0 :: rest ∧ x0 % p = 1 ∧ rest.length = r ∧ ∀ x ∈ rest, x % p ≠ 0

theorem fold_one (p : Nat) (hp : 2 ≤ p) : fold 1 p = 1 := by
  unfold fold; rw [Nat.mod_eq_of_lt (by omega)]; omega

theorem coversN_base {N p r : Nat} (hp : 2 ≤ p) (al : Nat → Nat)
    (hal : ∀ x, 1 ≤ x → x ≤ p / 2 → al x = allowedN N p x) :
    CoversN N p (QpN p r) ((enumC al (p / 2) r 1 [] (al 1)).map (1 :: ·)) := by
  intro w ⟨x0, rest, hw, hx0, hlen, hq⟩ hfw
  subst hw
  let u := rest.map (fold · p)
  let t := u.mergeSort leB
  have htp : t.Perm u := List.mergeSort_perm u leB
  have hsort := List.sorted_mergeSort (le := leB)
    (fun a b c h1 h2 => by simp [leB] at *; omega) (fun a b => by simp [leB]; omega) u
  have hrange : ∀ y ∈ t, 1 ≤ y ∧ y ≤ p / 2 := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp (htp.mem_iff.mp hy)
    have h1 := hq x hx
    have h2 := fold_le_half x p
    unfold fold at *
    have := Nat.mod_lt x (by omega : 0 < p)
    constructor <;> omega
  have hf0 : fold x0 p = 1 := by rw [← fold_mod, hx0, fold_one p hp]
  have hmapw : (x0 :: rest).map (fold · p) = 1 :: u := by simp [u, hf0]
  have hfail1 : failsN N p (1 :: u) := by
    rw [← hmapw]; exact (failsN_map_fold (by omega) _).mpr hfw
  have hft : failsN N p (1 :: t) := (failsN_perm (htp.cons 1)).mpr hfail1
  have hzero : finalCand al (al 1) t = 0 := by
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.zero_testBit, testBit_finalCand, hal 1 (Nat.le_refl 1) (by omega), allowedN, testBit_bitsOf]
    by_cases hi : i < p / 2
    · simp only [hi, decide_true, Bool.true_and]
      cases hb : decide (p ≤ N * fold ((i + 1) * 1) p)
      · rfl
      · simp only [Bool.true_and]
        cases ha : t.all (fun x => (al x).testBit i)
        · rfl
        · exfalso
          apply hft (i + 1)
          intro x hx
          rcases List.mem_cons.mp hx with rfl | hx
          · simpa using hb
          · have := List.all_eq_true.mp ha x hx
            rw [hal x (hrange x hx).1 (hrange x hx).2, allowedN, testBit_bitsOf] at this
            simpa [hi] using this
    · simp [hi]
  have hmem := enumC_complete al (p / 2) t 1 [] (al 1)
    (sortedFrom_of_pairwise hsort (fun y hy => (hrange y hy).1)) (fun y hy => (hrange y hy).2) hzero
  have hlen' : t.length = r := by rw [htp.length_eq]; simp [u, hlen]
  rw [hlen', List.nil_append] at hmem
  refine ⟨1 :: t, List.mem_map.mpr ⟨t, hmem, rfl⟩, ?_⟩
  rw [hmapw]; exact htp.cons 1


/-! climbing and the final exclusion -/

def nextLevelN (N k d : Nat) (L : List (List Nat)) : List (List Nat) :=
  (((L.flatMap (choicesK k d)).filter (failsNB N (k * d))).map (fun c => c.mergeSort leB)).eraseDups

def topD : List Nat → Nat → Nat
  | [], d => d
  | k :: ks, d => topD ks (k * d)

def climb (N : Nat) (qs : List Nat) : List Nat → Nat → List (List Nat) → Bool
  | [], _, L => L.all (fun s => qs.any (fun q => s.all (fun x => x % q == 0)))
  | k :: ks, d, L => decide (0 < k) && levelCheckN N k d L (nextLevelN N k d L) &&
      climb N qs ks (k * d) (nextLevelN N k d L)

theorem climb_sound (N : Nat) (qs : List Nat) (Q : List Nat → Prop) :
    ∀ (ks : List Nat) (d : Nat) (L : List (List Nat)), 0 < d → climb N qs ks d L = true →
      CoversN N d Q L → ∀ w, Q w → failsN N (topD ks d) w →
        ∃ q ∈ qs, ∀ y ∈ w.map (fold · (topD ks d)), y % q = 0 := by
  intro ks
  induction ks with
  | nil =>
    intro d L hd hc hcov w hq hf
    simp only [climb, List.all_eq_true, List.any_eq_true, beq_iff_eq] at hc
    obtain ⟨s, hs, hsp⟩ := hcov w hq hf
    obtain ⟨q, hq', hall⟩ := hc s hs
    exact ⟨q, hq', fun y hy => hall y (hsp.mem_iff.mpr hy)⟩
  | cons k ks ih =>
    intro d L hd hc hcov w hq hf
    simp only [climb, Bool.and_eq_true, decide_eq_true_eq] at hc
    obtain ⟨⟨hk, hl⟩, hrest⟩ := hc
    exact ih (k * d) _ (Nat.mul_pos hk hd) hrest (coversN_mul hk hd hcov hl) w hq hf

theorem dvd_of_fold_dvd {x D q : Nat} (hD : 0 < D) (hqD : q ∣ D) (h : fold x D % q = 0) : x % q = 0 := by
  have hxD : x % D % q = x % q := Nat.mod_mod_of_dvd x hqD
  unfold fold at h
  rcases Nat.le_total (x % D) (D - x % D) with h1 | h1
  · rw [Nat.min_eq_left h1] at h; rw [← hxD]; exact h
  · rw [Nat.min_eq_right h1] at h
    rw [← hxD]
    have h2 : q ∣ D - x % D := Nat.dvd_of_mod_eq_zero h
    have hle : x % D ≤ D := Nat.le_of_lt (Nat.mod_lt x hD)
    have h3 : q ∣ D - (D - x % D) := Nat.dvd_sub (Nat.sub_le D _) hqD h2
    rw [Nat.sub_sub_self hle] at h3
    exact Nat.mod_eq_zero_of_dvd h3

theorem climb_pos {N : Nat} {qs : List Nat} : ∀ {ks : List Nat} {d : Nat} {L : List (List Nat)},
    climb N qs ks d L = true → ∀ k ∈ ks, 0 < k := by
  intro ks
  induction ks with
  | nil => intro d L _ k hk; simp at hk
  | cons k ks ih =>
    intro d L hc k' hk'
    simp only [climb, Bool.and_eq_true, decide_eq_true_eq] at hc
    rcases List.mem_cons.mp hk' with rfl | hk'
    · exact hc.1.1
    · exact ih hc.2 k' hk'

theorem topD_pos : ∀ (ks : List Nat) (d : Nat), 0 < d → (∀ k ∈ ks, 0 < k) → 0 < topD ks d := by
  intro ks
  induction ks with
  | nil => intro d hd _; exact hd
  | cons k ks ih =>
    intro d hd hk
    exact ih (k * d) (Nat.mul_pos (hk k (List.mem_cons_self _ _)) hd) (fun k' h => hk k' (List.mem_cons_of_mem _ h))

def gridCheckN (N p r : Nat) (ks qs : List Nat) : Bool :=
  let n := p / 2
  let arr : Array Nat := (List.range (n + 1)).toArray.map (allowedN N p)
  let al : Nat → Nat := fun x => arr[x]!
  decide (2 ≤ p) && (List.range' 1 n).all (fun x => al x == allowedN N p x)
    && climb N qs ks p ((enumC al n r 1 [] (al 1)).map (1 :: ·))

theorem gridN_of_check (N p r : Nat) (ks qs : List Nat) (h : gridCheckN N p r ks qs = true) :
    ∀ w, QpN p r w → (∀ q ∈ qs, q ∣ topD ks p) → failsN N (topD ks p) w →
      ∃ q ∈ qs, ∀ x ∈ w, x % q = 0 := by
  simp only [gridCheckN, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, beq_iff_eq] at h
  obtain ⟨⟨hp, hal⟩, hcl⟩ := h
  have hal' : ∀ x, 1 ≤ x → x ≤ p / 2 → _ := fun x h1x hxn =>
    hal x (List.mem_range'.mpr ⟨x - 1, by omega, by omega⟩)
  have c1 := coversN_base (N := N) (r := r) hp _ hal'
  intro w hq hqs hf
  have hD : 0 < topD ks p := topD_pos ks p (by omega) (climb_pos hcl)
  obtain ⟨q, hq', hall⟩ := climb_sound N qs (QpN p r) ks p _ (by omega) hcl c1 w hq hf
  exact ⟨q, hq', fun x hx => dvd_of_fold_dvd hD (hqs q hq') (hall _ (List.mem_map.mpr ⟨x, hx, rfl⟩))⟩

end TF8

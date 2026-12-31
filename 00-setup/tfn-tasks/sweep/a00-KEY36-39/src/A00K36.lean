import Std

namespace A00K36

/-- One maximal open interval per label and centre, in integer ticks.
    A copy for another label is charged separately. -/
structure Arc where
  lo : Int
  hi : Int

def Hits (a : Arc) (z : Int) : Prop := a.lo < z ∧ z < a.hi
def Pins (a : Arc) (l r : Int) : Prop := a.lo < l ∧ r < a.hi
def leftCount (e : Int) : List Arc → Nat
  | [] => 0
  | a::xs => (if a.lo < e ∧ e ≤ a.hi then 1 else 0) + leftCount e xs

def weight (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => weight f n + f n

theorem one (e : Int) (xs : List Arc) (h : ∃ a ∈ xs, Hits a e) :
    1 ≤ leftCount e xs := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    rcases h with ⟨b,hb,lb,ub⟩
    rcases List.mem_cons.mp hb with rfl|ht
    · simp [leftCount,lb,Int.le_of_lt ub]
    · have u := ih ⟨b,ht,lb,ub⟩
      rw [leftCount]
      omega

theorem two (e : Int) (xs : List Arc) (h : ∃ a ∈ xs, Hits a e)
    (stop : ∃ a ∈ xs, a.lo < e ∧ a.hi = e) :
    2 ≤ leftCount e xs := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    rcases h with ⟨b,hb,lb,ub⟩
    rcases stop with ⟨c,hc,lc,uc⟩
    rcases List.mem_cons.mp hb with rfl|ht
    · rcases List.mem_cons.mp hc with rfl|htc
      · omega
      · have t : 1 ≤ leftCount e xs := by
          clear ih hb hc
          induction xs with
          | nil => simp at htc
          | cons d ys step =>
            rcases List.mem_cons.mp htc with rfl|htcc
            · simp [leftCount,lc,uc]
            · have u := step htcc
              rw [leftCount]
              omega
        simp only [leftCount, if_pos (And.intro lb (Int.le_of_lt ub))]
        omega
    · rcases List.mem_cons.mp hc with rfl|htc
      · have t := one e xs ⟨b,ht,lb,ub⟩
        simp only [leftCount, if_pos (And.intro lc ((show e ≤ c.hi by omega)))]
        omega
      · have t := ih ⟨b,ht,lb,ub⟩ ⟨c,htc,lc,uc⟩
        rw [leftCount]
        omega

theorem atLeast (f : Nat → Nat) (n : Nat) (h : ∀ i < n, 1 ≤ f i) :
    n ≤ weight f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    have t := ih (fun i hi => h i (by omega))
    have u := h n (by omega)
    rw [weight]
    omega

theorem excess (f : Nat → Nat) (n j : Nat) (hj : j < n)
    (h : ∀ i < n, 1 ≤ f i) (special : 2 ≤ f j) : n < weight f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    have t : ∀ i < n, 1 ≤ f i := fun i hi => h i (by omega)
    rw [weight]
    by_cases b : j < n
    · have u := ih b t
      have v := h n (by omega)
      omega
    · have u := atLeast f n t
      have v : j = n := by omega
      rw [v] at special
      omega

abbrev Chart := Nat → List Arc
def Full (X : Chart) (n : Nat) (e : Int) :=
  ∀ i < n, ∃ a ∈ X i, Hits a e
def Cap (X : Chart) (n : Nat) (e : Int) :=
  weight (fun i => leftCount e (X i)) n ≤ n

theorem exit (X : Chart) (n j : Nat) (a : Arc)
    (hj : j < n) (ha : a ∈ X j) (proper : a.lo < a.hi)
    (cap : Cap X n a.hi) : ¬ Full X n a.hi := by
  intro cover
  have b := excess (fun i => leftCount a.hi (X i)) n j hj
    (fun i hi => one a.hi (X i) (cover i hi))
    (two a.hi (X j) (cover j hj) ⟨a,ha,proper,rfl⟩)
  exact Nat.not_lt_of_ge cap b

theorem segment_iff (X : Chart) (n : Nat) (l r : Int) (lr : l ≤ r)
    (cap : ∀ e, l < e → e ≤ r → Cap X n e) :
    (∀ t, l ≤ t → t ≤ r → Full X n t) ↔
      ∀ i < n, ∃ a ∈ X i, Pins a l r := by
  constructor
  · intro h i hi
    obtain ⟨a,ha,al,la⟩ := h l (by omega) lr i hi
    refine ⟨a,ha,al,?_⟩
    by_cases b : a.hi ≤ r
    · exact False.elim (exit X n i a hi ha (by omega) (cap _ la b)
        (h _ (by omega) b))
    · omega
  · intro h t lt tr i hi
    obtain ⟨a,ha,al,rb⟩ := h i hi
    exact ⟨a,ha,by omega,by omega⟩

/-- If a single label has no long enough blocker, the left endpoint or
    the first chosen blocker's right endpoint is a witness for the chart. -/
theorem short (X : Chart) (n j : Nat) (l r : Int) (hj : j < n)
    (cap : ∀ e, l < e → e ≤ r → Cap X n e)
    (small : ∀ a ∈ X j, Hits a l → a.hi-a.lo ≤ r-l) :
    ¬ Full X n l ∨ ∃ a ∈ X j, l < a.hi ∧ a.hi ≤ r ∧ ¬ Full X n a.hi := by
  by_cases h : Full X n l
  · obtain ⟨a,ha,al,la⟩ := h j hj
    have t := small a ha ⟨al,la⟩
    have b : a.hi ≤ r := by omega
    exact Or.inr ⟨a,ha,la,b,exit X n j a hj ha (by omega) (cap _ la b)⟩
  · exact Or.inl h

#print axioms one
#print axioms two
#print axioms atLeast
#print axioms excess
#print axioms exit
#print axioms segment_iff
#print axioms short
end A00K36

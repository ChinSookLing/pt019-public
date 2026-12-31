-- Lean 4.16.0 core.  Edge i j A B stands for A * w i < B * w j.
namespace Chain
variable {ι : Type} (E : ι → ι → Nat → Nat → Prop) (f : ι) (cap : Nat)

def Pos (w : ι → Nat) : Prop := ∀ i, 0 < w i
def Edges (w : ι → Nat) : Prop := ∀ i j A B, E i j A B → A * w i < B * w j
def Sol (w : ι → Nat) : Prop := Pos w ∧ Edges E w ∧ w f ≤ cap

-- A bound h may be looser than the optimal one.
inductive Up : ι → Nat → Prop where
  | root : Up f cap
  | step {i j A B u h} : E i j A B → Up j u → B * u ≤ A * (h+1) → Up i h

theorem upper {w : ι → Nat} (hw : Sol E f cap w) {i u}
    (z : Up E f cap i u) : w i ≤ u := by
  induction z with
  | root => exact hw.2.2
  | @step i j A B u h e _ b ih =>
    have g := hw.2.1 i j A B e
    have s := Nat.mul_le_mul_left B ih
    apply Nat.le_of_not_gt
    intro bad
    have t := Nat.mul_le_mul_left A (show h+1 ≤ w i by omega)
    omega

private theorem least (P : Nat → Prop) (ex : ∃ n, P n) :
    ∃ n, P n ∧ ∀ k, P k → n ≤ k := by
  obtain ⟨n, hn⟩ := ex
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases a : ∃ k, k < n ∧ P k
    · obtain ⟨k,hk,b⟩ := a
      exact ih k hk b
    · exact ⟨n,hn,fun k h => Nat.le_of_not_gt (fun b => a ⟨k,b,h⟩)⟩

theorem greatest_solution (seen : ∀ i, ∃ u, Up E f cap i u)
    (live : ∀ i, ¬ Up E f cap i 0) :
    ∃ w, Sol E f cap w ∧ ∀ y, Sol E f cap y → ∀ i, y i ≤ w i := by
  have h := fun i => least _ (seen i)
  let w := fun i => Classical.choose (h i)
  have hw (i) : Up E f cap i (w i) ∧ ∀ k, Up E f cap i k → w i ≤ k :=
    Classical.choose_spec (h i)
  have pw : Pos w := by
    intro i
    have z := (hw i).1
    have ne : w i ≠ 0 := by
      intro eq
      rw [eq] at z
      exact live i z
    omega
  refine ⟨w, ⟨pw, ?_, (hw f).2 cap .root⟩, ?_⟩
  · intro i j A B e
    apply Nat.lt_of_not_ge
    intro bad
    have pi := pw i
    have lt : Up E f cap i (w i - 1) := by
      apply Up.step e (hw j).1
      rw [show w i - 1 + 1 = w i by omega]
      exact bad
    have z := (hw i).2 _ lt
    omega
  · intro y hy i
    exact upper E f cap hy (hw i).1

theorem alternative (seen : ∀ i, ∃ u, Up E f cap i u) :
    (∃ i, Up E f cap i 0) ↔ ¬ ∃ w, Sol E f cap w := by
  constructor
  · rintro ⟨i,hi⟩ ⟨w,hw⟩
    have h1 := upper E f cap hw hi
    have h2 := hw.1 i
    omega
  · intro no
    apply Classical.byContradiction
    intro bad
    obtain ⟨w,h,_⟩ := greatest_solution E f cap seen (fun i hi => bad ⟨i,hi⟩)
    exact no ⟨w,h⟩

-- Forward lower bounds are shared by all occurrences of a label.
inductive Lo : ι → Nat → Prop where
  | one (i) : Lo i 1
  | step {i j A B u h} : E i j A B → Lo i u → B * h ≤ A * u → Lo j (h+1)

theorem lower {w : ι → Nat} (pos : Pos w) (edges : Edges E w)
    {i u} (z : Lo E i u) : u ≤ w i := by
  induction z with
  | one i => exact pos i
  | @step i j A B u h e _ b ih =>
    have g := edges i j A B e
    have s := Nat.mul_le_mul_left A ih
    apply Nat.le_of_not_gt
    intro bad
    have t := Nat.mul_le_mul_left B (show w j ≤ h by omega)
    omega

private theorem largest (P : Nat → Prop) (ex : ∃ n, P n)
    (c : Nat) (hc : ∀ n, P n → n ≤ c) :
    ∃ n, P n ∧ ∀ k, P k → k ≤ n := by
  have he : ∃ d, ∃ k, P k ∧ d + k = c := by
    obtain ⟨k,h⟩ := ex
    have := hc k h
    exact ⟨c-k,k,h,by omega⟩
  obtain ⟨d,⟨n,hn,hnd⟩,hd⟩ := least _ he
  refine ⟨n,hn,?_⟩
  intro k hk
  have := hc k hk
  have := hd (c-k) ⟨k,hk,by omega⟩
  omega

theorem least_solution {v : ι → Nat} (hv : Sol E f cap v) :
    ∃ w, Sol E f cap w ∧ (∀ i, Lo E i (w i)) ∧
       ∀ y, Pos y → Edges E y → ∀ i, w i ≤ y i := by
  have h := fun i => largest (Lo E i) ⟨1,.one i⟩ (v i)
    (fun _ z => lower E hv.1 hv.2.1 z)
  let w := fun i => Classical.choose (h i)
  have hw (i) : Lo E i (w i) ∧ ∀ k, Lo E i k → k ≤ w i :=
    Classical.choose_spec (h i)
  have above : ∀ y, Pos y → Edges E y → ∀ i, w i ≤ y i :=
    fun _ hy ey i => lower E hy ey (hw i).1
  refine ⟨w,⟨fun i => (hw i).2 1 (.one i), ?_,
    Nat.le_trans (above v hv.1 hv.2.1 f) hv.2.2⟩,fun i => (hw i).1,above⟩
  intro i j A B e
  apply Nat.lt_of_not_ge
  intro bad
  have := (hw j).2 (w j + 1) (.step e (hw i).1 bad)
  omega

theorem all_tight {v : ι → Nat} (hv : Sol E f cap v)
    (minimal : ∀ w, Sol E f cap w → (∀ i, w i ≤ v i) → ∀ i, v i ≤ w i) :
    ∀ i, Lo E i (v i) := by
  obtain ⟨w,hw,s,b⟩ := least_solution E f cap hv
  have h := b v hv.1 hv.2.1
  intro i
  rw [Nat.le_antisymm (minimal w hw h i) (h i)]
  exact s i

theorem prefix_dies (seen : ∀ i, ∃ u, Up E f cap i u)
    {v : ι → Nat} (pos : Pos v) (edges : Edges E v) (terminal : cap < v f)
    (minimal : ∀ w, Sol E f cap w → (∀ i, w i ≤ v i) → ∀ i, v i ≤ w i) :
    ∃ i, Up E f cap i 0 := by
  apply (alternative E f cap seen).mpr
  rintro ⟨y,hy⟩
  obtain ⟨w,hw,_,b⟩ := least_solution E f cap hy
  have := minimal w hw (b v pos edges) f
  have := hw.2.2
  omega

-- Capping a coordinate below a number already forced in the forward
-- graph gives an explicit obstruction, even if not every row reaches f.
theorem meeting {i t u} (hi : Lo E i t) (hu : Up E f cap i u)
    (bad : u < t) : ∃ j, Up E f cap j 0 := by
  induction hi generalizing u with
  | one i =>
    have := show u = 0 by omega
    exact ⟨i,this ▸ hu⟩
  | @step i j A B v h e _ b ih =>
    by_cases z : v = 0
    · subst v
      have := Nat.mul_le_mul_left B (show u ≤ h by omega)
      simp at b
      by_cases u0 : u = 0
      · exact ⟨j,u0 ▸ hu⟩
      · exact ⟨i,.step e hu (by omega)⟩
    · have := Nat.mul_le_mul_left B (show u ≤ h by omega)
      have r : Up E f cap i (v-1) := by
        apply Up.step e hu
        rw [show v-1+1 = v by omega]
        omega
      exact ih r (by omega)

-- If lowering all coordinates in a set S by 1 is impossible, there is
-- an obstructing edge, with its exact two-sided integer cost.
theorem cut {v : ι → Nat} (hv : Sol E f cap v) (S : ι → Prop) [DecidablePred S]
    (hs : ∃ i, S i) (hp : ∀ i, S i → 1 < v i)
    (minimal : ∀ w, Sol E f cap w → (∀ i, w i ≤ v i) → ∀ i, v i ≤ w i) :
    ∃ i j A B, E i j A B ∧ S j ∧
      B * v j + (if S i then A else 0) ≤ A * v i + B := by
  apply Classical.byContradiction
  intro bad
  let w := fun i => if S i then v i - 1 else v i
  have h (i) : w i ≤ v i := by unfold w; split <;> omega
  have d (i) (a : Nat) : a * w i + (if S i then a else 0) = a * v i := by
    unfold w
    by_cases z : S i
    · simp only [if_pos z]
      have := hp i z
      rw [← Nat.mul_succ, show (v i - 1).succ = v i by omega]
    · simp [z]
  have sol : Sol E f cap w := by
    refine ⟨?_, ?_, Nat.le_trans (h f) hv.2.2⟩
    · intro i
      unfold w
      have := hv.1 i
      split
      · next z => have := hp i z; omega
      · assumption
    · intro i j A B e
      by_cases z : S j
      · have nij : ¬ (B * v j + (if S i then A else 0) ≤ A * v i + B) :=
          fun z' => bad ⟨i,j,A,B,e,z,z'⟩
        have di := d i A
        have dj := d j B
        rw [if_pos z] at dj
        omega
      · have t := Nat.mul_le_mul_left A (h i)
        have p := hv.2.1 i j A B e
        have : w j = v j := if_neg z
        rw [this]
        omega
  obtain ⟨i,hi⟩ := hs
  have k := minimal w sol h i
  have : w i = v i - 1 := if_pos hi
  have := hp i hi
  omega

-- A slack t which is no larger than BOTH coefficients forces both bounds.
theorem rigid {A B q d : Nat}
    (_cross : A*q < B*d)
    (forward_cost : B*d ≤ A*q+B) (back_cost : B*d ≤ A*q+A) :
    (∀ x y : Nat, A*x < B*y → q ≤ x → d ≤ y) ∧
    (∀ x y : Nat, A*x < B*y → y ≤ d → x ≤ q) := by
  constructor
  · intro x y h hx
    have := Nat.mul_le_mul_left A hx
    apply Nat.le_of_not_gt
    intro bad
    have r := Nat.mul_le_mul_left B (show y+1 ≤ d by omega)
    rw [Nat.mul_succ] at r
    omega
  · intro x y h hy
    have := Nat.mul_le_mul_left B hy
    apply Nat.le_of_not_gt
    intro bad
    have r := Nat.mul_le_mul_left A (show q+1 ≤ x by omega)
    rw [Nat.mul_succ] at r
    omega

theorem farey {n k l q d : Nat}
    (dn : d ≤ n) (qn : q ≤ n) (sum : n < q+d)
    (det : q*l = d*k+1) (lp : 1 ≤ l) (start : k=0 → q=1)
    (notboth : q < n ∨ d < n) :
    let A := n*l-1
    let B := n*k+1
    A*q < B*d ∧ B*d ≤ A*q+B ∧ B*d ≤ A*q+A := by
  dsimp
  have one := Nat.mul_le_mul_left n lp
  rw [Nat.mul_one] at one
  have h : n*l*q = n*k*d + n := by
    rw [Nat.mul_assoc n l q, Nat.mul_comm l q, det, Nat.mul_succ,
        Nat.mul_assoc n k d, Nat.mul_comm k d]
  have z : (n*l-1)*q + q = n*l*q := by
    have hh : (n*l-1).succ=n*l := by omega
    rw [← Nat.succ_mul, hh]
  have t : (n*k+1)*d=n*k*d+d := Nat.succ_mul _ _
  by_cases kz : k=0
  · have := start kz
    omega
  · have hh := Nat.mul_le_mul_left n (show 1 ≤ k by omega)
    rw [Nat.mul_one] at hh
    omega

end Chain
#print axioms Chain.upper
#print axioms Chain.greatest_solution
#print axioms Chain.alternative
#print axioms Chain.lower
#print axioms Chain.least_solution
#print axioms Chain.all_tight
#print axioms Chain.prefix_dies
#print axioms Chain.meeting
#print axioms Chain.cut
#print axioms Chain.rigid
#print axioms Chain.farey

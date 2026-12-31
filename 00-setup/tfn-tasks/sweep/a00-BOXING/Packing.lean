import Front
namespace Boxing
open ZBridge
variable {I : Type} {N a d : Nat}

-- "Repair" is the subfamily of open arcs chosen for counting.  Younger
-- means that replacement has lower speed sum, hence has a witness.
theorem no_repair {S : I → Prop} {V W : I → Nat}
    (younger : Win N W)
    (uses : ∀ x y, 0 < x → 2*x ≤ y → (∀ j, ok N (W j) x y) →
      ∀ i, ¬ S i → ok N (V i) x y)
    (repair : ∀ x y, 0 < x → 2*x ≤ y → (∀ i, ¬ S i → ok N (V i) x y) →
      ∃ j, ¬ ok N (W j) x y) : False := by
  obtain ⟨x,y,t,h,w⟩ := half younger
  have good (j) := (ok_iff_outside (show 0<y by omega)).mpr (w j)
  obtain ⟨j,bad⟩ := repair x y t h (uses x y t h good)
  exact bad (good j)

-- Disjoint successive label intervals require distinct small speeds.
theorem separate {l r L R x y : Nat} (e : r < L)
    (_p : l ≤ x) (q : x ≤ r) (s : L ≤ y) (_t : y ≤ R) : x ≠ y := by omega

-- The least right endpoint can replace the hitting point in any interval
-- it hit that does not lie strictly to the right.
theorem replace_right {l r L R x : Nat} (e : r ≤ R)
    (_p : l ≤ x) (q : x ≤ r) (s : L ≤ x) (_t : x ≤ R) :
    L ≤ r ∧ r ≤ R := by omega

theorem one_slot {j : Nat} (hd : d < N*a) (_pd : 0 < d) (_hn : 2 ≤ N)
    (left : N*(j*a)+d > N*d)
    (_right : N*(j*a) < N*d+d) (k : Nat) (jk : j+2 ≤ k) :
    ¬ (N*(k*a) < N*d+d) := by
  have g := Nat.mul_le_mul_right a jk
  have u := Nat.mul_le_mul_left N g
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_left_comm N 2] at u
  omega

def HitList (F : Nat → Nat → Prop) (n : Nat) : Prop :=
  ∃ a : Nat → Nat, ∀ l r, F l r → ∃ k, k<n ∧ l ≤ a k ∧ a k ≤ r

def Packed (F : Nat → Nat → Prop) (n : Nat) : Prop :=
  ∃ l r : Nat → Nat, (∀ i, i<n → F (l i) (r i)) ∧
    (∀ i j, i<j → j<n → r i < l j)

private theorem firstRight (P : Nat → Prop) (yes : ∃ n, P n) :
    ∃ k, P k ∧ ∀ n, P n → k ≤ n := by
  obtain ⟨n,hn⟩ := yes
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases b : ∃ i, i<n ∧ P i
    · obtain ⟨i,r,t⟩ := b
      exact ih i r t
    · exact ⟨n,hn, fun i q => Nat.le_of_not_gt (fun y => b ⟨i,y,q⟩)⟩

-- Only the endpoints must be bounded.  The family may be specified by
-- an arbitrary predicate, including one quantified over rational times.
theorem greedy {M k : Nat} {F : Nat → Nat → Prop}
    (bd : ∀ l r, F l r → l ≤ r ∧ r ≤ M) (lo : ∀ l r, F l r → k ≤ l) :
    ∃ n, HitList F n ∧ Packed F n := by
  suffices h : ∀ s, M < k+s → ∃ n, HitList F n ∧ Packed F n from h (M+1) (by omega)
  intro s
  induction s generalizing k F with
  | zero =>
    intro u
    have no (l r : Nat) (f : F l r) : False := by
      have := bd l r f
      have := lo l r f
      omega
    exact ⟨0, ⟨id,fun l r p => False.elim (no l r p)⟩, ⟨id,id,by intros; omega,by intros; omega⟩⟩
  | succ s ih =>
    intro u
    by_cases yes : ∃ r l, F l r
    · obtain ⟨R,⟨L,p⟩,sm⟩ := firstRight (fun r => ∃ l, F l r) yes
      have := bd L R p
      have := lo L R p
      let T := fun l r => F l r ∧ R < l
      obtain ⟨n,⟨a,hit⟩,⟨l,r,member,sep⟩⟩ := ih (k:=R+1) (F:=T)
        (fun x y f => bd x y f.1) (fun _ _ f => f.2) (by omega)
      refine ⟨n+1,⟨fun i => if i=0 then R else a (i-1),?_⟩,
        ⟨(fun i => if i=0 then L else l (i-1)),(fun i => if i=0 then R else r (i-1)),?_,?_⟩⟩
      · intro x y f
        by_cases t : R < x
        · obtain ⟨i,h,b,c⟩ := hit x y ⟨f,t⟩
          exact ⟨i+1,by omega,by simpa using b,by simpa using c⟩
        · exact ⟨0,by omega,by simp; omega,by simpa using sm y ⟨x,f⟩⟩
      · intro i hi
        cases i with
        | zero => simpa using p
        | succ i => simpa using (member i (by omega)).1
      · intro i j h g
        cases j with
        | zero => omega
        | succ j =>
          cases i with
          | zero => simpa using (member j (by omega)).2
          | succ i => simpa using sep i j (by omega) (by omega)
    · exact ⟨0, ⟨id,fun l r p => False.elim (yes ⟨r,l,p⟩)⟩, ⟨id,id,by intros; omega,by intros; omega⟩⟩

end Boxing
#print axioms Boxing.no_repair
#print axioms Boxing.separate
#print axioms Boxing.replace_right
#print axioms Boxing.one_slot
#print axioms Boxing.greedy

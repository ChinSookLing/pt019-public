import Guard
namespace Last
open ZBridge
variable {m N a D : Nat} {V : Fin m → Nat}
instance (n v a d) : Decidable (ok n v a d) := by unfold ok;infer_instance
def misses (N D : Nat) (V : Fin m → Nat) (a : Nat) :=
  (List.finRange m).filter fun i => decide (¬ok (N-1) (V i) a D)
def zeros (N D : Nat) (V : Fin m → Nat) (a : Nat) :=
  (misses N D V a).filter fun i => a*V i%D==0
def due (N D : Nat) (V : Fin m → Nat) (a : Nat) :=
  (misses N D V a).length

theorem mem_miss (i : Fin m) :
    i∈misses N D V a ↔ ¬ok (N-1) (V i) a D := by
  simp [misses,Rise.fin_mem i]

theorem one (pn : 2≤N) (pd : 0<D) (pa : a≤D) (pv : ∀ i, 0<V i)
    (no : ¬Win N V) (h : due N D V a=1) :
    ∃ i, i∈misses N D V a ∧ Trap N D V i a := by
  obtain ⟨i,e⟩ := List.length_eq_one.mp h
  refine ⟨i,by simp [e],two_sides pn pd pa (pv i) ?_ no⟩
  intro j ne
  apply Classical.byContradiction
  intro bad
  have z := (mem_miss _).mpr bad
  rw [e] at z
  exact ne (List.mem_singleton.mp z)

theorem balance (pn : 2≤N) (pd : 0<D) (pa : a≤D) (pv : ∀ i, 0<V i) (pm : 0<m)
    (no : ¬Win N V) {c : Nat}
    (risk : ∀ i, i∈misses N D V a → Trap N D V i a → 0<c) :
    2+((zeros N D V a).length-2) ≤ due N D V a + c := by
  have sub : (zeros N D V a).length ≤ due N D V a := List.length_filter_le _ _
  by_cases z : due N D V a=0
  · have eq : misses N D V a=[] := List.eq_nil_of_length_eq_zero z
    apply False.elim
    apply no
    apply trim pd ⟨0,pm⟩ (b:=a)
    intro j
    apply mono pd (by omega : N-1≤N)
    apply Classical.byContradiction
    intro bad
    have h := (mem_miss _).mpr bad
    rw [eq] at h
    contradiction
  by_cases e : due N D V a=1
  · obtain ⟨i,g,h⟩ := one pn pd pa pv no e
    have := risk i g h
    omega
  · omega

def total (s : List Nat) (f : Nat → Nat) := (s.map f).sum
def over (N D : Nat) (V : Fin m → Nat) (a : Nat) := (zeros N D V a).length-2

theorem mass (pn : 2≤N) (pd : 0<D) (pv : ∀ i, 0<V i) (pm : 0<m)
    (s : List Nat) (valid : ∀ a ∈ s, a≤D)
    (c : Nat → Nat)
    (risk : ∀ a ∈ s, ∀ i, i∈misses N D V a → Trap N D V i a → 0<c a)
    (gain : total s (due N D V)+total s c<2*s.length+total s (over N D V)) :
    Win N V := by
  apply Classical.byContradiction
  intro no
  induction s with
  | nil => simp [total] at gain
  | cons a s ih =>
    have r := balance pn pd (valid a (by simp)) pv pm no (risk a (by simp))
    apply ih (fun x g => valid x (by simp [g])) (fun x g => risk x (by simp [g]))
    simp only [total,List.map_cons,List.sum_cons,List.length_cons,Nat.mul_succ] at gain ⊢
    unfold over at *
    omega
end Last
#print axioms Last.mem_miss
#print axioms Last.one
#print axioms Last.balance
#print axioms Last.mass

import Forest
namespace Free
open ZBridge
variable {N D a b : Nat} {us : List Line}

def spare (f : Nat → Int) (a b : Nat) : Prop :=
  f b + (a:Int) < f a + (b:Int)
instance (f : Nat → Int) (a b : Nat) : Decidable (spare f a b) := by
  unfold spare; infer_instance

def read (f : Nat → Int) : Nat → Nat → Nat → Nat
  | 0,a,_ => a
  | k+1,a,b =>
    let m := (a+b)/2
    if spare f a m then read f k a m else read f k m b

theorem binary {f : Nat → Int} {k : Nat}
    (ab : a<b) (size : b≤a+2^k) (room : spare f a b) :
    let x := read f k a b
    a≤x ∧ x<b ∧ f (x+1)≤f x := by
  induction k generalizing a b with
  | zero =>
    rw [Nat.pow_zero] at size
    have e : b=a+1 := by omega
    subst b
    unfold spare at room
    simp only [read]
    omega
  | succ k ih =>
    rw [Nat.pow_succ] at size
    by_cases h : a+1=b
    · subst b
      have eq : (a+(a+1))/2=a := by omega
      have no : ¬spare f a a := by unfold spare;omega
      simp only [read,eq,if_neg no]
      exact ih ab (by have := Nat.two_pow_pos k; omega) room
    let m := (a+b)/2
    have l : a<m := by unfold m; omega
    have r : m<b := by unfold m; omega
    change a≤read f (k+1) a b ∧ _
    rw [read]
    by_cases t : spare f a m
    · simp only [← show m = (a+b)/2 from rfl,if_pos t]
      have z := ih l (by unfold m; omega) t
      dsimp only at z
      exact ⟨z.1, Nat.lt_trans z.2.1 r, z.2.2⟩
    · simp only [← show m = (a+b)/2 from rfl,if_neg t]
      have u : spare f m b := by unfold spare at *; omega
      have z := ih r (by unfold m; omega) u
      dsimp only at z
      exact ⟨Nat.le_trans (Nat.le_of_lt l) z.1, z.2⟩

theorem recover (pn : 2≤N) (valid : Valid N D us)
    {k : Nat} (ab : a<b) (size : b≤a+2^k) (room : spare (bill N us) a b) :
    let x := read (bill N us) k a b
    a≤x ∧ x<b ∧ Good N D us x := by
  obtain ⟨l,h,e⟩ := binary ab size room
  have z := account pn valid (read (bill N us) k a b)
  exact ⟨l,h,z.2.mp (Int.le_antisymm e z.1)⟩

structure Plan {I : Type} (N : Nat) (v : I → Nat) where
  D : Nat
  a : Nat
  b : Nat
  lines : List Line
  lo : 0<a
  len : a<b
  hi : b≤D
  valid : Valid N D lines
  room : spare (bill N lines) a b
  cover : ∀ i, (∀ x, a≤x → x<b → ok N (v i) x D) ∨ ∃ l ∈ lines, l.w=v i

theorem close {I : Type} {v : I → Nat} (pn : 2≤N) (p : Plan N v) :
    Win N v := by
  have sz : p.b≤p.a+2^p.b := by have := Nat.lt_two_pow_self (n:=p.b); omega
  obtain ⟨l,h,g⟩ := recover pn p.valid p.len sz p.room
  refine ⟨_,p.D, Nat.lt_of_lt_of_le p.lo l, Nat.lt_of_lt_of_le h p.hi,?_⟩
  intro i
  rcases p.cover i with k|⟨u,mem,e⟩
  · exact k _ l h
  · rw [← e]; exact g _ mem
end Free
#print axioms Free.binary
#print axioms Free.recover
#print axioms Free.close

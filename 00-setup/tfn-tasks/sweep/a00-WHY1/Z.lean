import Chain
-- Core Lean 4.16.0. All fractions are expressed by integer comparisons.
namespace ZBridge
open Chain
abbrev Graph (I : Type) := I → I → Nat → Nat → Prop

variable {I : Type} {N : Nat}
def ok (N w a d : Nat) : Prop :=
  d ≤ N * min ((a*w)%d) (d-(a*w)%d)

def Win (N : Nat) (v : I → Nat) : Prop :=
  ∃ a d : Nat, 0 < a ∧ a < d ∧ ∀ i, ok N (v i) a d

def Outside (N w a d : Nat) : Prop :=
  ∀ k : Nat, (N*k+1)*d ≤ N*a*w ∨ N*a*w + d ≤ N*k*d

private theorem splitMul (n x d : Nat) :
    n*x = n*(x/d)*d + n*(x%d) := by
  have t := congrArg (fun z => n*z) (Nat.div_add_mod x d)
  dsimp at t
  rw [Nat.mul_add, Nat.mul_comm d (x/d), ← Nat.mul_assoc] at t
  exact t.symm

private theorem pair_ok {N a d w : Nat} :
    ok N w a d ↔ d ≤ N*((a*w)%d) ∧ d ≤ N*(d-(a*w)%d) := by
  unfold ok
  by_cases h : (a*w)%d ≤ d-(a*w)%d
  · rw [Nat.min_eq_left h]
    have := Nat.mul_le_mul_left N h
    omega
  · have h' : d-(a*w)%d ≤ (a*w)%d := by omega
    rw [Nat.min_eq_right h']
    have := Nat.mul_le_mul_left N h'
    omega

theorem ok_iff_outside {N w a d : Nat} (hd : 0 < d) :
    ok N w a d ↔ Outside N w a d := by
  have r := Nat.mod_lt (a*w) hd
  have split := splitMul N (a*w) d
  rw [← Nat.mul_assoc N a w] at split
  have s : N*(d-(a*w)%d) + N*((a*w)%d) = N*d := by
    rw [← Nat.mul_add, Nat.sub_add_cancel (Nat.le_of_lt r)]
  rw [pair_ok]
  constructor
  · rintro ⟨h0,h1⟩ k
    by_cases hk : k ≤ (a*w)/d
    · left
      have q := Nat.mul_le_mul_right d (Nat.mul_le_mul_left N hk)
      rw [Nat.add_mul,Nat.one_mul]
      omega
    · right
      have q := Nat.mul_le_mul_right d
        (Nat.mul_le_mul_left N (show (a*w)/d + 1 ≤ k by omega))
      rw [Nat.mul_succ,Nat.add_mul] at q
      omega
  · intro h
    have m := h ((a*w)/d)
    have t := h ((a*w)/d+1)
    rw [Nat.add_mul,Nat.one_mul] at m
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_succ, Nat.add_mul] at t
    omega

theorem mirror {N w a d : Nat} (ha : a ≤ d) (hd : 0 < d)
    (h : ok N w a d) : ok N w (d-a) d := by
  apply (ok_iff_outside hd).mpr
  intro k
  have tot : N*(d-a)*w + N*a*w = N*w*d := by
    rw [← Nat.add_mul, ← Nat.mul_add, Nat.sub_add_cancel ha, Nat.mul_right_comm]
  rw [Nat.add_mul, Nat.one_mul]
  by_cases z : k ≤ w
  · have t := (ok_iff_outside hd).mp h (w-k)
    rw [Nat.add_mul, Nat.one_mul] at t
    have e : N*(w-k)*d + N*k*d = N*w*d := by
      rw [← Nat.add_mul, ← Nat.mul_add, Nat.sub_add_cancel z]
    omega
  · right
    have t := Nat.mul_le_mul_right d
      (Nat.mul_le_mul_left N (show w+1 ≤ k by omega))
    rw [Nat.mul_succ, Nat.add_mul] at t
    by_cases nz : N = 0
    · subst N
      have b := (pair_ok.mp h).1
      simp at b
      omega
    · have p := Nat.mul_le_mul_right d (show 1 ≤ N by omega)
      rw [Nat.one_mul] at p
      omega

theorem half {v : I → Nat} (h : Win N v) :
    ∃ a d : Nat, 0 < a ∧ 2*a ≤ d ∧ ∀ i, Outside N (v i) a d := by
  obtain ⟨a,d,ha,hd,w⟩ := h
  have pd : 0 < d := by omega
  by_cases sm : 2*a ≤ d
  · exact ⟨a,d,ha,sm,fun i => (ok_iff_outside pd).mp (w i)⟩
  · exact ⟨d-a,d,by omega,by omega,
      fun i => (ok_iff_outside pd).mp (mirror (Nat.le_of_lt hd) pd (w i))⟩

def emptyG : Graph I := fun _ _ _ _ => False
def ins (E : Graph I) (i j : I) (a b : Nat) : Graph I :=
  fun x y c d => E x y c d ∨ (x=i ∧ y=j ∧ c=a ∧ d=b)
def seenAt (i : I) (k : Nat) : I → Nat → Prop := fun j l => j=i ∧ l=k
def mark (P : I → Nat → Prop) (j : I) (l : Nat) :=
  fun x k => P x k ∨ (x=j ∧ k=l)

-- P records which positions have occurred. The terminal pair and E are derived.
inductive Word (N : Nat) : I → Nat → (I → Nat → Prop) → Graph I → Prop where
  | start (i : I) : Word N i 0 (seenAt i 0) emptyG
  | more {i k P E} (j : I) (l : Nat) :
      Word N i k P E → i ≠ j → 0 < l → (∀ b, P j b → b < l) →
      Word N j l (mark P j l) (ins E i j (N*l-1) (N*k+1))

-- The time a/d, if safe, must be to the right of EVERY arc's right endpoint.
theorem endpoint {v : I → Nat} {i k P E a d} (p : Word N i k P E)
    (edges : Edges E v) (_pv : Pos v) (pd : 0 < d)
    (safe : ∀ x, Outside N (v x) a d) :
    (N*k+1)*d ≤ N*a*v i := by
  induction p with
  | start i =>
    have z := safe i 0
    simp at z
    omega
  | @more i k P E j l _ _ _ _ ih =>
    have old : Edges E v := fun _ _ _ _ e => edges _ _ _ _ (Or.inl e)
    have b := ih old
    have e := edges i j (N*l-1) (N*k+1) (Or.inr ⟨rfl,rfl,rfl,rfl⟩)
    rcases safe j l with h | h
    · exact h
    · have h' : N*a*v j ≤ (N*l-1)*d := by
        rw [Nat.sub_one_mul]
        exact Nat.le_sub_of_add_le h
      have e' := Nat.mul_lt_mul_of_pos_right e pd
      rw [Nat.mul_right_comm (N*l-1), Nat.mul_right_comm (N*k+1)] at e'
      have l1 := Nat.mul_le_mul_right (v i) h'
      have r1 := Nat.mul_le_mul_right (v j) b
      rw [Nat.mul_right_comm (N*a) (v j)] at l1
      omega

theorem sol_no_win {v : I → Nat} {i k P E} (p : Word N i k P E)
    (sol : Sol E i (2*k) v) : ¬ Win N v := by
  intro w
  obtain ⟨a,d,ha,hd,s⟩ := half w
  have pd : 0 < d := by omega
  have t := endpoint p sol.2.1 sol.1 pd s
  rw [Nat.add_mul,Nat.one_mul] at t
  have g := Nat.mul_le_mul_left (N*a) sol.2.2
  have h := Nat.mul_le_mul_left (N*k) hd
  have b : N*a*(2*k) = N*k*(2*a) := by
    rw [Nat.mul_comm 2 k, ← Nat.mul_assoc, Nat.mul_right_comm N a k,
        Nat.mul_assoc (N*k), Nat.mul_comm a 2]
  omega

-- The right endpoint at (i,k) is a / (N * v i), a = N*k+1.
def EndWin (N : Nat) (v : I → Nat) : Prop :=
  ∃ i k, 2*(N*k+1) ≤ N*v i ∧ ∀ j, ok N (v j) (N*k+1) (N*v i)

theorem end_win {v : I → Nat} (h : EndWin N v) : Win N v := by
  obtain ⟨i,k,le,h⟩ := h
  exact ⟨_,_,by omega,by omega,h⟩

def Realized (N : Nat) (v : I → Nat) : Prop :=
  ∃ i k P E, Word N i k P E ∧ Sol E i (2*k) v

-- An auxiliary common scaling for the termination measure only.
private theorem common {m : Nat} (v : Fin m → Nat) (p : Pos v) :
    ∃ C : Nat, 0 < C ∧ ∀ i, ∃ q, 0 < q ∧ v i * q = C := by
  induction m with
  | zero => exact ⟨1,by decide, fun i => Fin.elim0 i⟩
  | succ m ih =>
    obtain ⟨c,pc,hc⟩ := ih (fun i => v i.succ) (fun i => p i.succ)
    refine ⟨v 0*c,Nat.mul_pos (p 0) pc,?_⟩
    intro i
    cases i using Fin.cases with
    | zero => exact ⟨c,pc,rfl⟩
    | succ i =>
      obtain ⟨q,pq,e⟩ := hc i
      exact ⟨v 0*q,Nat.mul_pos (p 0) pq,by rw [Nat.mul_left_comm, e]⟩

private theorem jump {u v a N : Nat} (hn : 2 ≤ N) (pu : 0 < u) (pav : 0 < a*v)
    (bad : ¬ ok N v a (N*u)) :
    ∃ l, (N*l-1)*u < a*v ∧ a*v < (N*l+1)*u := by
  have pn : 0 < N := by omega
  have pd := Nat.mul_pos pn pu
  have h : ¬ Outside N v a (N*u) :=
    fun t => bad ((ok_iff_outside pd).mpr t)
  apply Classical.byContradiction
  intro no
  apply h
  intro l
  rw [Nat.mul_left_comm (N*l+1) N u, Nat.mul_left_comm (N*l) N u,
      Nat.mul_assoc N a v, ← Nat.mul_add]
  by_cases z : (N*l+1)*u ≤ a*v
  · exact Or.inl (Nat.mul_le_mul_left _ z)
  · have hl : 0 < l := by
      by_cases e : l=0
      · subst l
        exact False.elim (no ⟨0,by simpa using pav,Nat.lt_of_not_ge z⟩)
      · omega
    have h1 : a*v ≤ (N*l-1)*u :=
      Nat.le_of_not_gt (fun r => no ⟨l,r,Nat.lt_of_not_ge z⟩)
    have h2 := Nat.mul_pos pn hl
    have e : (N*l-1)*u+u=N*l*u := by
      rw [← Nat.succ_mul, show (N*l-1).succ=N*l by omega]
    exact Or.inr (Nat.mul_le_mul_left _ (show a*v+u ≤ N*l*u by omega))

private theorem cmp {v q : I → Nat} {C : Nat}
    (_pv : Pos v) (pq : Pos q) (same : ∀ i, v i*q i = C)
    {i j : I} {a b : Nat} (h : a * v j < b * v i) : a*q i < b*q j := by
  have t := Nat.mul_lt_mul_of_pos_right h (Nat.mul_pos (pq i) (pq j))
  have e1 : a*v j*(q i*q j)=a*q i*C := by
    rw [← same j]
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  have e2 : b*v i*(q i*q j)=b*q j*C := by
    rw [← same i]
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  rw [e1,e2] at t
  exact Nat.lt_of_mul_lt_mul_right t

private theorem sweep {v q : I → Nat} {C : Nat} (hn : 2 ≤ N)
    (pv : Pos v) (pq : Pos q) (same : ∀ i, v i*q i = C)
    (t : Nat) (i : I) (k : Nat) (P : I → Nat → Prop) (E : Graph I)
    (p : Word N i k P E) (edges : Edges E v)
    (front : ∀ x b, P x b → (N*b+1)*q x ≤ (N*k+1)*q i)
    (measure : t = N*C - (N*k+1)*q i) :
    EndWin N v ∨ Realized N v := by
  induction t using Nat.strongRecOn generalizing i k P E with
  | ind t ih =>
    by_cases done : v i ≤ 2*k
    · exact Or.inr ⟨i,k,P,E,p,pv,edges,done⟩
    have s := Nat.mul_le_mul_left N (show k+k+1 ≤ v i by omega)
    rw [Nat.mul_succ,Nat.mul_add] at s
    have hhalf : 2*(N*k+1) ≤ N*v i := by omega
    have hm : (N*k+1)*q i < N*C := by
      rw [← same i,← Nat.mul_assoc]
      exact Nat.mul_lt_mul_of_pos_right (by omega) (pq i)
    by_cases win : ∀ j, ok N (v j) (N*k+1) (N*v i)
    · exact Or.inl ⟨i,k,hhalf,win⟩
    have ex : ∃ j, ¬ok N (v j) (N*k+1) (N*v i) := by
      apply Classical.byContradiction
      intro n
      exact win (fun j => Classical.byContradiction (fun z => n ⟨j,z⟩))
    obtain ⟨j,bad⟩ := ex
    obtain ⟨l,step,ext⟩ := jump hn (pv i) (Nat.mul_pos (Nat.succ_pos _) (pv j)) bad
    have grows : (N*k+1)*q i < (N*l+1)*q j := cmp pv pq same ext
    have dec : N*C - (N*l+1)*q j < t := by omega
    by_cases z : l=0
    · subst l
      apply ih _ dec j 0 _ _ (.start j) _ _ rfl
      · exact fun _ _ _ _ h => False.elim h
      · intro x b h
        obtain ⟨rfl,rfl⟩ := h
        exact Nat.le_refl _
    have ne : i ≠ j := by
      intro h
      subst j
      have hk := Nat.lt_of_mul_lt_mul_right ext
      have ht := Nat.lt_of_mul_lt_mul_right step
      have kl : k < l := Nat.lt_of_mul_lt_mul_left (by omega : N*k < N*l)
      have u := Nat.mul_le_mul_left N kl
      rw [Nat.mul_succ] at u
      omega
    have ordered : ∀ b, P j b → b < l := by
      intro b h
      have u := Nat.lt_of_mul_lt_mul_right (Nat.lt_of_le_of_lt (front j b h) grows)
      exact Nat.lt_of_mul_lt_mul_left (by omega : N*b < N*l)
    apply ih _ dec j l _ _ (.more j l p ne (by omega) ordered) _ _ rfl
    · intro a b c d e
      rcases e with e|⟨rfl,rfl,rfl,rfl⟩
      · exact edges _ _ _ _ e
      · exact step
    · intro a b h
      rcases h with h|⟨rfl,rfl⟩
      · exact Nat.le_trans (front a b h) (Nat.le_of_lt grows)
      · exact Nat.le_refl _

theorem endpoints_or_word {m : Nat} (hn : 2 ≤ N) (v : Fin (m+1) → Nat)
    (pv : Pos v) : EndWin N v ∨ Realized N v := by
  obtain ⟨C,_,hc⟩ := common v pv
  let q := fun i => Classical.choose (hc i)
  have g (i) : 0 < q i ∧ v i*q i = C := Classical.choose_spec (hc i)
  apply sweep hn pv (fun i => (g i).1) (fun i => (g i).2) _ 0 0 _ _ (.start 0) _ _ rfl
  · exact fun _ _ _ _ h => False.elim h
  · intro x b h
    obtain ⟨rfl,rfl⟩ := h
    exact Nat.le_refl _

theorem realized_iff {m : Nat} (hn : 2 ≤ N) (v : Fin (m+1) → Nat) (pv : Pos v) :
    Realized N v ↔ ¬ Win N v := by
  constructor
  · rintro ⟨_,_,_,_,p,s⟩
    exact sol_no_win p s
  · intro f
    rcases endpoints_or_word hn v pv with a|b
    · exact False.elim (f (end_win a))
    · exact b

theorem endpoint_iff {m : Nat} (hn : 2 ≤ N) (v : Fin (m+1) → Nat) (pv : Pos v) :
    Win N v ↔ EndWin N v := by
  constructor
  · intro f
    rcases endpoints_or_word hn v pv with a|b
    · exact a
    · exact False.elim ((realized_iff hn v pv).mp b f)
  · exact end_win

-- The exact update of CHAIN (2). No transitions from zero.
inductive Back (E : Graph I) (f : I) (cap : Nat) : I → Nat → Prop where
  | root : Back E f cap f cap
  | step {i j A B u} : E i j A B → Back E f cap j u → 0 < u →
      Back E f cap i ((B*u-1)/A)

theorem coefficients (hn : 2 ≤ N) {i : I} {k P E} (p : Word N i k P E) :
    ∀ x y A B, E x y A B → 0 < A ∧ 0 < B := by
  induction p with
  | start => exact fun _ _ _ _ f => False.elim f
  | @more i k P E j l _ _ pl _ ih =>
    intro x y A B e
    rcases e with e|⟨rfl,rfl,rfl,rfl⟩
    · exact ih x y A B e
    · have := Nat.mul_le_mul_left N pl
      rw [Nat.mul_one] at this
      omega

private theorem closure {i : I} {k P E} (p : Word N i k P E) (C : I → Prop)
    (root : C i) (closed : ∀ x y A B, E x y A B → C y → C x) :
    ∀ x y A B, E x y A B → C y := by
  induction p with
  | start => exact fun _ _ _ _ f => False.elim f
  | @more i k P E j l _ _ _ _ ih =>
    have b := closed i j (N*l-1) (N*k+1) (Or.inr ⟨rfl,rfl,rfl,rfl⟩) root
    have c : ∀ x y A B, E x y A B → C y → C x :=
      fun _ _ _ _ z => closed _ _ _ _ (Or.inl z)
    intro x y A B e
    rcases e with e|⟨rfl,rfl,rfl,rfl⟩
    · exact ih b c x y A B e
    · exact root

private theorem minNat (R : Nat → Prop) (e : ∃ n, R n) :
    ∃ n, R n ∧ ∀ b, R b → n ≤ b := by
  obtain ⟨n,h⟩ := e
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases z : ∃ b, b < n ∧ R b
    · obtain ⟨b,l,t⟩ := z
      exact ih b l t
    · exact ⟨n,h,fun b t => Nat.le_of_not_gt (fun l => z ⟨b,l,t⟩)⟩

theorem exact_bound {i : I} {k P E} (hn : 2 ≤ N) (p : Word N i k P E)
    {v : I → Nat} (s : Sol E i (2*k) v) {j b} (h : Back E i (2*k) j b) :
    v j ≤ b := by
  induction h with
  | root => exact s.2.2
  | @step x y A B u e _ _ ih =>
    have pa := (coefficients hn p x y A B e).1
    apply (Nat.le_div_iff_mul_le pa).mpr
    rw [Nat.mul_comm]
    have g := s.2.1 _ _ _ _ e
    have r := Nat.mul_le_mul_left B ih
    omega

theorem assemble {i : I} {k P E} (hn : 2 ≤ N) (p : Word N i k P E)
    (live : ∀ x, ¬ Back E i (2*k) x 0) :
    ∃ w, Sol E i (2*k) w ∧ ∀ j, (∃ b, Back E i (2*k) j b) →
        Back E i (2*k) j (w j) ∧ ∀ b, Back E i (2*k) j b → w j ≤ b := by
  let R := Back E i (2*k)
  have choose (x : I) : ∃ n, 0 < n ∧ ((∃ b, R x b) →
      R x n ∧ ∀ b, R x b → n ≤ b) := by
    by_cases ex : ∃ b, R x b
    · obtain ⟨n,h,m⟩ := minNat (R x) ex
      have ne : n ≠ 0 := fun z => live x (z ▸ h)
      exact ⟨n,by omega,fun _ => ⟨h,m⟩⟩
    · exact ⟨1,by decide,fun z => False.elim (ex z)⟩
  let w := fun x => Classical.choose (choose x)
  have h (x) : 0 < w x ∧ ((∃ b, R x b) → R x (w x) ∧ ∀ b, R x b → w x ≤ b) :=
    Classical.choose_spec (choose x)
  have r : R i (2*k) := .root
  have reach : ∀ x y A B, E x y A B → ∃ b, R y b := by
    apply closure p (fun x => ∃ b, R x b) ⟨_,r⟩
    rintro x y A B e ⟨b,hb⟩
    have nb : b ≠ 0 := fun z => live y (z ▸ hb)
    exact ⟨_,.step e hb (by omega)⟩
  refine ⟨w,⟨fun x => (h x).1,?_,((h i).2 ⟨_,r⟩).2 _ r⟩,fun x => (h x).2⟩
  intro x y A B e
  obtain ⟨pa,pb⟩ := coefficients hn p x y A B e
  have ry := ((h y).2 (reach x y A B e)).1
  have rx : R x ((B*w y-1)/A) := .step e ry (h y).1
  have le := ((h x).2 ⟨_,rx⟩).2 _ rx
  have u := (Nat.le_div_iff_mul_le pa).mp le
  rw [Nat.mul_comm] at u
  have pos := Nat.mul_pos pb (h y).1
  omega

theorem fixed_word {i : I} {k P E} (hn : 2 ≤ N) (p : Word N i k P E) :
    (∃ j, Back E i (2*k) j 0) ↔ ¬ ∃ v, Sol E i (2*k) v := by
  constructor
  · rintro ⟨j,b⟩ ⟨v,s⟩
    have h := exact_bound hn p s b
    have r := s.1 j
    omega
  · intro h
    apply Classical.byContradiction
    intro z
    obtain ⟨v,hv,_⟩ := assemble hn p (fun x s => z ⟨x,s⟩)
    exact h ⟨v,hv⟩

def Z (N m : Nat) : Prop :=
  ∀ (i : Fin m) k P E, Word N i k P E → 0 < k → ∃ j, Back E i (2*k) j 0

def AllWin (N m : Nat) : Prop := ∀ v : Fin m → Nat, Pos v → Win N v

theorem all_iff_Z {m : Nat} (hn : 2 ≤ N) :
    AllWin N (m+1) ↔ Z N (m+1) := by
  constructor
  · intro all i k P E p _
    apply (fixed_word hn p).mpr
    rintro ⟨v,s⟩
    exact sol_no_win p s (all v s.1)
  · intro z v pv
    apply Classical.byContradiction
    intro bad
    obtain ⟨i,k,P,E,p,s⟩ := (realized_iff hn v pv).mpr bad
    have u := s.2.2
    have w := pv i
    exact (fixed_word hn p).mp (z i k P E p (by omega)) ⟨v,s⟩

theorem why_iff_Z (N : Nat) (hn : 2 ≤ N) : AllWin N (N-1) ↔ Z N (N-1) := by
  rw [show N-1=N-2+1 by omega]
  exact all_iff_Z hn

-- Signed speeds accepted via the absolute speed in the folded distance.
def AllSigned (N m : Nat) : Prop :=
  ∀ v : Fin m → Int, (∀ i, v i ≠ 0) → Win N (fun i => (v i).natAbs)

theorem signed_iff_Z (N : Nat) (hn : 2 ≤ N) :
    AllSigned N (N-1) ↔ Z N (N-1) := by
  rw [← why_iff_Z N hn]
  constructor
  · intro h v pv
    have u := h (fun x => Int.ofNat (v x)) (fun i => by change (↑(v i) : Int) ≠ 0; have := pv i; omega)
    exact u
  · intro h v pv
    exact h _ (fun i => by have := pv i; omega)

end ZBridge
#print axioms ZBridge.ok_iff_outside
#print axioms ZBridge.mirror
#print axioms ZBridge.half
#print axioms ZBridge.endpoint
#print axioms ZBridge.sol_no_win
#print axioms ZBridge.end_win
#print axioms ZBridge.endpoints_or_word
#print axioms ZBridge.realized_iff
#print axioms ZBridge.endpoint_iff
#print axioms ZBridge.coefficients
#print axioms ZBridge.exact_bound
#print axioms ZBridge.assemble
#print axioms ZBridge.fixed_word
#print axioms ZBridge.all_iff_Z
#print axioms ZBridge.why_iff_Z
#print axioms ZBridge.signed_iff_Z

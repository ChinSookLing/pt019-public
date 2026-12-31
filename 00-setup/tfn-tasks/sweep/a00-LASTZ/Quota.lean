import Sectors
namespace Last
open ZBridge Direct
variable {m N q H A w a : Nat} {V : Fin m → Nat}

def left (N q H A w : Nat) :=
  (tokens N q H A w).erase (slot q (N*H) A w 0)

theorem spare_slot (pq : 3≤q) (range : 2*q≤3*N) (ph : 0<H)
    (unit : Nat.gcd q w=1) (pa : 0<a) (sm : a<q)
    (miss : ¬ok N w (N*H*a+A) (N*H*q)) :
    slot q (N*H) A w a ∈ left N q H A w := by
  have neq : slot q (N*H) A w a ≠ slot q (N*H) A w 0 := by
    intro e
    have := slot_unique (by omega) unit sm (by omega) e
    omega
  exact (List.mem_erase_of_ne neq).mpr (classify pq range ph miss)

theorem ticket_sum {I : Type} (s : List I) (f : I → List Nat) :
    (rows s f).length=(s.map fun i => (f i).length).sum := by
  induction s with
  | nil => simp [rows]
  | cons i s ih =>
    simp only [rows,List.flatMap_cons,List.map_cons,List.length_append,
      List.length_map,List.sum_cons] at *
    rw [ih]

def budget (N q H A : Nat) (V : Fin m → Nat) : Nat :=
  ((List.finRange m).map fun i => (left N q H A (V i)).length).sum

theorem quota (pq : 3≤q) (range : 2*q≤3*N) (ph : 0<H) (ps : A<N*H)
    (units : ∀ i, Nat.gcd q (V i)=1)
    (pay : budget N q H A V < q-1) :
    ∃ a, 0<a ∧ a<q ∧ 0<N*H*a+A ∧ N*H*a+A<N*H*q ∧
      ∀ i, ok N (V i) (N*H*a+A) (N*H*q) := by
  apply Classical.byContradiction
  intro no
  let s := (List.range q).erase 0
  let f := fun i => left N q H A (V i)
  have le : s.length ≤ (rows (List.finRange m) f).length := by
    apply tickets (List.nodup_range q |>.erase 0)
      (fun a t => a<q ∧ slot q (N*H) A (V t.1) a=t.2)
    · intro a ha
      have ap : a≠0 := by
        intro e
        subst a
        exact List.Nodup.not_mem_erase (List.nodup_range q) ha
      have sm := List.mem_range.mp ((List.mem_erase_of_ne ap).mp ha)
      have lo := Nat.mul_pos (by omega : 0<N*H) (by omega : 0<a)
      have eq := Nat.mul_le_mul_left (N*H) (show a+1≤q by omega)
      rw [Nat.mul_succ] at eq
      have miss : ∃ i, ¬ok N (V i) (N*H*a+A) (N*H*q) := by
        apply Classical.byContradiction
        intro h
        exact no ⟨a,by omega,sm,by omega,by omega,fun i =>
          Classical.byContradiction (fun y => h ⟨i,y⟩)⟩
      obtain ⟨i,h⟩ := miss
      exact ⟨(i,_),mem_rows.mpr ⟨Rise.fin_mem i,spare_slot pq range ph (units i)
        (by omega) sm h⟩,sm,rfl⟩
    · rintro a b ⟨i,u⟩ ⟨sa,ca⟩ ⟨sb,cb⟩
      exact slot_unique (by omega) (units i) sa sb (ca.trans cb.symm)
  unfold s at le
  rw [List.length_erase_of_mem (List.mem_range.mpr (by omega : 0<q)),List.length_range,
    ticket_sum] at le
  exact Nat.not_lt_of_ge le pay

theorem one_slot (_pq : 3≤q) (lo : q*H≤N*H+A*w)
    (hi : q*H+A*w≤2*(N*H)) (gap : N<q) (ph : 0<H) :
    (left N q H A w).length=1 := by
  have h := Nat.mul_lt_mul_of_pos_right gap ph
  have z : A*w<N*H := by omega
  have e : slot q (N*H) A w 0=0 := by simp [slot,Nat.div_eq_of_lt z]
  unfold left tokens
  rw [e,Nat.mod_eq_of_lt z]
  dsimp only
  rw [if_neg (by omega),if_neg (by omega)]
  rfl

theorem max_three (N q H A w : Nat) : (left N q H A w).length≤3 := by
  unfold left
  apply Nat.le_trans ((List.erase_sublist _ _).length_le)
  unfold tokens
  dsimp only
  split
  · simp
  · split <;> simp
end Last
#print axioms Last.spare_slot
#print axioms Last.ticket_sum
#print axioms Last.quota
#print axioms Last.one_slot
#print axioms Last.max_three

import Sample
namespace Rise
open Cross Chain Direct ZBridge
variable {N m : Nat} {V : Fin m → Nat}

def Has (V : Fin m → Nat) (x : Nat) := ∃ i, V i=x

def Packed (N : Nat) (V : Fin m → Nat) :=
  ∀ c, 1≤c → c<N → ∃ i, V i%(N+1)=c

theorem forced (p : Prime (N+1)) (pv : Pos V)
    (cap : ∀ i, V i+2≤3*N) (none : ∀ i, ¬(N+1)∣V i)
    (bad : ¬Found N V) : Packed N V := by
  intro c hc cn
  let k := N+1-c
  have k2 : 2≤k := by unfold k; omega
  have kn : k≤N := by unfold k; omega
  obtain ⟨a,j,_,inv,jk⟩ := inverse p (by omega : 0<k) (by omega)
  have l := Nat.mul_le_mul_left N (show j+1≤k by omega)
  rw [Nat.mul_add,Nat.mul_one] at l
  obtain ⟨i,b,_,hit⟩ := blocked bad (.shift k j k2 kn jk (by rw [← inv]; exact Nat.dvd_mul_left _ _)) (by omega) (by omega)
  have t := (shift_mod k2 kn (pv i) (cap i) inv hit).resolve_left (none i)
  exact ⟨i,t.trans (by unfold k; omega)⟩

theorem fin_mem (i : Fin m) : i ∈ List.finRange m := by
  have h := List.getElem_mem (l:=List.finRange m) (n:=i.val) (by simp)
  simpa using h

theorem exclusive (pn : 2≤N) (len : m<N) (pack : Packed N V) (i : Fin m) :
    1≤V i%(N+1) ∧ V i%(N+1)<N ∧ ∀ b, V b%(N+1)=V i%(N+1) → b=i := by
  apply Classical.byContradiction
  intro no
  have avail : ∀ c, 1≤c → c<N → ∃ b, b≠i ∧ V b%(N+1)=c := by
    intro c pc cn
    obtain ⟨b,e⟩ := pack c pc cn
    by_cases eq : b=i
    · subst b
      apply Classical.byContradiction
      intro h
      exact no ⟨by omega,by omega,fun b u =>
        Classical.byContradiction (fun ne => h ⟨b,ne,u.trans e⟩)⟩
    · exact ⟨b,eq,e⟩
  have l : (List.range' 1 (N-1)).length ≤ ((List.finRange m).erase i).length := by
    apply tickets (List.nodup_range' _ _) (fun c b => V b%(N+1)=c)
    · intro c hc
      obtain ⟨x,hx,rfl⟩ := List.mem_range'.mp hc
      obtain ⟨b,ne,e⟩ := avail (1+1*x) (by omega) (by omega)
      exact ⟨b,(List.mem_erase_of_ne ne).mpr (fin_mem b),e⟩
    · intro c d b h g
      exact h.symm.trans g
  rw [List.length_range',List.length_erase_of_mem (fin_mem i),List.length_finRange] at l
  omega

theorem top_missing (pn : 2≤N) (len : m<N) (pack : Packed N V) :
    ¬Has V N := by
  rintro ⟨i,h⟩
  have l := (exclusive pn len pack i).2.1
  rw [h,Nat.mod_eq_of_lt (by omega)] at l
  omega

theorem paired (pn : 2≤N) (len : m<N) (pack : Packed N V) {x : Nat}
    (hi : Has V (N+1+x)) : ¬Has V x := by
  obtain ⟨i,h⟩ := hi
  rintro ⟨b,g⟩
  have z := (exclusive pn len pack i).2.2 b (by rw [g,h,Nat.add_mod_left])
  subst b
  omega
end Rise
#print axioms Rise.forced
#print axioms Rise.fin_mem
#print axioms Rise.exclusive
#print axioms Rise.top_missing
#print axioms Rise.paired

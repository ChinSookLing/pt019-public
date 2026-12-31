/- PT-019 | count distinct bad labels without Finset. -/
import Labels
namespace PT019.DoubleCore
open PT019.Double
set_option maxHeartbeats 3000000

theorem pigeon {α : Type} (f : α → Nat) (F : List α) (T : List Nat)
    (nd : F.Nodup) (h : ∀ l ∈ F, f l ∈ T)
    (inj : ∀ l ∈ F, ∀ l' ∈ F, f l = f l' → l = l') :
    F.length ≤ T.length := by
  induction F generalizing T with
  | nil => exact Nat.zero_le _
  | cons a F ih =>
    obtain ⟨na,ndf⟩ := List.nodup_cons.mp nd
    have ha := h a (List.mem_cons_self _ _)
    have he := List.length_erase_of_mem ha
    have ht : ∀ l ∈ F, f l ∈ T.erase (f a) := by
      intro l hl
      have hm := List.mem_cons_of_mem a hl
      have ne : f l ≠ f a := fun e => na ((inj l hm a (List.mem_cons_self _ _) e) ▸ hl)
      exact (List.mem_erase_of_ne ne).mpr (h l hm)
    have len := ih _ ndf ht (fun l hl l' hl' =>
      inj l (List.mem_cons_of_mem a hl) l' (List.mem_cons_of_mem a hl'))
    have hp : 0 < T.length := List.length_pos_of_mem ha
    rw [List.length_cons]
    omega

theorem enc_inj {q v : Int} (hq : 0 < q) {j k : Nat}
    (hd : q ∣ v*((j:Int)-k))
    (he : (((Int.gcd v q:Int)*j / q).toNat) = (((Int.gcd v q:Int)*k / q).toNat)) :
    j = k := by
  let g : Int := Int.gcd v q
  have hg : 0 < g := by
    have hdv : g ∣ q := Int.gcd_dvd_right
    have h0 : g ≠ 0 := by
      intro hz
      obtain ⟨w,hw⟩ := hdv
      rw [hz,Int.zero_mul] at hw
      omega
    have : 0 ≤ g := by unfold g; omega
    omega
  have hm := dvd_gcd_factor hd
  rw [Int.mul_sub] at hm
  have hr := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.emod_eq_zero_of_dvd hm)
  have hp (u : Nat) : 0 ≤ g*u/q :=
    Int.ediv_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
  have eq : g*j/q = g*k/q := by
    change (g*j/q).toNat = (g*k/q).toNat at he
    have := hp j
    have := hp k
    omega
  have ee : g*j = g*k := by
    calc g*j = q*(g*j/q) + (g*j)%q := (Int.ediv_add_emod _ _).symm
      _ = q*(g*k/q) + (g*k)%q := by rw [eq,hr]
      _ = g*k := Int.ediv_add_emod _ _
  have := Int.eq_of_mul_eq_mul_left (show g ≠ 0 by omega) ee
  omega

-- Any list of distinct labels hit by the row, including the entire filtered list.
theorem row_count {p a e : Nat} {n E μ v : Int} (hp : PrimeP p)
    (hn : ((p : Int) ^ e + 1) * (p : Int) ^ a ≤ n) (hE : 0 < E) (hv : ¬ (p : Int) ^ a ∣ v)
    (F : List Label) (nd : F.Nodup)
    (hf : ∀ l ∈ F, l ∈ S p (p ^ a) e ∧ Hit n ((p : Int)^a * E) (ph p μ E v l)) :
    F.length ≤ Int.gcd v ((p : Int) ^ a) := by
  let q := (p:Int)^a
  have hQ := pos_pow hp a
  have mono : ∀ d : Nat, d ≤ e → (1+(p:Int)^d)*q ≤ n := by
    intro d hd
    have hp2 := hp.1
    have hle : (p:Int)^d ≤ (p:Int)^e := by
      rw [← Int.natCast_pow, ← Int.natCast_pow,Int.ofNat_le]
      exact Nat.pow_le_pow_right (by omega) hd
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_right (by omega : 1+(p:Int)^d ≤ (p:Int)^e+1)
      (Int.le_of_lt hQ)) hn
  have h2q : 2*q ≤ n := by
    have h0 := mono 0 (Nat.zero_le _)
    simpa using h0
  let g := Int.gcd v q
  let f := fun l : Label => (((g:Int)*l.2/q).toNat)
  have hpG : (0:Int) < g := by
    have hpos : 0 < q.natAbs := by change 0 < ((p:Int)^a).natAbs; omega
    have hh : 0 < g := Nat.gcd_pos_of_pos_right _ hpos
    omega
  suffices F.length ≤ (List.range g).length by simpa [g,q] using this
  refine pigeon f F (List.range g) nd ?_ ?_
  · intro l hl
    have h := (mem_S.mp (hf l hl).1).2.1
    have h' := Int.ofNat_lt.mpr h
    rw [Int.natCast_pow] at h'
    have hb : (g:Int)*l.2/q < (g:Int) :=
      Int.ediv_lt_of_lt_mul hQ (Int.mul_lt_mul_of_pos_left h' hpG)
    exact List.mem_range.mpr (by unfold f; omega)
  · intro l hl l' hl' he
    obtain ⟨hs,hit⟩ := hf l hl
    obtain ⟨ht,hit'⟩ := hf l' hl'
    obtain ⟨hr,_,hp1⟩ := mem_S.mp hs
    obtain ⟨hr',_,hp2⟩ := mem_S.mp ht
    have e1 : l.1 = l'.1 := by
      by_cases lt : l.1 < l'.1
      · exact False.elim (hv (cross (d:=l'.1-l.1) (l:=l) (l':=l') hp hE (by omega)
          (by omega) (mono _ (by omega)) (hp2 (by omega)) hit hit'))
      by_cases gt : l'.1 < l.1
      · exact False.elim (hv (cross (d:=l.1-l'.1) (l:=l') (l':=l) hp hE (by omega)
          (by omega) (mono _ (by omega)) (hp1 (by omega)) hit' hit))
      omega
    have hd := same (l:=l') (l':=l) hp hE h2q e1 hit' hit
    exact Prod.ext e1 (enc_inj hQ hd he)

#print axioms row_count
end PT019.DoubleCore

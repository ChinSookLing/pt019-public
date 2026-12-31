/- PT-019 | Build the deduplicated subinstance and recover the common numerator. -/
import LayerLift
namespace PT019.DoubleCore
open PT019.Double
set_option maxHeartbeats 2000000

def distinct : List Int → List Int
  | [] => []
  | x::xs => if x ∈ distinct xs then distinct xs else x::distinct xs

theorem mem_distinct {w : Int} (T : List Int) : w ∈ distinct T ↔ w ∈ T := by
  induction T with
  | nil => rfl
  | cons a T ih =>
    rw [distinct,List.mem_cons]
    split
    · rename_i h
      exact ⟨fun h1 => Or.inr (ih.mp h1),fun h1 => h1.elim (fun e => e.symm ▸ h) ih.mpr⟩
    · rw [List.mem_cons,ih]

theorem nd_distinct (T : List Int) : (distinct T).Nodup := by
  induction T with
  | nil => exact List.nodup_nil
  | cons a T ih =>
    rw [distinct]
    split
    · exact ih
    · exact List.nodup_cons.mpr ⟨by assumption,ih⟩

def De (p a e : Nat) (C : List Int) :=
  distinct (C.flatMap (fun v => (List.range (e+1)).map
    (fun r => (v/((p:Int)^a))*(p:Int)^r)))

theorem mem_De {p a e : Nat} {C : List Int} {w : Int} :
    w ∈ De p a e C ↔ ∃ v ∈ C, ∃ r : Nat, r ≤ e ∧ (v/((p:Int)^a))*(p:Int)^r = w := by
  simp only [De,mem_distinct,List.mem_flatMap,List.mem_map,List.mem_range,Nat.lt_succ_iff]

def Smaller (n : Int) : Prop :=
  ∀ W : List Int, W ≠ [] → W.Nodup → (∀ w ∈ W, w ≠ 0) → (W.length:Int)+1 < n →
    ∃ μ E : Int, 0 < E ∧ ∀ w ∈ W, Good ((W.length:Int)+1) E E (w*μ)

theorem weaken {n m d x : Int} (h : Good m d d x)
    (hm : 0 < m) (hd : 0 < d) (hlo : m ≤ n) : Good n d d x := by
  intro c
  rcases h c with a|a
  · have t : 0 ≤ x-d*c := by
      by_cases b : x-d*c ≤ 0
      · have := Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt hm) b
        omega
      omega
    exact Or.inl (Int.le_trans a (Int.mul_le_mul_of_nonneg_right hlo t))
  · have t : x-d*c ≤ 0 := by
      by_cases b : 0 ≤ x-d*c
      · have := Int.mul_nonneg (Int.le_of_lt hm) b
        omega
      omega
    exact Or.inr (Int.le_trans (Int.mul_le_mul_of_nonpos_right hlo t) a)

theorem get_u {p a e : Nat} {n : Int} (hp : PrimeP p) (C : List Int)
    (hC : ∀ v ∈ C, v ≠ 0 ∧ (p:Int)^a ∣ v)
    (hsize : ((De p a e C).length:Int) ≤ n-2)
    (ih : Smaller n) :
    ∃ μ E : Int, 0 < E ∧ ∀ v ∈ C, ∃ w0 : Int, v = (p:Int)^a*w0 ∧
      ∀ r : Nat, r ≤ e → Good n E E (w0*((p:Int)^r*μ)) := by
  let W := De p a e C
  have hnz : ∀ w ∈ W, w ≠ 0 := by
    intro w hw
    obtain ⟨v,hv,r,_,rfl⟩ := mem_De.mp hw
    intro hz
    rcases Int.mul_eq_zero.mp hz with l|r0
    · have eq := Int.mul_ediv_cancel' (hC v hv).2
      rw [l,Int.mul_zero] at eq
      exact (hC v hv).1 eq.symm
    · have := pos_pow hp r
      omega
  have hex : ∃ μ E : Int, 0 < E ∧ ∀ w ∈ W, Good n E E (w*μ) := by
    by_cases empty : W = []
    · exact ⟨0,1,by omega,by simp [empty]⟩
    · have hlt : (W.length:Int)+1 < n := by unfold W; omega
      obtain ⟨μ,E,hE,hgood⟩ := ih W empty (nd_distinct _) hnz hlt
      exact ⟨μ,E,hE,fun v hv => weaken (hgood v hv) (by omega) hE (by omega)⟩
  obtain ⟨μ,E,hE,hu⟩ := hex
  refine ⟨μ,E,hE,?_⟩
  intro v hv
  refine ⟨v/((p:Int)^a),(Int.mul_ediv_cancel' (hC v hv).2).symm,?_⟩
  intro r hr
  rw [← Int.mul_assoc]
  exact hu _ (mem_De.mpr ⟨v,hv,r,hr,rfl⟩)

-- Output in the open unit interval. Nonempty input is needed to exclude zero.
theorem reduce_num {T : List Int} {n D z : Int} (hD : 0 < D)
    (ht : T ≠ []) (hg : ∀ v ∈ T, Good n D D (v*z)) :
    0 < z%D ∧ z%D < D ∧ ∀ v ∈ T, Good n D D (v*(z%D)) := by
  have hs : ∀ v ∈ T, Good n D D (v*(z%D)) := by
    intro v hv c
    have e : v*(z%D)-D*c = v*z-D*(c+v*(z/D)) := by
      have eq : z%D = z-D*(z/D) := by have := Int.ediv_add_emod z D; omega
      rw [eq,Int.mul_sub,Int.mul_add D c,Int.mul_left_comm v D]
      omega
    rw [e]
    exact hg v hv (c+v*(z/D))
  refine ⟨?_,Int.emod_lt_of_pos _ hD,hs⟩
  obtain ⟨a,ha⟩ := List.exists_mem_of_ne_nil T ht
  have h0 := Int.emod_nonneg z (show D ≠ 0 by omega)
  by_cases hz : z%D=0
  · have h := hs a ha 0
    rw [hz,Int.mul_zero,Int.mul_zero,Int.sub_zero,Int.mul_zero] at h
    omega
  omega

theorem D2_fromSmaller {p a e : Nat} {n : Int} (hp : PrimeP p) (ha : 1 ≤ a)
    (hn : ((p:Int)^e+1)*(p:Int)^a ≤ n) (B C : List Int)
    (ht : B ++ C ≠ [])
    (hB : ∀ v ∈ B, ¬ (p:Int)^a ∣ v)
    (hC : ∀ v ∈ C, v ≠ 0 ∧ (p:Int)^a ∣ v)
    (hR : (B.map (fun v => Int.gcd v ((p:Int)^a))).sum < p^a + e*(p^a-p^a/p))
    (hsize : ((De p a e C).length:Int) ≤ n-2) (ih : Smaller n) :
    ∃ A D : Int, 0 < A ∧ A < D ∧ ∀ v ∈ B ++ C, Good n D D (v*A) := by
  obtain ⟨μ,E,hE,hu⟩ := get_u hp C hC hsize ih
  obtain ⟨l,_,hg⟩ := D2 hp ha hn hE B C hB hu hR
  let z := (p:Int)^l.1 * μ + (l.2:Int)*E
  let D := (p:Int)^a * E
  exact ⟨z%D,D,reduce_num (z:=z) (Int.mul_pos (pos_pow hp a) hE) ht hg⟩

#print axioms mem_De
#print axioms get_u
#print axioms reduce_num
#print axioms D2_fromSmaller
end PT019.DoubleCore

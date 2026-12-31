import Std
namespace Rank12
set_option maxHeartbeats 2500000
variable {ι : Type} {U W D : ι → Int} {i j k : ι}

-- Minimum of a finite list of rational numbers with positive denominators.
def LeRat (D W : ι → Int) (i j : ι) := D i*W j ≤ D j*W i

theorem trans_rat (p : ∀ a, 0<W a) (f : LeRat D W i j) (g : LeRat D W j k) :
    LeRat D W i k := by
  unfold LeRat at *
  have a:=Int.mul_le_mul_of_nonneg_right f (Int.le_of_lt (p k))
  have b:=Int.mul_le_mul_of_nonneg_right g (Int.le_of_lt (p i))
  apply Int.le_of_mul_le_mul_left _ (p j)
  calc
    _ = D i * W j * W k := by ac_rfl
    _ ≤ D j * W i * W k := a
    _ = D j * W k * W i := by ac_rfl
    _ ≤ D k * W j * W i := b
    _ = _ := by ac_rfl

theorem min_rat (D : ι → Int) (p : ∀ a,0<W a) (xs : List ι) (ne : xs≠[]) :
    ∃ j∈xs, ∀ k∈xs,LeRat D W j k := by
  induction xs with
  | nil => exact False.elim (ne rfl)
  | cons x xs ih =>
    by_cases e:xs=[]
    · subst xs
      exact ⟨x,by simp,by simp [LeRat]⟩
    obtain ⟨j,hj,le⟩:=ih e
    by_cases f:LeRat D W x j
    · refine ⟨x,by simp,?_⟩
      intro k hk
      rcases List.mem_cons.mp hk with h|h
      · subst k;exact Int.le_refl _
      · exact trans_rat p f (le k h)
    · refine ⟨j,List.mem_cons_of_mem _ hj,?_⟩
      intro k hk
      rcases List.mem_cons.mp hk with h|h
      · subst k;unfold LeRat at *;omega
      · exact le k h

def delta (W U : ι → Int) (i k : ι) := W i*U k-U i*W k
def diff (W D : ι → Int) (i j k : ι) :=
  (W i+W j)*D k-D j*W k

theorem nonzero (p : ∀ a, 0<W a) (h : 0<D j)
    (low : ∀ k, 0<D k → LeRat D W j k) (i k : ι) : diff W D i j k ≠ 0 := by
  unfold diff
  have a:=Int.mul_pos h (p k)
  by_cases b:0<D k
  · have z:=low k b
    unfold LeRat at z
    have pos:=Int.mul_pos (p i) b
    rw [Int.add_mul,Int.mul_comm (W j)]
    omega
  · have e:=Int.mul_le_mul_of_nonneg_right (show D k≤0 by omega)
        (show 0≤W i+W j from Int.le_of_lt (Int.add_pos (p i) (p j)))
    rw [Int.zero_mul,Int.mul_comm] at e
    omega

-- S may be the common kernel of all short relations. No clock is an input.
def Linear (S : (ι → Int) → Prop) :=
  ∀ (x y : ι → Int), S x → S y → ∀ a b : Int, S (fun k=>a*x k-b*y k)

theorem merge (xs : List ι) (all : ∀ k,k∈xs) (p : ∀ a,0<W a)
    (S : (ι → Int) → Prop) (lin : Linear S) (w : S W) (u : S U)
    (indep : ∃ i j,0<delta W U i j) :
    ∃ V, S V ∧ (∀ k, V k≠0) ∧ ∃ i j, i≠j ∧ V i = -V j := by
  obtain ⟨i,l,e⟩:=indep
  let D:=delta W U i
  have di:D i=0:=by simp [D,delta,Int.mul_comm]
  have mem:S D:=lin U W u w (W i) (U i)
  let ys:=xs.filter fun k=>decide (0<D k)
  have hm : ∀ k,k∈ys ↔ 0<D k:=by intro k;simp [ys,all k]
  have ne:ys≠[]:=by
    have t:=(hm l).mpr e
    intro f
    rw [f] at t
    contradiction
  obtain ⟨j,hj,m⟩:=min_rat D p ys ne
  have pos:=(hm j).mp hj
  have neq:i≠j:=by intro a;rw [←a,di] at pos;omega
  refine ⟨diff W D i j,lin D W mem w (W i+W j) (D j),
    nonzero p pos (fun k hk=>m k ((hm k).mpr hk)) i,i,j,neq,?_⟩
  unfold diff
  rw [di,Int.mul_zero,Int.add_mul,Int.mul_comm (W i),Int.mul_comm (W j)]
  omega

#print axioms Rank12.trans_rat
#print axioms Rank12.min_rat
#print axioms Rank12.nonzero
#print axioms Rank12.merge
end Rank12

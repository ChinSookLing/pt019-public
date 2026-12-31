import Tail
import Central
namespace Boxing
open ZBridge
variable {I : Type} {V W : I → Nat} {N d a D u : Nat}

theorem forced_center (pd : 0 < d) (dn : d ≤ N) (bad : ¬ ok N u a d) :
    (a*u)%d=0 := by
  have z := Nat.mod_lt (a*u) pd
  apply Classical.byContradiction
  intro b
  have one : 1 ≤ min ((a*u)%d) (d-(a*u)%d) := by omega
  have k := Nat.mul_le_mul_left N one
  rw [Nat.mul_one] at k
  exact bad (Nat.le_trans dn k)

theorem private_one {i : I} (one : W i = 1) (others : ∀ j, j ≠ i → W j = V j)
    (lower : Win N W) (fail : ¬ Win N V) :
    ∃ a d, 0 < a ∧ 2*a ≤ d ∧ d ≤ N*a ∧ ¬ ok N (V i) a d ∧
      ∀ j, j ≠ i → ok N (V j) a d := by
  obtain ⟨x,D,px,half,good⟩ := ZBridge.half lower
  have pd : 0 < D := by omega
  have t (j : I) (ne : j ≠ i) : ok N (V j) x D := by
    rw [← others j ne]
    exact (ok_iff_outside pd).mpr (good j)
  have h := (ok_iff_outside pd).mpr (good i)
  unfold ok at h
  rw [one,Nat.mul_one,Nat.mod_eq_of_lt (show x<D by omega)] at h
  refine ⟨x,D,px,half,Nat.le_trans h (Nat.mul_le_mul_left N (Nat.min_le_left _ _)),?_,t⟩
  intro b
  apply fail
  refine ⟨x,D,px,by omega,?_⟩
  intro j
  by_cases eq : j=i
  · exact eq.symm ▸ b
  · exact t j eq

def LateCover (N D : Nat) (V : I → Nat) (S : I → Prop) : Prop :=
  ∀ x d, 0 < d → d ≤ D*x → 2*x ≤ d → ∃ i, S i ∧ ¬ ok N (V i) x d

-- Plug in the smaller theorem for S and the additional speed 1.
theorem crowd {S : I → Prop} {M : Nat} (mn : M ≤ N) (md : M ≤ D)
    (late : LateCover N D V S) (pd : 0 < d) (ad : a < d)
    (one : ok M 1 a d) (all : ∀ i, S i → ok M (V i) a d) : False := by
  unfold ok at one
  rw [Nat.mul_one,Nat.mod_eq_of_lt ad] at one
  have l := Nat.le_trans one (Nat.mul_le_mul_left M (Nat.min_le_left _ _))
  have r := Nat.le_trans one (Nat.mul_le_mul_left M (Nat.min_le_right _ _))
  by_cases small : 2*a ≤ d
  · obtain ⟨i,s,b⟩ := late a d pd (Nat.le_trans l (Nat.mul_le_mul_right _ md)) small
    exact b (lower_threshold mn (all i s))
  · obtain ⟨i,s,b⟩ := late (d-a) d pd (Nat.le_trans r (Nat.mul_le_mul_right _ md)) (by omega)
    exact b (lower_threshold mn (mirror (Nat.le_of_lt ad) pd (all i s)))

-- Once the late cover holds, all private witnesses for omitted rows
-- coming from replacement by speed 1 fall in a common short interval.
theorem private_band {i : I} {S : I → Prop} (om : ¬ S i) (late : LateCover N D V S)
    (one : W i = 1) (others : ∀ j, j ≠ i → W j = V j)
    (lower : Win N W) (fail : ¬ Win N V) :
    ∃ a d, 0 < a ∧ 2*a ≤ d ∧ d ≤ N*a ∧ D*a < d ∧ ¬ ok N (V i) a d ∧
      ∀ j, j ≠ i → ok N (V j) a d := by
  obtain ⟨x,y,p,h,q,b,g⟩ := private_one one others lower fail
  refine ⟨x,y,p,h,q,?_,b,g⟩
  apply Nat.lt_of_not_ge
  intro e
  obtain ⟨j,s,bj⟩ := late x y (by omega) e h
  exact bj (g j (fun eq => om (eq ▸ s)))
end Boxing
#print axioms Boxing.forced_center
#print axioms Boxing.private_one
#print axioms Boxing.crowd
#print axioms Boxing.private_band

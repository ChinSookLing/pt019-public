import Dyad
namespace Free
open ZBridge
variable {N H A h w i j : Nat}

theorem later (ph : 0<H) (odd : w%2=1) (ij : i<j) (jh : j≤h)
    (cap : 2*2^h+2≤N) (fa : ¬ok N w (H+2^i*A) (2*H)) :
    ok N w (H+2^j*A) (2*H) := by
  have le := Nat.pow_le_pow_right (by decide : 0<2) (show j-i≤h by omega)
  have ev : 2^(j-i)%2=0 := by
    rw [show j-i=j-i-1+1 by omega,Nat.pow_succ,Nat.mul_mod_left]
  have e : 2^(j-i)*2^i=2^j := by rw [← Nat.pow_add,Nat.sub_add_cancel (by omega)]
  apply once ph odd (Nat.two_pow_pos _) ev (by omega) _ fa
  rw [Nat.mul_add (2^(j-i)),← Nat.mul_assoc (2^(j-i)) (2^i),e]
  omega

theorem dyadic {I : Type} {V : I → Nat} {E : List Nat} (ph : 0<H)
    (len : E.length≤h) (cap : 2*2^h+2≤N) (lim : 2^h*A<H)
    (cover : ∀ x, (∀ j, j≤h → ok N (V x) (H+2^j*A) (2*H)) ∨
       (V x ∈ E ∧ V x%2=1)) :
    ∃ j, j≤h ∧ 0<H+2^j*A ∧ H+2^j*A<2*H ∧ ∀ x, ok N (V x) (H+2^j*A) (2*H) := by
  apply Classical.byContradiction
  intro no
  have cnt : (List.range (h+1)).length ≤ E.length := by
    apply Direct.tickets (List.nodup_range _) (fun j w =>
      j≤h ∧ w%2=1 ∧ ¬ok N w (H+2^j*A) (2*H))
    · intro j hj
      have small : j≤h := by have := List.mem_range.mp hj; omega
      have b := Nat.mul_le_mul_right A (Nat.pow_le_pow_right (by decide : 0<2) small)
      apply Classical.byContradiction
      intro none
      apply no
      refine ⟨j,small,by omega,by omega,?_⟩
      intro x
      rcases cover x with okv|⟨mem,odd⟩
      · exact okv j small
      · exact Classical.byContradiction (fun z => none ⟨V x,mem,small,odd,z⟩)
    · rintro i j w ⟨ih,odd,fi⟩ ⟨jh,_,fj⟩
      apply Classical.byContradiction
      intro ne
      rcases Nat.lt_or_gt_of_ne ne with l|l
      · exact fj (later ph odd l jh cap fi)
      · exact fi (later ph odd l ih cap fj)
  rw [List.length_range] at cnt
  omega
end Free
#print axioms Free.later
#print axioms Free.dyadic

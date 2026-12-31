import Z
-- Addendum to WHY-FINAL, using the very same integer test as ZBRIDGE.
namespace GridBridge
open ZBridge
variable {d a v B N H : Nat}

def face (a d B : Nat) := if 2*((a*B)%d) ≤ d then a else d-a

theorem face_half (hd : 0<d) (ad : a≤d) : 2*((face a d B*B)%d)≤d := by
  unfold face
  split
  · assumption
  · rename_i h
    have r := Nat.mod_lt (a*B) hd
    have q := Nat.div_add_mod (a*B) d
    have ub : a*B < d*B := by
      have le := Nat.mul_le_mul_right B ad
      have ne : a*B ≠ d*B := by
        intro eq
        rw [eq, Nat.mul_mod_right] at h
        omega
      omega
    have k : a*B/d+1≤B := Nat.div_lt_of_lt_mul ub
    have e : (d-a)*B = d*(B-(a*B/d+1)) + (d-a*B%d) := by
      have f := congrArg (fun x => d*x) (Nat.sub_add_cancel k)
      dsimp at f
      rw [Nat.mul_add, Nat.mul_succ] at f
      have g : (d-a)*B+a*B=d*B := by rw [← Nat.add_mul, Nat.sub_add_cancel ad]
      omega
    rw [e,Nat.mul_add_mod,Nat.mod_eq_of_lt (show d-a*B%d<d by omega)]
    omega

private theorem shift (hd : 0<d) (pb : 0<B) (pn : 6≤N)
    (bounds : (v=B ∧ 2*(a*v%d)≤d) ∨ (v≤B ∧ ok 3 v a d)) :
    ok N v (N*B*a+d) (N*B*d) := by
  let r := a*v%d
  have rd : r<d := Nat.mod_lt _ hd
  have pb' := Nat.mul_pos pb hd
  have margins : B*d ≤ N*B*r+d*v ∧ N*B*r+d*v+B*d ≤ N*B*d := by
    have scale : N*B*d=N*(B*d) := Nat.mul_assoc _ _ _
    have scale' : N*B*r=N*(B*r) := Nat.mul_assoc _ _ _
    rcases bounds with ⟨e,h⟩ | ⟨s,h⟩
    · change 2*r≤d at h
      have mul := Nat.mul_le_mul_left B h
      rw [Nat.mul_left_comm B 2 r] at mul
      have gap := Nat.mul_le_mul_left N (show 2*(B*r)≤B*d by omega)
      rw [Nat.mul_left_comm N 2 _] at gap
      have size := Nat.mul_le_mul_right (B*d) pn
      rw [e, Nat.mul_comm d B]
      omega
    · change d ≤ 3 * min r (d-r) at h
      have low : d≤3*r := Nat.le_trans h (Nat.mul_le_mul_left 3 (Nat.min_le_left _ _))
      have high : d≤3*(d-r) := Nat.le_trans h (Nat.mul_le_mul_left 3 (Nat.min_le_right _ _))
      have two (x) (p : d≤3*x) : 2*(B*d)≤N*(B*x) := by
        have t := Nat.mul_le_mul_left B p
        rw [Nat.mul_left_comm B 3 _] at t
        have z := Nat.mul_le_mul_right (B*x) pn
        omega
      have l := two r low
      have u := two (d-r) high
      have add : N*(B*(d-r))+N*(B*r)=N*(B*d) := by
        rw [← Nat.mul_add,← Nat.mul_add,Nat.sub_add_cancel (by omega)]
      have vel := Nat.mul_le_mul_left d s
      rw [Nat.mul_comm d B] at vel
      omega
  have eq : (N*B*a+d)*v=N*B*d*(a*v/d)+(N*B*r+d*v) := by
    have p : d*(a*v/d)+r=a*v := Nat.div_add_mod _ _
    rw [Nat.add_mul,Nat.mul_assoc (N*B) a v, ← Nat.add_assoc,
        Nat.mul_assoc (N*B) d _,← Nat.mul_add,p]
  unfold ok
  rw [eq, Nat.mul_add_mod, Nat.mod_eq_of_lt (show N*B*r+d*v<N*B*d by omega)]
  have h : B*d ≤ min (N*B*r+d*v) (N*B*d-(N*B*r+d*v)) := Nat.le_min.mpr ⟨by omega, by omega⟩
  exact Nat.le_trans (Nat.le_of_eq (Nat.mul_assoc N B d)) (Nat.mul_le_mul_left N h)

theorem attach (pn : 6≤N) (pb : 0<B) (hd : 0<d) (aa : d≤3*a) (ab : 3*a≤2*d)
    (C : Nat → Prop) (rows : ∀ v, C v → v≤B ∧ ok 3 v a d) :
    let A := N*B*face a d B+d
    let D := N*B*d
    0<A ∧ A<D ∧ ∀ v, C v ∨ v=B → ok N v A D := by
  have ad : a≤d := by omega
  have f : 3*face a d B≤2*d := by unfold face; split <;> omega
  have z := Nat.mul_le_mul_left (N*B) f
  rw [Nat.mul_left_comm (N*B) 3 _,Nat.mul_left_comm (N*B) 2 _] at z
  have t := Nat.mul_le_mul_right d (Nat.le_trans pn (Nat.le_mul_of_pos_right N pb))
  refine ⟨by omega,by omega,?_⟩
  intro v h
  apply shift hd pb pn
  rcases h with mem|eq
  · obtain ⟨s,o⟩ := rows v mem
    right
    refine ⟨s,?_⟩
    unfold face
    split
    · exact o
    · exact mirror ad hd o
  · subst v
    exact Or.inl ⟨rfl,face_half hd ad⟩

-- A superset of the retained rows in WHY-FINAL §3.
def Family (H v : Nat) : Prop := v=H ∨ v=2*H ∨ ∃ j, v=3*H*j+1

theorem family_third (ph : 3≤H) (div : 3∣H) (hv : Family H v) :
    ok 3 v (H+1) (3*H) := by
  obtain ⟨u,hu⟩ := div
  have base : (H+1)*H = 3*H*u+H := by
    rw [Nat.add_mul,Nat.one_mul, Nat.mul_right_comm 3 H u, ←hu]
  have mid : H ≤ (H+1)*v%(3*H) ∧ (H+1)*v%(3*H) ≤ 2*H := by
    rcases hv with h|h|⟨j,h⟩
    · rw [h,base,Nat.mul_add_mod,Nat.mod_eq_of_lt (show H<3*H by omega)]
      omega
    · rw [h,Nat.mul_left_comm (H+1) 2 H,base,Nat.mul_add,Nat.mul_left_comm 2 (3*H) u,
          Nat.mul_add_mod,Nat.mod_eq_of_lt (show 2*H<3*H by omega)]
      omega
    · rw [h,Nat.mul_add,Nat.mul_one,Nat.mul_left_comm (H+1) (3*H) j,Nat.mul_add_mod,
          Nat.mod_eq_of_lt (show H+1<3*H by omega)]
      omega
  unfold ok
  exact Nat.mul_le_mul_left _ (Nat.le_min.mpr ⟨mid.1, by omega⟩)

theorem family_attach (pn : 6≤N) (pb : 0<B) (ph : 3≤H) (div : 3∣H) :
    let A := N*B*face (H+1) (3*H) B+3*H
    let D := N*B*(3*H)
    0<A ∧ A<D ∧ ∀ v, (Family H v ∧ v≤B) ∨ v=B → ok N v A D :=
  attach (a:=H+1) (d:=3*H) pn pb (by omega) (by omega) (by omega)
    (fun v => Family H v ∧ v≤B)
    (fun _ hv => ⟨hv.2, family_third ph div hv.1⟩)

theorem embedded (div : 3∣N) (H j : Nat) : Family H (j*N*H+1) := by
  obtain ⟨k,h⟩ := div
  refine Or.inr (Or.inr ⟨j*k,?_⟩)
  rw [h]
  ac_rfl
end GridBridge

#print axioms GridBridge.face_half
#print axioms GridBridge.attach
#print axioms GridBridge.family_third
#print axioms GridBridge.family_attach
#print axioms GridBridge.embedded

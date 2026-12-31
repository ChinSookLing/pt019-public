-- PT-019 SEP; local certificates, Lean 4.16.0 core. All lengths scaled.
namespace Sep
-- E=N(vt-k), scaled by Q; R=bk-vj.  N v(bt-j)=bE+N R before scaling.
theorem transfer (v b Q E R : Int)
    (hb : 0 < b) (_hv : b < v) (_hQ : 0 < Q)
    (he : -Q < E ∧ E < Q)
    (hr : -(v-b)*Q ≤ R ∧ R ≤ (v-b)*Q) :
    -(v*Q) < b*E+R ∧ b*E+R < v*Q := by
  have h1 := Int.mul_lt_mul_of_pos_left he.1 hb
  have h2 := Int.mul_lt_mul_of_pos_left he.2 hb
  rw [Int.mul_neg] at h1
  rw [Int.neg_mul, Int.sub_mul] at hr
  omega

-- The jump from the inner endpoint to the other endpoint of the same arc.
-- X=N i (v t-k) in the orientation of the jump.
theorem jump (N i v X : Int)
    (small : i < v) (inBand : -i < X ∧ X < i)
    (room : 2*v ≤ (N-2)*i) :
    i < X+2*v ∧ X+2*v < (N-1)*i := by
  rw [Int.sub_mul] at room
  rw [Int.sub_mul, Int.one_mul]
  omega

-- Integer interval intersection: endpoints P,Q and real endpoints L/D,R/D.
theorem intersect (P Q L R D t : Int)
    (pq : P ≤ Q) (d : 0 < D)
    (l : L ≤ Q*D) (r : P*D ≤ R)
    (z : L ≤ t*D ∧ t*D ≤ R) :
    ∃ k : Int, P ≤ k ∧ k ≤ Q ∧ L ≤ k*D ∧ k*D ≤ R := by
  by_cases a : t < P
  · have h := Int.mul_lt_mul_of_pos_right a d
    exact ⟨P, by omega, pq, by omega, r⟩
  by_cases b : Q < t
  · have h := Int.mul_lt_mul_of_pos_right b d
    exact ⟨Q, pq, by omega, l, by omega⟩
  exact ⟨t, by omega, by omega, z⟩

-- Equal-width closed subintervals at the common child time overlap.
theorem shear_overlap (X Y D eps : Int)
    (width : 4*eps ≤ D) (near : -D ≤ 2*(Y-X) ∧ 2*(Y-X) ≤ D) :
    X-D+eps ≤ Y-eps ∧ Y-D+eps ≤ X-eps := by omega

-- A cell absent at the larger threshold has an integer deficit.
theorem new_height (N S H : Int) (lo : (N-1)*H < S) (hi : S ≤ N*H) :
    0 < H ∧ 0 ≤ N*H-S ∧ N*H-S ≤ H-1 := by
  rw [Int.sub_mul, Int.one_mul] at lo
  omega

theorem height_one (N S H r : Int)
    (lo : (N-1)*H < S) (hi : S ≤ N*H) (one : H = 1)
    (hit : -H < r ∧ r < H) : S=N ∧ r=0 := by
  subst H
  rw [Int.mul_one] at lo hi
  omega

theorem lock_width (s q a b : Int)
    (h : -q < a ∧ a < q) (g : -q < b ∧ b < q) (e : s = a-b) :
    -2*q < s ∧ s < 2*q := by omega

-- An integer target already exists if the cross strip hits a singleton.
theorem one_turn (P Q L R D : Int) (same : P=Q)
    (lo : L ≤ Q*D) (hi : P*D ≤ R) : L ≤ P*D ∧ P*D ≤ R := by
  subst Q
  exact ⟨lo,hi⟩

-- Exact point checks, separate from the general lemmas.
def ok (N a D : Nat) (rows : List Nat) : Bool :=
  rows.all fun v => decide (D ≤ N*min (a*v%D) (D-a*v%D))
theorem lower_in : ok 7 5 14 [1,2,4,5,6,7] = true := by decide
theorem old_out : ok 7 5 14 [1,4,5,6,7,11] = false := by decide
theorem across : ok 7 13 42 [1,4,5,6,7,11] = true := by decide
theorem third_repaired_child : ok 7 11 14 [1,2,2,3,3,4,4] = true := by decide
theorem third_repaired_mother : ok 8 17 64 [2,6,7,8,10,13,14] = true := by decide
theorem same_record :
    ([1,2,2,3,3,4,4] : List Nat).map (fun v => v*11/14) =
    ([2,6,7,8,10,13,14] : List Nat).map (fun v => v*17/64) := by decide
end Sep
#print axioms Sep.transfer
#print axioms Sep.jump
#print axioms Sep.intersect
#print axioms Sep.shear_overlap
#print axioms Sep.new_height
#print axioms Sep.height_one
#print axioms Sep.lock_width
#print axioms Sep.one_turn
#print axioms Sep.lower_in
#print axioms Sep.old_out
#print axioms Sep.across
#print axioms Sep.third_repaired_child
#print axioms Sep.third_repaired_mother
#print axioms Sep.same_record

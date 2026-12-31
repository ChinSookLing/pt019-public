import Lift
namespace Rise
open Chain Cross ZBridge
variable {a d S b N w m : Nat} {V : Fin m → Nat}

theorem mid_res (ps : 0<S) (ds : d<S) (pd : 0<d)
    (inv : a*d=S*b+1) (sn : S≤2*N) (bad : ¬ok N w a S) :
    w%S=0 ∨ w%S=d ∨ w%S=S-d := by
  let r := a*w%S
  have rs : r<S := Nat.mod_lt _ ps
  have z : w%S=r*d%S := by
    unfold r
    rw [Nat.mod_mul_mod,Nat.mul_right_comm a w d,inv,Nat.add_mul,Nat.one_mul,
      Nat.mul_assoc,Nat.mul_add_mod_self_left]
  have low : min r (S-r)<2 := by
    by_cases h : 2≤min r (S-r)
    · have g := Nat.mul_le_mul_left N h
      rw [Nat.mul_two] at g
      exact False.elim (bad (show S≤N*min r (S-r) by omega))
    · omega
  have cases : r=0 ∨ r=1 ∨ r=S-1 := by omega
  rw [z]
  rcases cases with h|h|h
  · left; simp [h]
  · right; left; rw [h,Nat.one_mul,Nat.mod_eq_of_lt ds]
  · right; right
    have eq : (S-1)*d=(S-d)+S*(d-1) := by
      have := Nat.mul_le_mul_left S (show 1≤d by omega)
      rw [Nat.mul_one] at this
      rw [Nat.mul_sub_right_distrib,Nat.one_mul,Nat.mul_sub_left_distrib,Nat.mul_one]
      omega
    rw [h,eq,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt (by omega)]

theorem middle (pa : 0<a) (as' : a<S) (ds : d<S) (pd : 0<d) (inv : a*d=S*b+1)
    (sn : S≤2*N) (free : ∀ i, V i%S≠0 ∧ V i%S≠d ∧ V i%S≠S-d) :
    Win N V := by
  refine ⟨a,S,pa,as',?_⟩
  intro i
  apply Classical.byContradiction
  intro bad
  obtain ⟨l,x,y⟩ := free i
  rcases mid_res (by omega) ds pd inv sn bad with g|g|g
  · exact l g
  · exact x g
  · exact y g

def ex46 (i : Fin 45) : Nat :=
  [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,24,25,26,27,28,30,31,32,34,35,36,37,38,39,40,41,42,46,47,66,79,83,86,87,88,89,90,91,94][i.val]'(by simp)

theorem forty_six : Win 46 ex46 := by
  apply middle (S:=48) (a:=5) (d:=29) (b:=3) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide)
  decide
end Rise
#print axioms Rise.mid_res
#print axioms Rise.middle
#print axioms Rise.forty_six

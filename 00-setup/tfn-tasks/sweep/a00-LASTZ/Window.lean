import Capacity
namespace Cross
open Direct Chain ZBridge
variable {N p j e k w q f C R t : Nat}

def Arc (N w k a D : Nat) : Prop :=
  N*k*D < N*a*w+D ∧ N*a*w < N*k*D+D

def Low (N w k : Nat) : Prop :=
  ∃ q f b, 0<q ∧ q≤N ∧ 0<b ∧ w=q*b ∧ k=f*b

def Last (N p j e : Nat) : Prop :=
  ∀ q f, q≤N → p*f=j*q+1 → q≤e

def Gap (N p C j t w k : Nat) : Prop :=
  N*C*(p*k) < N*C*(j*w)+t*w+p*C ∧ N*C*(j*w)+t*w < N*C*(p*k)+p*C

theorem cross_mul
    (a : Arc N w k (j*(N*C)+t) (p*(N*C))) : Gap N p C j t w k := by
  have x : N*k*(p*(N*C)) = N*(N*C*(p*k)) := by
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  have y : N*(j*(N*C)+t)*w = N*(N*C*(j*w)+t*w) := by
    rw [Nat.mul_add,Nat.mul_add,Nat.add_mul]
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  have z : p*(N*C)=N*(p*C) := by rw [Nat.mul_left_comm]
  unfold Arc at a
  rw [x,y,z,← Nat.mul_add,← Nat.mul_add] at a
  exact ⟨Nat.lt_of_mul_lt_mul_left a.1,Nat.lt_of_mul_lt_mul_left a.2⟩

theorem weak_divide {b : Nat} (pb : 0<b)
    (a : Gap N p C j t (q*b) (f*b)) : Gap N p C j t q f := by
  have u : p*C ≤ p*C*b := by
    simpa using Nat.mul_le_mul_left (p*C) (show 1≤b by omega)
  unfold Gap at a
  simp only [← Nat.mul_assoc,← Nat.add_mul] at a
  unfold Gap
  constructor
  · apply Nat.lt_of_mul_lt_mul_right (a:=b)
    simp only [Nat.add_mul,← Nat.mul_assoc] at *
    omega
  · apply Nat.lt_of_mul_lt_mul_right (a:=b)
    simp only [Nat.add_mul,← Nat.mul_assoc] at *
    omega

theorem positive (pn : p≤N) (out : p*k=j*w → p*C≤t*w)
    (a : Gap N p C j t w k) : j*w < p*k := by
  have h := a.2
  rcases Nat.lt_trichotomy (j*w) (p*k) with z|z|z
  · exact z
  · have := out z.symm
    rw [z] at h
    omega
  · have l := Nat.mul_le_mul_left (N*C) (show p*k+1 ≤ j*w by omega)
    rw [Nat.mul_add,Nat.mul_one] at l
    have := Nat.mul_le_mul_right C pn
    omega

theorem high (cap : t*N+p*C ≤ 2*(N*C))
    (endpt : t*e+p*C≤N*C) (last : Last N p j e)
    (lt : j*w < p*k) (a : Gap N p C j t w k) : ¬Low N w k := by
  rintro ⟨q,f,b,_,qn,pb,rfl,rfl⟩
  have g := weak_divide pb a
  rw [← Nat.mul_assoc,← Nat.mul_assoc] at lt
  have l : j*q < p*f := Nat.lt_of_mul_lt_mul_right lt
  have u := g.1
  have eq : p*f=j*q+1 := by
    by_cases h : j*q+2≤p*f
    · have z := Nat.mul_le_mul_left (N*C) h
      rw [Nat.mul_add,Nat.mul_two] at z
      have := Nat.mul_le_mul_left t qn
      omega
    · omega
  have z := Nat.mul_le_mul_left t (last q f qn eq)
  rw [eq,Nat.mul_add,Nat.mul_one] at u
  omega

theorem tick (sc : C=w*R) (lt : j*w < p*k) (a : Gap N p C j t w k) :
    ∃ r, Hit N p w R j t r ∧ N*R*Nat.gcd p w < t+p*R := by
  have x (b : Nat) : N*C*b=(N*R*b)*w := by
    rw [sc]; simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  have z : p*C=p*R*w := by
    rw [sc]; simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  unfold Gap at a
  rw [x,x,z,← Nat.add_mul,← Nat.add_mul,← Nat.add_mul] at a
  have u := Nat.lt_of_mul_lt_mul_right a.1
  have v := Nat.lt_of_mul_lt_mul_right a.2
  let r := p*k-j*w
  have pos : 0<r := by unfold r; omega
  have eq : r+j*w=p*k := Nat.sub_add_cancel (by omega)
  have d : p ∣ r+j*w := by rw [eq]; exact Nat.dvd_mul_right _ _
  have y := congrArg (fun x => N*R*x) eq
  dsimp at y
  rw [Nat.mul_add] at y
  have le := Nat.mul_le_mul_left (N*R) (Nat.le_of_dvd pos (step_dvd d))
  refine ⟨r,⟨pos,d,?_,?_⟩,by omega⟩
  · unfold right
    rw [Nat.add_mul,Nat.mul_right_comm N r R]
    omega
  · unfold right width
    rw [Nat.add_mul,Nat.mul_right_comm N r R,Nat.mul_assoc 2 p R]
    omega
end Cross
#print axioms Cross.cross_mul
#print axioms Cross.weak_divide
#print axioms Cross.positive
#print axioms Cross.high
#print axioms Cross.tick

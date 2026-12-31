import Std
namespace GateB
set_option maxHeartbeats 2500000

def fold (x d : Nat) := min (x%d) (d-x%d)
def Safe (n : Nat) (W : List Nat) (a d : Nat) :=
  0<a ∧ a<d ∧ ∀ v∈W, d≤n*fold (a*v) d
def Hit (n : Nat) (W : List Nat) := ∃ a d, Safe n W a d
def Pos (W : List Nat) := ∀ v∈W,0<v
def Primitive (W : List Nat) := ∀ g : Nat,(∀ v∈W,g∣v) → g=1
def Box (n Q : Nat) := Q^(n-2)

theorem nearest_lower (x : Nat) {d : Nat} (pd : 0<d) (k : Int) :
    fold x d ≤ ((x:Int)-k*d).natAbs := by
  have l:=Nat.mod_lt x pd
  have e: (x:Int)=(x%d:Nat)+(d:Int)*(x/d:Nat) := by
    rw [←Int.ofNat_mul,←Int.ofNat_add,Nat.mod_add_div]
  by_cases h:k≤(x/d:Nat)
  · have f:=Int.mul_le_mul_of_nonneg_left h (Int.ofNat_nonneg d)
    rw [Int.mul_comm k]
    unfold fold
    omega
  · have f:=Int.mul_le_mul_of_nonneg_left
      (show (x/d:Nat)+(1:Int)≤k by omega) (Int.ofNat_nonneg d)
    rw [Int.mul_add,Int.mul_one] at f
    rw [Int.mul_comm k]
    unfold fold
    omega

theorem signed_lower (a : Nat) {d : Nat} (pd : 0<d) (x k : Int) :
    fold (a*x.natAbs) d ≤ ((a:Int)*x-k*d).natAbs := by
  by_cases px:0≤x
  · have h:=nearest_lower (a*x.natAbs) pd k
    rw [Int.ofNat_mul,Int.natAbs_of_nonneg px] at h
    exact h
  · have h:=nearest_lower (a*(-x).natAbs) pd (-k)
    rw [Int.ofNat_mul,Int.natAbs_of_nonneg (by omega : 0≤ -x),Int.natAbs_neg,
        Int.mul_neg,Int.neg_mul] at h
    rw [show -((a:Int)*x) - -(k*(d:Int)) = -((a:Int)*x-k*d) by omega] at h
    simpa only [Int.natAbs_neg] using h

theorem nearest_upper (x : Nat) {d : Nat} (pd : 0<d) :
    ∃ k : Int, ((x:Int)-k*d).natAbs=fold x d := by
  have l:=Nat.mod_lt x pd
  have e: (x:Int)=(x%d:Nat)+(d:Int)*(x/d:Nat) := by
    rw [←Int.ofNat_mul,←Int.ofNat_add,Nat.mod_add_div]
  unfold fold
  by_cases h:x%d≤d-x%d
  · refine ⟨(x/d:Nat),?_⟩
    rw [Int.mul_comm (↑(x/d):Int)];omega
  · refine ⟨(x/d:Nat)+(1:Int),?_⟩
    rw [Int.add_mul,Int.one_mul,Int.mul_comm (↑(x/d):Int)]
    omega

def residue (T : Int) (d : Nat) := (T%d).toNat

theorem residue_lt (T : Int) {d : Nat} (pd : 0<d) : residue T d < d := by
  have:=Int.emod_lt_of_pos T (by omega : (0:Int)<d)
  unfold residue;omega

theorem read_nearest (T : Int) {d : Nat} (pd : 0<d) (v : Nat) :
    ∃ k : Int,(T*v-k*d).natAbs=fold (residue T d*v) d := by
  have e:(residue T d:Int)=T-d*(T/d):=by
    unfold residue
    rw [Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega)),Int.emod_def]
  obtain ⟨k,h⟩:=nearest_upper (residue T d*v) pd
  rw [Int.ofNat_mul,e,Int.sub_mul] at h
  refine ⟨(T/d)*v+k,?_⟩
  rw [Int.add_mul,←Int.sub_sub,show T/d*(v:Int)*d=d*(T/d)*(v:Int) by ac_rfl]
  exact h

-- Nearest integer, ties rounded up.
def rnd (x d : Int) := (x+d/2)/d

theorem rnd_error (x : Int) {d : Nat} (pd : 0<d) :
    2*(rnd x d*d-x).natAbs≤d := by
  have u:=Int.ediv_add_emod (x+(d:Int)/2) d
  have v:=Int.emod_nonneg (x+(d:Int)/2) (by omega : (d:Int)≠0)
  have h:=Int.emod_lt_of_pos (x+(d:Int)/2) (by omega : (0:Int)<d)
  rw [Int.mul_comm (rnd x d)]
  unfold rnd
  omega

#print axioms GateB.nearest_lower
#print axioms GateB.signed_lower
#print axioms GateB.nearest_upper
#print axioms GateB.residue_lt
#print axioms GateB.read_nearest
#print axioms GateB.rnd_error
end GateB

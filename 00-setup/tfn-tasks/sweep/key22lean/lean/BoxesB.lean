import DistanceB
namespace GateB
set_option maxHeartbeats 2500000
variable {Q M a b v : Nat} {W : List Nat}

-- Counting argument from K5.charge, used here only for finite pigeonholes.
theorem charge {α : Type} (xs : List α) (P : List Nat) (rel : α → Nat → Prop)
    (each : ∀ x ∈ xs, ∃ y ∈ P, rel x y)
    (sep : xs.Pairwise (fun a b => ∀ y, rel a y → rel b y → False)) :
    xs.length ≤ P.length := by
  induction xs generalizing P with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨y,hy,ry⟩ := each x (by simp)
    obtain ⟨dis,sub⟩ := List.pairwise_cons.mp sep
    have more : ∀ z ∈ xs, ∃ t ∈ P.erase y, rel z t := by
      intro z hz
      obtain ⟨t,ht,rt⟩ := each z (by simp [hz])
      have ne : t≠y := fun eq => dis z hz y ry (eq ▸ rt)
      exact ⟨t,(List.mem_erase_of_ne ne).mpr ht,rt⟩
    have e := ih (P.erase y) more sub
    have r := List.length_pos_of_mem hy
    rw [List.length_erase_of_mem hy] at e
    simp only [List.length_cons];omega

theorem collision (f : Nat → Nat) (h : ∀ x, f x<Q) :
    ∃ a b, a<b ∧ b≤Q ∧ f a=f b := by
  apply Classical.byContradiction
  intro bad
  have z:=charge (List.range (Q+1)) (List.range Q) (fun x y=>f x=y)
    (fun x _=>⟨f x,List.mem_range.mpr (h x),rfl⟩)
    (by
      apply (List.pairwise_lt_range (Q+1)).imp_of_mem
      intro i j _ hj ij y hi hy
      have:=List.mem_range.mp hj
      exact bad ⟨i,j,ij,by omega,hi.trans hy.symm⟩)
  simp at z;omega

def cell (Q M a v : Nat) := Q*(a*v%M)/M
def code (Q M a : Nat) : List Nat → Nat
  | []=>0
  | v::vs=>cell Q M a v + Q*code Q M a vs

theorem digit_lt (p : 0<Q) (m : 0<M) : cell Q M a v < Q :=
  (Nat.div_lt_iff_lt_mul m).mpr (Nat.mul_lt_mul_of_pos_left (Nat.mod_lt _ m) p)

theorem encode_lt (p : 0<Q) (m : 0<M) (W : List Nat) :
    code Q M a W < Q^W.length := by
  induction W with
  | nil=>simp [code]
  | cons v vs ih =>
    have low:=digit_lt (a:=a) (v:=v) p m
    have step:=Nat.mul_le_mul_left Q (show code Q M a vs+1≤Q^vs.length by omega)
    rw [Nat.mul_add,Nat.mul_one] at step
    rw [code,List.length_cons,Nat.pow_succ,Nat.mul_comm (Q^vs.length)]
    omega

theorem same (p : 0<Q) (m : 0<M) (eq : code Q M a W=code Q M b W) :
    ∀ v∈W, cell Q M a v=cell Q M b v := by
  induction W with
  | nil=>simp
  | cons v vs ih =>
    simp only [code] at eq
    have h:=congrArg (·%Q) eq
    dsimp only at h
    rw [Nat.add_mul_mod_self_left,Nat.add_mul_mod_self_left,
        Nat.mod_eq_of_lt (digit_lt p m),Nat.mod_eq_of_lt (digit_lt p m)] at h
    rw [h] at eq
    have t:=Nat.mul_left_cancel p (Nat.add_left_cancel eq)
    intro x hx
    rcases List.mem_cons.mp hx with rfl|i
    · exact h
    · exact ih t _ i

def diff (a b M v : Nat) := ((a*v%M:Nat):Int)-((b*v%M:Nat):Int)

theorem tiny (m : 0<M) (e : cell Q M a v=cell Q M b v) :
    Q*(diff a b M v).natAbs<M := by
  unfold cell at e
  have ea:=Nat.div_add_mod (Q*(a*v%M)) M
  have eb:=Nat.div_add_mod (Q*(b*v%M)) M
  rw [e] at ea
  have za:=Nat.mod_lt (Q*(a*v%M)) m
  have zb:=Nat.mod_lt (Q*(b*v%M)) m
  rw [←Int.natAbs_ofNat Q,←Int.natAbs_mul]
  unfold diff
  rw [Int.mul_sub,←Int.ofNat_mul,←Int.ofNat_mul]
  omega

theorem repr (a b M v : Nat) :
    ∃ s : Int, ((a:Int)-b)*v=diff a b M v+(M:Int)*s := by
  have h (n : Nat) : (n:Int)*v=(n*v%M:Nat)+(M:Int)*(n*v/M:Nat):=by
    rw [←Int.ofNat_mul,←Int.ofNat_mul,←Int.ofNat_add,Nat.mod_add_div]
  refine ⟨(a*v/M:Nat)-(↑(b*v/M):Int),?_⟩
  rw [Int.sub_mul,h a,h b,Int.mul_sub]
  unfold diff
  omega

theorem zero_forces (pr : Primitive W) (m : 0<M)
    (ab : a<b) (bm : b<M) (eq : ∀ v∈W,diff b a M v=0) : False := by
  let c:=b-a
  have cp:0<c:=by unfold c;omega
  have dv : ∀ v∈W,M∣c*v:=by
    intro v hv
    obtain ⟨s,rel⟩:=repr b a M v
    rw [eq v hv,Int.zero_add] at rel
    apply Int.ofNat_dvd.mp
    rw [Int.ofNat_mul,show (c:Int)=(b:Int)-a by unfold c;omega]
    exact ⟨s,rel⟩
  let g:=Nat.gcd M c
  have gp:0<g:=Nat.gcd_pos_of_pos_left _ m
  have dm:g∣M:=Nat.gcd_dvd_left M c
  have dc:g∣c:=Nat.gcd_dvd_right M c
  have cop:Nat.gcd (M/g) (c/g)=1:=by
    rw [Nat.gcd_div dm dc];exact Nat.div_self gp
  have f : M/g=1:=by
    apply pr
    intro v hv
    obtain ⟨t,ht⟩:=dv v hv
    have h : M/g∣(c/g)*v:=by
      refine ⟨t,?_⟩
      apply Nat.mul_left_cancel gp
      rw [←Nat.mul_assoc,←Nat.mul_assoc,Nat.mul_div_cancel' dm,Nat.mul_div_cancel' dc,ht]
    have u:M/g∣v*Nat.gcd (M/g) (c/g):=by
      rw [←Nat.gcd_mul_left]
      exact Nat.dvd_gcd (Nat.dvd_mul_left _ _) (by rwa [Nat.mul_comm v])
    rwa [cop,Nat.mul_one] at u
  have z:=Nat.mul_div_cancel' dm
  rw [f,Nat.mul_one] at z
  have l:=Nat.le_of_dvd cp dc
  unfold c at l
  omega

#print axioms GateB.charge
#print axioms GateB.collision
#print axioms GateB.digit_lt
#print axioms GateB.encode_lt
#print axioms GateB.same
#print axioms GateB.tiny
#print axioms GateB.repr
#print axioms GateB.zero_forces
end GateB

import BoxesB
import Merge12
namespace GateB
set_option maxHeartbeats 3300000
variable {Q M n : Nat} {W : List Nat}

-- Each difference records a complete, simultaneously compatible set of phases.
structure Direction (Q M : Nat) (W : List Nat) where
  b : Int
  U : Nat → Int
  base : U M=0
  up : ∃ i∈W,0<U i
  small : ∀ v∈W,Q*(U v).natAbs<M
  phase : ∀ v∈W,∃ s : Int,b*v=U v+(M:Int)*s

theorem find_direction (p : 0<Q) (pr : Primitive W) (mem : M∈W)
    (high : Q^(W.length-1)<M) : Nonempty (Direction Q M W) := by
  have m:0<M:=by omega
  let L:=W.erase M
  have l:L.length=W.length-1:=List.length_erase_of_mem mem
  obtain ⟨a,b,ab,bq,t⟩:=collision (fun a=>code Q M a L) (fun _=>encode_lt p m L)
  rw [l] at bq
  have bm:b<M:=by omega
  have sameAll:∀ v∈W,cell Q M a v=cell Q M b v:=by
    intro v hv
    by_cases h:v=M
    · subst v;simp [cell]
    · exact same p m t v ((List.mem_erase_of_ne h).mpr hv)
  have diffM:∀ x y, diff x y M M=0:=by intro x y;simp [diff]
  by_cases h:∃ i∈W,0<diff b a M i
  · exact ⟨⟨(b:Int)-a,diff b a M,diffM _ _,h,
      fun v hv=>tiny m (sameAll v hv).symm,fun v _=>repr b a M v⟩⟩
  · have rev:∃ i∈W,0<diff a b M i:=by
      apply Classical.byContradiction
      intro no
      apply zero_forces pr m ab bm
      intro v hv
      have f:¬0<diff a b M v:=fun e=>no ⟨v,hv,e⟩
      have g:¬0<diff b a M v:=fun e=>h ⟨v,hv,e⟩
      unfold diff at *
      omega
    exact ⟨⟨(a:Int)-b,diff a b M,diffM _ _,rev,
       fun v hv=>tiny m (sameAll v hv),fun v _=>repr a b M v⟩⟩

-- A certificate whose fields contain only input data, no time.
structure Step (Q M : Nat) (W C : List Nat) where
  dir : Direction Q M W
  P : Int
  R : Int
  shorter : C.length+1=W.length
  pos : Pos C
  covers : ∀ v∈W,(P*dir.U v-R*v).natAbs∈C
  pivot : ∃ j∈W,P=(M:Int)+j ∧ R=dir.U j
  origin : ∀ u∈C,∃ v∈W,u=(P*dir.U v-R*v).natAbs

def vel (v : Nat) : Int := ↑(max 1 v)

theorem make_step (pos : Pos W) (mem : M∈W) (r : Direction Q M W) :
    ∃ C, Nonempty (Step Q M W C) := by
  have pv:∀ v,0<vel v:=by intro v;unfold vel;omega
  have vv:∀ v∈W,vel v=(v:Int):=by
    intro v hv;unfold vel;rw [Nat.max_eq_right (pos _ hv)]
  let F:=W.filter (fun i=>decide (0<r.U i))
  have hm:∀ v,v∈F ↔ v∈W ∧ 0<r.U v:=by intro v;simp [F]
  obtain ⟨i,hi,h⟩:=r.up
  have ne:F≠[]:=by
    have a:=(hm i).mpr ⟨hi,h⟩
    intro e;rw [e] at a;contradiction
  obtain ⟨j,hj,mn⟩:=Rank12.min_rat r.U pv F ne
  obtain ⟨jw,pj⟩:=(hm j).mp hj
  have mj:M≠j:=by intro t;rw [←t,r.base] at pj;omega
  let P:=(M:Int)+j
  let R:=r.U j
  let V:=fun v : Nat=>P*r.U v-R*v
  have nz:∀ v∈W,V v≠0:=by
    intro v hv
    unfold V P R
    have z:=Int.mul_pos pj (Int.ofNat_pos.mpr (pos v hv))
    by_cases u:0<r.U v
    · have l:=mn v ((hm v).mpr ⟨hv,u⟩)
      unfold Rank12.LeRat at l
      rw [vv v hv,vv j jw] at l
      have a:=Int.mul_pos (Int.ofNat_pos.mpr (pos M mem)) u
      rw [Int.add_mul,Int.mul_comm (j:Int)]
      omega
    · have l:=Int.mul_le_mul_of_nonneg_right (show r.U v≤0 by omega)
        (show 0≤(M:Int)+j by omega)
      rw [Int.zero_mul,Int.mul_comm] at l
      omega
  have eq:V M= -V j:=by
    simp only [V,P,R,r.base,Int.mul_zero,Int.add_mul]
    rw [Int.mul_comm (M:Int),Int.mul_comm (j:Int)]
    omega
  let C:=(W.erase j).map (fun v=>(V v).natAbs)
  refine ⟨C,⟨⟨r,P,R,?_,?_,?_,⟨j,jw,rfl,rfl⟩,?_⟩⟩⟩
  · unfold C
    rw [List.length_map,List.length_erase_of_mem jw]
    have:=List.length_pos_of_mem jw
    omega
  · intro v hv
    obtain ⟨w,hw,rfl⟩:=List.mem_map.mp hv
    exact Int.natAbs_pos.mpr (nz w (List.mem_of_mem_erase hw))
  · intro v hv
    change (V v).natAbs∈C
    by_cases e:v=j
    · subst v
      exact List.mem_map.mpr ⟨M,(List.mem_erase_of_ne mj).mpr mem,by simp only [eq,Int.natAbs_neg]⟩
    · exact List.mem_map.mpr ⟨v,(List.mem_erase_of_ne e).mpr hv,rfl⟩

  · intro u hu
    obtain ⟨v,hv,rfl⟩:=List.mem_map.mp hu
    exact ⟨v,List.mem_of_mem_erase hv,rfl⟩

theorem select (p : 0<Q) (pos : Pos W) (pr : Primitive W) (mem : M∈W)
    (high : Q^(W.length-1)<M) : ∃ C, Nonempty (Step Q M W C) := by
  obtain ⟨r⟩:=find_direction p pr mem high
  exact make_step pos mem r

#print axioms GateB.find_direction
#print axioms GateB.make_step
#print axioms GateB.select
end GateB

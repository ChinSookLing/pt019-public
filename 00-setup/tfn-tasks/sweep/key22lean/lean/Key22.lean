import Find22
import InductB
namespace GateB
set_option maxHeartbeats 4000000

/-! KEY-22 main statement: the sum-bound descent, list form matching KEY-12B. -/

theorem getD_mem {W : List Nat} {k : Nat} (h : k<W.length) : W.getD k 0 ∈ W := by
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem h]
  exact List.getElem_mem h

theorem mem_getD {W : List Nat} {v : Nat} (h : v∈W) : ∃ k<W.length, W.getD k 0 = v := by
  obtain ⟨k,hk,e⟩:=List.mem_iff_getElem.mp h
  refine ⟨k,hk,?_⟩
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hk]
  exact e

theorem sum_getD (W : List Nat) :
    ((List.range W.length).map (fun k=>W.getD k 0)).sum = W.sum := by
  induction W with
  | nil => simp
  | cons x xs ih =>
    rw [List.length_cons, List.range_succ_eq_map, List.map_cons, List.map_map, List.sum_cons,
        List.sum_cons]
    have : ((fun k=>(x::xs).getD k 0) ∘ Nat.succ) = fun k=>xs.getD k 0 := by
      funext k; simp
    rw [this, ih]
    simp

theorem two_half {m : Nat} : 2*half m = m*(m+1) := by
  unfold half
  have e:=Nat.div_add_mod m 2
  have l:=Nat.mod_lt m (show 0<2 by decide)
  rcases (show m%2=0 ∨ m%2=1 by omega) with h|h
  · rw [h] at e
    rw [←e]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.add_zero] at *
    simp only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] at *
    omega
  · rw [h] at e
    rw [←e]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul] at *
    simp only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] at *
    omega

theorem descend_sum {m : Nat} {W : List Nat} (pm : 2≤m) (len : W.length=m) (pos : Pos W)
    (pr : Primitive W) (big : (half m)^(m-1) < W.sum) :
    ∃ C : List Nat, C.length+1=m ∧ Pos C ∧ ∃ D : Nat, 0<D ∧
      ∃ f : Nat → Nat → Nat, ∀ a d, Safe m C a d → Safe (m+1) W (f a d) (D*d) := by
  let Q:=half m
  let w:Nat → Nat:=fun k=>W.getD k 0
  have pq:2*Q=m*(m+1):=two_half
  have q3:3≤Q:=by
    have:=Nat.mul_le_mul pm (show 3≤m+1 by omega)
    omega
  have back:∀ k<m, w k∈W:=fun k hk=>getD_mem (by omega)
  have posw:∀ k<m, 0<w k:=fun k hk=>pos _ (back k hk)
  have prw:∀ g, (∀ k<m, g∣w k) → g=1 := by
    intro g h
    apply pr
    intro v hv
    obtain ⟨k,hk,e⟩:=mem_getD hv
    rw [←e]
    exact h k (by omega)
  have bigw:Q^m < ((List.range m).map w).sum*Q := by
    have s:=sum_getD W
    rw [len] at s
    change ((List.range m).map w).sum = W.sum at s
    rw [s]
    have e:m=(m-1)+1:=by omega
    rw [e,Nat.pow_succ]
    exact Nat.mul_lt_mul_of_pos_right big (by omega)
  obtain ⟨D,pD,b,s,near,k,hk,l,hl,nkl⟩:=find22 q3 posw prw bigw
  -- one s per value: rows with equal speed get equal s since Q≥3
  have uniq:∀ k<m, ∀ k'<m, w k=w k' → s k=s k' := by
    intro k hk k' hk' e
    have a1:=near k hk
    have a2:=near k' hk'
    rw [e] at a1
    apply Classical.byContradiction
    intro t
    have t1:1≤(s k-s k').natAbs:=Int.natAbs_pos.mpr (by omega)
    have tri:((D:Int)*(s k-s k')).natAbs ≤ (b*(w k':Int)-(D:Int)*s k).natAbs
        + (b*(w k':Int)-(D:Int)*s k').natAbs := by
      have:(D:Int)*(s k-s k') = (b*(w k':Int)-(D:Int)*s k') - (b*(w k':Int)-(D:Int)*s k) := by
        rw [Int.mul_sub]; omega
      rw [this]
      have:=Int.natAbs_sub_le (b*(w k':Int)-(D:Int)*s k') (b*(w k':Int)-(D:Int)*s k)
      omega
    rw [Int.natAbs_mul,Int.natAbs_ofNat] at tri
    generalize (b*(w k':Int)-(D:Int)*s k).natAbs = A1 at a1 tri
    generalize (b*(w k':Int)-(D:Int)*s k').natAbs = A2 at a2 tri
    generalize (s k-s k').natAbs = t at t1 tri
    have m1:=Nat.mul_le_mul_left Q tri
    rw [Nat.mul_add] at m1
    have m2:=Nat.mul_le_mul_left D t1
    rw [Nat.mul_one] at m2
    have m3:=Nat.mul_le_mul_left Q m2
    have m4:=Nat.mul_le_mul_right D q3
    omega
  let sv:Nat → Int:=fun v=>if h:∃ k, k<m ∧ w k=v then s (Classical.choose h) else 0
  have sv_eq:∀ k<m, sv (w k)=s k := by
    intro k hk
    have h:∃ k', k'<m ∧ w k'=w k:=⟨k,hk,rfl⟩
    simp only [sv,dif_pos h]
    obtain ⟨l1,l2⟩:=Classical.choose_spec h
    exact uniq _ l1 _ hk l2
  let A:Approx Q W:=⟨D,pD,b,sv,fun v hv=>by
    obtain ⟨k,hk,e⟩:=mem_getD hv
    rw [len] at hk
    rw [←e]
    change Q*(b*(w k:Int)-(D:Int)*sv (w k)).natAbs ≤ D
    rw [sv_eq k hk]
    exact near k hk⟩
  have nt:∃ v∈W, ∃ v'∈W, A.s v*v' ≠ A.s v'*v := by
    refine ⟨w k,back k hk,w l,back l hl,?_⟩
    change sv (w k)*(w l:Int) ≠ sv (w l)*(w k:Int)
    rw [sv_eq k hk,sv_eq l hl]
    exact nkl
  obtain ⟨P,R,C,cl,cp,cov⟩:=pick22 A pos nt
  have ne:W≠[]:=by intro e;rw [e] at len;simp at len;omega
  exact ⟨C,by omega,cp,D,pD,fun a d=>residue (answer22 D a d b P R) (D*d),
    fun a d sol=>return22 A P R cov (by omega) pq ne sol⟩

-- Induction step with the Σ-box, as in KEY-12B `extend` (Cap by max there).
def SumSmall (m : Nat) := ∀ W : List Nat,W.length=m → Pos W → Primitive W →
    W.sum ≤ (half m)^(m-1) → Hit (m+1) W

theorem extend_sum {m : Nat} (pm : 0<m) (child : AllRows (m-1)) (box : SumSmall m) :
    AllRows m := by
  intro W len pos
  have ne:W≠[]:=by intro e;rw [e,List.length_nil] at len;omega
  obtain ⟨rl,rp,pr⟩:=reduced pos ne
  suffices r:Hit (m+1) (reduce W) by
    obtain ⟨a,d,t⟩:=r
    exact ⟨a,_,unscale pos ne t⟩
  by_cases sm:(reduce W).sum ≤ (half m)^(m-1)
  · exact box _ (rl.trans len) rp pr sm
  · by_cases m1:m=1
    · subst m1
      -- one row: the sum is the row itself and 1 = (half 1)^0 bounds a primitive row
      exfalso
      apply sm
      have l:(reduce W).length=1:=rl.trans len
      match h:reduce W, l with
      | [x], _ =>
        have p1:x=1 := by
          apply pr
          intro v hv; rw [h] at hv; simp at hv; subst hv; exact Nat.dvd_refl _
        simp [p1]
    · obtain ⟨C,cl,cp,D,pD,f,run⟩:=descend_sum (by omega) (rl.trans len) rp pr (by omega)
      have y:=child C (by omega) cp
      rw [Nat.sub_add_cancel pm] at y
      obtain ⟨a,d,t⟩:=y
      exact ⟨_,_,run a d t⟩

-- A least-row counterexample has primitive reduction with Σ ≤ H (closed bound).
theorem minimal_sum {m : Nat} {W : List Nat} (pm : 2≤m) (child : AllRows (m-1))
    (len : W.length=m) (pos : Pos W) (fail : ¬Hit (m+1) W) :
    (reduce W).sum ≤ (half m)^(m-1) := by
  have ne:W≠[]:=by intro e;rw [e,List.length_nil] at len;omega
  obtain ⟨rl,rp,pr⟩:=reduced pos ne
  apply Classical.byContradiction
  intro sm
  obtain ⟨C,cl,cp,D,pD,f,run⟩:=descend_sum pm (rl.trans len) rp pr (by omega)
  have y:=child C (by omega) cp
  rw [Nat.sub_add_cancel (by omega : 0<m)] at y
  obtain ⟨a,d,t⟩:=y
  exact fail ⟨_,_,unscale pos ne (run a d t)⟩

theorem all_iff_sum : (∀ m,0<m → AllRows m) ↔ (∀ m,0<m → SumSmall m) := by
  refine ⟨fun all m pm W len pos _ _=>all m pm W len pos,fun box m _=>?_⟩
  induction m with
  | zero => exact empty
  | succ k ih =>
    exact extend_sum (by omega) (by
      by_cases k0:k=0
      · subst k0; exact empty
      · exact ih (by omega)) (box _ (by omega))

#print axioms GateB.getD_mem
#print axioms GateB.mem_getD
#print axioms GateB.sum_getD
#print axioms GateB.two_half
#print axioms GateB.descend_sum
#print axioms GateB.extend_sum
#print axioms GateB.minimal_sum
#print axioms GateB.all_iff_sum
end GateB

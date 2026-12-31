import DistanceB
import Merge12
namespace GateB
set_option maxHeartbeats 4000000

/-! KEY-22 §3: lifting through a rational approximation with closed error `1/Q`
and the adjacent-ratio pivot. A03 Hesper formalisation, reusing KEY-12B's
`DistanceB` (fold, Safe, rnd, residue, read_nearest, signed_lower). -/

def answer22 (D a d : Nat) (b P R : Int) : Int :=
  R*a*D + b*(rnd (P*a) d*d - P*a)

theorem id22 {b U s P R c k : Int} {v D a d : Nat} (e : b*v = U + (D:Int)*s) :
    (R*a*D + b*(c*d-P*a))*v - k*((D*d:Nat):Int) =
      (D:Int)*((a:Int)*(R*v-P*s)-(k-c*s)*d) + U*(c*d-P*a) := by
  have h : b*v*(c*d-P*a) = (U + (D:Int)*s)*(c*d-P*a) := by rw [e]
  rw [Int.ofNat_mul]
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul] at h ⊢
  simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc] at h ⊢
  omega

theorem dev22 {Q D a d v : Nat} {b U s P R : Int} (pD : 0<D) (pd : 0<d)
    (tiny : Q*U.natAbs ≤ D) (e : b*v = U + (D:Int)*s) :
    2*Q*(D*fold (a*(R*v-P*s).natAbs) d) ≤
      2*Q*fold (residue (answer22 D a d b P R) (D*d)*v) (D*d) + D*d := by
  let c:=rnd (P*a) d
  let T:=answer22 D a d b P R
  let E:=c*d-P*a
  have sm : 2*Q*(U*E).natAbs ≤ D*d := by
    rw [Int.natAbs_mul, show 2*Q*(U.natAbs*E.natAbs)=Q*U.natAbs*(2*E.natAbs) by ac_rfl]
    exact Nat.mul_le_mul tiny (rnd_error (P*a) pd)
  obtain ⟨k,h⟩:=read_nearest T (Nat.mul_pos pD pd) v
  let J:=(a:Int)*(R*v-P*s)-(k-c*s)*d
  have eq:(D:Int)*J=T*v-k*((D*d:Nat):Int)-U*E:=by
    have f:=id22 (c:=c) (k:=k) (P:=P) (R:=R) (a:=a) (d:=d) e
    change T*v-k*((D*d:Nat):Int)=(D:Int)*J+U*E at f
    omega
  have f:=Int.natAbs_sub_le (T*v-k*((D*d:Nat):Int)) (U*E)
  rw [←eq,Int.natAbs_mul,Int.natAbs_ofNat,h] at f
  have g:=Nat.mul_le_mul_left D (signed_lower a pd (R*v-P*s) (k-c*s))
  have z:=Nat.mul_le_mul_left (2*Q) (Nat.le_trans g f)
  rw [Nat.mul_add] at z
  exact Nat.le_trans z (Nat.add_le_add_left sm _)

theorem arith22 {m Q D d Y F : Nat} (pm : 0<m) (pq : 2*Q=m*(m+1))
    (dv : 2*Q*(D*Y) ≤ 2*Q*F + D*d) (ch : d ≤ m*Y) : D*d ≤ (m+1)*F := by
  have a1:=Nat.mul_le_mul_left (2*Q*D) ch
  rw [pq] at a1 dv
  have a2:=Nat.mul_le_mul_left m dv
  apply Nat.le_of_mul_le_mul_left (c:=m*m) _ (Nat.mul_pos pm pm)
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul] at a1 a2 ⊢
  simp only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] at a1 a2 ⊢
  omega

-- A rational approximation alpha=b/D with closed error 1/Q on every row.
structure Approx (Q : Nat) (W : List Nat) where
  D : Nat
  pD : 0<D
  b : Int
  s : Nat → Int
  near : ∀ v∈W, Q*(b*v-(D:Int)*s v).natAbs ≤ D

def ent {Q : Nat} {W : List Nat} (A : Approx Q W) (P R : Int) (v : Nat) : Nat :=
  (R*v-P*A.s v).natAbs

theorem return22 {Q m a d : Nat} {W C : List Nat} (A : Approx Q W) (P R : Int)
    (cov : ∀ v∈W, ent A P R v ∈ C) (pm : 0<m) (pq : 2*Q = m*(m+1)) (ne : W ≠ [])
    (sol : Safe m C a d) :
    Safe (m+1) W (residue (answer22 A.D a d A.b P R) (A.D*d)) (A.D*d) := by
  obtain ⟨pa,ad,h⟩:=sol
  have pd:0<d:=by omega
  have key:∀ v∈W, A.D*d ≤ (m+1)*fold (residue (answer22 A.D a d A.b P R) (A.D*d)*v) (A.D*d) := by
    intro v hv
    have dv:=dev22 (Q:=Q) (a:=a) (v:=v) (s:=A.s v) (P:=P) (R:=R) A.pD pd (A.near v hv)
      (show A.b*v = (A.b*v - A.D*A.s v) + A.D*A.s v by omega)
    have ch:=h _ (cov v hv)
    unfold ent at ch
    exact arith22 pm pq dv ch
  have pD':=Nat.mul_pos A.pD pd
  refine ⟨?_,residue_lt _ pD',key⟩
  obtain ⟨v,hv⟩:=List.exists_mem_of_ne_nil _ ne
  have e:=key v hv
  apply Nat.pos_of_ne_zero
  intro z
  rw [z] at e
  simp [fold] at e
  omega

def vel22 (v : Nat) : Int := ↑(max 1 v)

-- §3 pivot: the two smallest distinct ratios s/v; their mediant hits no row.
theorem med_lt {i j v : Int} {si sj sv : Int} (hj : 0<j) (hv : 0<v)
    (h1 : sj*v ≤ sv*j) (h2 : si*j < sj*i) (hi : 0≤i+j) : (si+sj)*v < (i+j)*sv := by
  have A:=Int.mul_le_mul_of_nonneg_left h1 hi
  have B:=Int.mul_lt_mul_of_pos_left h2 hv
  apply Int.lt_of_mul_lt_mul_left (a:=j) _ (Int.le_of_lt hj)
  simp only [Int.mul_add, Int.add_mul] at A B ⊢
  simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc] at A B ⊢
  omega

theorem pick22 {Q : Nat} {W : List Nat} (A : Approx Q W) (pos : Pos W)
    (nt : ∃ v∈W, ∃ v'∈W, A.s v * v' ≠ A.s v' * v) :
    ∃ P R : Int, ∃ C : List Nat, C.length+1 = W.length ∧ Pos C ∧
      ∀ v∈W, ent A P R v ∈ C := by
  have pv:∀ v,0<vel22 v:=by intro v;unfold vel22;omega
  have vv:∀ v∈W,vel22 v=(v:Int):=by
    intro v hv;unfold vel22;rw [Nat.max_eq_right (pos _ hv)]
  obtain ⟨x,hx,y,hy,nxy⟩:=nt
  have ne:W≠[]:=by intro e;rw [e] at hx;simp at hx
  obtain ⟨i,hi,mi⟩:=Rank12.min_rat A.s pv W ne
  have mi':∀ v∈W, A.s i*v ≤ A.s v*i:=by
    intro v hv
    have t:=mi v hv
    unfold Rank12.LeRat at t
    rwa [vv v hv,vv i hi] at t
  let F:=W.filter (fun v=>decide (A.s i*v < A.s v*i))
  have hm:∀ v,v∈F ↔ v∈W ∧ A.s i*v < A.s v*i:=by intro v;simp [F]
  have neF:F≠[]:=by
    intro e
    have nx:¬(A.s i*x < A.s x*i):=fun t=>by
      have:=(hm x).mpr ⟨hx,t⟩;rw [e] at this;simp at this
    have ny:¬(A.s i*y < A.s y*i):=fun t=>by
      have:=(hm y).mpr ⟨hy,t⟩;rw [e] at this;simp at this
    have ex:A.s i*x = A.s x*i:=by have:=mi' x hx;omega
    have ey:A.s i*y = A.s y*i:=by have:=mi' y hy;omega
    apply nxy
    have pi:(0:Int)<i:=Int.ofNat_pos.mpr (pos i hi)
    apply Int.eq_of_mul_eq_mul_left (a:=(i:Int)) (by omega)
    have u:=congrArg (·*(y:Int)) ex
    have w:=congrArg (·*(x:Int)) ey
    simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc] at u w ⊢
    omega
  obtain ⟨j,hj,mj⟩:=Rank12.min_rat A.s pv F neF
  obtain ⟨jw,ij⟩:=(hm j).mp hj
  have mj':∀ v∈F, A.s j*v ≤ A.s v*j:=by
    intro v hv
    have t:=mj v hv
    unfold Rank12.LeRat at t
    rwa [vv v ((hm v).mp hv).1,vv j jw] at t
  have nij:i≠j:=by intro e;subst e;omega
  let P:Int:=(i:Int)+j
  let R:Int:=A.s i+A.s j
  have pi:(0:Int)<i:=Int.ofNat_pos.mpr (pos i hi)
  have pj:(0:Int)<j:=Int.ofNat_pos.mpr (pos j jw)
  have nz:∀ v∈W, R*v-P*A.s v≠0:=by
    intro v hv
    have pv':(0:Int)<v:=Int.ofNat_pos.mpr (pos v hv)
    by_cases t:A.s i*v < A.s v*i
    · have l:=mj' v ((hm v).mpr ⟨hv,t⟩)
      have k:=med_lt (i:=(i:Int)) (si:=A.s i) pj pv' l ij (by omega)
      change R*v<P*A.s v at k
      omega
    · have ev:A.s i*v = A.s v*i:=by have:=mi' v hv;omega
      have q:=Int.mul_pos pv' (show 0<A.s j*i-A.s i*j by omega)
      have r:(i:Int)*(R*v-P*A.s v)=v*(A.s j*i-A.s i*j):=by
        have u:=congrArg (fun t=>(i:Int)*t) ev
        have u2:=congrArg (fun t=>(j:Int)*t) ev
        simp only [R,P,Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul] at u u2 ⊢
        simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc] at u u2 ⊢
        omega
      intro z
      rw [z,Int.mul_zero] at r
      omega
  have eqj:R*j-P*A.s j = -(R*i-P*A.s i):=by
    simp only [R,P,Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
    simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    omega
  refine ⟨P,R,(W.erase j).map (ent A P R),?_,?_,?_⟩
  · rw [List.length_map,List.length_erase_of_mem jw]
    have:=List.length_pos_of_mem jw
    omega
  · intro u hu
    obtain ⟨v,hv,rfl⟩:=List.mem_map.mp hu
    exact Int.natAbs_pos.mpr (nz v (List.mem_of_mem_erase hv))
  · intro v hv
    by_cases e:v=j
    · subst v
      refine List.mem_map.mpr ⟨i,(List.mem_erase_of_ne nij).mpr hi,?_⟩
      unfold ent
      change (R*i-P*A.s i).natAbs=(R*j-P*A.s j).natAbs
      rw [eqj,Int.natAbs_neg]
    · exact List.mem_map.mpr ⟨v,(List.mem_erase_of_ne e).mpr hv,rfl⟩

#print axioms GateB.id22
#print axioms GateB.dev22
#print axioms GateB.arith22
#print axioms GateB.return22
#print axioms GateB.med_lt
#print axioms GateB.pick22
end GateB

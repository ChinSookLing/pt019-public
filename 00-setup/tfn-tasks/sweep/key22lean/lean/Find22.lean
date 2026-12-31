import BoxesB
import Lift22
namespace GateB
set_option maxHeartbeats 4000000

/-! KEY-22 §1–2: labels from every row, residues mod Q, pigeonhole, and the
non-proportional approximation. Rows are indexed `k<m` by a function `w`. -/

def yv (w : Nat → Nat) (i a k : Nat) : Int :=
  if k < i then ((a*w k/w i : Nat):Int)+1 else (((a*w k+w i-1)/w i : Nat):Int)
def Xv (w : Nat → Nat) (i a k : Nat) : Int := yv w i a k*(w i:Int) - (a:Int)*(w k:Int)

theorem X_bounds {w : Nat → Nat} {i a k : Nat} (pi : 0<w i) :
    0 ≤ Xv w i a k ∧ Xv w i a k ≤ w i ∧ (k<i → 0<Xv w i a k) := by
  unfold Xv yv
  by_cases h:k<i
  · simp only [if_pos h]
    have e:=Nat.div_add_mod (a*w k) (w i)
    have l:=Nat.mod_lt (a*w k) pi
    have e':(a:Int)*(w k:Int) = (w i:Int)*((a*w k/w i:Nat):Int) + ((a*w k%w i:Nat):Int) := by
      rw [←Int.ofNat_mul, ←Int.ofNat_mul, ←Int.ofNat_add, e]
    rw [e', Int.add_mul, Int.one_mul, Int.mul_comm (((a*w k/w i:Nat):Int))]
    omega
  · simp only [if_neg h]
    have e:=Nat.div_add_mod (a*w k+w i-1) (w i)
    have l:=Nat.mod_lt (a*w k+w i-1) pi
    have e':((a*w k+w i-1:Nat):Int) = (w i:Int)*(((a*w k+w i-1)/w i:Nat):Int)
        + (((a*w k+w i-1)%w i:Nat):Int) := by
      rw [←Int.ofNat_mul, ←Int.ofNat_add, e]
    have f:((a*w k+w i-1:Nat):Int) = (a:Int)*(w k:Int) + (w i:Int) - 1 := by
      rw [←Int.ofNat_mul]; omega
    rw [Int.mul_comm (((a*w k+w i-1)/w i:Nat):Int)]
    exact ⟨by omega, by omega, fun t=>absurd t h⟩

theorem X_self {w : Nat → Nat} {i a : Nat} (pi : 0<w i) : Xv w i a i = 0 := by
  unfold Xv yv
  simp only [Nat.lt_irrefl, if_false]
  have q:(a*w i+w i-1)/w i = a := by
    rw [show a*w i+w i-1 = (w i-1) + w i*a by rw [Nat.mul_comm]; omega,
        Nat.add_mul_div_left _ _ pi, Nat.div_eq_of_lt (by omega), Nat.zero_add]
  rw [q]
  exact Int.sub_self _

def dig (Q : Nat) (w : Nat → Nat) (i a j k : Nat) : Nat :=
  ((yv w i a k - (j:Int)*(w k:Int)) % (Q:Int)).toNat

def codeL (Q : Nat) (w : Nat → Nat) (i a j : Nat) : List Nat → Nat
  | [] => 0
  | k::ks => dig Q w i a j k + Q*codeL Q w i a j ks

theorem dig_lt {Q : Nat} {w : Nat → Nat} {i a j k : Nat} (p : 0<Q) : dig Q w i a j k < Q := by
  unfold dig
  have u:=Int.emod_nonneg (yv w i a k - (j:Int)*(w k:Int)) (show (Q:Int)≠0 by omega)
  have v:=Int.emod_lt_of_pos (yv w i a k - (j:Int)*(w k:Int)) (show (0:Int)<Q by omega)
  omega

theorem codeL_lt {Q : Nat} {w : Nat → Nat} {i a j : Nat} (p : 0<Q) (ks : List Nat) :
    codeL Q w i a j ks < Q^ks.length := by
  induction ks with
  | nil => simp [codeL]
  | cons k ks ih =>
    have low:=dig_lt (w:=w) (i:=i) (a:=a) (j:=j) (k:=k) p
    have step:=Nat.mul_le_mul_left Q (show codeL Q w i a j ks+1≤Q^ks.length by omega)
    rw [Nat.mul_add,Nat.mul_one] at step
    rw [codeL,List.length_cons,Nat.pow_succ,Nat.mul_comm (Q^ks.length)]
    omega

theorem codeL_same {Q : Nat} {w : Nat → Nat} {i a j i' a' j' : Nat} (p : 0<Q) (ks : List Nat)
    (eq : codeL Q w i a j ks = codeL Q w i' a' j' ks) :
    ∀ k∈ks, dig Q w i a j k = dig Q w i' a' j' k := by
  induction ks with
  | nil => simp
  | cons k ks ih =>
    simp only [codeL] at eq
    have h:=congrArg (·%Q) eq
    dsimp only at h
    rw [Nat.add_mul_mod_self_left,Nat.add_mul_mod_self_left,
        Nat.mod_eq_of_lt (dig_lt p),Nat.mod_eq_of_lt (dig_lt p)] at h
    rw [h] at eq
    have t:=Nat.mul_left_cancel p (Nat.add_left_cancel eq)
    intro x hx
    rcases List.mem_cons.mp hx with rfl|r
    · exact h
    · exact ih t _ r

theorem dig_dvd {Q : Nat} {x y : Int} (p : 0<Q)
    (h : (x % (Q:Int)).toNat = (y % (Q:Int)).toNat) : (Q:Int) ∣ x - y := by
  have u:=Int.emod_nonneg x (show (Q:Int)≠0 by omega)
  have v:=Int.emod_nonneg y (show (Q:Int)≠0 by omega)
  have e:x % (Q:Int) = y % (Q:Int) := by omega
  have ex:=Int.emod_add_ediv x Q
  have ey:=Int.emod_add_ediv y Q
  refine ⟨x/Q - y/Q, ?_⟩
  rw [Int.mul_sub]
  omega

def label (Q : Nat) (w : Nat → Nat) (m : Nat) : List (Nat×Nat×Nat) :=
  (List.range m).flatMap (fun i=>(List.range (w i)).flatMap (fun a=>(List.range Q).map (fun j=>(i,a,j))))

theorem mem_label {Q m : Nat} {w : Nat → Nat} {x : Nat×Nat×Nat} :
    x∈label Q w m ↔ x.1<m ∧ x.2.1<w x.1 ∧ x.2.2<Q := by
  obtain ⟨i,a,j⟩:=x
  simp only [label,List.mem_flatMap,List.mem_map,List.mem_range]
  constructor
  · rintro ⟨i',hi,a',ha,j',hj,e⟩
    simp only [Prod.mk.injEq] at e
    obtain ⟨rfl,rfl,rfl⟩:=e
    exact ⟨hi,ha,hj⟩
  · rintro ⟨hi,ha,hj⟩
    exact ⟨i,hi,a,ha,j,hj,rfl⟩

theorem sum_mul_right (l : List Nat) (f : Nat → Nat) (c : Nat) :
    (l.map (fun i=>f i*c)).sum = (l.map f).sum*c := by
  induction l with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons,List.sum_cons,ih,Nat.add_mul]

theorem sum_app (l1 l2 : List Nat) : (l1++l2).sum = l1.sum+l2.sum := by
  induction l1 with
  | nil => simp
  | cons x xs ih => simp only [List.cons_append,List.sum_cons,ih,Nat.add_assoc]

theorem inner_len {α : Type} (Q n : Nat) (f : Nat → List α) (hf : ∀ a, (f a).length = Q) :
    ((List.range n).map (List.length ∘ f)).sum = n*Q := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.map_append, sum_app, ih]
    simp [hf, Nat.succ_mul]

theorem label_length {Q m : Nat} {w : Nat → Nat} :
    (label Q w m).length = ((List.range m).map w).sum*Q := by
  unfold label
  rw [List.length_flatMap]
  have : (List.length ∘ fun i=>(List.range (w i)).flatMap (fun a=>(List.range Q).map (fun j=>(i,a,j))))
      = fun i=>w i*Q := by
    funext i
    simp only [Function.comp,List.length_flatMap]
    exact inner_len Q (w i) _ (fun a=>by simp)
  rw [this,sum_mul_right]

theorem label_pairwise {Q m : Nat} {w : Nat → Nat} : (label Q w m).Pairwise (·≠·) := by
  unfold label
  rw [List.pairwise_flatMap]
  refine ⟨fun i _=>?_,?_⟩
  · rw [List.pairwise_flatMap]
    refine ⟨fun a _=>?_,?_⟩
    · rw [List.pairwise_map]
      exact (List.pairwise_lt_range Q).imp (fun h e=>by simp only [Prod.mk.injEq] at e; omega)
    · apply (List.pairwise_lt_range (w i)).imp
      intro x y h p hp q hq e
      simp only [List.mem_map,List.mem_range] at hp hq
      obtain ⟨_,_,rfl⟩:=hp
      obtain ⟨_,_,rfl⟩:=hq
      simp only [Prod.mk.injEq] at e; omega
  · apply (List.pairwise_lt_range m).imp
    intro x y h p hp q hq e
    simp only [List.mem_flatMap,List.mem_map,List.mem_range] at hp hq
    obtain ⟨_,_,_,_,rfl⟩:=hp
    obtain ⟨_,_,_,_,rfl⟩:=hq
    simp only [Prod.mk.injEq] at e; omega

def code22 (Q : Nat) (w : Nat → Nat) (m : Nat) (x : Nat×Nat×Nat) : Nat :=
  codeL Q w x.1 x.2.1 x.2.2 (List.range m)

theorem collide22 {Q m : Nat} {w : Nat → Nat} (p : 0<Q)
    (big : Q^m < ((List.range m).map w).sum*Q) :
    ∃ x∈label Q w m, ∃ y∈label Q w m, x≠y ∧ code22 Q w m x = code22 Q w m y := by
  apply Classical.byContradiction
  intro bad
  have z:=charge (label Q w m) (List.range (Q^m)) (fun x y=>code22 Q w m x=y)
    (fun x _=>⟨code22 Q w m x,List.mem_range.mpr (by
        have:=codeL_lt (w:=w) (i:=x.1) (a:=x.2.1) (j:=x.2.2) p (List.range m)
        rwa [List.length_range] at this),rfl⟩)
    (label_pairwise.imp_of_mem (fun hx hy ne y e1 e2=>bad ⟨_,hx,_,hy,ne,e1.trans e2.symm⟩))
  rw [label_length,List.length_range] at z
  omega

-- Index form of primitivity: M ∣ c*w_k for all k with 0<c<M is impossible.
theorem prim_idx {m M c : Nat} {w : Nat → Nat} (pr : ∀ g, (∀ k<m, g∣w k) → g=1)
    (pM : 0<M) (cp : 0<c) (cm : c<M) (dv : ∀ k<m, M∣c*w k) : False := by
  let g:=Nat.gcd M c
  have gp:0<g:=Nat.gcd_pos_of_pos_left _ pM
  have dm:g∣M:=Nat.gcd_dvd_left M c
  have dc:g∣c:=Nat.gcd_dvd_right M c
  have cop:Nat.gcd (M/g) (c/g)=1:=by
    rw [Nat.gcd_div dm dc];exact Nat.div_self gp
  have f : M/g=1:=by
    apply pr
    intro k hk
    obtain ⟨t,ht⟩:=dv k hk
    have h : M/g∣(c/g)*w k:=by
      refine ⟨t,?_⟩
      apply Nat.mul_left_cancel gp
      rw [←Nat.mul_assoc,←Nat.mul_assoc,Nat.mul_div_cancel' dm,Nat.mul_div_cancel' dc,ht]
    have u:M/g∣w k*Nat.gcd (M/g) (c/g):=by
      rw [←Nat.gcd_mul_left]
      exact Nat.dvd_gcd (Nat.dvd_mul_left _ _) (by rwa [Nat.mul_comm (w k)])
    rwa [cop,Nat.mul_one] at u
  have z:=Nat.mul_div_cancel' dm
  rw [f,Nat.mul_one] at z
  have l:=Nat.le_of_dvd cp dc
  omega

theorem prim_int {m M : Nat} {w : Nat → Nat} {c : Int} (pr : ∀ g, (∀ k<m, g∣w k) → g=1)
    (pM : 0<M) (c0 : c≠0) (cm : c.natAbs<M) (dv : ∀ k<m, (M:Int)∣c*(w k:Int)) : False := by
  apply prim_idx pr pM (Int.natAbs_pos.mpr c0) cm
  intro k hk
  have t:=Int.natAbs_dvd_natAbs.mpr (dv k hk)
  rwa [Int.natAbs_mul,Int.natAbs_ofNat,Int.natAbs_ofNat] at t

theorem find22 {Q m : Nat} {w : Nat → Nat} (pQ : 3≤Q) (pos : ∀ k<m, 0<w k)
    (pr : ∀ g, (∀ k<m, g∣w k) → g=1) (big : Q^m < ((List.range m).map w).sum*Q) :
    ∃ D : Nat, 0<D ∧ ∃ b : Int, ∃ s : Nat → Int,
      (∀ k<m, Q*(b*(w k:Int)-(D:Int)*s k).natAbs ≤ D) ∧
      ∃ k<m, ∃ l<m, s k*(w l:Int) ≠ s l*(w k:Int) := by
  have p:0<Q:=by omega
  obtain ⟨⟨i,a,j⟩,hx,⟨i',a',j'⟩,hy,ne,ce⟩:=collide22 p big
  obtain ⟨hi,ha,hj⟩:=mem_label.mp hx
  obtain ⟨hi',ha',hj'⟩:=mem_label.mp hy
  dsimp only at hi ha hj hi' ha' hj'
  have pi:=pos i hi
  have pi':=pos i' hi'
  have cong:∀ k<m, (Q:Int)∣(yv w i a k-(j:Int)*(w k:Int))-(yv w i' a' k-(j':Int)*(w k:Int)) := by
    intro k hk
    exact dig_dvd p (codeL_same p (List.range m) ce k (List.mem_range.mpr hk))
  by_cases sm:i=i' ∧ a=a'
  · obtain ⟨rfl,rfl⟩:=sm
    have jj:j≠j':=by intro e;subst e;exact ne rfl
    exfalso
    apply prim_int (c:=(j':Int)-j) pr p (by omega) (by omega)
    intro k hk
    have t:=cong k hk
    rw [show yv w i a k-(j:Int)*(w k:Int)-(yv w i a k-(j':Int)*(w k:Int)) = ((j':Int)-j)*(w k:Int) by
      rw [Int.sub_mul]; omega] at t
    exact t
  -- the approximation alpha = b/D
  let D:=Q*w i*w i'
  let b:Int:=(a:Int)*(w i':Int)-(a':Int)*(w i:Int)-((j:Int)-j')*(w i:Int)*(w i':Int)
  let s:Nat → Int:=fun k=>((yv w i a k-(j:Int)*(w k:Int))-(yv w i' a' k-(j':Int)*(w k:Int)))/Q
  have hs:∀ k<m, (Q:Int)*s k = (yv w i a k-(j:Int)*(w k:Int))-(yv w i' a' k-(j':Int)*(w k:Int)) :=
    fun k hk=>Int.mul_ediv_cancel' (cong k hk)
  have iden:∀ k<m, b*(w k:Int)-(D:Int)*s k = (w i:Int)*Xv w i' a' k-(w i':Int)*Xv w i a k := by
    intro k hk
    have h:=hs k hk
    have h2:=congrArg (fun t=>(w i:Int)*(w i':Int)*t) h
    simp only [D,b,Xv,Int.ofNat_mul] at h2 ⊢
    simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul] at h2 ⊢
    simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc] at h2 ⊢
    omega
  have pD:0<D:=Nat.mul_pos (Nat.mul_pos p pi) pi'
  refine ⟨D,pD,b,s,?_,?_⟩
  · intro k hk
    rw [iden k hk]
    obtain ⟨x0,x1,_⟩:=X_bounds (w:=w) (a:=a) (k:=k) pi
    obtain ⟨y0,y1,_⟩:=X_bounds (w:=w) (a:=a') (k:=k) pi'
    have u0:=Int.mul_nonneg (Int.ofNat_nonneg (w i)) y0
    have u1:=Int.mul_le_mul_of_nonneg_left y1 (Int.ofNat_nonneg (w i))
    have v0:=Int.mul_nonneg (Int.ofNat_nonneg (w i')) x0
    have v1:=Int.mul_le_mul_of_nonneg_left x1 (Int.ofNat_nonneg (w i'))
    have hb:((w i:Int)*Xv w i' a' k-(w i':Int)*Xv w i a k).natAbs ≤ w i*w i' := by
      rw [Int.mul_comm (w i':Int) (w i:Int)] at v1
      have:((w i*w i':Nat):Int)=(w i:Int)*(w i':Int):=Int.ofNat_mul _ _
      omega
    have:=Nat.mul_le_mul_left Q hb
    simp only [D]
    rw [Nat.mul_assoc]
    exact this
  · apply Classical.byContradiction
    intro all
    have al:∀ k<m, ∀ l<m, s k*(w l:Int) = s l*(w k:Int) := by
      intro k hk l hl
      apply Classical.byContradiction
      intro t
      exact all ⟨k,hk,l,hl,t⟩
    let E:Nat → Int:=fun k=>b*(w k:Int)-(D:Int)*s k
    have prop:∀ k<m, ∀ l<m, E k*(w l:Int) = E l*(w k:Int) := by
      intro k hk l hl
      have t:=congrArg (fun x=>(D:Int)*x) (al k hk l hl)
      simp only [E,Int.mul_sub,Int.sub_mul] at t ⊢
      simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc] at t ⊢
      omega
    have Ei:E i = (w i:Int)*Xv w i' a' i := by
      simp only [E]; rw [iden i hi,X_self pi]; simp
    have Ei':E i' = -((w i':Int)*Xv w i a i') := by
      simp only [E]; rw [iden i' hi',X_self pi']; simp
    obtain ⟨y0,_,y2⟩:=X_bounds (w:=w) (a:=a') (k:=i) pi'
    obtain ⟨x0,_,x2⟩:=X_bounds (w:=w) (a:=a) (k:=i') pi
    have wi:(0:Int)<w i:=Int.ofNat_pos.mpr pi
    have wi':(0:Int)<w i':=Int.ofNat_pos.mpr pi'
    have e1:=prop i hi i' hi'
    have n1:0≤E i := by rw [Ei]; exact Int.mul_nonneg (Int.le_of_lt wi) y0
    have n2:E i'≤0 := by rw [Ei']; have:=Int.mul_nonneg (Int.le_of_lt wi') x0; omega
    have z1:E i=0 := by
      apply Classical.byContradiction
      intro t
      have q:=Int.mul_pos (show 0<E i by omega) wi'
      have r:=Int.mul_nonpos_of_nonpos_of_nonneg n2 (Int.le_of_lt wi)
      omega
    have z2:E i'=0 := by
      apply Classical.byContradiction
      intro t
      have q:=Int.mul_neg_of_neg_of_pos (show E i'<0 by omega) wi
      rw [z1,Int.zero_mul] at e1
      omega
    have allz:∀ k<m, E k=0 := by
      intro k hk
      have t:=prop k hk i hi
      rw [z1,Int.zero_mul] at t
      rcases Int.mul_eq_zero.mp t with h|h
      · exact h
      · omega
    have eqX:∀ k<m, (w i:Int)*Xv w i' a' k = (w i':Int)*Xv w i a k := by
      intro k hk
      have t:=allz k hk
      simp only [E] at t
      rw [iden k hk] at t
      omega
    have ii:i=i' := by
      rcases Nat.lt_trichotomy i i' with h|h|h
      · exfalso
        have t:=eqX i hi
        rw [X_self pi,Int.mul_zero] at t
        have:=Int.mul_pos wi (y2 h)
        omega
      · exact h
      · exfalso
        have t:=eqX i' hi'
        rw [X_self pi',Int.mul_zero] at t
        have:=Int.mul_pos wi' (x2 h)
        omega
    subst ii
    have aa:a≠a' := fun e=>sm ⟨rfl,e⟩
    apply prim_int (c:=(a:Int)-a') pr pi (by omega) (by omega)
    intro k hk
    have t:=Int.eq_of_mul_eq_mul_left (by omega) (eqX k hk)
    unfold Xv at t
    refine ⟨yv w i a k-yv w i a' k,?_⟩
    rw [Int.sub_mul,Int.mul_sub,Int.mul_comm (w i:Int) (yv w i a k),Int.mul_comm (w i:Int) (yv w i a' k)]
    omega

#print axioms GateB.X_bounds
#print axioms GateB.X_self
#print axioms GateB.codeL_lt
#print axioms GateB.codeL_same
#print axioms GateB.dig_dvd
#print axioms GateB.mem_label
#print axioms GateB.inner_len
#print axioms GateB.label_length
#print axioms GateB.label_pairwise
#print axioms GateB.collide22
#print axioms GateB.prim_idx
#print axioms GateB.prim_int
#print axioms GateB.find22
end GateB

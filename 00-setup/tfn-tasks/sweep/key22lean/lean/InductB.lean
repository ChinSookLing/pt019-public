import GateB
namespace GateB
set_option maxHeartbeats 3000000
variable {g v a d m n : Nat} {W C : List Nat}

def content : List Nat → Nat
  | [] => 0
  | x::xs => Nat.gcd x (content xs)

theorem common : g∣content W ↔ ∀ v∈W,g∣v := by
  induction W with
  | nil => simp [content,Nat.dvd_zero]
  | cons x xs ih =>
    simp only [content,List.forall_mem_cons,←ih]
    exact ⟨fun h=>⟨Nat.dvd_trans h (Nat.gcd_dvd_left _ _),Nat.dvd_trans h (Nat.gcd_dvd_right _ _)⟩,
      fun h=>Nat.dvd_gcd h.1 h.2⟩

def reduce (W : List Nat) := W.map (fun v=>v/content W)

theorem content_pos (pos : Pos W) (ne : W≠[]) : 0<content W := by
  obtain ⟨v,h⟩:=List.exists_mem_of_ne_nil _ ne
  exact Nat.pos_of_dvd_of_pos (common.mp (Nat.dvd_refl _) _ h) (pos _ h)

theorem reduced (pos : Pos W) (ne : W≠[]) :
    (reduce W).length=W.length ∧ Pos (reduce W) ∧ Primitive (reduce W) := by
  have pg:=content_pos pos ne
  refine ⟨by simp [reduce],?_,?_⟩
  · intro u hu
    obtain ⟨v,h,rfl⟩:=List.mem_map.mp hu
    have f:=Nat.mul_div_cancel' (common.mp (Nat.dvd_refl (content W)) _ h)
    exact Nat.pos_of_mul_pos_left (by rw [f];exact pos _ h : 0<content W*(v/content W))
  · intro g hg
    have t:content W*g ∣ content W:=by
      apply common.mpr
      intro v hv
      have e:=hg (v/content W) (List.mem_map.mpr ⟨v,hv,rfl⟩)
      obtain ⟨y,hy⟩:=e
      refine ⟨y,?_⟩
      rw [Nat.mul_assoc,←hy,Nat.mul_div_cancel' (common.mp (Nat.dvd_refl _) _ hv)]
    exact Nat.eq_one_of_dvd_one (Nat.dvd_of_mul_dvd_mul_left pg (by simpa using t))

theorem unscale (pos : Pos W) (ne : W≠[]) (h : Safe n (reduce W) a d) :
    Safe n W a (content W*d) := by
  obtain ⟨p,l,h⟩:=h
  have step:=Nat.mul_le_mul_right d (content_pos pos ne)
  have dn:d≤content W*d:=by simpa using step
  refine ⟨p,by omega,?_⟩
  intro v hv
  have old:=Nat.mul_le_mul_left (content W) (h (v/content W) (List.mem_map.mpr ⟨v,hv,rfl⟩))
  have eq:=Nat.mul_div_cancel' (common.mp (Nat.dvd_refl (content W)) _ hv)
  unfold fold at *
  rw [Nat.mul_left_comm (content W) n, ←Nat.mul_min_mul_left,
      Nat.mul_sub_left_distrib,←Nat.mul_mod_mul_left,
      Nat.mul_left_comm (content W) a,eq] at old
  exact old

-- Index all assertions by row count m. The threshold remains 1/(m+1).
def AllRows (m : Nat) := ∀ W : List Nat,W.length=m → Pos W → Hit (m+1) W
def Small (m : Nat) := ∀ W : List Nat,W.length=m → Pos W → Primitive W →
    Cap ((half m)^(m-1)) W → Hit (m+1) W

theorem extend (pm : 0<m) (child : AllRows (m-1)) (box : Small m) : AllRows m := by
  intro W len pos
  have ne:W≠[]:=by intro e;rw [e,List.length_nil] at len;omega
  obtain ⟨rl,rp,pr⟩:=reduced pos ne
  suffices r:Hit (m+1) (reduce W) by
    obtain ⟨a,d,t⟩:=r
    exact ⟨a,_,unscale pos ne t⟩
  rcases small_gate pm (rl.trans len) rp pr with cap|⟨M,hM,C,cnt,cp,S,run⟩
  · exact box _ (rl.trans len) rp pr cap
  · have h:Hit m C:=by
      have y:=child C (by omega) cp
      rwa [Nat.sub_add_cancel pm] at y
    obtain ⟨a,d,t⟩:=h
    exact ⟨_,_,(run a d t).1⟩

theorem empty : AllRows 0 := by
  intro W l _
  have h:W=[]:=by simpa using l
  subst W
  exact ⟨1,2,by decide,by decide,by simp⟩

theorem via_boxes (m : Nat) (boxes : ∀ j,0<j → j≤m → Small j) : AllRows m := by
  induction m with
  | zero => exact empty
  | succ k ih =>
    exact extend (by omega) (ih (fun j p h=>boxes j p (by omega)))
      (boxes _ (by omega) (by omega))

theorem all_iff_small : (∀ m,0<m → AllRows m) ↔ (∀ m,0<m → Small m) := by
  exact ⟨fun all m pm W len pos _ _=>all m pm W len pos,
    fun box m _=>via_boxes m (fun j p _=>box j p)⟩

-- In particular, the primitive reduction of a least-row counterexample
-- has bounded height. This direction uses no assumption on the boxes.
theorem minimal_height (pm : 0<m) (child : AllRows (m-1))
    (len : W.length=m) (pos : Pos W) (fail : ¬Hit (m+1) W) :
    Cap ((half m)^(m-1)) (reduce W) := by
  have ne:W≠[]:=by intro e;rw [e,List.length_nil] at len;omega
  obtain ⟨rl,rp,pr⟩:=reduced pos ne
  rcases small_gate pm (rl.trans len) rp pr with cap|⟨M,hM,C,cnt,cp,S,run⟩
  · exact cap
  · have y:=child C (by omega) cp
    rw [Nat.sub_add_cancel pm] at y
    obtain ⟨a,d,t⟩:=y
    exact False.elim (fail ⟨_,_,unscale pos ne (run a d t).1⟩)

#print axioms GateB.common
#print axioms GateB.content_pos
#print axioms GateB.reduced
#print axioms GateB.unscale
#print axioms GateB.extend
#print axioms GateB.empty
#print axioms GateB.via_boxes
#print axioms GateB.all_iff_small
#print axioms GateB.minimal_height
end GateB

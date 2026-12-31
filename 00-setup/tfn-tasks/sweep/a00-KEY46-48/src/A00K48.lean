import Std

namespace A00K48

/-- All phase distances are in integer ticks of a common period D. -/
def Band (D R w x : Int) : Prop :=
  ∃ j : Int, R ≤ w*x-j*D ∧ w*x-j*D ≤ D-R
def Core (D R x : Int) (F : List Int) : Prop :=
  ∀ w ∈ F, Band D R w x
def Period (D P : Int) (F : List Int) : Prop :=
  ∀ w ∈ F, ∃ j : Int, w*P=j*D
def Bound (M : Int) (F : List Int) : Prop :=
  ∀ w ∈ F, 0 ≤ w ∧ w ≤ M
def Accepted (N D t : Int) (F : List Int) : Prop :=
  0 < t ∧ t < D ∧ ∀ w ∈ F,
    D ≤ N*((w*t)%D) ∧ D ≤ N*(D-(w*t)%D)

theorem move {D R S w M r x u : Int} (b : Band D S w x)
    (hw : 0 ≤ w) (hm : w ≤ M) (hr : 0 ≤ r)
    (h : -r ≤ u ∧ u ≤ r) (pay : R+M*r ≤ S) : Band D R w (x+u) := by
  obtain ⟨k,l,p⟩ := b
  refine ⟨k,?_⟩
  have a := Int.mul_le_mul_of_nonneg_left h.1 hw
  have c := Int.mul_le_mul_of_nonneg_left h.2 hw
  have m := Int.mul_le_mul_of_nonneg_right hm hr
  rw [Int.mul_neg] at a
  rw [Int.mul_add]
  omega

theorem translate {D R w x P j : Int} (b : Band D R w x)
    (p : w*P=j*D) (m : Int) : Band D R w (x+m*P) := by
  obtain ⟨k,l,u⟩ := b
  refine ⟨k+m*j,?_⟩
  rw [Int.mul_add,Int.add_mul,Int.mul_left_comm w m P,p,Int.mul_assoc m j D]
  omega

theorem adjust {D R S M r x u P : Int} {F : List Int} (m : Int)
    (s : Core D S x F) (bd : Bound M F) (per : Period D P F)
    (hr : 0 ≤ r) (h : -r ≤ u ∧ u ≤ r) (pay : R+M*r ≤ S) :
    Core D R (x+m*P+u) F := by
  intro w hw
  obtain ⟨j,e⟩ := per w hw
  exact move (translate (s w hw) e m) (bd w hw).1 (bd w hw).2 hr h pay

theorem nearest (z L : Int) (p : 0 < L) :
    ∃ m, -L ≤ 2*(z-m*L) ∧ 2*(z-m*L) ≤ L := by
  have a := Int.emod_add_ediv z L
  have b := Int.emod_nonneg z (Int.ne_of_gt p)
  have c := Int.emod_lt_of_pos z p
  rw [Int.mul_comm L] at a
  by_cases small : 2*(z%L) ≤ L
  · exact ⟨z/L,by omega⟩
  · refine ⟨z/L+1,?_⟩
    rw [Int.add_mul,Int.one_mul]
    omega

theorem split_gap {a b z : Int} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : -(a+b) ≤ z ∧ z ≤ a+b) :
    ∃ u v, (-a ≤ u ∧ u ≤ a) ∧ (-b ≤ v ∧ v ≤ b) ∧ u-v=z := by
  exact ⟨max (-a) (z-b),max (-a) (z-b)-z,by omega⟩

theorem residue {w D x R : Int} (r : 0 < R) (h : Band D R w x) :
    R ≤ (w*(x%D))%D ∧ (w*(x%D))%D ≤ D-R := by
  obtain ⟨k,l,u⟩ := h
  have p := Int.emod_eq_of_lt (show 0 ≤ w*x-k*D by omega)
    (show w*x-k*D < D by omega)
  rw [Int.sub_emod,Int.mul_emod_left,Int.sub_zero,Int.emod_emod] at p
  have q : (w*(x%D))%D = (w*x)%D := by
    rw [Int.emod_def x D,Int.mul_sub,Int.sub_emod,← Int.mul_assoc,
        Int.mul_comm w D,Int.mul_assoc,Int.mul_emod_right,Int.sub_zero,Int.emod_emod]
  rw [q,p]
  exact ⟨l,u⟩

theorem certify {D N R x : Int} {F : List Int} (ne : F ≠ [])
    (hd : 0 < D) (hn : 0 < N) (hr : 0 < R) (goal : D ≤ N*R)
    (g : Core D R x F) : Accepted N D (x%D) F := by
  have pos : 0 < x%D := by
    have h := Int.emod_nonneg x (Int.ne_of_gt hd)
    cases F with
    | nil => contradiction
    | cons v vs =>
      have p := (residue hr (g v (by simp))).1
      by_cases e : x%D = 0
      · rw [e,Int.mul_zero,Int.zero_emod] at p; omega
      · omega
  refine ⟨pos,Int.emod_lt_of_pos x hd,?_⟩
  intro w hw
  have z := residue hr (g w hw)
  exact ⟨Int.le_trans goal (Int.mul_le_mul_of_nonneg_left z.1 (by omega)),
    Int.le_trans goal (Int.mul_le_mul_of_nonneg_left (by omega) (by omega))⟩

def Fold (L x : Int) : Int := min (x%L) (L-x%L)
def Orient (x u : Int) := u=x ∨ u= -x

theorem foldedBounds {L : Int} (hl : 0 < L) (x : Int) :
    0 ≤ Fold L x ∧ 2*Fold L x ≤ L := by
  have a := Int.emod_nonneg x (Int.ne_of_gt hl)
  have b := Int.emod_lt_of_pos x hl
  unfold Fold;omega

theorem representative (L x : Int) :
    ∃ u k : Int, Orient x u ∧ u-k*L=Fold L x := by
  have e := Int.emod_add_ediv x L
  rw [Int.mul_comm L] at e
  by_cases h : x%L ≤ L-x%L
  · refine ⟨x,x/L,Or.inl rfl,?_⟩
    unfold Fold;omega
  · refine ⟨-x,-(x/L)-1,Or.inr rfl,?_⟩
    rw [Int.sub_mul,Int.neg_mul,Int.one_mul]
    unfold Fold;omega

theorem signed_rep {x u L : Int} (ori : Orient x u) :
    ∃ k : Int, u-k*L=Fold L x ∨ u-k*L= -Fold L x := by
  obtain ⟨v,k,h,e⟩ := representative L x
  have z : u=v ∨ u= -v := by unfold Orient at *;omega
  rcases z with h|h
  · exact ⟨k,Or.inl (by rw [h,e])⟩
  · refine ⟨-k,Or.inr ?_⟩
    rw [Int.neg_mul];omega

def Near (a b x y : Int) := -(a+b) ≤ x-y ∧ x-y ≤ a+b

def Meet (P Q a b x y : Int) :=
  ∃ u v k r s : Int, Orient x u ∧ Orient y v ∧
    (-a ≤ r ∧ r ≤ a) ∧ (-b ≤ s ∧ s ≤ b) ∧ u+k*P+r=v+k*Q+s

theorem shortest {L b x y z p q : Int} (hl : 0 < L)
    (a : 0 ≤ x ∧ 2*x ≤ L) (c : 0 ≤ y ∧ 2*y ≤ L)
    (s : p=x ∨ p= -x) (t : q=y ∨ q= -y)
    (h : -b ≤ p-q+z*L ∧ p-q+z*L ≤ b) :
    -b ≤ x-y ∧ x-y ≤ b := by
  by_cases r : z=0
  · rw [r,Int.zero_mul] at h;omega
  by_cases m : z>0
  · have u := Int.mul_le_mul_of_nonneg_right (show 1 ≤ z by omega) (Int.le_of_lt hl)
    rw [Int.one_mul] at u
    omega
  · have u := Int.mul_le_mul_of_nonneg_right (show z ≤ -1 by omega) (Int.le_of_lt hl)
    rw [Int.neg_mul,Int.one_mul] at u
    omega

theorem meet_iff {P Q a b x y : Int} (hl : 0 < P-Q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Meet P Q a b x y ↔ Near a b (Fold (P-Q) x) (Fold (P-Q) y) := by
  constructor
  · rintro ⟨u,v,k,r,s,h,g,i,j,e⟩
    obtain ⟨p,l⟩ := signed_rep (L:=P-Q) h
    obtain ⟨q,m⟩ := signed_rep (L:=P-Q) g
    apply shortest (z:=p-q+k) hl (foldedBounds hl x) (foldedBounds hl y) l m
    rw [Int.add_mul,Int.sub_mul,Int.mul_sub k]
    omega
  · intro h
    obtain ⟨u,p,ou,l⟩ := representative (P-Q) x
    obtain ⟨v,q,ov,m⟩ := representative (P-Q) y
    unfold Near at h
    obtain ⟨r,s,i,j,e⟩ := split_gap (z:=Fold (P-Q) y-Fold (P-Q) x) ha hb (by omega)
    refine ⟨u,v,q-p,r,s,ou,ov,i,j,?_⟩
    rw [Int.mul_sub] at l m
    rw [Int.sub_mul,Int.sub_mul]
    omega

theorem reflect {D R x u : Int} {F : List Int} (p : Orient x u)
    (h : Core D R x F) : Core D R u F := by
  rcases p with p|p
  · subst u; exact h
  · subst u
    intro w hw
    obtain ⟨j,r⟩ := h w hw
    refine ⟨-j-1,?_⟩
    rw [Int.mul_neg,Int.sub_mul,Int.neg_mul,Int.one_mul]
    omega

theorem phase_exit {N D R S T M H a b P Q x y : Int} {F G : List Int}
    (ne : F++G ≠ []) (hd : 0<D) (hn : 0<N) (hr : 0<R) (pay : D≤N*R)
    (sx : Core D S x F) (sy : Core D T y G)
    (mf : Bound M F) (mg : Bound H G)
    (pf : Period D P F) (pg : Period D Q G)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (pa : R+M*a ≤ S) (pb : R+H*b ≤ T)
    (hl : 0<P-Q) (near : Near a b (Fold (P-Q) x) (Fold (P-Q) y)) :
    ∃ t, Accepted N D t (F++G) := by
  obtain ⟨u,v,k,r,s,ou,ov,i,j,e⟩ := (meet_iff hl ha hb).mpr near
  refine ⟨_,certify (x:=u+k*P+r) ne hd hn hr pay ?_⟩
  intro w hw
  rcases List.mem_append.mp hw with f|g
  · exact adjust k (reflect ou sx) mf pf ha i pa w f
  · rw [e]; exact adjust k (reflect ov sy) mg pg hb j pb w g

theorem uniform_gate {L a b : Int} (x y : Int) (hl : 0<L)
    (threshold : L ≤ 2*(a+b)) : Near a b (Fold L x) (Fold L y) := by
  have r := foldedBounds hl x
  have s := foldedBounds hl y
  unfold Near;omega

theorem sign_priority {L a b x y : Int}
    (h : Near a b (Fold L x) (Fold L y))
    (fail : ¬(L ≤ 2*(a+b))) : 2*(Fold L x-Fold L y) < L ∧
    -L < 2*(Fold L x-Fold L y) := by
  unfold Near at h;omega


/-- The complete guaranteed shift can be enlarged when the rows have
different reserves. No common stronger margin is required here. -/
theorem per_row {F : List Int} {D R r x u : Int}
    (h : ∀ w ∈ F, 0 ≤ w ∧ Band D (R+w*r) w x)
    (hr : 0 ≤ r) (step : -r ≤ u ∧ u ≤ r) : Core D R (x+u) F := by
  intro w hw
  exact move (h w hw).2 (h w hw).1 (Int.le_refl w) hr step (Int.le_refl _)

theorem slow_strict {D R S w M r x u : Int} (b : Band D S w x)
    (hw : 0 ≤ w) (hm : w < M) (hr : 0 ≤ r)
    (h : -r ≤ u ∧ u ≤ r) (pay : R+M*r ≤ S) (hs : R < S) :
    Band D (R+1) w (x+u) := by
  refine move b hw (Int.le_refl w) hr h ?_
  by_cases z : r = 0
  · rw [z,Int.mul_zero];omega
  · have a := Int.mul_lt_mul_of_pos_right hm (show 0<r by omega)
    omega

/-- A single extra tick is valid both for the ordinary and the exceptional row. -/
theorem family_child {p w : Int} (hp : 7 ≤ p)
    (hw : (2 ≤ w ∧ w ≤ p) ∨ w=2*p-2) :
    Band ((p+1)*(p*p)) ((p+1)*p) w (p*p-1) ∧
    Band ((p+1)*(p*p)) (p*p+w) w (p*p-1) := by
  have a := Int.mul_le_mul_of_nonneg_right hp (show 0 ≤ p by omega)
  have b := Int.mul_le_mul_of_nonneg_right hp (show 0 ≤ p*p by omega)
  rcases hw with ⟨l,u⟩ | e
  · have c := Int.mul_le_mul_of_nonneg_right l (show 0 ≤ p*p-1 by omega)
    have d := Int.mul_le_mul_of_nonneg_right u (show 0 ≤ p*p-1 by omega)
    refine ⟨⟨0,?_⟩,⟨0,?_⟩⟩ <;>
      simp only [Int.zero_mul,Int.add_mul,Int.one_mul,Int.mul_sub,Int.mul_one] at * <;>
      omega
  · subst w
    refine ⟨⟨1,?_⟩,⟨1,?_⟩⟩ <;>
      simp only [Int.sub_mul,Int.add_mul,Int.one_mul,Int.mul_sub,Int.mul_one,Int.mul_assoc] <;>
      omega

theorem family_shift {p : Int} {F : List Int} (hp : 7 ≤ p)
    (hf : ∀ w ∈ F, (2 ≤ w ∧ w ≤ p) ∨ w=2*p-2) :
    Core ((p+1)*(p*p)) ((p+1)*p) (p*p-1) F ∧
    Accepted (p+1) ((p+1)*(p*p)) ((p*p)%((p+1)*(p*p))) (1::F) := by
  have a := Int.mul_le_mul_of_nonneg_right hp (show 0 ≤ p by omega)
  have b := Int.mul_le_mul_of_nonneg_right hp (show 0 ≤ p*p by omega)
  have c : 2*(p*p) ≤ (p+1)*(p*p) := by rw [Int.add_mul,Int.one_mul];omega
  refine ⟨fun w hw => (family_child hp (hf w hw)).1,
    certify (by simp) (by omega) (by omega) (by omega) (Int.le_refl _) ?_⟩
  have t : Core ((p+1)*(p*p)) (p*p) (p*p-1+1) F := by
    apply per_row (r:=1) _ (by omega) (by omega)
    intro w hw
    rw [Int.mul_one]
    exact ⟨by have e := hf w hw;omega,(family_child hp (hf w hw)).2⟩
  rw [Int.sub_add_cancel] at t
  intro w hw
  rcases List.mem_cons.mp hw with h|h
  · subst w; exact ⟨0,by rw [Int.one_mul,Int.zero_mul];omega⟩
  · exact t w h

theorem size_subset {A B : List Int} (nd : A.Nodup) (sub : A ⊆ B) :
    A.length ≤ B.length := by
  induction A generalizing B with
  | nil => simp
  | cons b A ih =>
    obtain ⟨ne,tail⟩ := List.nodup_cons.mp nd
    have mem : b ∈ B := sub (by simp)
    have s : A ⊆ B.erase b := by
      intro v hv
      have diff : v ≠ b := by intro e; subst v; exact ne hv
      exact (List.mem_erase_of_ne diff).mpr (sub (List.mem_cons_of_mem _ hv))
    have h := ih tail s
    rw [List.length_erase_of_mem mem] at h
    have p := List.length_pos_of_mem mem
    rw [List.length_cons]
    omega

def Away (D H z : Int) := ∀ k : Int, z-k*D ≤ -H ∨ H ≤ z-k*D
def Prefix (m D H t : Int) := ∀ v : Int, 1 ≤ v → v < m → Away D H (v*t)

theorem box_cover {m : Int} (hm : 1 ≤ m) (f : Int → Int)
    (ran : ∀ i : Int, 0 ≤ f i ∧ f i < m)
    (inj : ∀ i j : Int, 0 ≤ i → i < j → j < m → f i ≠ f j)
    {q : Int} (hq : 0 ≤ q ∧ q < m) :
    ∃ i : Int, 0 ≤ i ∧ i < m ∧ f i = q := by
  let S := List.range m.toNat
  let g := fun i : Nat => f (i : Int)
  have nd : (S.map g).Nodup := by
    apply List.pairwise_map.mpr
    apply List.Pairwise.imp_of_mem _ (List.pairwise_lt_range m.toNat)
    intro i j _ hj hij
    have := List.mem_range.mp hj
    exact inj i j (by omega) (by omega) (by omega)
  have mem : q ∈ S.map g := by
    apply Classical.byContradiction
    intro missing
    have sub : S.map g ⊆ (S.map (fun i : Nat => (i:Int))).erase q := by
      intro a ha
      have h : a≠q := fun e => missing (e ▸ ha)
      apply (List.mem_erase_of_ne h).mpr
      obtain ⟨i,_,rfl⟩ := List.mem_map.mp ha
      have u := ran i
      unfold g
      exact List.mem_map.mpr ⟨(f i).toNat,List.mem_range.mpr (by omega),by omega⟩
    have qm : q ∈ (S.map (fun i : Nat => (i:Int))) :=
      List.mem_map.mpr ⟨q.toNat,List.mem_range.mpr (by omega),by omega⟩
    have z := size_subset nd sub
    rw [List.length_erase_of_mem qm,List.length_map,List.length_map] at z
    unfold S at z
    rw [List.length_range] at z
    omega
  obtain ⟨j,h,e⟩ := List.mem_map.mp mem
  have := List.mem_range.mp h
  exact ⟨j,by omega,by omega,e⟩

def cell (D H x : Int) := (x%D)/H
theorem cell_range {D H m : Int} (hm : 1 ≤ m) (hh : 0<H) (e : D=m*H)
    (x : Int) : 0 ≤ cell D H x ∧ cell D H x < m := by
  have hd : 0<D := by rw [e];exact Int.mul_pos (by omega) hh
  unfold cell
  exact ⟨Int.ediv_nonneg (Int.emod_nonneg _ (Int.ne_of_gt hd)) (by omega),
    (Int.ediv_lt_iff_lt_mul hh).mpr (by rw [←e]; exact Int.emod_lt_of_pos _ hd)⟩

theorem distinct_cells {D H t i j : Int} (hh : 0<H) (a : Away D H ((j-i)*t)) :
    cell D H (i*t) ≠ cell D H (j*t) := by
  intro e
  unfold cell at e
  have f (x : Int) : x/H*H ≤ x ∧ x < x/H*H+H := by
    have l := Int.emod_nonneg x (Int.ne_of_gt hh)
    have u := Int.emod_lt_of_pos x hh
    have h := Int.emod_add_ediv x H
    rw [Int.mul_comm H] at h
    omega
  have b := f (i*t%D)
  have c := f (j*t%D)
  rw [e] at b
  have p := a (j*t/D-i*t/D)
  rw [Int.sub_mul,Int.sub_mul,Int.mul_comm (j*t/D),Int.mul_comm (i*t/D)] at p
  have r := Int.emod_add_ediv (j*t) D
  have s := Int.emod_add_ediv (i*t) D
  omega

theorem prefix_hits {D H m t : Int} (hm : 1 ≤ m) (hh : 0<H) (e : D=m*H)
    (a : Prefix m D H t) {q : Int} (hq : 0 ≤ q ∧ q<m) :
    ∃ i : Int, 0 ≤ i ∧ i<m ∧ cell D H (i*t)=q := by
  apply box_cover hm (fun i => cell D H (i*t)) (fun i => cell_range hm hh e _) _ hq
  intro i j hi hij hj
  exact distinct_cells hh (a (j-i) (by omega) (by omega))

theorem last_box {D H m t : Int} (hm : 1 ≤ m) (hh : 0<H) (e : D=m*H)
    (a : Prefix m D H t) : m*t%D < H := by
  obtain ⟨i,lo,hi,f⟩ := prefix_hits hm hh e a (cell_range hm hh e (m*t))
  have z : i=0 := by
    by_cases u : i=0
    · exact u
    · exact False.elim (distinct_cells hh (a (m-i) (by omega) (by omega)) f)
  unfold cell at f
  rw [z,Int.zero_mul,Int.zero_emod,Int.zero_ediv] at f
  have p := (Int.ediv_lt_iff_lt_mul hh).mp (show (m*t%D)/H < 1 by omega)
  rw [Int.one_mul] at p; exact p

theorem standard {D H m t : Int} (hm : 2 ≤ m) (hh : 0<H) (e : D=m*H)
    (a : Prefix m D H t) : m*t%D=0 := by
  have neg : Prefix m D H (-t) := by
    intro v l u k
    have z := a v l u (-k)
    rw [Int.neg_mul] at z
    rw [Int.mul_neg];omega
  have b := last_box (by omega) hh e a
  have c := last_box (by omega) hh e neg
  rw [Int.mul_neg] at c
  have g := Int.mul_le_mul_of_nonneg_right hm (show 0≤H by omega)
  have d := Int.emod_nonneg (m*t) (show D≠0 by omega)
  by_cases h : m*t%D=0
  · exact h
  · rw [Int.neg_emod,Int.sub_emod,Int.emod_self,Int.zero_sub] at c
    have l : (- (m*t%D))%D=(D-m*t%D) := by
      have u := Int.emod_eq_of_lt (show 0≤D-m*t%D by omega) (show D-m*t%D<D by omega)
      rw [Int.sub_emod,Int.emod_self,Int.zero_sub,Int.emod_emod] at u
      exact u
    omega


theorem balance {m D t a z : Int} (e : m*t-a*D=z) (v k : Int) :
    m*(v*t-k*D)=(v*a-k*m)*D+v*z := by
  have h : m*t=a*D+z := by omega
  rw [Int.mul_sub,Int.mul_left_comm m v t,h,Int.mul_add,Int.sub_mul,
      Int.mul_assoc v a,Int.mul_assoc k m,Int.mul_left_comm m k D]
  omega

theorem invertible {m D H t a z : Int} (hm : 6 ≤ m) (hh : 0<H)
    (e : m*t-a*D=z) (lo : 0≤z) (hi : z<H)
    (s : Prefix m D H t) : Prefix m m 1 a := by
  intro v l u k
  by_cases ok : v*a-k*m=0
  · have p := balance e v k
    rw [ok,Int.zero_mul,Int.zero_add] at p
    have b := Int.mul_le_mul_of_nonneg_right (show v ≤ m by omega) lo
    have c := Int.mul_lt_mul_of_pos_left hi (show 0 < m by omega)
    have d := Int.mul_nonneg (show 0 ≤ v by omega) lo
    have f := Int.mul_pos (show 0 < m by omega) hh
    rcases s v l u k with x|x
    · have y := Int.mul_le_mul_of_nonneg_left x (show 0 ≤ m by omega)
      rw [Int.mul_neg] at y
      omega
    · have y := Int.mul_le_mul_of_nonneg_left x (show 0 ≤ m by omega)
      omega
  · omega

theorem inverse_bound {m D H t a z v k : Int} (hm : 6 ≤ m) (hh : 0<H)
    (scale : D=(m+2)*H) (e : m*t-a*D=z) (hi : z<H) (z2 : H≤2*z)
    (hv : 1≤v ∧ v≤m+1) (iv : v*a-k*m= -1) (s : Away D H (v*t)) :
    v≤4 := by
  have p := balance e v k
  rw [iv,Int.neg_mul,Int.one_mul] at p
  have b := Int.mul_le_mul_of_nonneg_right hv.2 (show 0 ≤ z by omega)
  have c := Int.mul_lt_mul_of_pos_left hi (show 0<m+1 by omega)
  rw [Int.add_mul,Int.one_mul,Int.add_mul,Int.one_mul] at c
  rw [Int.add_mul,Int.one_mul] at b
  rw [Int.add_mul] at scale
  have g := Int.mul_pos (show 0<m by omega) hh
  rcases s k with x|x
  · have y := Int.mul_le_mul_of_nonneg_left x (show 0 ≤ m by omega)
    rw [Int.mul_neg] at y
    by_cases f : v≤4
    · exact f
    · have j := Int.mul_le_mul_of_nonneg_right (show 5≤v by omega) (show 0≤z by omega)
      omega
  · have y := Int.mul_le_mul_of_nonneg_left x (show 0 ≤ m by omega)
    omega

theorem no_small_residue {m D H t a : Int} (hm : 6 ≤ m) (div : m%6=0)
    (hh : 0<H) (scale : D=(m+2)*H) (s : Prefix m D H t)
    (top : Away D H ((m+1)*t)) (dbl : Away D H ((2*m)*t))
    (lo : 0 ≤ m*t-a*D) (hi : m*t-a*D<H) : False := by
  have z2 := dbl (2*a)
  rw [Int.mul_assoc,Int.mul_assoc] at z2
  have e : m*t-a*D=m*t-a*D := rfl
  obtain ⟨v,l,u,c⟩ := prefix_hits (by omega) (by omega) (Int.mul_one m).symm
    (invertible hm hh e lo hi s) (q:=m-1) (by omega)
  unfold cell at c
  rw [Int.ediv_one] at c
  let k := v*a/m+1
  have iv : v*a-k*m= -1 := by
    have j := Int.emod_add_ediv (v*a) m
    rw [Int.mul_comm m] at j
    unfold k
    rw [Int.add_mul,Int.one_mul];omega
  have pos : 1≤v := by
    by_cases h : v=0
    · rw [h,Int.zero_mul,Int.zero_emod] at c
      omega
    · omega
  have r := inverse_bound hm hh scale e hi (by omega) ⟨pos,by omega⟩ iv (s v pos u)
  have six : k*m=6*(k*(m/6)) := by
    have b := Int.emod_add_ediv m 6
    have j : m=6*(m/6) := by omega
    calc
      k*m = k*(6*(m/6)) := congrArg (k*·) j
      _ = _ := Int.mul_left_comm k 6 _
  have one : v=1 := by
    have f : v=1 ∨ v=2 ∨ v=3 ∨ v=4 := by omega
    rcases f with h|h|h|h <;> rw [h] at iv <;> omega
  rw [one,Int.one_mul] at iv
  have iv' : (m+1)*a-(k+a)*m= -1 := by
    rw [Int.add_mul,Int.add_mul,Int.one_mul,Int.mul_comm m a];omega
  have := inverse_bound hm hh scale e hi (by omega) ⟨by omega,by omega⟩ iv' top
  omega

theorem away_neg {D H z : Int} (a : Away D H z) : Away D H (-z) := by
  intro k
  have e := a (-k)
  rw [Int.neg_mul] at e;omega

theorem fill_missing {m D H t : Int} (hm : 6 ≤ m) (div : m%6=0)
    (hh : 0<H) (scale : D=(m+2)*H) (s : Prefix m D H t)
    (top : Away D H ((m+1)*t)) (dbl : Away D H ((2*m)*t)) :
    Prefix (m+2) D H t := by
  have middle : Away D H (m*t) := by
    intro a
    by_cases bad : -H<m*t-a*D ∧ m*t-a*D<H
    · by_cases pos : 0≤m*t-a*D
      · exact False.elim (no_small_residue hm div hh scale s top dbl pos bad.2)
      · have s' : Prefix m D H (-t) := by
          intro v l u
          rw [Int.mul_neg]; exact away_neg (s v l u)
        have f := away_neg top
        have g := away_neg dbl
        rw [←Int.mul_neg] at f g
        apply False.elim
        apply no_small_residue (a:= -a) hm div hh scale s' f g <;>
          rw [Int.mul_neg,Int.neg_mul] <;> omega
    · omega
  intro v l u
  by_cases x : v<m
  · exact s v l x
  · have r : v=m ∨ v=m+1 := by omega
    rcases r with h|h
    · rw [h]; exact middle
    · rw [h]; exact top


theorem family_grid {m D H t : Int} (hm : 6 ≤ m) (div : m%6=0)
    (hh : 0<H) (scale : D=(m+2)*H) (s : Prefix m D H t)
    (top : Away D H ((m+1)*t)) (dbl : Away D H ((2*m)*t)) :
    (m+2)*t%D=0 :=
  standard (by omega) hh scale (fill_missing hm div hh scale s top dbl)

theorem reduced_grid {N D H t : Int} (hn : 2≤N) (hh : 0<H) (scale : D=N*H)
    (s : Prefix N D H t) : ∃ a, t=a*H ∧ Prefix N N 1 a := by
  have h := Int.mul_ediv_cancel_of_emod_eq_zero (standard hn hh scale s)
  let a := N*t/D
  have g : t=a*H := by
    apply Int.eq_of_mul_eq_mul_left (show N≠0 by omega)
    rw [Int.mul_left_comm N a H,←scale,Int.mul_comm a]
    exact h.symm
  refine ⟨a,g,?_⟩
  intro v l r k
  by_cases b : v*a-k*N=0
  · have y := s v l r k
    rw [g,scale,← Int.mul_assoc,← Int.mul_assoc,← Int.sub_mul,b,Int.zero_mul] at y
    omega
  · omega

/-- The two unit contacts avoid both the omitted row and the fastest row. -/
def Row (m v : Int) := (1≤v ∧ v<m) ∨ v=m+1 ∨ v=2*m
def Tied (D H t v : Int) := ∃ k, v*t-k*D=H ∨ v*t-k*D= -H

theorem contacts {m D H t : Int} (hm : 6 ≤ m) (div : m%6=0)
    (hh : 0<H) (scale : D=(m+2)*H) (s : Prefix m D H t)
    (top : Away D H ((m+1)*t)) (dbl : Away D H ((2*m)*t)) :
    ∃ v w, Row m v ∧ Row m w ∧ v≠w ∧ v<2*m ∧ w<2*m ∧
      Tied D H t v ∧ Tied D H t w := by
  obtain ⟨a,g,pre⟩ := reduced_grid (by omega) hh scale (fill_missing hm div hh scale s top dbl)
  obtain ⟨v,l,u,c⟩ := prefix_hits (by omega) (by omega) (Int.mul_one _).symm pre
    (q:=1) (by omega)
  unfold cell at c
  rw [Int.ediv_one] at c
  let k := v*a/(m+2)
  have b : v*a-k*(m+2)=1 := by
    have y := Int.emod_add_ediv (v*a) (m+2)
    rw [Int.mul_comm (m+2)] at y
    unfold k;omega
  have iv : v≠0 := by
    intro h;rw [h,Int.zero_mul,Int.zero_emod] at c;omega
  have e : m+2=2*((m+2)/2) := by omega
  have f : k*(m+2)=2*(k*((m+2)/2)) := by
    conv => lhs;arg 2;rw [e]
    exact Int.mul_left_comm k 2 _
  have ne : v≠m := by
    intro r
    have j : v=2*(v/2) := by omega
    have h : v*a=2*(v/2*a) := by
      conv => lhs;arg 1;rw [j]
      rw [Int.mul_assoc]
    omega
  have nw : m+2-v≠m := by
    intro r
    have j : v=2 := by omega
    rw [j] at b;omega
  have diff : v≠m+2-v := by
    intro j
    have h : 2*(v*a)=(m+2)*a := by rw [←Int.mul_assoc,show 2*v=m+2 by omega]
    have z : (a-2*k)*(m+2)=2 := by
      rw [Int.sub_mul,Int.mul_assoc 2 k, Int.mul_comm a (m+2)];omega
    by_cases y : a-2*k≤0
    · have i := Int.mul_le_mul_of_nonneg_right y (show 0≤m+2 by omega)
      rw [Int.zero_mul] at i;omega
    · have i := Int.mul_le_mul_of_nonneg_right (show 1≤a-2*k by omega) (show 0≤m+2 by omega)
      rw [Int.one_mul] at i;omega
  have left : v*t-k*D=H := by
    rw [g,scale,←Int.mul_assoc,←Int.mul_assoc,←Int.sub_mul,b,Int.one_mul]
  have right : (m+2-v)*t-(a-k)*D= -H := by
    have r : (m+2)*t=a*D := by rw [g,Int.mul_left_comm (m+2) a H,←scale]
    rw [Int.sub_mul,Int.sub_mul,r];omega
  exact ⟨v,m+2-v,by unfold Row;omega,by unfold Row;omega,diff,by omega,by omega,
    ⟨k,Or.inl left⟩,⟨a-k,Or.inr right⟩⟩

theorem tied_cannot_improve {D H v t : Int}
    (hd : 0<D) (hh : 0<H) (tie : Tied D H t v) :
    ¬ Band D (H+1) v t := by
  rintro ⟨k,l,r⟩
  obtain ⟨j,p⟩ := tie
  by_cases z : j ≤ k
  · have := Int.mul_le_mul_of_nonneg_right z (Int.le_of_lt hd)
    omega
  · have b := Int.mul_le_mul_of_nonneg_right (show k+1≤j by omega) (Int.le_of_lt hd)
    rw [Int.add_mul,Int.one_mul] at b
    omega

/-- A group with a strictly higher child target, followed by a shift
certified solely by its maximum speed. -/
def Flat (D H t M v : Int) : Prop :=
  ∃ S r x u, H<S ∧ 0≤v ∧ v≤M ∧ 0≤r ∧ -r≤u ∧ u≤r ∧ H+M*r≤S ∧
    Band D S v x ∧ t=x+u

theorem band_away {D H v t : Int} (hd : 0<D) (b : Band D H v t) : Away D H (v*t) := by
  obtain ⟨k,l,r⟩ := b
  intro j
  by_cases e : j≤k
  · have := Int.mul_le_mul_of_nonneg_right e (Int.le_of_lt hd)
    omega
  · have f := Int.mul_le_mul_of_nonneg_right (show k+1≤j by omega) (Int.le_of_lt hd)
    rw [Int.add_mul,Int.one_mul] at f
    omega

theorem flat_band {D H v t M : Int} (b : Flat D H t M v) : Band D H v t := by
  obtain ⟨S,r,x,u,_,l,h,f,a,c,s,y,e⟩ := b
  rw [e];exact move y l h f ⟨a,c⟩ s

theorem flat_max {D H v t M : Int} (hd : 0<D) (hh : 0<H)
    (tie : Tied D H t v) (b : Flat D H t M v) : v=M := by
  obtain ⟨S,r,x,u,p,l,h,f,a,c,s,y,e⟩ := b
  by_cases z : v=M
  · exact z
  · have t' := tied_cannot_improve hd hh tie
    rw [e] at t'
    exact False.elim (t' (slow_strict y l (by omega) f ⟨a,c⟩ s p))

/-- No split works even if the two groups get to choose a separate
stronger starting time and a separate uniform move for EACH row. -/
theorem no_flat_pair {m D H t U V : Int} (hm : 6 ≤ m) (div : m%6=0)
    (hh : 0<H) (scale : D=(m+2)*H) :
    ¬ (∀ v, Row m v → Flat D H t U v ∨ Flat D H t V v) := by
  intro cover
  have hd : 0<D := by rw [scale]; exact Int.mul_pos (by omega) hh
  have s (v : Int) (hv : Row m v) : Away D H (v*t) := by
    apply band_away (v:=v) hd
    rcases cover v hv with p|p <;> exact flat_band p
  obtain ⟨v,w,rv,rw',d,l,r,tv,tw⟩ :=
    contacts hm div hh scale (t:=t) (fun i a b => s i (Or.inl ⟨a,b⟩))
      (s _ (Or.inr (Or.inl rfl))) (s _ (Or.inr (Or.inr rfl)))
  have a := (cover v rv).imp (flat_max hd hh tv) (flat_max hd hh tv)
  have b := (cover w rw').imp (flat_max hd hh tw) (flat_max hd hh tw)
  rcases cover _ (Or.inr (Or.inr rfl)) with p|p <;>
    obtain ⟨_,_,_,_,_,_,h,_⟩ := p <;> omega

#print axioms move
#print axioms translate
#print axioms adjust
#print axioms nearest
#print axioms split_gap
#print axioms residue
#print axioms certify
#print axioms foldedBounds
#print axioms representative
#print axioms signed_rep
#print axioms shortest
#print axioms meet_iff
#print axioms reflect
#print axioms phase_exit
#print axioms uniform_gate
#print axioms sign_priority
#print axioms per_row
#print axioms slow_strict
#print axioms family_child
#print axioms family_shift
#print axioms size_subset
#print axioms box_cover
#print axioms cell_range
#print axioms distinct_cells
#print axioms prefix_hits
#print axioms last_box
#print axioms standard
#print axioms balance
#print axioms invertible
#print axioms inverse_bound
#print axioms no_small_residue
#print axioms away_neg
#print axioms fill_missing
#print axioms family_grid
#print axioms reduced_grid
#print axioms contacts
#print axioms tied_cannot_improve
#print axioms band_away
#print axioms flat_band
#print axioms flat_max
#print axioms no_flat_pair

end A00K48

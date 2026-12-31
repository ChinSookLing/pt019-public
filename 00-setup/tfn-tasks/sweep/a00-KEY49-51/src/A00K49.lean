import Std

namespace A00K49

/- Integer time ticks. When taking midpoints, first double the scale. -/
structure Side where
  w : Int
  s : Int
deriving Repr

def Well (a b : Side) : Prop := a.w ≤ a.s ∧ a.s ≤ b.s ∧ b.s ≤ b.w
def Reach (a b : Side) (t : Int) : Prop :=
  ∃ x, a.s ≤ x ∧ x ≤ b.s ∧ a.w ≤ t ∧ t ≤ b.w ∧
    a.w ≤ 2*x-t ∧ 2*x-t ≤ b.w

def L (a b : Side) := max a.w (2*a.s-b.w)
def R (a b : Side) := min b.w (2*b.s-a.w)

def Clip (a b : Side) (c : Int) := max a.s (min c b.s)

theorem centre_all {a b : Side} {c t : Int}
    (good : Well a b) (mid : 2*c=a.w+b.w) (h : L a b ≤ t ∧ t ≤ R a b) :
    a.s ≤ Clip a b c ∧ Clip a b c ≤ b.s ∧ a.w ≤ t ∧ t ≤ b.w ∧
    a.w ≤ 2*Clip a b c-t ∧ 2*Clip a b c-t ≤ b.w := by
  unfold Well at good
  unfold L R at h
  unfold Clip
  omega

theorem reach_iff {a b : Side} {c t : Int} (good : Well a b) (mid : 2*c=a.w+b.w) :
    Reach a b t ↔ L a b ≤ t ∧ t ≤ R a b := by
  constructor
  · rintro ⟨x,h⟩
    unfold L R; omega
  · intro h
    exact ⟨_,centre_all good mid h⟩

theorem contains_strong {a b : Side} (good : Well a b) :
    L a b ≤ a.s ∧ b.s ≤ R a b := by
  unfold Well at good
  unfold L R; omega

theorem no_two_cuts {a b : Side} (good : Well a b) :
    L a b = a.w ∨ R a b = b.w := by
  unfold Well at good
  unfold L R; omega

def Trapped (a b : Side) (lo hi : Int) : Prop := lo < L a b ∧ R a b < hi

theorem trapped_iff {a b : Side} {c lo hi : Int} (g : Well a b) (m : 2*c=a.w+b.w) :
    Trapped a b lo hi ↔ ∀ t, Reach a b t → lo<t ∧ t<hi := by
  constructor
  · intro h t p
    have := (reach_iff g m).mp p
    unfold Trapped at h; omega
  · intro h
    have r := contains_strong g
    have l : L a b ≤ R a b := by unfold Well at g; omega
    exact ⟨(h (L a b) ((reach_iff g m).mpr ⟨Int.le_refl _,l⟩)).1,
      (h (R a b) ((reach_iff g m).mpr ⟨l,Int.le_refl _⟩)).2⟩

theorem one_window {a b : Side} {c lo hi step : Int}
    (g : Well a b) (m : 2*c=a.w+b.w) (sep : hi-lo ≤ step) (low : lo<L a b)
    (base : L a b < hi)
    (cover : ∀ t, Reach a b t → ∃ j, lo+j*step<t ∧ t<hi+j*step) :
    Trapped a b lo hi := by
  refine ⟨low,?_⟩
  by_cases e : R a b<hi
  · exact e
  · obtain ⟨j,l,r⟩ := cover hi ((reach_iff g m).mpr (by omega))
    by_cases p : j ≤ 0
    · have h := Int.mul_le_mul_of_nonneg_right p (show 0≤step by omega)
      rw [Int.zero_mul] at h;omega
    · have h := Int.mul_le_mul_of_nonneg_right (show 1≤j by omega) (show 0≤step by omega)
      rw [Int.one_mul] at h;omega

def Envelope (A B : List Side) (l r : Side) :=
  (∀ a ∈ A, a.w ≤ l.w ∧ a.s ≤ l.s) ∧
  (∀ b ∈ B, r.w ≤ b.w ∧ r.s ≤ b.s) ∧
  (∃ a ∈ A, a.w=l.w) ∧ (∃ a ∈ A, a.s=l.s) ∧
  (∃ b ∈ B, b.w=r.w) ∧ (∃ b ∈ B, b.s=r.s)

theorem get_max (f : Side → Int) (A : List Side) (ne : A ≠ []) :
    ∃ a ∈ A, ∀ b ∈ A, f b ≤ f a := by
  induction A with
  | nil => contradiction
  | cons x X ih =>
    by_cases emp : X=[]
    · subst X;exact ⟨x,by simp,by simp⟩
    obtain ⟨y,hy,top⟩ := ih emp
    by_cases h : f x ≤ f y
    · refine ⟨y, List.mem_cons_of_mem x hy,?_⟩
      intro z hz
      rcases List.mem_cons.mp hz with hz|hz
      · subst z;exact h
      · exact top z hz
    · refine ⟨x,by simp,?_⟩
      intro z hz
      rcases List.mem_cons.mp hz with hz|hz
      · subst z;omega
      · have := top z hz;omega

theorem make_envelope (A B : List Side) (na : A ≠ []) (nb : B ≠ []) :
    ∃ l r, Envelope A B l r := by
  obtain ⟨i,hi,u⟩ := get_max Side.w A na
  obtain ⟨j,hj,v⟩ := get_max Side.s A na
  obtain ⟨k,hk,e⟩ := get_max (fun b => -b.w) B nb
  obtain ⟨p,hp,f⟩ := get_max (fun b => -b.s) B nb
  refine ⟨⟨i.w,j.s⟩,⟨k.w,p.s⟩,fun a ha => ⟨u a ha,v a ha⟩,?_,
    ⟨i,hi,rfl⟩,⟨j,hj,rfl⟩,⟨k,hk,rfl⟩,⟨p,hp,rfl⟩⟩
  intro b hb
  have g := e b hb
  have h := f b hb
  dsimp at *
  omega

theorem envelope_well {A B : List Side} {l r : Side} (env : Envelope A B l r)
    (wl : ∀ a ∈ A, a.w ≤ a.s) (wr : ∀ b ∈ B, b.s ≤ b.w)
    (ok : l.s ≤ r.s) : Well l r := by
  obtain ⟨u,v,⟨a,ha,g⟩,_,⟨b,hb,h⟩,_⟩ := env
  have e := u a ha
  have f := v b hb
  have c := wl a ha
  have d := wr b hb
  unfold Well;omega

theorem monotone {l r a b : Side} {lo hi : Int}
    (le : a.w ≤ l.w ∧ a.s ≤ l.s) (ge : r.w ≤ b.w ∧ r.s ≤ b.s)
    (h : Trapped a b lo hi) : Trapped l r lo hi := by
  unfold Trapped L R at *;omega

/-- Exact compression to one lower and one upper row, with labels fixed.
The two rows need not be distinct. -/
theorem two_rows {A B : List Side} {l r : Side} {lo hi : Int}
    (env : Envelope A B l r) (g : Well l r) :
    Trapped l r lo hi ↔ ∃ a ∈ A, ∃ b ∈ B, Trapped a b lo hi := by
  obtain ⟨u,v,⟨a,ha,lw⟩,⟨p,hp,ls⟩,⟨b,hb,rw'⟩,⟨q,hq,rs⟩⟩ := env
  constructor
  · intro z
    have c := no_two_cuts g
    unfold Trapped L R at z
    unfold L R at c
    by_cases h : lo<l.w
    · by_cases k : r.w<hi
      · exact ⟨a,ha,b,hb,by unfold Trapped L R;omega⟩
      · exact ⟨a,ha,q,hq,by unfold Trapped L R;omega⟩
    · exact ⟨p,hp,b,hb,by unfold Trapped L R;omega⟩
  · rintro ⟨x,hx,y,hy,h⟩
    exact monotone (u x hx) (v y hy) h

theorem trap_width {a b : Side} {lo hi z : Int}
    (g : Well a b) (h : Trapped a b lo hi)
    (m : a.w+z ≤ a.s) (n : b.s+z ≤ b.w) :
    lo+z < a.s ∧ b.s+z < hi ∧ b.s-a.s+2*z < hi-lo := by
  unfold Trapped L R at h
  unfold Well at g;omega

#print axioms centre_all
#print axioms reach_iff
#print axioms contains_strong
#print axioms no_two_cuts
#print axioms trapped_iff
#print axioms one_window
#print axioms get_max
#print axioms make_envelope
#print axioms envelope_well
#print axioms monotone
#print axioms two_rows
#print axioms trap_width

end A00K49

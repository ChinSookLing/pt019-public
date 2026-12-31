import Std

namespace A00K47

def Fits (N D w a : Int) : Prop :=
  D ≤ N*((w*a)%D) ∧ D ≤ N*(D-(w*a)%D)

def OK (N D a : Int) (W : List Int) : Prop :=
  0 < a ∧ a < D ∧ ∀ w ∈ W, Fits N D w a

def blocked (N D w a : Int) : Bool :=
  decide (N*((w*a)%D)<D ∨ N*(D-(w*a)%D)<D)

theorem clear {N D w a : Int} (h : blocked N D w a = false) : Fits N D w a := by
  unfold blocked at h
  have g := of_decide_eq_false h
  unfold Fits
  omega

def count (T : List Int) (p : Int → Bool) := (T.filter p).length
def unionBad (N D : Int) (W : List Int) (a : Int) := W.any (fun w => blocked N D w a)
def charge (N D w : Int) (P : List Int) (a : Int) :=
  blocked N D w a && !(unionBad N D P a)

theorem coverCount (N D w : Int) (P W T : List Int) (sub : P ⊆ W) :
    count T (unionBad N D (w::W)) ≤
    count T (unionBad N D W) + count T (charge N D w P) := by
  induction T with
  | nil => simp [count]
  | cons a T ih =>
    have imp : unionBad N D P a = true → unionBad N D W a = true := by
      intro h
      obtain ⟨v,hv,t⟩ := List.any_eq_true.mp h
      exact List.any_eq_true.mpr ⟨v,sub hv,t⟩
    have e : unionBad N D (w::W) a =
        (blocked N D w a || unionBad N D W a) := by simp [unionBad]
    unfold count at *
    simp only [List.filter_cons,e,charge]
    by_cases hb : blocked N D w a = true <;> by_cases hw : unionBad N D W a = true <;>
      by_cases hp : unionBad N D P a = true <;> simp_all <;> omega

/-- New rows can deduct only overlaps with earlier rows. -/
inductive Ledger (N D : Int) (T : List Int) : List Int → Nat → Prop
  | empty : Ledger N D T [] 0
  | put {W P : List Int} {s : Nat} (w : Int) (old : Ledger N D T W s)
      (sub : P ⊆ W) :
      Ledger N D T (w::W) (s+count T (charge N D w P))

theorem ledgerBound {N D : Int} {T W : List Int} {s : Nat} (h : Ledger N D T W s) :
    count T (unionBad N D W) ≤ s := by
  induction h with
  | empty => simp [count,unionBad]
  | @put W P s w _ sub ih =>
    exact Nat.le_trans (coverCount N D w P W T sub) (Nat.add_le_add_right ih _)

theorem gap {T : List Int} {p : Int → Bool} (h : count T p < T.length) :
    ∃ a ∈ T, p a = false := by
  apply Classical.byContradiction
  intro no
  have all : T.filter p = T := by
    apply List.filter_eq_self.mpr
    intro a ha
    cases hp : p a with
    | true => rfl
    | false => exact False.elim (no ⟨a,ha,hp⟩)
  unfold count at h
  rw [all] at h
  omega

theorem ledgerExit {N D : Int} {T W : List Int} {s : Nat}
    (h : Ledger N D T W s) (small : s < T.length)
    (legal : ∀ a ∈ T, 0 < a ∧ a < D) :
    ∃ a ∈ T, OK N D a W := by
  obtain ⟨a,ha,t⟩ := gap (Nat.lt_of_le_of_lt (ledgerBound h) small)
  refine ⟨a,ha,(legal a ha).1,(legal a ha).2,?_⟩
  intro w hw
  apply clear
  by_cases hit : blocked N D w a = true
  · have u : unionBad N D W a = true := List.any_eq_true.mpr ⟨w,hw,hit⟩
    rw [u] at t; cases t
  · cases z : blocked N D w a <;> simp_all

def slack (D R x w k : Int) := D-R-(w*x-k*D)

theorem ratioTrans {a b c u v w : Int}
    (hu : 0 < u) (hv : 0 < v) (hw : 0 < w)
    (p : v*a ≤ u*b) (q : w*b ≤ v*c) : w*a ≤ u*c := by
  have h := Int.mul_le_mul_of_nonneg_left p (Int.le_of_lt hw)
  have g := Int.mul_le_mul_of_nonneg_left q (Int.le_of_lt hu)
  apply Int.le_of_mul_le_mul_left _ hv
  calc
    v*(w*a) = w*(v*a) := by ac_rfl
    _ ≤ w*(u*b) := h
    _ = u*(w*b) := by ac_rfl
    _ ≤ u*(v*c) := g
    _ = v*(u*c) := by ac_rfl

theorem attain (F : List Int) (b : Int) (s : Int → Int)
    (ne : F ≠ []) (pos : ∀ v ∈ F, 0 < b+v) :
    ∃ c ∈ F, ∀ v ∈ F, (b+v)*s c ≤ (b+c)*s v := by
  induction F with
  | nil => contradiction
  | cons v F ih =>
    by_cases t : F = []
    · subst F; exact ⟨v,by simp,by simp⟩
    have first := pos v (by simp)
    obtain ⟨c,m,q⟩ := ih t (fun w h => pos w (List.mem_cons_of_mem _ h))
    by_cases e : (b+v)*s c ≤ (b+c)*s v
    · refine ⟨c,List.mem_cons_of_mem _ m,?_⟩
      intro u h
      rcases List.mem_cons.mp h with f|f
      · subst u; exact e
      · exact q u f
    · refine ⟨v,by simp,?_⟩
      intro u h
      rcases List.mem_cons.mp h with f|f
      · subst u; exact Int.le_refl _
      · exact ratioTrans first (pos c (List.mem_cons_of_mem _ m))
          (pos u h) (Int.le_of_lt (Int.lt_of_not_ge e)) (q u f)


theorem project {D R N q y w j : Int} (hd : 0 < D) (hr : 0 < R)
    (hn : N*R = D) (hq : 0 < q)
    (l : q*R ≤ D*(w*y-j*q))
    (u : D*(w*y-j*q) ≤ q*(D-R)) : Fits N q w (y%q) := by
  have p : 0 < q*R := Int.mul_pos hq hr
  have de : q*(D-R)=D*q-q*R := by rw [Int.mul_sub,Int.mul_comm q D]
  have a : 0 < w*y-j*q := by
    apply Int.lt_of_mul_lt_mul_left _ (Int.le_of_lt hd)
    rw [Int.mul_zero]; omega
  have c : w*y-j*q < q := by
    apply Int.lt_of_mul_lt_mul_left _ (Int.le_of_lt hd)
    omega
  have e := Int.emod_eq_of_lt (Int.le_of_lt a) c
  rw [Int.sub_emod,Int.mul_emod_left,Int.sub_zero,Int.emod_emod] at e
  have f : (w*(y%q))%q = (w*y)%q := by
    rw [Int.emod_def y q,Int.mul_sub,Int.sub_emod,← Int.mul_assoc,
        Int.mul_comm w q,Int.mul_assoc,Int.mul_emod_right,Int.sub_zero,Int.emod_emod]
  unfold Fits
  rw [f,e]
  constructor
  · apply Int.le_of_mul_le_mul_left _ hr
    rw [Int.mul_comm R q,← Int.mul_assoc,Int.mul_comm R N,hn]
    exact l
  · apply Int.le_of_mul_le_mul_left _ hr
    rw [Int.mul_comm R q,← Int.mul_assoc,Int.mul_comm R N,hn,Int.mul_sub]
    omega

theorem tick {D q x r y : Int} (eq : D*y=q*x+r) (w j : Int) :
    D*(w*y-j*q)=q*(w*x-j*D)+w*r := by
  rw [Int.mul_sub,Int.mul_sub q,Int.mul_left_comm D w y,eq,Int.mul_add]
  have u : D*(j*q)=q*(j*D) := by ac_rfl
  rw [u,Int.mul_left_comm w q x]
  omega

theorem positive_residue {N q w y : Int} (pos : 0 < q)
    (h : Fits N q w (y%q)) : 0 < y%q := by
  have z := Int.emod_nonneg y (Int.ne_of_gt pos)
  by_cases e : y%q=0
  · have a := h.1
    rw [e,Int.mul_zero,Int.zero_emod,Int.mul_zero] at a
    omega
  · omega

/-- A left equality at b maps to a grid b+c. The new numerator
    is derived from the old row windings and a one-sided minimum. -/
theorem touch {N D R x b k : Int} {F : List Int} (j : Int → Int)
    (hd : 0 < D) (hr : 0 < R) (hn : N*R = D) (hb : 0 < b)
    (ne : F ≠ []) (pos : ∀ v ∈ F, 0 < v)
    (eq : b*x-k*D=R)
    (stay : ∀ v ∈ F, R ≤ v*x-j v*D ∧ v*x-j v*D ≤ D-R) :
    ∃ c ∈ F, ∃ a, OK N (b+c) a (b::F) := by
  let s (v : Int) := D-R-(v*x-j v*D)
  obtain ⟨c,hc,small⟩ := attain F b s ne
    (fun v h => Int.add_pos hb (pos v h))
  have pc := pos c hc
  have q := Int.add_pos hb pc
  let y := k+j c+1
  have e : D*y=(b+c)*x+s c := by
    unfold y s
    rw [Int.mul_add,Int.mul_add,Int.mul_one,Int.add_mul,Int.mul_comm D k,Int.mul_comm D (j c)]
    omega
  have l : 0 ≤ s c := by have r := stay c hc; unfold s; omega
  have g : s c ≤ D-R-R := by have r := stay c hc; unfold s; omega
  have top : Fits N (b+c) b (y%(b+c)) := by
    have a := Int.mul_nonneg (Int.le_of_lt hb) l
    have u := Int.mul_le_mul_of_nonneg_right (show b ≤ b+c by omega) l
    have w := Int.mul_le_mul_of_nonneg_left g (Int.le_of_lt q)
    rw [Int.mul_sub _ (D-R) R] at w
    apply project (j:=k) hd hr hn q
    · rw [tick e,eq]; omega
    · rw [tick e,eq]; omega
  refine ⟨c,hc,y%(b+c),positive_residue q top,Int.emod_lt_of_pos y q,?_⟩
  intro v hv
  rcases List.mem_cons.mp hv with h|h
  · subst v; exact top
  · have pv := pos v h
    have r := stay v h
    have a := Int.mul_nonneg (Int.le_of_lt pv) l
    have z := Int.mul_nonneg (Int.le_of_lt hb) l
    have t := Int.mul_le_mul_of_nonneg_left r.1 (Int.le_of_lt q)
    have u := small v h
    rw [Int.add_mul,show s v=D-R-(v*x-j v*D) from rfl,Int.mul_sub (b+c) (D-R)] at u
    apply project (j:=j v) hd hr hn q
    · rw [tick e]; omega
    · rw [tick e]; omega

theorem reflected {N D R x b k : Int} {F : List Int} (j : Int → Int)
    (hd : 0 < D) (hr : 0 < R) (hn : N*R = D) (hb : 0 < b)
    (ne : F ≠ []) (pos : ∀ v ∈ F, 0 < v)
    (eq : b*x-k*D=D-R)
    (stay : ∀ v ∈ F, R ≤ v*x-j v*D ∧ v*x-j v*D ≤ D-R) :
    ∃ c ∈ F, ∃ a, OK N (b+c) a (b::F) := by
  apply touch (x:=D-x) (k:=b-k-1) (fun v => v-j v-1) hd hr hn hb ne pos
  · rw [Int.mul_sub,Int.sub_mul,Int.sub_mul,Int.one_mul];omega
  · intro v hv
    have p := stay v hv
    rw [Int.mul_sub,Int.sub_mul,Int.sub_mul,Int.one_mul]
    omega

def fee (N D : Int) (T : List Int) : List Int → Nat
  | [] => 0
  | w::ws => fee N D T ws + count T (charge N D w (ws.take 1))

theorem chain (N D : Int) (T W : List Int) : Ledger N D T W (fee N D T W) := by
  induction W with
  | nil => exact .empty
  | cons w W ih =>
    apply Ledger.put (P:=W.take 1) w ih
    exact List.take_subset _ _

def K : List Int := [48,56,72,13,11,45,1]
def U : List Int := [1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31]

theorem cost64 : fee 8 64 U K = 12 := by decide
theorem kimi : ∃ a ∈ U, OK 8 64 a K := by
  apply ledgerExit (chain 8 64 U K) (by decide)
  intro a h
  simp [U] at h
  omega

def pass (W : List Int) (N D a : Int) :=
  W.all (fun w => !blocked N D w a)

theorem pass_sound {W : List Int} {N D a : Int} (l : 0<a) (r : a<D)
    (h : pass W N D a = true) : OK N D a W := by
  refine ⟨l,r,?_⟩
  intro w hw
  apply clear
  have p := List.all_eq_true.mp h w hw
  simpa using p

theorem nine : OK 8 64 9 K := pass_sound (by decide) (by decide) (by decide)
theorem equality64 : 72*9-10*64 = (8:Int) ∧ 56*9-7*64=(56:Int) := by decide

def E : List Int := [1,4,5,6,7,11]
def gridEmpty (N D : Int) (W : List Int) :=
  (List.range D.toNat).all fun a => !(pass W N D (a : Int))

theorem empty_sound {N D : Int} {W : List Int} (e : gridEmpty N D W = true) :
    ¬∃ a, OK N D a W := by
  rintro ⟨a,l,r,h⟩
  have q : a.toNat ∈ List.range D.toNat := List.mem_range.mpr (by omega)
  have t := List.all_eq_true.mp e _ q
  rw [Int.toNat_of_nonneg (Int.le_of_lt l)] at t
  have yes : pass W N D a = true := by
    apply List.all_eq_true.mpr
    intro w hw
    have y := h w hw
    unfold Fits at y
    simp [blocked]
    omega
  simp [yes] at t

theorem star_fails : ∀ v ∈ ([1,4,5,6,7]:List Int), ¬∃ a, OK 7 (11+v) a E := by
  intro v hv
  apply empty_sound
  simp at hv
  rcases hv with e|e|e|e|e <;> subst v <;> decide

theorem star_escape : OK 7 13 4 E := pass_sound (by decide) (by decide) (by decide)


/-- A prescribed set of references is intersected with the earlier rows. -/
def bill (N D : Int) (T : List Int) (refs : Int → List Int) : List Int → Nat
  | [] => 0
  | w::ws =>
    bill N D T refs ws + count T (charge N D w (ws.filter fun v => (refs w).contains v))

theorem bill_sound (N D : Int) (T W : List Int) (refs : Int → List Int) :
    Ledger N D T W (bill N D T refs W) := by
  induction W with
  | nil => exact .empty
  | cons w W ih =>
    exact Ledger.put (P:=W.filter fun v => (refs w).contains v) w ih
      (fun _ h => (List.mem_filter.mp h).1)

def units (d : Nat) : List Int :=
  (((List.range (d/2+1)).filter fun a => decide (0 < a ∧ Nat.gcd a d=1))).map Int.ofNat

theorem paidExit {N D : Int} {W T : List Int} (refs : Int → List Int)
    (range : T.all (fun a => decide (0<a ∧ a<D)) = true)
    (lt : bill N D T refs W < T.length) : ∃ a ∈ T, OK N D a W := by
  apply ledgerExit (bill_sound N D T W refs) lt
  intro a h
  exact of_decide_eq_true (List.all_eq_true.mp range a h)

set_option maxRecDepth 4096
set_option maxHeartbeats 1200000


def refs1 (w : Int) : List Int :=
  if w=16 then [21] else
  if w=15 then [16] else
  if w=14 then [21] else
  if w=13 then [15, 14] else
  if w=12 then [21] else
  if w=1 then [16] else
  []
theorem local1 : ∃ a ∈ units 33, OK 8 33 a [1, 12, 13, 14, 15, 16, 21] :=
  paidExit refs1 (by decide) (by decide)

def refs2 (w : Int) : List Int :=
  if w=21 then [24] else
  if w=15 then [24, 21] else
  if w=9 then [26] else
  if w=6 then [26] else
  if w=3 then [26] else
  []
theorem local2 : ∃ a ∈ units 29, OK 8 29 a [3, 6, 9, 15, 21, 24, 26] :=
  paidExit refs2 (by decide) (by decide)

def refs3 (w : Int) : List Int :=
  if w=21 then [24] else
  if w=17 then [24, 21] else
  if w=15 then [24, 21] else
  if w=9 then [26] else
  if w=3 then [26] else
  []
theorem local3 : ∃ a ∈ units 29, OK 8 29 a [3, 9, 15, 17, 21, 24, 26] :=
  paidExit refs3 (by decide) (by decide)

def refs4 (w : Int) : List Int :=
  if w=24 then [30] else
  if w=21 then [30, 24] else
  if w=17 then [30, 24] else
  if w=13 then [30] else
  if w=9 then [24, 17] else
  if w=4 then [30] else
  []
theorem local4 : ∃ a ∈ units 43, OK 8 43 a [4, 9, 13, 17, 21, 24, 30] :=
  paidExit refs4 (by decide) (by decide)

def refs5 (w : Int) : List Int :=
  if w=23 then [32] else
  if w=17 then [32, 23] else
  if w=14 then [23] else
  if w=11 then [32] else
  if w=9 then [23] else
  if w=6 then [23, 9] else
  if w=5 then [32] else
  []
theorem local5 : ∃ a ∈ units 37, OK 9 37 a [5, 6, 9, 11, 14, 17, 23, 32] :=
  paidExit refs5 (by decide) (by decide)

#print axioms clear
#print axioms coverCount
#print axioms ledgerBound
#print axioms gap
#print axioms ledgerExit
#print axioms ratioTrans
#print axioms attain
#print axioms project
#print axioms tick
#print axioms positive_residue
#print axioms touch
#print axioms reflected
#print axioms chain
#print axioms cost64
#print axioms kimi
#print axioms pass_sound
#print axioms nine
#print axioms equality64
#print axioms empty_sound
#print axioms star_fails
#print axioms star_escape
#print axioms bill_sound
#print axioms paidExit
#print axioms local1
#print axioms local2
#print axioms local3
#print axioms local4
#print axioms local5

end A00K47

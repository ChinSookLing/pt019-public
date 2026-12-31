/- PT-019 FLIP. Lean 4.16.0 core. All variables encode phases in
   [-M,M] modulo 2*M. The open forbidden radius is R, with M >= 6*R.
   This file proves the local implicational steps only. -/
namespace Flip
def Rep (M x : Int) := -M ≤ x ∧ x ≤ M
def Home (R x : Int) := -R < x ∧ x < R
def Half (M R x : Int) := x < -M + R ∨ M - R < x
def Hit (M R x : Int) := Home R x ∨ x < -2*M + R ∨ 2*M - R < x
def Opp (M R a b : Int) :=
  (Home R a ∧ Half M R b) ∨ (Half M R a ∧ Home R b)
def Block (M R a b c d : Int) :=
  (Home R a ∨ Home R b) ∧
  (Hit M R (a+c) ∨ Hit M R (b+d)) ∧
  (Hit M R (a-c) ∨ Hit M R (b-d))

variable {M R a b c d : Int}

/-- The two signs both hit only in matching windows. -/
theorem both (_hr : 0 < R) (_hm : 6*R ≤ M)
    (ha : Rep M a) (hc : Rep M c)
    (hp : Hit M R (a+c)) (hn : Hit M R (a-c)) :
    (Home R a ∧ Home R c) ∨ (Half M R a ∧ Half M R c) := by
  unfold Rep at *
  unfold Hit at *
  unfold Half Home at *
  omega

/-- A home row cannot hit either shifted point with a far shift. -/
theorem miss (_hr : 0 < R) (hm : 6*R ≤ M)
    (hc : Rep M c) (ha : Home R a) (hf : ¬Home (2*R) c) :
    ¬Hit M R (a+c) ∧ ¬Hit M R (a-c) := by
  unfold Rep at *
  unfold Hit at *
  unfold Home at *
  omega

/-- Given a home row and a far shift, both signs force the other row
    and its shift into the half-circle window. -/
theorem force (_hr : 0 < R) (hm : 6*R ≤ M)
    (hb : Rep M b) (hc : Rep M c) (hd : Rep M d)
    (ha : Home R a) (hf : ¬Home (2*R) c)
    (hb0 : ¬Home R b ∨ ¬Home R d)
    (h : Block M R a b c d) : Half M R b ∧ Half M R d := by
  have hh := miss _hr hm hc ha hf
  have hp := h.2.1.resolve_left hh.1
  have hn := h.2.2.resolve_left hh.2
  exact (both _hr hm hb hd hp hn).resolve_left (fun x => hb0.elim
    (fun g => g x.1) (fun g => g x.2))

theorem flipAt (_hr : 0 < R) (hm : 6*R ≤ M)
    (ha : Rep M a) (hb : Rep M b) (hc : Rep M c) (hd : Rep M d)
    (hfc : ¬Home (2*R) c) (hfd : ¬Home (2*R) d)
    (h : Block M R a b c d) : Opp M R a b := by
  rcases h.1 with h0|h0
  · have hd0 : ¬Home R d := by unfold Home at *; omega
    exact Or.inl ⟨h0,(force _hr hm hb hc hd h0 hfc (Or.inr hd0) h).1⟩
  · have hc0 : ¬Home R c := by unfold Home at *; omega
    have h' : Block M R b a d c := ⟨h.1.symm,h.2.1.symm,h.2.2.symm⟩
    exact Or.inr ⟨(force _hr hm ha hd hc h0 hfd (Or.inr hc0) h').1,h0⟩

/-- Use two possibly different deletion witnesses. Then the same shift
    forces opposite phases at ANY protected centre. -/
theorem uniform (_hr : 0 < R) (hm : 6*R ≤ M)
    (hc : Rep M c) (hd : Rep M d) (hfc : ¬Home (2*R) c)
    (delA : ∃ s t : Int, Rep M t ∧ ¬Home R t ∧ Block M R s t c d)
    (delB : ∃ s t : Int, Rep M s ∧ ¬Home R s ∧ Block M R s t c d) :
    Half M R c ∧ Half M R d ∧
    ∀ x y : Int, Rep M x → Rep M y → Block M R x y c d → Opp M R x y := by
  obtain ⟨s,t,ht,ht0,h1⟩ := delA
  have hd1 := (force _hr hm ht hc hd (h1.1.resolve_right ht0)
     hfc (Or.inl ht0) h1).2
  have hfd : ¬Home (2*R) d := by unfold Half Home at *; omega
  obtain ⟨x,y,hx,hx0,h2⟩ := delB
  have h' : Block M R y x d c := ⟨h2.1.symm,h2.2.1.symm,h2.2.2.symm⟩
  have hc1 := (force _hr hm hx hd hc (h2.1.resolve_left hx0)
    hfd (Or.inl hx0) h').2
  exact ⟨hc1, hd1, fun _ _ hx' hy' h => flipAt _hr hm hx' hy' hc hd hfc hfd h⟩

/-- Parity obstruction for a relation x+y=z on protected centres.
    A marker a = (v+j)x has half-width 2R about M. -/
theorem noTriple (hm : 6*R ≤ M) (ha : Rep M a) (hb : Rep M b) (hc : Rep M c)
    (xa : Half M (2*R) a) (xb : Half M (2*R) b) (xc : Half M (2*R) c)
    (rel : a+b-c = 0 ∨ a+b-c = 2*M ∨ a+b-c = -2*M) : False := by
  unfold Rep Half at *
  omega

/-- The marker at a protected centre. -/
theorem marker (hr : 0 < R) (_hm : 6*R ≤ M) (ha : Rep M a)
    (hb : Rep M b) (hc : Rep M c) (hop : Opp M R a b)
    (rel : a+b-c = 0 ∨ a+b-c = 2*M ∨ a+b-c = -2*M) :
    Half M (2*R) c := by
  unfold Rep Opp at *
  unfold Home Half at *
  omega

/-- A path ending in one row which blocks both signs. The path shift
    at that row is farther than one forbidden radius from home. -/
theorem endRow (hr : 0 < R) (hm : 6*R ≤ M) (ha : Rep M a)
    (hc : Rep M c) (far : ¬Home R c)
    (hp : Hit M R (a+c)) (hn : Hit M R (a-c)) : Half M R a :=
  ((both hr hm ha hc hp hn).resolve_left (fun g => far g.2)).1

end Flip
#print axioms Flip.both
#print axioms Flip.miss
#print axioms Flip.force
#print axioms Flip.flipAt
#print axioms Flip.uniform
#print axioms Flip.marker
#print axioms Flip.noTriple
#print axioms Flip.endRow

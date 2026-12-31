import Std
namespace A00K49S

-- Integer time ticks. l,r are weak bounds; p,q are strong bounds.
def Ball (l r x t : Int) := l ≤ t ∧ t ≤ r ∧ l ≤ 2*x-t ∧ 2*x-t ≤ r

theorem endpoint_read {l p q r lo hi : Int}
    (shape : l ≤ p ∧ p ≤ q ∧ q ≤ r) (bad : lo < p ∧ p < hi) :
    (∃ x t, p ≤ x ∧ x ≤ q ∧ Ball l r x t ∧ (t ≤ lo ∨ hi ≤ t)) ↔
    Ball l r p lo ∨ hi ≤ q ∨ (q < hi ∧ Ball l r q hi) := by
  unfold Ball
  constructor
  · rintro ⟨x,t,h⟩; omega
  · intro h
    rcases h with h | h | h
    · exact ⟨p,lo,by omega⟩
    · exact ⟨hi,hi,by omega⟩
    · exact ⟨q,hi,by omega⟩

theorem endpoint_failure {l p q r lo hi : Int}
    (shape : l ≤ p ∧ p ≤ q ∧ q ≤ r) (bad : lo < p ∧ p < hi) :
    (¬ ∃ x t, p ≤ x ∧ x ≤ q ∧ Ball l r x t ∧ (t ≤ lo ∨ hi ≤ t)) ↔
    lo < max l (2*p-r) ∧ min r (2*q-l) < hi := by
  rw [endpoint_read shape bad];unfold Ball;omega

theorem one_choice {α : Type} (bad : α → Prop) (a b : α)
    (ret : ∀ i, i≠b → ¬bad i) (fail : bad a) : a=b := by
  apply Classical.byContradiction
  intro h
  exact ret a h fail

theorem opposite_contacts {v w x : Int} (p : 0<v) (q : 0<w)
    (l : 0<v*x) (r : w*x<0) : False := by
  by_cases h : 0≤x
  · have g := Int.mul_nonneg (show 0≤w by omega) h;omega
  · have g := Int.mul_le_mul_of_nonneg_left (show x≤0 by omega) (show 0≤v by omega)
    rw [Int.mul_zero] at g;omega

-- D=(n+1)*H. At t the retained phase is j*H; x=t+d. Symmetric movement
-- from x to t costs v*d, i.e. 2*v*d of space above the phase at t.
def Fits (n H d v j : Int) :=
  let X := j*H+v*d
  (n+1)*H ≤ n*X ∧ (n+1)*H ≤ n*((n+1)*H-X) ∧
  H+v*d ≤ X ∧ H+v*d ≤ (n+1)*H-X

theorem contact_cost {n H d c : Int} (h : Fits n H d c 1) :
    H ≤ (n*c)*d := by
  have s := h.1
  rw [Int.one_mul,Int.add_mul,Int.one_mul,Int.mul_add,←Int.mul_assoc] at s
  omega

theorem reflection_cost {n H d v j : Int} (h : Fits n H d v j) :
    (2*v)*d ≤ (n-j)*H := by
  have s := h.2.2.2
  rw [Int.add_mul,Int.one_mul] at s
  rw [Int.sub_mul,Int.mul_assoc];omega

theorem forced {n H d c v j : Int}
    (hd : 0<d) (hj : j≤n) (contact : Fits n H d c 1) (row : Fits n H d v j) :
    2*v ≤ (n-j)*(n*c) := by
  have L := contact_cost contact
  have U := reflection_cost row
  have B := Int.mul_le_mul_of_nonneg_left L (show 0≤n-j by omega)
  rw [←Int.mul_assoc] at B
  exact Int.le_of_mul_le_mul_right (Int.le_trans U B) hd

theorem row_at_one {n c v j : Int} (hn : 3≤n) (hc : 1≤c) (hv : 1≤v)
    (hj : 1≤j ∧ j<n) (pin : j=1 → c≤v)
    (ok : 2*v ≤ (n-j)*(n*c)) : Fits n (n*c) 1 v j := by
  have c3 := Int.mul_le_mul_of_nonneg_right hn (show 0≤c by omega)
  have big : 2*c ≤ (n-j)*(n*c) := by
    have g := Int.mul_le_mul_of_nonneg_right (show 1≤n-j by omega)
      (show 0≤n*c by omega)
    rw [Int.one_mul] at g;omega
  have low : n*c+c≤j*(n*c)+v := by
    by_cases h : j=1
    · have u:=pin h; rw [h,Int.one_mul];omega
    · have u := Int.mul_le_mul_of_nonneg_right (show 2≤j by omega)
        (show 0≤n*c by omega)
      omega
  rw [Int.sub_mul] at ok big
  have high : n*c+c ≤ (n+1)*(n*c)-(j*(n*c)+v) := by
    rw [Int.add_mul,Int.one_mul];omega
  have scale : n*(n*c+c)=(n+1)*(n*c) := by
    rw [Int.mul_add,Int.add_mul,Int.one_mul]
  have g := Int.mul_le_mul_of_nonneg_left low (show 0≤n by omega)
  have f := Int.mul_le_mul_of_nonneg_left high (show 0≤n by omega)
  rw [scale] at g f
  unfold Fits
  simp only [Int.mul_one]
  refine ⟨g,f,?_,?_⟩
  · have u:=Int.mul_le_mul_of_nonneg_right hj.1 (show 0≤n*c by omega)
    rw [Int.one_mul] at u;omega
  · rw [Int.add_mul,Int.one_mul];omega

-- A labelled table of retained rows and their residues.
def At (R : Int → Int → Prop) (n : Int) :=
    ∃ H d : Int, 0<H ∧ 0<d ∧ ∀ v j, R v j → Fits n H d v j

theorem labelled_iff {R : Int → Int → Prop} {n c : Int} (hn : 3≤n) (hc : 1≤c)
    (contact : R c 1)
    (shape : ∀ v j, R v j → 1≤v ∧ 1≤j ∧ j<n ∧ (j=1 → c≤v)) :
    At R n ↔ ∀ v j, R v j → 2*v ≤ (n-j)*(n*c) := by
  constructor
  · rintro ⟨H,d,_,hd,h⟩ v j g
    have a := (shape v j g).2.2.1
    exact forced hd (by omega) (h c 1 contact) (h v j g)
  · intro h
    refine ⟨n*c,1,Int.mul_pos (by omega) (by omega),by decide,?_⟩
    intro v j g
    obtain ⟨p,u,w,z⟩ := shape v j g
    exact row_at_one hn hc p ⟨u,w⟩ z (h v j g)

theorem ordinary {n c v j : Int} (hn : 3≤n) (hc : 2≤c) (hv : v≤n) (hj : j<n) :
    2*v ≤ (n-j)*(n*c) := by
  have e := Int.mul_le_mul_of_nonneg_left hc (show 0≤n by omega)
  rw [Int.mul_comm n 2] at e
  have f := Int.mul_le_mul_of_nonneg_right (show 1≤n-j by omega)
      (show 0≤n*c by omega)
  rw [Int.one_mul] at f;omega

theorem extra_row {n c j : Int} (hn : 7≤n) (hc : 3≤c) (hj : j<n)
    (neq : c=3 → j≠n-1) : 2*(2*n-2) ≤ (n-j)*(n*c) := by
  have f := Int.mul_le_mul_of_nonneg_left hc (show 0≤n by omega)
  rw [Int.mul_comm n 3] at f
  by_cases h : c=3
  · have u := neq h
    have g:=Int.mul_le_mul_of_nonneg_right (show 2≤n-j by omega) (show 0≤n*c by omega)
    omega
  · have u:=Int.mul_le_mul_of_nonneg_left (show 4≤c by omega) (show 0≤n by omega)
    rw [Int.mul_comm n 4] at u
    have g:=Int.mul_le_mul_of_nonneg_right (show 1≤n-j by omega) (show 0≤n*c by omega)
    rw [Int.one_mul] at g;omega

theorem not_two {N k : Int} (h : 8≤N) (e : N*k=2) : False := by
  by_cases z : 1≤k
  · have f:=Int.mul_le_mul_of_nonneg_left z (show 0≤N by omega)
    rw [Int.mul_one] at f;omega
  · have f:=Int.mul_le_mul_of_nonneg_left (show k≤0 by omega) (show 0≤N by omega)
    rw [Int.mul_zero] at f;omega

theorem three_exclusion {N a h k : Int} (n8 : 8≤N)
    (contact : 3*a=1+N*h) (edge : 4*a=2+N*k) : False := by
  apply not_two (k:=4*h-3*k) n8
  rw [Int.mul_sub,Int.mul_left_comm N 4,Int.mul_left_comm N 3]
  omega

theorem fastest_standard {n : Int} (hn : 3≤n) :
    ¬ 2*(n-1) ≤ (n-(n-1))*(n*1) := by
  rw [show n-(n-1)=1 by omega,Int.one_mul,Int.mul_one];omega
theorem fastest_alt {n : Int} (hn : 7≤n) :
    ¬ 2*(2*n-2) ≤ (n-(n-3))*(n*1) := by
  rw [show n-(n-3)=3 by omega,Int.mul_one];omega


-- For b=g*B, c=g*C, at c*t=j+sign/N the b test has period N*C.
def Guard (N B C : Int) : Prop := ∀ k : Int, B-N*k ≤ -C ∨ C ≤ B-N*k

def Boundary (N B C : Int) : Prop :=
    ∀ j k s : Int, s=1 ∨ s= -1 →
      B*(N*j+s)-N*C*k ≤ -C ∨ C ≤ B*(N*j+s)-N*C*k

theorem boundary_identity (N B C j k s : Int) :
    B*(N*j+s)-N*C*k = B*s-N*(C*k-B*j) := by
  rw [Int.mul_add,Int.mul_left_comm B N,Int.mul_assoc N C,Int.mul_sub];omega

theorem guard_boundary {N B C : Int} (h : Guard N B C) : Boundary N B C := by
  intro j k s e
  rw [boundary_identity]
  rcases e with rfl|rfl
  · rw [Int.mul_one]; exact h _
  · rw [Int.mul_neg, Int.mul_one]
    have f:= h (-(C*k-B*j))
    rw [Int.mul_neg] at f;omega

theorem boundary_guard {N B C : Int} (h : Boundary N B C)
    (bez : ∃ u v, C*u-B*v=1) : Guard N B C := by
  obtain ⟨u,v,hb⟩ := bez
  intro z
  have f:=h (v*z) (u*z) 1 (Or.inl rfl)
  rw [boundary_identity,Int.mul_one,←Int.mul_assoc C,←Int.mul_assoc B,
    ←Int.sub_mul,hb,Int.one_mul] at f
  exact f

theorem short_pair {N B C : Int} (hc : 1≤C) (ord : C≤B) (small : B+C≤N) :
    Guard N B C := by
  intro z
  by_cases lo : z≤0
  · have h:=Int.mul_le_mul_of_nonneg_left lo (show 0≤N by omega)
    rw [Int.mul_zero] at h;omega
  · have h:=Int.mul_le_mul_of_nonneg_left (show 1≤z by omega) (show 0≤N by omega)
    rw [Int.mul_one] at h;omega

theorem forced_long {N B C j k s : Int} (hc : 1≤C) (ord : C≤B)
    (sg : s=1 ∨ s= -1)
    (miss : -C<B*(N*j+s)-N*C*k ∧ B*(N*j+s)-N*C*k<C) :
    N < B+C := by
  apply Classical.byContradiction
  intro small
  have z:=guard_boundary (short_pair (N:=N) hc ord (by omega)) j k s sg
  omega

-- A fast and a slow row with a reduced coefficient sum <=N protect a true
-- nearest face. This says nothing about how many inputs have this property.
theorem actual_face {N B C D H t b c j s : Int} (g : Guard N B C)
    (sg : s=1 ∨ s= -1) (pos : 0<H) (cp : 0<C)
    (link : C*b=B*c) (scale : D=N*H)
    (contact : c*t=(N*j+s)*H) :
    ∀ k : Int, b*t-D*k ≤ -H ∨ H ≤ b*t-D*k := by
  intro k
  have e : C*(b*t-D*k)=(B*(N*j+s)-N*C*k)*H := by
    rw [Int.mul_sub,←Int.mul_assoc C b t,link,Int.mul_assoc B c,contact,
      ←Int.mul_assoc B,Int.sub_mul,scale]
    have aux : C*(N*H*k)=N*C*k*H := by
      rw [Int.mul_assoc N H,Int.mul_left_comm C N,Int.mul_comm H k,
        Int.mul_assoc N C k,Int.mul_assoc N,Int.mul_assoc C k]
    rw [aux]
  rcases guard_boundary g j k s sg with lt|gt
  · have a:=Int.mul_le_mul_of_nonneg_right lt (show 0≤H by omega)
    rw [← e,Int.neg_mul,←Int.mul_neg] at a
    exact Or.inl (Int.le_of_mul_le_mul_left a cp)
  · have a:=Int.mul_le_mul_of_nonneg_right gt (show 0≤H by omega)
    rw [←e] at a
    exact Or.inr (Int.le_of_mul_le_mul_left a cp)


theorem even_no_edge {N v a j s : Int} (hN : N%2=0) (hv : v%2=0)
    (sign : s=1 ∨ s= -1) (eq : v*a=N*j+s) : False := by
  have p : v*a=2*((v/2)*a) := by
    rw [←Int.mul_assoc, show 2*(v/2)=v by omega]
  have q : N*j=2*((N/2)*j) := by
    rw [←Int.mul_assoc, show 2*(N/2)=N by omega]
  omega

theorem all_even_block {N v w a j k x : Int} {A : Int → Prop}
    (hN : N%2=0) (vpos : 0<v) (wpos : 0<w) (ev : ∀ u, A u → u%2=0)
    (lo : v*a=N*j+1) (hi : w*a=N*k+(-1))
    (onLeft : ¬A v → 0<v*x) (onRight : ¬A w → w*x<0) : False := by
  have a1 : ¬A v := fun h => even_no_edge hN (ev _ h) (Or.inl rfl) lo
  have a2 : ¬A w := fun h => even_no_edge hN (ev _ h) (Or.inr rfl) hi
  exact opposite_contacts vpos wpos (onLeft a1) (onRight a2)

#print axioms endpoint_read
#print axioms endpoint_failure
#print axioms one_choice
#print axioms opposite_contacts
#print axioms contact_cost
#print axioms reflection_cost
#print axioms forced
#print axioms row_at_one
#print axioms labelled_iff
#print axioms ordinary
#print axioms extra_row
#print axioms not_two
#print axioms three_exclusion
#print axioms fastest_standard
#print axioms fastest_alt
#print axioms boundary_identity
#print axioms guard_boundary
#print axioms boundary_guard
#print axioms short_pair
#print axioms forced_long
#print axioms actual_face
#print axioms even_no_edge
#print axioms all_even_block

end A00K49S

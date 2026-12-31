-- PT-019 SWEEP-SHARE. Lean 4.16 core. No imports.
namespace Share
abbrev Edge := Int × Int

def Apart (e f : Edge) : Prop :=
  e.1 ≠ f.1 ∧ e.1 ≠ f.2 ∧ e.2 ≠ f.1 ∧ e.2 ≠ f.2

def Paid (P : List Int) (e : Edge) : Prop := e.1 ∈ P ∨ e.2 ∈ P

theorem capacity (P : List Int) (E : List Edge) (h : E.Pairwise Apart)
    (pay : ∀ e ∈ E, Paid P e) : E.length ≤ P.length := by
  induction E generalizing P with
  | nil => simp
  | cons e E ih =>
    obtain ⟨sep, rest⟩ := List.pairwise_cons.mp h
    have hp : ∃ z ∈ P, z = e.1 ∨ z = e.2 := by
      rcases pay e (by simp) with h1 | h2
      · exact ⟨e.1,h1,Or.inl rfl⟩
      · exact ⟨e.2,h2,Or.inr rfl⟩
    obtain ⟨z,hz,hend⟩ := hp
    have smaller : ∀ f ∈ E, Paid (P.erase z) f := by
      intro f hf
      obtain ⟨h11,h12,h21,h22⟩ := sep f hf
      have hn : f.1 ≠ z ∧ f.2 ≠ z := by
        rcases hend with rfl | rfl
        · exact ⟨Ne.symm h11,Ne.symm h12⟩
        · exact ⟨Ne.symm h21,Ne.symm h22⟩
      unfold Paid
      rw [List.mem_erase_of_ne hn.1, List.mem_erase_of_ne hn.2]
      exact pay f (List.mem_cons.mpr (Or.inr hf))
    have H := ih (P.erase z) rest smaller
    rw [List.length_erase_of_mem hz] at H
    have pos : 0 < P.length := by
      cases P with
      | nil => simp at hz
      | cons => simp
    simp only [List.length_cons]
    omega

theorem together (P : List Int) (E R : List Edge) (a t : Nat)
    (budget : P.length ≤ a+t)
    (M : E.Pairwise Apart) (D : R.Pairwise Apart)
    (h : ∀ e ∈ E, ∀ r ∈ R, Apart e r)
    (hp : ∀ e ∈ E, Paid P e) (hr : ∀ r ∈ R, Paid P r) :
    E.length + R.length ≤ a+t := by
  have j : (E++R).Pairwise Apart := List.pairwise_append.mpr ⟨M,D,h⟩
  have g : ∀ e ∈ E++R, Paid P e := by
    intro e he
    rcases List.mem_append.mp he with m | m
    · exact hp e m
    · exact hr e m
  have c := capacity P (E++R) j g
  rw [List.length_append] at c
  omega

theorem budget (a t size z : Nat) (h : size ≤ a+t)
    (c : 2*t ≤ size) (p : z ≤ size) : t ≤ a ∧ z ≤ 2*a := by omega

theorem reserve (a t z : Nat) (h : z+t ≤ a+t) : z ≤ a := by omega

theorem whichTest (N b s : Int) (hn : 12 ≤ N) (lo : N < b) (hs : 0 < s)
    (ha : 2*s ≤ N) (bound : 3*b < 4*N ∨ (3*b = 4*N ∧ 3*s>N)) :
    b+s<2*N ∧ (2*b+s<3*N ∨ (b+2*s>2*N ∧ 2*(b+s)-s>2*N)) := by
  omega

def inOdd (N s y : Int) : Prop :=
  N+s<y ∧ 3*(y-s) ≤ 4*N ∧ (y-s)%4=0

theorem signReserve (N s t : Int) (hn : 12 ≤ N) (lo : N < 2*t) :
    (¬ inOdd N s (2*t-1) ∧ ¬ inOdd N s (3*t-1)) ∨
    (¬ inOdd N s (2*t+1) ∧ ¬ inOdd N s (3*t+1)) := by
  unfold inOdd
  omega

theorem boundary (N s t : Int) (hn : 12 ≤ N) (h : 3*t=2*N)
    (hs : N<3*s) (ha : 2*s≤N) :
    ¬ inOdd N s (2*t-1) ∧ ¬ inOdd N s (3*t-1) := by
  unfold inOdd
  omega

theorem reserveApart (N s t b r : Int) (hb : b%4=0) (h : inOdd N s (b+s))
    (ht : t%2=0) (hr : r=1 ∨ r= -1)
    (outside : ¬ inOdd N s (2*t+r) ∧ ¬ inOdd N s (3*t+r)) :
    Apart (b,b+s) (2*t+r,3*t+r) := by
  simp only [Apart]
  unfold inOdd at *
  omega

theorem regularLabels (N t r : Int) (hn : 12 ≤ N) (he : t%2=0)
    (ho : N < 2*t) (hi : 3*t < 2*N ∨ (3*t=2*N ∧ r= -1))
    (hr : r=1 ∨ r= -1) :
    3*N < 2*(3*t+r) ∧ 3*t+r < 2*N ∧ N ≤ 2*t+r ∧ 2*(2*t+r)<3*N ∧
    2*N < 4*t+r ∧ 2*N < 5*t+2*r ∧ (2*t+r)%2=1 ∧
    (3*t+r)%2=1 ∧ (3*t+r)%3 ≠ 0 := by omega

theorem labelsApart (N t u r s : Int) (hn : 12 ≤ N)
    (ht : N<2*t ∧ 3*t≤2*N ∧ t%2=0) (hu : N<2*u ∧ 3*u≤2*N ∧ u%2=0)
    (hr : r=1 ∨ r= -1) (hs : s=1 ∨ s= -1) (diff : t ≠ u ∨ r ≠ s) :
    Apart (2*t+r,3*t+r) (2*u+s,3*u+s) := by
  simp only [Apart]
  omega

theorem upperHole (N s : Int) (hn : 12 ≤ N)
    (lo : N<2*s) (hi : 3*s≤2*N) (odd : s%2=1) :
    ∃ q : Int, (q=3*s-2 ∨ q=3*s+2) ∧ N<q ∧ q<2*N ∧
      q+s>2*N ∧ 2*q-s>2*N ∧ q%2=1 ∧ q%3≠0 ∧
      N≤q-s ∧ 3*(q-s)<4*N ∧ (q-s)%4=0 := by
  by_cases h : 2*s=N+1
  · exact ⟨3*s+2,by omega⟩
  · exact ⟨3*s-2,by omega⟩

theorem forcedNext (N b x : Int) (hb : 2*N<3*b ∧ b<N)
    (hx : N-b≤x ∧ x<2*(N-b)) :
    N<2*b+x ∧ 2*b+x<2*N ∧ N≤b+x ∧ 3*(b+x)<4*N ∧
    2*N < 3*b+x ∧ 2*N < 3*b+2*x := by omega

theorem oddStep (N b x c : Int) (hodd : b%2=1) (h : 2*c=2*b+x)
    (hx : N-b≤x ∧ x<2*(N-b)) (hp : x=1 ∨ x=2 ∨ x%4=0)
    : (c=N-1 ∧ x=2) ∨ (b<c ∧ c<N ∧ c%2=1) := by omega

theorem endpoint (N b x : Int) (h : x=2*(N-b))
    (cop : ∀ d : Int, d ∣ b → d ∣ x → d=1 ∨ d= -1)
    (d : Int) (hb : d ∣ b) (ha : d ∣ N-b) : d=1 ∨ d= -1 := by
  apply cop d hb
  obtain ⟨u,hu⟩ := ha
  exact ⟨2*u,by rw [h,hu,Int.mul_left_comm]⟩

end Share
#print axioms Share.capacity
#print axioms Share.together
#print axioms Share.budget
#print axioms Share.reserve
#print axioms Share.whichTest
#print axioms Share.signReserve
#print axioms Share.boundary
#print axioms Share.reserveApart
#print axioms Share.regularLabels
#print axioms Share.labelsApart
#print axioms Share.upperHole
#print axioms Share.forcedNext
#print axioms Share.oddStep
#print axioms Share.endpoint

namespace Share

theorem oversize (a z P R u d l k : Int)
    (small : P ≤ a + z + d - u)
    (loss : 2*z ≤ P + l)
    (kd : d ≤ 2*u) (kl : l ≤ u) (kk : k ≤ 3*u)
    (odd : R + z ≤ P + k + l) :
    R ≤ a + 5*u ∧ P + k ≤ 2*a + 6*u := by omega

theorem firstWrap (N y s b : Int)
    (yn : 2*N<y) (hi : 2*y≤5*N) (sn : 0<s) (bs : N<b)
    (bn : b+s<2*N) :
    let q := 2*b+s
    b<y ∧ b+s<y ∧ s<y ∧ q+b>y ∧ q+(b+s)>y ∧
      2*q-s>y ∧ 2*q>y := by
  dsimp
  omega

theorem secondWrap (N y s b : Int)
    (yn : 2*N<y) (hi : 2*y≤5*N) (sn : 0<s) (bs : N<b)
    (bn : b+s<2*N) (second : 3*N≤2*b+s) :
    let q := b+s
    q<y ∧ q-s<y ∧ s<y ∧ 2*q-s>y ∧ 2*q>y := by
  dsimp
  omega

theorem signRange (N y q : Int)
    (yn : 2*N<y) (hi : 2*y≤5*N)
    (lo : 3*N<2*q) (qn : q<2*N) :
    3*q<3*y-1 ∧ 3*y+1<5*q := by omega

end Share
#print axioms Share.oversize
#print axioms Share.firstWrap
#print axioms Share.secondWrap
#print axioms Share.signRange

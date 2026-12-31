import Window
namespace Cross
open Chain ZBridge Direct
variable {I : Type} {N p C T L : Nat} {V R : I → Nat} {E U : Nat → Nat}
  {active : List I} {J : List Nat} {P : I → Nat → Prop}

def bands (J : List Nat) (L : Nat) (U : Nat → Nat) :=
  rows J (fun j => List.range' L (U j+1-L))

theorem in_band {j t} :
    (j,t) ∈ bands J L U ↔ j∈J ∧ L≤t ∧ t≤U j := by
  simp only [bands,mem_rows,List.mem_range',Nat.one_mul]
  constructor
  · rintro ⟨x,⟨u,hu,rfl⟩⟩
    exact ⟨x,by omega,by omega⟩
  · rintro ⟨x,c,d⟩
    exact ⟨x,⟨t-L,by omega,by omega⟩⟩

def Bill (N p : Nat) (V R : I → Nat) (x : Nat × Nat) (y : I × Nat) : Prop :=
    x.1<p ∧ ∃ r, Hit N p (V y.1) (R y.1) x.1 x.2 r ∧
      code N p (V y.1) (R y.1) x.1 x.2 r = y.2+1

theorem one_use (hp : 0<p) (x z : Nat × Nat) (y : I × Nat)
    (f : Bill N p V R x y) (g : Bill N p V R z y) : x=z := by
  obtain ⟨k,r,a,b⟩ := f
  obtain ⟨n,s,d,e⟩ := g
  obtain ⟨u,v⟩ := code_inj hp k n a d (b.trans e.symm)
  exact Prod.ext u v

def Full (N : Nat) (V : I → Nat) (P : I → Nat → Prop) : Prop :=
  ∀ a D, 0<a → a<D → ∃ i k, P i k ∧ Arc N (V i) k a D

structure Data (N p C T L : Nat) (V R : I → Nat) (J : List Nat)
    (E U : Nat → Nat) : Prop where
  pos : 0<p
  pn : p≤N
  low : 0<L
  cap : T*N+p*C≤2*(N*C)
  inside : T<N*C
  nd : J.Nodup
  scale : ∀ i, C=V i*R i
  setup : ∀ j, j∈J → j<p ∧ U j≤T ∧ U j*E j+p*C≤N*C ∧ Last N p j (E j)
  init : ∀ j, j∈J → ∀ i k, p*k=j*V i → p*C≤L*V i

def Needed (N p C L : Nat) (V : I → Nat) (P : I → Nat → Prop)
    (J : List Nat) (U : Nat → Nat) (i : I) : Prop :=
  ∃ j t k, (j,t) ∈ bands J L U ∧ P i k ∧ ¬Low N (V i) k ∧
    Arc N (V i) k (j*(N*C)+t) (p*(N*C))

theorem count (a : Data N p C T L V R J E U) (full : Full N V P)
    (keep : ∀ i, Needed N p C L V P J U i →
      N*R i*Nat.gcd p (V i)<T+p*R i → i∈active) :
    (bands J L U).length ≤ active.length * (2*p*T / N) := by
  have hp := a.pos
  have pn := a.pn
  have np : 0<N := by omega
  rw [← len_rows]
  apply tickets (nd_rows a.nd (fun _ => List.nodup_range' _ _)) (Bill N p V R)
  · rintro ⟨j,t⟩ h
    obtain ⟨mem,low,top⟩ := in_band.mp h
    obtain ⟨jp,ub,fin,last⟩ := a.setup j mem
    have tt := Nat.le_trans top ub
    have ineq := Nat.mul_le_mul_right (N*C) (show j+1≤p by omega)
    rw [Nat.succ_mul] at ineq
    have := a.inside
    have pl := a.low
    obtain ⟨i,k,seen,bad⟩ := full (j*(N*C)+t) (p*(N*C)) (by omega) (by omega)
    have g := cross_mul bad
    have lt := positive pn (fun eq => Nat.le_trans (a.init j mem i k eq)
      (Nat.mul_le_mul_right (V i) low)) g
    have cap := a.cap
    have hi := high (by have := Nat.mul_le_mul_right N tt; omega)
      (by have := Nat.mul_le_mul_right (E j) top; omega) last lt g
    obtain ⟨r,hit,less⟩ := tick (a.scale i) lt g
    have payee := keep i ⟨j,t,k,h,seen,hi,bad⟩ (by omega)
    let s := code N p (V i) (R i) j t r
    have ps : 0<s := Nat.lt_of_le_of_lt (Nat.zero_le _) (code_range hp jp hit).1
    have lim : s ≤ 2*p*T / N := by
      apply (Nat.le_div_iff_mul_le np).mpr
      rw [Nat.mul_comm]
      exact Nat.le_trans (pay pn hit) (Nat.mul_le_mul_left (2*p) tt)
    refine ⟨(i,s-1),mem_rows.mpr ⟨payee,List.mem_range.mpr (by omega)⟩,jp,r,hit,?_⟩
    exact (Nat.sub_add_cancel ps).symm
  · exact one_use hp

theorem no_win_cover (bad : ¬Win N V) : Full N V (fun _ _ => True) := by
  intro a D ha ad
  apply Classical.byContradiction
  intro no
  apply bad
  refine ⟨a,D,ha,ad,fun i => (ok_iff_outside (by omega)).mpr ?_⟩
  intro k
  have h : ¬Arc N (V i) k a D := fun s => no ⟨i,k,trivial,s⟩
  unfold Arc at h
  rw [Nat.add_mul,Nat.one_mul]
  omega

theorem win (a : Data N p C T L V R J E U)
    (keep : ∀ i, Needed N p C L V (fun _ _ => True) J U i →
      N*R i*Nat.gcd p (V i)<T+p*R i → i∈active)
    (small : active.length * (2*p*T / N) < (bands J L U).length) :
    Win N V := by
  exact Classical.byContradiction (fun bad =>
    Nat.not_lt_of_le (count a (no_win_cover bad) keep) small)
end Cross
#print axioms Cross.in_band
#print axioms Cross.one_use
#print axioms Cross.count
#print axioms Cross.no_win_cover
#print axioms Cross.win

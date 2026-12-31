import Credit
namespace Free
open ZBridge
variable {N D n L d a : Nat} {us : List Line}
def Enough (N D K : Nat) (us : List Line) : Prop :=
  (∀ u ∈ us, u.t=0 ∨ N*u.t∣D) ∧ limit N D K us < ↑(D*K)

theorem combine {I J : Type} {V : I → Nat} {W : J → Nat}
    (pn : 0<n) (pN : 2≤N) (i : I) (pa : 0<a) (ad : a<d) (pd : 0<D) (div : d∣D)
    (core : ∀ i, ok n (V i) a d) (sizes : ∀ i, n*(D+N*(L*V i))≤N*D)
    (valid : Valid N D us) (fee : Enough N D (2*L+1) us)
    (all : ∀ j, collect V us (W j)) : Win N W := by
  obtain ⟨g,rfl⟩ := div
  have pg : 0<g := by
    by_cases z : g=0
    · rw [z,Nat.mul_zero] at pd;omega
    · omega
  obtain ⟨l,r⟩ := interior pn (by omega) pa ad pg (core i) (sizes i)
  apply extend pn pN pa ad pg core sizes l r valid _ all
  apply room_net pN valid fee.1 (by omega)
  rw [show a*g+L+1-(a*g-L)=2*L+1 by omega]
  exact fee.2

theorem whole {I : Type} {V : I → Nat} (pn : 2≤n) (pd : 0<d) (i : I)
    (okv : Valid n d us) (room : spare (bill n us) 0 d)
    (cover : ∀ j, ∃ u ∈ us, u.w=V j) :
    ∃ a, 0<a ∧ a<d ∧ ∀ j, ok n (V j) a d := by
  obtain ⟨a0,l,h⟩ := recover pn okv pd
    (k:=d) (by have := Nat.lt_two_pow_self (n:=d);omega) room
  let x := read (bill n us) d 0 d
  have good (j : I) : ok n (V j) x d := by
    obtain ⟨u,mem,e⟩ := cover j
    rw [← e];exact h u mem
  have p : 0<x := by
    have z := good i
    by_cases b : x=0
    · simp [ok,b] at z;omega
    · omega
  exact ⟨x,p,l,good⟩

theorem split {I J : Type} {V : I → Nat} {W : J → Nat} {vs : List Line}
    (pn : 2≤n) (pN : n<N) (i : I) (pd : 0<d) (big : 0<D) (div : d∣D)
    (okv : Valid n d vs) (room : spare (bill n vs) 0 d)
    (cover : ∀ j, ∃ u ∈ vs, u.w=V j)
    (sizes : ∀ j, n*(D+N*(L*V j))≤N*D)
    (valid : Valid N D us) (fee : Enough N D (2*L+1) us)
    (all : ∀ j, collect V us (W j)) : Win N W := by
  obtain ⟨x,px,l,h⟩ := whole pn pd i okv room cover
  exact combine (by omega) (by omega) i px l big div h sizes valid fee all
end Free
#print axioms Free.combine
#print axioms Free.whole
#print axioms Free.split

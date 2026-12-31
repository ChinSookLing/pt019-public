-- PT-019, Lean 4.16 core. Algebraic and integer parts only.
namespace Crossings

private theorem times {d x : Int} (h : d ∣ x) (a : Int) : d ∣ a*x := by
  obtain ⟨b, hb⟩ := h
  exact ⟨a*b, by rw [hb, Int.mul_left_comm]⟩

-- All common divisors, not just the selected gcd. Bézout coefficients for q,x.
theorem sameDivisors (e x q h l d A B : Int)
    (eq : e = h*x+l*q) (cop : A*x+B*q=1) (dx : d ∣ x) :
    d ∣ e ↔ d ∣ l := by
  constructor
  · intro de
    have dlq : d ∣ l*q := by
      have aux := Int.dvd_sub de (times dx h)
      rw [show e - h*x = l*q by omega] at aux
      exact aux
    have aux := Int.dvd_add (times dx (l*A)) (times dlq B)
    rw [Int.mul_assoc l A x, Int.mul_left_comm B l q, ← Int.mul_add, cop,
        Int.mul_one] at aux
    exact aux
  · intro dl
    rw [eq, Int.mul_comm l q]
    exact Int.dvd_add (times dx h) (times dl q)

-- One circle number l cannot serve arbitrary h's. A*x+B*l is g.
theorem spacing (e x q r h j l g A B : Int)
    (eq : e=h*x+l*q) (er : e=j*x+l*r) (hg : g=A*x+B*l) :
    l ∣ (h-j)*g := by
  have hdx : l ∣ (h-j)*x := by
    refine ⟨r-q, ?_⟩
    rw [Int.sub_mul, Int.mul_sub]
    omega
  have aux := Int.dvd_add (times hdx A) (times (Int.dvd_refl l) ((h-j)*B))
  rw [Int.mul_left_comm A (h-j) x, Int.mul_assoc (h-j) B l, ← Int.mul_add, ← hg] at aux
  exact aux

theorem anchor (e x h l : Int) (q : Int)
    (eq : e=h*x+l*q) (hx : 0<x) (he : x<e) (hz : l=0) : 2≤h := by
  rw [hz, Int.zero_mul, Int.add_zero] at eq
  by_cases hs : h≤1
  · have aux := Int.mul_le_mul_of_nonneg_right hs (show 0≤x by omega)
    rw [Int.one_mul] at aux
    omega
  · omega

-- Scaled numerical part of the row estimate, z=a/b>2.
theorem weighted (a b f : Nat) (hb : 0<b) (ha : 2*b<a)
    (hf : 16*f≤16*b+48*a+176*a+33*a) :
    f ≤ 17*a ∧ 6*f ≤ 128*a := by omega

theorem strip (n K T c b : Nat) (hn : n≥64*K) (_hk : K≥2)
    (ht : T+6*K=n) (hc : c+14*K=2*n)
    (hb : 8*K≤b ∧ b<10*K) :
    7*n≤4*c ∧ n<c ∧ b<T ∧ 2*K< T ∧ 2*T=c+2*K := by omega

theorem prefixGrid (n K c b x y : Nat) (hc : c+14*K=2*n)
    (hb : b<10*K) (hx : x≤b) (hy : c<y ∧ y≤c+2*K) :
    c<x+y ∧ x+y+2*K≤2*n := by omega

theorem blockGrid (n K T c b x u y : Nat)
    (ht : T+6*K=n) (hc : c+14*K=2*n)
    (hb : 8*K≤b) (hu : b<u ∧ u≤T)
    (hy : u+y=n+T+1) (diff : x<u+2*K ∧ u<x+2*K) :
    n<y ∧ y≤c ∧ c<x+y ∧ x+y+2*K≤2*n := by omega

theorem tieGrid (n K T c d u y : Nat)
    (ht : T+6*K=n) (hc : c+14*K=2*n)
    (hu : 0<u ∧ u≤d ∧ d<u+2*K) (hd : d≤T)
    (hy : u+y=n+T+1) :
    n<y ∧ c<d+y ∧ d+y+2*K≤2*n := by omega

theorem ledger (n T r H L A : Nat) (hn : 1≤n)
    (ht : T+H+A+1=n) (hl : T≤L) (he : L+A+r≤n-1) :
    r≤H ∧ (r=H → L=T ∧ L+A+r=n-1) := by omega

theorem modRange (n K T d c u s : Nat) (hn : n≥64*K) (_hk : 0<K)
    (ht : T+6*K=n) (hc : c+14*K=2*n) (hd : T<d ∧ d<n)
    (hu : u≤c) (hs : K≤s ∧ s<2*K) :
    u+s<2*d ∧ 4*(n-d)<d ∧ 2*K<d := by omega

theorem tightRange (n K T d s p : Nat) (hn : n≥64*K) (_hk : 0<K)
    (ht : T+6*K=n) (hd : T<d ∧ d<n)
    (hs : 6*K≤s ∧ s<7*K) (hp : p≥8*K) :
    d+s≥n ∧ s<d ∧ 8*s<7*p ∧ n<2*d := by omega

theorem tightShift (n K p m : Nat) (hn : n≥64*K) (hm : 2≤m ∧ m≤p)
    (hp : p<8*K) : 1≤p ∧ p+m≤n ∧ p<n := by omega

#print axioms sameDivisors
#print axioms spacing
#print axioms anchor
#print axioms weighted
#print axioms strip
#print axioms prefixGrid
#print axioms blockGrid
#print axioms tieGrid
#print axioms ledger
#print axioms modRange
#print axioms tightRange
#print axioms tightShift
end Crossings

namespace Crossings

-- L: total lower slots. A: occupied upper slots. H,G,D: upper holes, regular, exceptional.
-- z: exceptional lower count. Every regular upper hole is assigned a distinct exterior.
theorem surplus (n T r H L A z D G special : Nat)
    (hu : T+H+A+1=n) (hl : T+special≤L+z) (he : L+A+r+1≤n)
    (hh : H=G+D) (hg : G≤r) :
    special≤z+D ∧ r≤G+(z+D) := by omega

-- After exclusion of the first regular hole.
theorem unmatched (n T r H A D G z u f : Nat)
    (hu : T+H+A+1=n) (hH : H=G+D) (hg : G≤r)
    (hz : T+A+r+u+f+1=n+z) :
    (r-G)+u+f=z+D := by omega

theorem forced (A P r count : Nat) (ha : A=P+128*r)
    (hr : 0<r) (hc : 3*A≤count+2*P) : A+20*r<count := by omega

theorem sameGrid (n K T c x u y : Nat)
    (ht : T+6*K=n) (hc : c+14*K=2*n)
    (hu : u≤T) (hy : u+y=n+T+1)
    (diff : u<x ∧ x<u+4*K) :
    n<y ∧ c<x+y ∧ x+y+2*K≤2*n := by omega

#print axioms surplus
#print axioms unmatched
#print axioms forced
#print axioms sameGrid
end Crossings

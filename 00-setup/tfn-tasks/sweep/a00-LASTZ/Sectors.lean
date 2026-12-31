import Balance
namespace Last
open ZBridge
variable {N q H A w a x y b P r : Nat}

def slot (q P A w a : Nat) := (a*w+A*w/P)%q

theorem readphase (q P A w a : Nat) (pq : 0<q) (pp : 0<P) :
    ((P*a+A)*w)%(P*q)=P*slot q P A w a+A*w%P := by
  have s := Nat.div_add_mod (A*w) P
  have k := Nat.div_add_mod (a*w+A*w/P) q
  have e : (P*a+A)*w=(P*q)*((a*w+A*w/P)/q)+(P*slot q P A w a+A*w%P) := by
    unfold slot
    rw [Nat.mul_assoc P q,← Nat.add_assoc,← Nat.mul_add,k,Nat.mul_add,Nat.add_mul,Nat.mul_assoc P a]
    omega
  have h : slot q P A w a < q := Nat.mod_lt _ pq
  have z := Nat.mul_le_mul_left P (show slot q P A w a+1≤q by omega)
  rw [Nat.mul_succ] at z
  rw [e,Nat.mul_add_mod_self_left,Nat.mod_eq_of_lt (by have := Nat.mod_lt (A*w) pp;omega)]

theorem slot_unique (pq : 0<q) (unit : Nat.gcd q w=1) (xq : x<q) (yq : y<q)
    (h : slot q P A w x = slot q P A w y) : x=y := by
  let s := A*w/P
  have e : ((x*w+s)%q+(q-s%q))%q=((y*w+s)%q+(q-s%q))%q := by rw [show (x*w+s)%q=(y*w+s)%q from h]
  have f (u) : ((u+s)%q+(q-s%q))%q=u%q := by
    rw [← Nat.add_mod_mod u s q,Nat.mod_add_mod,Nat.add_assoc,
      Nat.add_sub_of_le (Nat.le_of_lt (Nat.mod_lt s pq)),Nat.add_mod_right]
  rw [f,f] at e
  exact Rise.perm_sep unit xq yq e

def extra (N q H r : Nat) := N*H+r<q*H ∨ 2*(N*H)<q*H+r
instance (N q H r) : Decidable (extra N q H r) := by unfold extra;infer_instance

def tokens (N q H A w : Nat) :=
  let r := A*w%(N*H)
  if N*H+r<q*H then [0,1,q-1]
  else if 2*(N*H)<q*H+r then [0,q-2,q-1]
  else [0,q-1]

theorem classify (pq : 3≤q) (range : 2*q≤3*N) (ph : 0<H)
    (miss : ¬ok N w (N*H*a+A) (N*H*q)) :
    slot q (N*H) A w a ∈ tokens N q H A w := by
  have pn : 0<N := by omega
  have pp := Nat.mul_pos pn ph
  have pc : 0<q := by omega
  have pd := Nat.mul_pos pp pc
  let b := slot q (N*H) A w a
  let r := A*w%(N*H)
  have br : b<q := Nat.mod_lt _ pc
  have rr : r<N*H := Nat.mod_lt _ pp
  have lo : N*H*b+r < q*H ∨ N*H*q< N*H*b+r+q*H := by
    apply Classical.byContradiction
    intro bad
    apply miss
    rw [residue_ok pd,readphase _ _ _ _ _ pc pp]
    have eq : N*H*q=N*(q*H) := by rw [Nat.mul_right_comm,Nat.mul_assoc]
    constructor
    · exact Nat.le_trans (Nat.le_of_eq eq) (Nat.mul_le_mul_left N (by change q*H ≤ N*H*b+r;omega))
    · apply Nat.le_trans (Nat.le_of_eq eq)
      apply Nat.mul_le_mul_left N
      change q*H ≤ N*H*q-(N*H*b+r)
      omega
  have rn := Nat.mul_le_mul_right H range
  rw [Nat.mul_assoc,Nat.mul_assoc 3] at rn
  have t : b=0 ∨ (b=1 ∧ N*H+r<q*H) ∨ b=q-1 ∨ (b=q-2 ∧ 2*(N*H)<q*H+r) := by
    rcases lo with l|l
    · by_cases g : 2≤b
      · have := Nat.mul_le_mul_left (N*H) g
        rw [Nat.mul_two] at this
        omega
      · by_cases e : b=1
        · rw [e,Nat.mul_one] at l;omega
        · omega
    · by_cases g : b+3≤q
      · have := Nat.mul_le_mul_left (N*H) g
        rw [Nat.mul_add,Nat.mul_comm (N*H) 3] at this;omega
      · by_cases e : b+2=q
        · have f := congrArg (fun z => N*H*z) e
          dsimp only at f
          rw [Nat.mul_add,Nat.mul_two] at f;omega
        · omega
  change b ∈ (if N*H+r<q*H then [0,1,q-1] else if 2*(N*H)<q*H+r then [0,q-2,q-1] else [0,q-1])
  split
  · simp only [List.mem_cons,List.not_mem_nil,or_false];omega
  · split <;> simp only [List.mem_cons,List.not_mem_nil,or_false] <;> omega
end Last
#print axioms Last.readphase
#print axioms Last.slot_unique
#print axioms Last.classify

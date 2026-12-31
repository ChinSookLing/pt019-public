/- PT-019, R7 Sol. Conditional node/image bridge, NOT compiled here.
   Target: frozen v1.0-r1, R6 source 6ef404b0.
   No additional axioms; no claim that Reach establishes the premises. -/
import Routing

namespace PT019Spec.R7Sol
open T5R3Box R3Handoff R3Endpoint R6Machine
set_option maxHeartbeats 2000000

def put (a : Nat → Int) (i : Nat) (v : Int) : Nat → Int :=
  fun j => if j = i then v else a j

def dot : Nat → (Nat → Int) → (Nat → Int) → Int
  | 0, _, _ => 0
  | k+1, a, z => dot k a z + a k * z k

theorem dotCong (k : Nat) (a a' z z' : Nat → Int)
    (ha : ∀ j, j < k → a j = a' j)
    (hz : ∀ j, j < k → z j = z' j) :
    dot k a z = dot k a' z' := by
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [dot]
    rw [ih (fun j h => ha j (by omega)) (fun j h => hz j (by omega)),
      ha k (by omega), hz k (by omega)]

theorem dotPut (k i : Nat) (a z : Nat → Int) (v : Int) (hi : i < k) :
    dot k (put a i v) z = dot k a z + (v-a i)*z i := by
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases e : i = k
    · subst i
      have h : dot k (put a k v) z = dot k a z :=
        dotCong k _ _ _ _ (fun j hj => by
          simp [put, show j ≠ k by omega]) (fun _ _ => rfl)
      simp only [dot, h, put, ite_true, Int.sub_mul]
      omega
    · have h : i < k := by omega
      simp only [dot, ih h, put, if_neg (Ne.symm e), Int.sub_mul]
      omega

theorem dotComm (k : Nat) (a z : Nat → Int) : dot k a z = dot k z a := by
  induction k with
  | zero => rfl
  | succ k ih => simp only [dot, ih, Int.mul_comm (a k) (z k)]

theorem dotPutRight (k i : Nat) (a z : Nat → Int) (v : Int) (hi : i < k) :
    dot k a (put z i v) = dot k a z + a i*(v-z i) := by
  rw [dotComm k a (put z i v), dotPut k i z a v hi, dotComm k z a,
    Int.mul_comm (v-z i) (a i)]

theorem dotZero (k : Nat) (z : Nat → Int) : dot k (fun _ => 0) z = 0 := by
  induction k with
  | zero => rfl
  | succ k ih => simp [dot, ih]

structure Node (I : Input) (k : Nat) where
  c : Row I → Int
  B : Row I → Nat → Int

def ev {I : Input} {k : Nat} (M : Node I k) (z : Nat → Int) (i : Row I) : Int :=
  M.c i + dot k (M.B i) z

def orig (I : Input) (p : Row I) (x : Row I → Int) (i : Row I) : Int :=
  if i = p then x p else value I p x i

def upper (I : Input) (p : Row I) (i : Row I) : Int :=
  if i = p then speed I p - 1 else ((I.N : Int)-2)*speed I p

def Img {I : Input} {k : Nat} (p : Row I) (M : Node I k) : Prop :=
  ∀ z : Nat → Int, ∃ x : Row I → Int, ∀ i, ev M z i = orig I p x i

def root (I : Input) (p : Row I) : Node I I.v.length :=
  ⟨fun i => if i = p then 0 else speed I i - speed I p,
    fun i => if i = p then put (fun _ => 0) p.val 1
      else put (put (fun _ => 0) i.val (-((I.N : Int)*speed I p)))
        p.val ((I.N : Int)*speed I i)⟩

theorem rootImg (I : Input) (p : Row I) : Img p (root I p) := by
  intro z
  refine ⟨fun i => z i.val, ?_⟩
  intro i
  by_cases hi : i = p
  · subst i
    simp [ev, root, orig, dotPut _ _ _ _ _ p.isLt, dotZero]
  · have hn : p.val ≠ i.val := by
      intro h
      apply hi
      exact Fin.ext h.symm
    simp only [ev, root, orig, if_neg hi]
    rw [dotPut _ _ _ _ _ p.isLt, dotPut _ _ _ _ _ i.isLt, dotZero]
    simp only [put, if_neg hn, Int.sub_zero, Int.neg_mul, value]
    omega

def shear {I : Input} {k : Nat} (M : Node I k) (l j : Nat) (q : Int) : Node I k :=
  ⟨M.c, fun i => put (M.B i) j (M.B i j - q*M.B i l)⟩

theorem shearEv {I : Input} {k : Nat} (M : Node I k)
    (l j : Nat) (q : Int) (hl : l < k) (hj : j < k) (z : Nat → Int) (i : Row I) :
    ev (shear M l j q) z i = ev M (put z l (z l-q*z j)) i := by
  simp only [ev, shear]
  rw [dotPut _ _ _ _ _ hj, dotPutRight _ _ _ _ _ hl]
  have h (a b : Int) : a-b-a = -b := by omega
  rw [h, h]
  simp only [Int.neg_mul, Int.mul_neg, Int.mul_assoc]
  rw [Int.mul_left_comm q (M.B i l) (z j)]

-- No condition on the quotient beyond being an integer.
theorem shearImg {I : Input} {k : Nat} (p : Row I) (M : Node I k)
    (l j : Nat) (q : Int) (hl : l < k) (hj : j < k) (h : Img p M) :
    Img p (shear M l j q) := by
  intro z
  obtain ⟨x, hx⟩ := h (put z l (z l-q*z j))
  exact ⟨x, fun i => (shearEv M l j q hl hj z i).trans (hx i)⟩

def swapVec (a : Nat → Int) (l j : Nat) : Nat → Int :=
  put (put a l (a j)) j (a l)

def swap {I : Input} {k : Nat} (M : Node I k) (l j : Nat) : Node I k :=
  ⟨M.c, fun i => swapVec (M.B i) l j⟩

theorem swapEv {I : Input} {k : Nat} (M : Node I k)
    (l j : Nat) (hl : l < k) (hj : j < k) (hne : l ≠ j)
    (z : Nat → Int) (i : Row I) :
    ev (swap M l j) z i = ev M (swapVec z l j) i := by
  simp only [ev, swap, swapVec]
  rw [dotPut _ _ _ _ _ hj, dotPut _ _ _ _ _ hl,
    dotPutRight _ _ _ _ _ hj, dotPutRight _ _ _ _ _ hl]
  simp only [put, if_neg (Ne.symm hne), Int.sub_mul, Int.mul_sub]
  omega

theorem swapImg {I : Input} {k : Nat} (p : Row I) (M : Node I k)
    (l j : Nat) (hl : l < k) (hj : j < k) (hne : l ≠ j) (h : Img p M) :
    Img p (swap M l j) := by
  intro z
  obtain ⟨x, hx⟩ := h (swapVec z l j)
  exact ⟨x, fun i => (swapEv M l j hl hj hne z i).trans (hx i)⟩

def euclid {I : Input} {k : Nat} (M : Node I k) (j last : Nat) (q : Int) :=
  swap (shear M j last q) j last

theorem euclidImg {I : Input} {k : Nat} (p : Row I) (M : Node I k)
    (j last : Nat) (q : Int) (hj : j < k) (hl : last < k) (hne : j ≠ last)
    (h : Img p M) : Img p (euclid M j last q) :=
  swapImg p _ j last hj hl hne (shearImg p M j last q hj hl h)

def fixLast {I : Input} {k : Nat} (M : Node I (k+1)) (b : Int) : Node I k :=
  ⟨fun i => M.c i + M.B i k*b, M.B⟩

theorem fixEv {I : Input} {k : Nat} (M : Node I (k+1))
    (b : Int) (z : Nat → Int) (i : Row I) :
    ev (fixLast M b) z i = ev M (put z k b) i := by
  have h : dot k (M.B i) (put z k b) = dot k (M.B i) z :=
    dotCong k _ _ _ _ (fun _ _ => rfl) (fun j hj => by
      simp [put, show j ≠ k by omega])
  simp only [ev, fixLast, dot, h, put, ite_true]
  omega

theorem fixImg {I : Input} {k : Nat} (p : Row I) (M : Node I (k+1))
    (b : Int) (h : Img p M) : Img p (fixLast M b) := by
  intro z
  obtain ⟨x, hx⟩ := h (put z k b)
  exact ⟨x, fun i => (fixEv M b z i).trans (hx i)⟩

def Fits {I : Input} {k : Nat} (p : Row I) (M : Node I k) (z : Nat → Int) : Prop :=
  ∀ i, 0 ≤ ev M z i ∧ ev M z i ≤ upper I p i

theorem readBox {I : Input} {k : Nat} (p : Row I) (M : Node I k)
    (z : Nat → Int) (h : Img p M) (hf : Fits p M z) :
    ∃ x, Box I p x ∧ ev M z p = x p := by
  obtain ⟨x, hx⟩ := h z
  have hp := hx p
  simp only [orig, if_pos rfl] at hp
  have hb := hf p
  rw [hp] at hb
  simp only [upper, if_pos rfl] at hb
  refine ⟨x, ⟨hb.1, hb.2, ?_⟩, hp⟩
  intro i hi
  have hrow := hf i
  rw [hx i] at hrow
  simpa only [orig, upper, if_neg hi] using hrow

-- Concrete readback views of frozen machine memory. Address nonnegativity,
-- dimension/pivot identity and whole-frame linkage are reachability obligations.
def memAt (s : State) (a : Int) : Int := getD s.mem a.natAbs

def nodeOfState (I : Input) (s : State) (k : Nat) : Node I k :=
  ⟨fun i => memAt s (getD s.reg 14 + (i.val : Int)*(I.N : Int) + (I.v.length : Int)),
    fun i j => memAt s (getD s.reg 14 + (i.val : Int)*(I.N : Int) + (j : Int))⟩

def rounded (s : State) (j : Nat) : Int :=
  (2*memAt s (getD s.reg 3+(j : Int))+getD s.reg 22)/(2*getD s.reg 22)

-- A common seam for pc 174 (k=0) or pc 1122 (k=R13).
-- This is deliberately NOT a claim that the seam follows from Reach.
theorem atExit {I : Input} {s : State} {k : Nat} (p : Row I) (z : Nat → Int)
    (hImage : Img p (nodeOfState I s k))
    (hFit : Fits p (nodeOfState I s k) z)
    (hRaw : raw s = ev (nodeOfState I s k) z p)
    (hSpeed : getD s.reg 12 = speed I p) :
    ∃ p' x, Box I p' x ∧ raw s = x p' ∧ getD s.reg 12 = speed I p' := by
  obtain ⟨x, hx, he⟩ := readBox p _ z hImage hFit
  exact ⟨p, x, hx, hRaw.trans he, hSpeed⟩

def CenterFrame (I : Input) (s : State) : Prop :=
  ∃ (p : Row I) (k : Nat), getD s.reg 11 = (p.val : Int) ∧
    getD s.reg 13 = (k : Int) ∧ k ≤ I.v.length ∧ 0 < getD s.reg 22 ∧
    Img p (nodeOfState I s k) ∧ Fits p (nodeOfState I s k) (rounded s) ∧
    getD s.reg 52 = ev (nodeOfState I s k) (rounded s) p ∧
    getD s.reg 12 = speed I p

theorem centerReadback (h : ∀ (I : Input) (s : State),
    Reach I s → s.pc = 1122 → CenterFrame I s) : Readback 1122 := by
  intro I s hr hc
  obtain ⟨p,k,_,_,_,_,hi,hf,ha,hs⟩ := h I s hr hc
  have he : raw s = getD s.reg 52 := by simp [raw, hc]
  exact atExit p (rounded s) hi hf (he.trans ha) hs

def LeafFrame (I : Input) (s : State) : Prop :=
  ∃ p : Row I, getD s.reg 11 = (p.val : Int) ∧ getD s.reg 13 = 0 ∧
    Img p (nodeOfState I s 0) ∧ Fits p (nodeOfState I s 0) (fun _ => 0) ∧
    getD s.reg 57 = ev (nodeOfState I s 0) (fun _ => 0) p ∧
    getD s.reg 12 = speed I p

theorem leafReadback (h : ∀ (I : Input) (s : State),
    Reach I s → s.pc = 174 → LeafFrame I s) : Readback 174 := by
  intro I s hr hc
  obtain ⟨p,_,_,hi,hf,ha,hs⟩ := h I s hr hc
  have he : raw s = getD s.reg 57 := by simp [raw, hc]
  exact atExit p (fun _ => 0) hi hf (he.trans ha) hs

#print axioms rootImg
#print axioms shearImg
#print axioms swapImg
#print axioms euclidImg
#print axioms fixImg
#print axioms readBox
#print axioms atExit
#print axioms centerReadback
#print axioms leafReadback
end PT019Spec.R7Sol

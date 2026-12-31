import Std

namespace A00K41

/-- A lower estimate for the fixed, unpruned KEY-37 net length.
    T ticks make each rational coordinate integral.
    Row 91 is omitted. Each retained arc is overcharged by 2e9 ticks. -/
def T : Nat := 51963714042240
def rows : List Nat := [77,101,103,113,115]
def fee : Nat := 2000000000

def pairFee (w v : Nat) :=
  (((w+v-1) % (8*Nat.gcd w v))+1)*T/(8*w*v)

def inputsOK : Bool := rows.all fun v =>
  (T % (8*v) == 0) && (5*v > 384) &&
  (rows.any fun w => (v != w) && (pairFee v w ≤ fee) &&
      ((((w+v-1) % (8*Nat.gcd w v))+1)*T) % (8*w*v) == 0)

theorem fees_ok : inputsOK = true := by decide

def term (a b v j : Nat) :=
  let k := a*v/T+j
  let l := (8*k-1)*T/(8*v)
  let r := (8*k+1)*T/(8*v)
  min b r - (max a l + fee)
def lower (a b : Nat) :=
  (rows.map fun v => ((List.range 6).map (term a b v)).sum).sum
def cell (k i j : Nat) : Bool :=
  let a := (16*k+i)*(T/384)
  let b := (16*k+j)*(T/384)
  decide (b-a < lower a b)
def four (k : Nat) : Bool :=
  cell k 2 14 && cell k 2 7 && cell k 9 14 &&
    (if k%2 == 0 then cell k 4 14 else cell k 2 12)

set_option maxRecDepth 8000 in
set_option maxHeartbeats 8000000 in
theorem all96 : (List.range 24).all four = true := by decide

theorem no_short (k : Nat) (h : k < 24) : four k = true :=
  (List.all_eq_true.mp all96) k (List.mem_range.mpr h)

def W : List Nat := [24,77,91,101,103,113,115]
def accepts (a d : Nat) : Bool :=
  0 < a && a < d && W.all (fun v =>
    let x := v*a%d
    decide (d ≤ 8*min x (d-x)))

theorem safe25 : accepts 7 25 = true := by decide
theorem safe56 : accepts 11 56 = true := by decide
theorem opposite : 77*11%56 = 7 ∧ 91*11%56 = 49 := by decide
theorem denominatorTest : ((List.range 25).all (fun d =>
    (List.range d).all (fun a => !(accepts a d)))) = true := by decide

#print axioms fees_ok
#print axioms all96
#print axioms no_short
#print axioms safe25
#print axioms safe56
#print axioms opposite
#print axioms denominatorTest

def Y : List Nat := [24,221,245,247,253,271,277]
def otherRows : List Nat := [221,245,247,253,271,277]
def TY : Nat := 7502616787585920
def surviving (v k : Nat) : Bool := !(v == 247 && k%19 == 0)

def charge (v k w : Nat) : Nat :=
  let h := w*(8*k-1)
  let l := (h+4*v)/(8*v)
  if v != w && surviving w l && h+v > 8*v*l && h < 8*v*l+v
    then (((v+w-1)%(8*Nat.gcd v w))+1)*TY/(8*v*w)
    else 0

def contribution (a b v j : Nat) : Nat :=
  let k := a*v/TY + j
  let l := (8*k-1)*TY/(8*v)
  let r := (8*k+1)*TY/(8*v)
  if l < b && a < r && surviving v k then
    if l < a then min r b - a else
      let c := otherRows.foldl (fun z w => max z (charge v k w)) 0
      if c == 0 then 0 else min r b - (l+c)
  else 0

def netY (a b : Nat) :=
  (otherRows.map fun v => ((List.range 11).map (contribution a b v)).sum).sum
def cellY (k i j : Nat) : Bool :=
  let a := (16*k+i)*(TY/384)
  let b := (16*k+j)*(TY/384)
  decide (100*netY a b ≥ 101*(b-a))
def testY (k : Nat) : Bool :=
  cellY k 2 14 && cellY k 2 7 && cellY k 9 14 &&
  (if k%2 == 0 then cellY k 4 14 else cellY k 2 12)
def acceptsY (a d : Nat) : Bool :=
  0 < a && a < d && Y.all (fun v =>
    let x := v*a%d
    decide (d ≤ 8*min x (d-x)))

theorem safeY : acceptsY 4 25 = true := by decide
theorem gridY : ((List.range 25).all (fun d =>
    (List.range d).all (fun a => !(acceptsY a d)))) = true := by decide

def isolatedAt (v k : Nat) : Bool :=
  let a := 8*k + 1
  let d := 8*v
  acceptsY a d && (Y.any fun w => w*a%d == 7*v)

set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8000 in
theorem noIsoY : (Y.all fun v => (List.range v).all (fun k => !(isolatedAt v k))) = true := by decide

#print axioms safeY
#print axioms gridY
#print axioms noIsoY

def quad (k : Nat) := testY k && testY (k+1) && testY (k+2) && testY (k+3)
set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8000 in
theorem fourY0 : quad 0 = true := by decide
#print axioms fourY0
set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8000 in
theorem fourY4 : quad 4 = true := by decide
#print axioms fourY4
set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8000 in
theorem fourY8 : quad 8 = true := by decide
#print axioms fourY8
set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8000 in
theorem fourY12 : quad 12 = true := by decide
#print axioms fourY12
set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8000 in
theorem fourY16 : quad 16 = true := by decide
#print axioms fourY16
set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8000 in
theorem fourY20 : quad 20 = true := by decide
#print axioms fourY20
end A00K41

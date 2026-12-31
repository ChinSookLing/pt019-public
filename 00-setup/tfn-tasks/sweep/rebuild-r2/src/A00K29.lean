import Std

/- PT-019 KEY-29 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K29
set_option autoImplicit false

-- At fixed winding q_i, moving inside the child component leaves
-- the entire parent interval unchanged, including zero-width intervals.
def window {I : Type} (N : Int) (w s q : I → Int) (c A D : Int) : Prop :=
  ∀ i, D ≤ N * (w i * A - (q i + c*s i)*D) ∧
    N * (w i * A - (q i + c*s i)*D) ≤ (N-1)*D

theorem same_winding {I : Type} (N : Int) (w s q q' : I → Int) (c A D : Int)
    (h : ∀ i, q i = q' i) :
    window N w s q c A D ↔ window N w s q' c A D := by
  have e : q = q' := funext h
  rw [e]

-- Certificate for all 975 row starts, indexed by v and z.
-- x = 0 encodes an excluded child time with failing row y.
-- x > 0 encodes the common parent time x/y, with unchanged old windings.
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
def old : List Nat := [1,2,3,4,5,30,42,66,77,105,120,143,182,195]
def row (n a d w : Nat) : Bool :=
  decide (d ≤ n * min ((a*w)%d) (d-(a*w)%d))

def verify (v z x y : Nat) : Bool :=
  let a := 15*z+1
  let d := 15*v
  decide (z < v) && old.contains v &&
  (if x = 0 then old.contains y && !(row 15 a d y)
   else decide (x < y) && row 16 x y 210 &&
    old.all (fun w => row 15 a d w && row 16 x y w &&
      decide (w*a/d = w*x/y)))

def batch (v z : Nat) (ps : List (Nat × Nat)) : Bool :=
  match ps with
  | [] => true
  | (x,y) :: rest => verify v z x y && batch v (z+1) rest

theorem batch_01 : batch 1 0
    [(0,30)] = true := by decide

theorem batch_02 : batch 2 0
    [(0,1),(0,30)] = true := by decide

theorem batch_03 : batch 3 0
    [(0,1),(17,48),(0,77)] = true := by decide

theorem batch_04 : batch 4 0
    [(0,1),(0,30),(0,2),(0,30)] = true := by decide

theorem batch_05 : batch 5 0
    [(0,1),(0,42),(945,2288),(49,80),(0,182)] = true := by decide

theorem batch_06 : batch 30 0
    [(0,1),(0,1),(11,160),(49,480),(0,66),(0,77),(0,5),(0,4),(0,182),(0,66),(0,3),(59,160),(0,5),(209,480),(0,2),(0,2)] = true := by decide

theorem batch_07 : batch 30 16
    [(257,480),(91,160),(0,5),(0,66),(0,3),(865,1232),(0,4),(0,143),(0,5),(2433,2912),(139,160),(0,143),(0,1),(0,1)] = true := by decide

theorem batch_08 : batch 42 0
    [(0,1),(0,1),(0,1),(7,96),(65,672),(0,66),(97,672),(0,30),(0,5),(145,672),(0,4),(0,4),(0,66),(0,77),(0,3),(0,120)] = true := by decide

theorem batch_09 : batch 42 16
    [(257,672),(0,5),(289,672),(0,66),(0,2),(0,2),(0,2),(0,182),(0,143),(0,5),(0,66),(433,672),(0,3),(0,120),(481,672),(0,4)] = true := by decide

theorem batch_10 : batch 42 32
    [(0,4),(0,5),(0,5),(0,30),(0,120),(0,77),(0,182),(0,143),(0,1),(0,1)] = true := by decide

theorem batch_11 : batch 66 0
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,105),(0,120),(113,1056),(43,352),(0,182),(0,105),(0,30),(0,120),(0,5),(0,5),(0,105)] = true := by decide

theorem batch_12 : batch 66 16
    [(0,4),(0,4),(289,1056),(305,1056),(107,352),(0,3),(0,3),(0,3),(0,30),(0,42),(0,5),(0,5),(0,120),(0,143),(481,1056),(0,2)] = true := by decide

theorem batch_13 : batch 66 32
    [(0,2),(0,2),(0,2),(0,2),(0,42),(0,105),(0,182),(0,5),(0,5),(0,143),(0,182),(0,3),(0,3),(0,3),(0,30),(0,42)] = true := by decide

theorem batch_14 : batch 66 48
    [(0,195),(0,4),(0,4),(817,1056),(0,5),(0,5),(0,105),(0,30),(0,120),(0,30),(0,42),(0,105),(961,1056),(0,120),(0,1),(0,1)] = true := by decide

theorem batch_15 : batch 66 64
    [(0,1),(0,1)] = true := by decide

theorem batch_16 : batch 77 0
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(97,1232),(0,66),(0,105),(0,42),(23,176),(0,42),(193,1232),(19,112),(0,66),(0,5)] = true := by decide

theorem batch_17 : batch 77 16
    [(0,5),(39,176),(0,4),(0,4),(0,4),(0,66),(0,42),(0,30),(0,3),(0,3),(0,3),(0,3),(0,30),(0,143),(0,5),(0,5)] = true := by decide

theorem batch_18 : batch 77 32
    [(0,120),(0,42),(545,1232),(0,66),(0,2),(0,2),(0,2),(0,2),(0,2),(0,30),(0,42),(0,143),(0,42),(103,176),(0,5),(0,5)] = true := by decide

theorem batch_19 : batch 77 48
    [(769,1232),(0,66),(0,3),(0,3),(0,3),(0,42),(0,30),(0,42),(0,66),(0,4),(0,4),(0,30),(0,182),(0,5),(0,5),(0,66)] = true := by decide

theorem batch_20 : batch 77 64
    [(0,30),(1041,1232),(0,42),(1073,1232),(99,112),(1105,1232),(0,66),(0,143),(0,1),(0,1),(0,1),(0,1),(0,1)] = true := by decide

theorem batch_21 : batch 105 0
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,30),(0,143),(29,336),(0,42),(0,66),(193,1680),(209,1680),(0,30),(0,42)] = true := by decide

theorem batch_22 : batch 105 16
    [(257,1680),(13,80),(289,1680),(0,66),(0,5),(0,5),(0,5),(0,182),(11,48),(0,4),(0,4),(0,4),(0,30),(0,195),(0,42),(71,240)] = true := by decide

theorem batch_23 : batch 105 32
    [(171,560),(0,3),(0,3),(0,3),(0,3),(0,3),(0,182),(125,336),(0,42),(0,5),(0,5),(0,5),(0,143),(0,42),(0,66),(251,560)] = true := by decide

theorem batch_24 : batch 105 48
    [(769,1680),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,30),(0,195),(929,1680),(9,16),(0,42),(977,1680),(0,5),(0,5)] = true := by decide

theorem batch_25 : batch 105 64
    [(0,5),(0,42),(0,143),(1073,1680),(0,3),(0,3),(0,3),(0,3),(0,3),(167,240),(79,112),(0,42),(1217,1680),(0,4),(0,4),(0,4)] = true := by decide

theorem batch_26 : batch 105 80
    [(0,4),(0,66),(1313,1680),(0,5),(0,5),(0,5),(459,560),(199,240),(0,143),(0,66),(0,42),(0,30),(0,195),(1489,1680),(0,77),(0,42)] = true := by decide

theorem batch_27 : batch 105 96
    [(1537,1680),(0,66),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1)] = true := by decide

theorem batch_28 : batch 120 0
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,30),(0,66),(0,143),(0,195),(0,30),(209,1920),(0,77),(0,143)] = true := by decide

theorem batch_29 : batch 120 16
    [(0,30),(0,42),(0,66),(0,195),(0,30),(0,182),(353,1920),(0,5),(0,5),(0,5),(0,143),(0,182),(0,4),(0,4),(0,4),(0,4)] = true := by decide

theorem batch_30 : batch 120 32
    [(0,30),(529,1920),(109,384),(0,195),(0,30),(0,42),(0,3),(0,3),(0,3),(0,3),(0,3),(0,195),(0,30),(721,1920),(737,1920),(0,5)] = true := by decide

theorem batch_31 : batch 120 48
    [(0,5),(0,5),(0,182),(0,195),(0,30),(0,77),(0,182),(881,1920),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2)] = true := by decide

theorem batch_32 : batch 120 64
    [(0,30),(347,640),(1057,1920),(0,77),(0,30),(0,66),(0,77),(0,5),(0,5),(0,5),(79,128),(0,195),(0,30),(0,42),(0,3),(0,3)] = true := by decide

theorem batch_33 : batch 120 80
    [(0,3),(0,3),(0,3),(0,143),(0,30),(0,182),(459,640),(0,182),(0,4),(0,4),(0,4),(0,4),(0,30),(1489,1920),(301,384),(0,5)] = true := by decide

theorem batch_34 : batch 120 96
    [(0,5),(0,5),(0,66),(0,143),(0,30),(539,640),(1633,1920),(1649,1920),(0,30),(1681,1920),(0,77),(0,195),(0,30),(0,66),(0,182),(1777,1920)] = true := by decide

theorem batch_35 : batch 120 112
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1)] = true := by decide

theorem batch_36 : batch 143 0
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,42),(0,77),(193,2288),(0,66),(0,30),(0,66)] = true := by decide

theorem batch_37 : batch 143 16
    [(257,2288),(0,42),(0,182),(0,30),(321,2288),(337,2288),(353,2288),(0,105),(0,30),(0,120),(0,66),(0,5),(0,5),(0,5),(0,5),(497,2288)] = true := by decide

theorem batch_38 : batch 143 32
    [(513,2288),(0,30),(0,4),(0,4),(0,4),(0,4),(0,4),(0,66),(0,182),(0,42),(673,2288),(0,30),(0,42),(0,3),(0,3),(0,3)] = true := by decide

theorem batch_39 : batch 143 48
    [(0,3),(0,3),(0,3),(0,42),(0,66),(0,105),(0,66),(881,2288),(0,5),(0,5),(0,5),(0,5),(961,2288),(0,42),(0,30),(0,77)] = true := by decide

theorem batch_40 : batch 143 64
    [(0,105),(0,66),(1553,3360),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(1233,2288),(0,66),(0,105)] = true := by decide

theorem batch_41 : batch 143 80
    [(0,66),(0,30),(101,176),(0,105),(0,5),(0,5),(0,5),(0,5),(1409,2288),(0,77),(131,208),(0,66),(0,42),(0,3),(0,3),(0,3)] = true := by decide

theorem batch_42 : batch 143 96
    [(0,3),(0,3),(0,3),(1585,2288),(0,30),(147,208),(0,42),(1649,2288),(0,66),(0,4),(0,4),(0,4),(0,4),(0,4),(1761,2288),(1777,2288)] = true := by decide

theorem batch_43 : batch 143 112
    [(0,120),(0,5),(0,5),(0,5),(0,5),(0,66),(0,195),(0,30),(1921,2288),(149,176),(1953,2288),(179,208),(0,30),(0,120),(0,42),(2033,2288)] = true := by decide

theorem batch_44 : batch 143 128
    [(0,77),(0,195),(0,66),(0,120),(0,66),(2129,2288),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1)] = true := by decide

theorem batch_45 : batch 182 0
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,42),(0,77),(0,120)] = true := by decide

theorem batch_46 : batch 182 16
    [(257,2912),(0,42),(0,30),(0,105),(321,2912),(337,2912),(0,66),(369,2912),(0,30),(401,2912),(0,42),(0,195),(0,143),(465,2912),(0,30),(71,416)] = true := by decide

theorem batch_47 : batch 182 32
    [(593,3360),(0,66),(0,5),(0,5),(0,5),(0,5),(0,5),(0,42),(0,77),(0,195),(0,30),(0,4),(0,4),(0,4),(0,4),(0,4)] = true := by decide

theorem batch_48 : batch 182 48
    [(0,4),(785,2912),(0,120),(817,2912),(0,42),(0,120),(865,2912),(0,66),(0,42),(0,3),(0,3),(0,3),(0,3),(0,3),(0,3),(0,3)] = true := by decide

theorem batch_49 : batch 182 64
    [(0,3),(0,42),(0,66),(0,30),(1089,2912),(0,42),(0,143),(0,5),(0,5),(0,5),(0,5),(0,5),(1217,2912),(0,66),(0,42),(0,30)] = true := by decide

theorem batch_50 : batch 182 80
    [(0,66),(1297,2912),(0,42),(0,195),(0,143),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2)] = true := by decide

theorem batch_51 : batch 182 96
    [(0,2),(0,30),(0,143),(1585,2912),(0,120),(231,416),(0,66),(0,30),(0,42),(1681,2912),(0,120),(0,5),(0,5),(0,5),(0,5),(0,5)] = true := by decide

theorem batch_52 : batch 182 112
    [(0,143),(0,66),(1825,2912),(0,30),(0,105),(0,42),(0,3),(0,3),(0,3),(0,3),(0,3),(0,3),(0,3),(0,3),(0,143),(0,30)] = true := by decide

theorem batch_53 : batch 182 128
    [(2049,2912),(295,416),(0,42),(0,143),(2113,2912),(0,30),(0,4),(0,4),(0,4),(0,4),(0,4),(0,4),(0,143),(0,120),(0,105),(0,42)] = true := by decide

theorem batch_54 : batch 182 144
    [(0,5),(0,5),(0,5),(0,5),(2369,2912),(0,66),(0,120),(2417,2912),(0,30),(0,195),(0,143),(2481,2912),(0,42),(0,66),(0,30),(0,143)] = true := by decide

theorem batch_55 : batch 182 160
    [(0,42),(2577,2912),(2993,3360),(0,77),(0,30),(2641,2912),(2657,2912),(0,195),(0,66),(0,42),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1)] = true := by decide

theorem batch_56 : batch 182 176
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,1)] = true := by decide

theorem batch_57 : batch 195 0
    [(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,30),(0,42),(0,77)] = true := by decide

theorem batch_58 : batch 195 16
    [(0,182),(7,80),(289,3120),(0,143),(107,1040),(0,120),(353,3120),(0,42),(0,105),(433,3360),(0,30),(433,3120),(0,42),(31,208),(0,143),(0,182)] = true := by decide

theorem batch_59 : batch 195 32
    [(171,1040),(0,77),(0,120),(187,1040),(577,3120),(0,5),(0,5),(0,5),(0,5),(0,5),(0,42),(0,77),(47,208),(0,143),(0,4),(0,4)] = true := by decide

theorem batch_60 : batch 195 48
    [(0,4),(0,4),(0,4),(0,4),(0,30),(0,66),(173,624),(881,3120),(0,66),(913,3120),(929,3120),(0,66),(0,42),(0,3),(0,3),(0,3)] = true := by decide

theorem batch_61 : batch 195 64
    [(0,3),(0,3),(0,3),(0,3),(0,3),(0,3),(1121,3120),(0,66),(1153,3120),(0,120),(0,42),(0,143),(0,5),(0,5),(0,5),(0,5)] = true := by decide

theorem batch_62 : batch 195 80
    [(0,5),(0,77),(101,240),(443,1040),(269,624),(1361,3120),(0,77),(1393,3120),(0,42),(0,105),(0,143),(0,2),(0,2),(0,2),(0,2),(0,2)] = true := by decide

theorem batch_63 : batch 195 96
    [(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,30),(0,143),(0,182),(0,42),(133,240),(0,143),(587,1040),(1777,3120)] = true := by decide

theorem batch_64 : batch 195 112
    [(0,120),(603,1040),(0,77),(0,5),(0,5),(0,5),(0,5),(0,5),(0,143),(0,66),(651,1040),(1969,3120),(0,66),(0,42),(0,3),(0,3)] = true := by decide

theorem batch_65 : batch 195 128
    [(0,3),(0,3),(0,3),(0,3),(0,3),(0,3),(0,3),(0,143),(0,66),(731,1040),(0,120),(0,42),(747,1040),(0,105),(2449,3360),(0,4)] = true := by decide

theorem batch_66 : batch 195 144
    [(0,4),(0,4),(0,4),(0,4),(0,4),(0,4),(0,143),(0,120),(0,77),(0,42),(0,5),(0,5),(0,5),(0,5),(0,5),(509,624)] = true := by decide

theorem batch_67 : batch 195 160
    [(197,240),(859,1040),(0,77),(2609,3120),(0,120),(0,143),(0,182),(0,42),(2897,3360),(0,30),(907,1040),(2737,3120),(0,42),(71,80),(557,624),(2801,3120)] = true := by decide

theorem batch_68 : batch 195 176
    [(939,1040),(0,120),(2849,3120),(191,208),(0,66),(0,42),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1),(0,1)] = true := by decide

theorem batch_69 : batch 195 192
    [(0,1),(0,1),(0,1)] = true := by decide

#print axioms same_winding
#print axioms batch_01
#print axioms batch_02
#print axioms batch_03
#print axioms batch_04
#print axioms batch_05
#print axioms batch_06
#print axioms batch_07
#print axioms batch_08
#print axioms batch_09
#print axioms batch_10
#print axioms batch_11
#print axioms batch_12
#print axioms batch_13
#print axioms batch_14
#print axioms batch_15
#print axioms batch_16
#print axioms batch_17
#print axioms batch_18
#print axioms batch_19
#print axioms batch_20
#print axioms batch_21
#print axioms batch_22
#print axioms batch_23
#print axioms batch_24
#print axioms batch_25
#print axioms batch_26
#print axioms batch_27
#print axioms batch_28
#print axioms batch_29
#print axioms batch_30
#print axioms batch_31
#print axioms batch_32
#print axioms batch_33
#print axioms batch_34
#print axioms batch_35
#print axioms batch_36
#print axioms batch_37
#print axioms batch_38
#print axioms batch_39
#print axioms batch_40
#print axioms batch_41
#print axioms batch_42
#print axioms batch_43
#print axioms batch_44
#print axioms batch_45
#print axioms batch_46
#print axioms batch_47
#print axioms batch_48
#print axioms batch_49
#print axioms batch_50
#print axioms batch_51
#print axioms batch_52
#print axioms batch_53
#print axioms batch_54
#print axioms batch_55
#print axioms batch_56
#print axioms batch_57
#print axioms batch_58
#print axioms batch_59
#print axioms batch_60
#print axioms batch_61
#print axioms batch_62
#print axioms batch_63
#print axioms batch_64
#print axioms batch_65
#print axioms batch_66
#print axioms batch_67
#print axioms batch_68
#print axioms batch_69
end A00K29

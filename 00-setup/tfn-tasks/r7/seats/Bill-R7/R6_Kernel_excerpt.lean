/-
PT019-T5-R6 · concatenate the chunked scans from `KernelChunks`.
No `Lean.ofReduceBool`. The scans themselves are `decide` on at most
100 pcs; this file only reassembles the lists.
-/
import KernelChunks

namespace PT019Spec.T5R6

theorem append_reassoc_14 (a b c d e f g h i j k l m n : List Nat) :
    a ++ (b ++ (c ++ (d ++ (e ++ (f ++ (g ++ (h ++ (i ++ (j ++ (k ++ (l ++ (m ++ n))))))))))))
    = a ++ b ++ c ++ d ++ e ++ f ++ g ++ h ++ i ++ j ++ k ++ l ++ m ++ n := by
  simp [List.append_assoc]

theorem store_pieces : storePcs =
    schunk 0 100 ++ schunk 100 100 ++ schunk 200 100 ++ schunk 300 100 ++ schunk 400 100 ++
    schunk 500 100 ++ schunk 600 100 ++ schunk 700 100 ++ schunk 800 100 ++ schunk 900 100 ++
    schunk 1000 100 ++ schunk 1100 100 ++ schunk 1200 100 ++ schunk 1300 48 := by
  -- 14 次 schunk_append，最后 rw (1200+100)=1300，再用 append_reassoc_14
  rw [store_base]
  -- … 见文件 19–49 行 …
  exact append_reassoc_14 (schunk 0 100) (schunk 100 100) (schunk 200 100) (schunk 300 100)
    (schunk 400 100) (schunk 500 100) (schunk 600 100) (schunk 700 100) (schunk 800 100)
    (schunk 900 100) (schunk 1000 100) (schunk 1100 100) (schunk 1200 100) (schunk 1300 48)

theorem storePcs_eq : storePcs =
    [34, 60, 72, 76, 83, 89, 95, 100, 121, 124, 188, 219, 228, 245, 272, 292, 338, 342, 382,
     433, 501, 541, 558, 620, 636, 664, 666, 730, 734, 760, 764, 768, 811, 833, 883, 941, 953,
     970, 1045, 1049, 1064, 1066, 1221, 1224, 1227, 1230, 1270, 1310, 1324] := by
  rw [store_pieces]
  rw [sc_0, sc_100, sc_200, sc_300, sc_400, sc_500, sc_600, sc_700, sc_800, sc_900, sc_1000,
      sc_1100, sc_1200, sc_1300]
  decide

theorem store_count : storePcs.length = 49 := by
  rw [storePcs_eq]; decide

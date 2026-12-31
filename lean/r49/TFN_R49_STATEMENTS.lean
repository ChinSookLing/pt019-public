/-
PT-019 TF-N · R49 · Lean 4 陳述檔 TFN_R49_STATEMENTS（A03 Hesper，2026-12-20 +08）
狀態：IDEA —— 只有形式陳述（`def … : Prop`），沒有證明。
  三條結果 MAIN (A)、(S)、(D) 已由 A00 在紙上裁為專案內 PROOF（R48 topr / mainr 裁定、R49-E 第③步裁定），
  但尚未在 Lean 中證明。本檔無未證占位、無自訂公理、無任何定理；
  每條結果寫成一個命題常量 Stmt_…，供日後證明對接。DEFS v1 凍結，不改。

依存：
· import 與 TFN_R48_v19a.lean（sha256 a9bc2069…）的六個窄 import 完全相同，不加新 import。
· 本專案的 lakefile 沒有 PT019 lib，無法直接 `import` v19a；故將 v19a 中用到的五個定義
  cdist、SafeL、R40Along、GAt、AllFail 逐字複製到命名空間 TFN.R49（文字與 v19a 相同，
  只換命名空間以免日後與 v19a 合併時撞名）。合併時可刪去本檔的副本，改用 TFN.* 原件。
· 位置以列表下標 i < v.length 表示；GIdx N v i := GAt N (v.take i) (v.drop (i+1)) (v.getD i 0)，
  即 v = take i ++ v[i] :: drop (i+1) 這一種切法下的 G(i)。

簡化（因不得加 import 而作的忠實改寫，見各段註）：
· 4sin²(πx) 需要三角函數庫（不在六個窄 import 內）：(S) 對函數 f 參數化，紙面版本是 f x = 4 sin²(π x)。
· √(2p) 需要開方：MAIN (A) 改以 D = √(2p) 為參數（1 ≤ D、D² ≤ 2，p = D²/2），等價於 1/2 ≤ p ≤ 1。
· ⌈log₂ q⌉ 寫為 Nat.size (q − 1)（q ≥ 2 時兩者相等）。
· 多項式以整數係數列表（稠密）表示，係數能量 = 係數平方和；不用 Polynomial 庫。
-/
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.Floor
import Mathlib.Order.WellFounded
import Mathlib.Data.List.Dedup
import Mathlib.Data.Nat.Size
import Mathlib.Data.Prod.Lex

namespace TFN.R49

/-! ### v19a 定義的逐字副本（DEFS v1） -/

/-- 圆距 ‖y‖。 -/
noncomputable def cdist (y : ℝ) : ℝ := min (Int.fract y) (1 - Int.fract y)

/-- D3 Safe：门槛 N 与速度列分离。 -/
def SafeL (N : ℕ) (v : List ℤ) (t : ℝ) : Prop :=
  0 < t ∧ t < 1 ∧ ∀ x ∈ v, (1 : ℝ) / N ≤ cdist ((x : ℝ) * t)

def R40Along (N : ℕ) (v : List ℤ) (s t : ℝ) : Prop :=
  ∀ τ : ℝ, min s t ≤ τ → τ ≤ max s t →
    ∀ x ∈ v, (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * τ)

/-- G：v = a ++ w :: b 删去 w；子列 a ++ b 在门槛 N−1 有强点 s，父题有安全点 t，
    且 s 与 t 之间子列全程放宽安全（同圈父段）。 -/
def GAt (N : ℕ) (a b : List ℤ) (w : ℤ) : Prop :=
  ∃ s t : ℝ, SafeL (N - 1) (a ++ b) s ∧ SafeL N (a ++ w :: b) t ∧ R40Along N (a ++ b) s t

/-- 全员失败：每个删法都接不回。 -/
def AllFail (N : ℕ) (v : List ℤ) : Prop :=
  ∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ¬ GAt N a b w

/-! ### R49 共用小定義 -/

/-- 下標 i 處的 G(i)。 -/
def GIdx (N : ℕ) (v : List ℤ) (i : ℕ) : Prop :=
  GAt N (v.take i) (v.drop (i + 1)) (v.getD i 0)

/-- 列最大值（正速度列；空列記 0）。 -/
def lmax (v : List ℤ) : ℤ := v.foldr max 0

/-- w_i = max_{j≠i} v_j（在整列中刪掉位置 i 後的最大值）。 -/
def wOther (v : List ℤ) (i : ℕ) : ℤ := lmax (v.eraseIdx i)

/-- 內積 c·V。 -/
def dot (c v : List ℤ) : ℤ := (List.zipWith (· * ·) c v).sum

/-- 合法 R49 輸入：q = N − 1 ≥ 3 個正整數速度（可重複，位置可區分）。 -/
def GoodIn (N : ℕ) (v : List ℤ) : Prop :=
  4 ≤ N ∧ v.length = N - 1 ∧ ∀ x ∈ v, 0 < x

/-- 奇係數和短關係：c·V = 0，‖c‖∞ ≤ B，Σ c_j 為奇數（odd coefficient sum，非 ODD 支撐）。 -/
def OddRel (v : List ℤ) (B : ℤ) (c : List ℤ) : Prop :=
  c.length = v.length ∧ dot c v = 0 ∧ (∀ x ∈ c, |x| ≤ B) ∧ Odd c.sum

/-! ### MAIN (A)：加權擊中集不等式（R48 topr/MAIN.md §1；A00 R48 裁定 PROOF） -/

/-- d = ⌈log₂ q⌉ + 6，以 Nat.size (q−1) 表 ⌈log₂ q⌉（q ≥ 2）。 -/
def dA (q : ℕ) : ℕ := Nat.size (q - 1) + 6

/-- B = 199 d。 -/
def BA (q : ℕ) : ℤ := 199 * (dA q : ℤ)

/-- F（位置列）擊中 𝒜 的每一個支撐。 -/
def Hits (v : List ℤ) (B : ℤ) (F : List ℕ) : Prop :=
  ∀ c : List ℤ, OddRel v B c → ∃ j ∈ F, c.getD j 0 ≠ 0

/-- u = max W，W = V ∖ F（按位置），W 空時 0。 -/
def uMax (v : List ℤ) (F : List ℕ) : ℤ :=
  lmax (((List.range v.length).filter (fun j => j ∉ F)).map (fun j => v.getD j 0))

/-- γ_v = max(0, (1 − v/(q w_v))/N)（v 為位置 i 的速度，w_v = wOther）。 -/
noncomputable def gammaA (N : ℕ) (v : List ℤ) (i : ℕ) : ℝ :=
  max 0 ((1 - (v.getD i 0 : ℝ) / (((N - 1 : ℕ) : ℝ) * (wOther v i : ℝ))) / (N : ℝ))

/-- a_v = (1 + q γ_v)/2。 -/
noncomputable def aA (N : ℕ) (v : List ℤ) (i : ℕ) : ℝ :=
  (1 + ((N - 1 : ℕ) : ℝ) * gammaA N v i) / 2

/-- b = 99/100 − 2/q。 -/
noncomputable def bA (N : ℕ) : ℝ := 99 / 100 - 2 / ((N - 1 : ℕ) : ℝ)

/-- M(p) = 2√(2p) − p − 1，以 D = √(2p)、p = D²/2 改寫：M = 2D − D²/2 − 1。 -/
noncomputable def MA (D : ℝ) : ℝ := 2 * D - D ^ 2 / 2 - 1

/-- 式 (A) 左側：Σ_{v∈F} a_v · max(1, p u/(b v))，p = D²/2。 -/
noncomputable def lhsA (N : ℕ) (v : List ℤ) (F : List ℕ) (D : ℝ) : ℝ :=
  (F.map (fun i => aA N v i *
    max 1 ((D ^ 2 / 2) * (uMax v F : ℝ) / (bA N * (v.getD i 0 : ℝ))))).sum

/-- **MAIN (A)**：q = N−1 ≥ 3，正整數速度（可重複）。若 AllFail(N,V)，則對每個擊中 𝒜 的位置集 F
    （互異下標）及每個 p ∈ [1/2,1]（即 D = √(2p) ∈ [1, √2]），有
    Σ_{v∈F} a_v max(1, p u/(b v)) ≥ q M(p)/2。 -/
def Stmt_MainA : Prop :=
  ∀ (N : ℕ) (v : List ℤ), GoodIn N v → AllFail N v →
    ∀ F : List ℕ, F.Nodup → (∀ j ∈ F, j < v.length) → Hits v (BA (N - 1)) F →
      ∀ D : ℝ, 1 ≤ D → D ^ 2 ≤ 2 →
        ((N - 1 : ℕ) : ℝ) * MA D / 2 ≤ lhsA N v F D

/-- **MAIN (A) q ≥ 200 推論**：全敗時，對任何 m ≤ ⌊41q/100⌋ 及任何「最快 m 行」位置集 F
    （F 內每行速度 ≥ F 外每行速度；並列時任取），剩下的慢行內仍有一條
    高度 ≤ 199(⌈log₂ q⌉+6)、係數和為奇數的整關係（支撐避開 F）。 -/
def Stmt_MainA_q200 : Prop :=
  ∀ (N : ℕ) (v : List ℤ), GoodIn N v → 201 ≤ N → AllFail N v →
    ∀ F : List ℕ, F.Nodup → (∀ j ∈ F, j < v.length) →
      F.length ≤ 41 * (N - 1) / 100 →
      (∀ j ∈ F, ∀ k, k < v.length → k ∉ F → v.getD k 0 ≤ v.getD j 0) →
      ∃ c : List ℤ, OddRel v (BA (N - 1)) c ∧ ∀ j ∈ F, c.getD j 0 = 0

/-! ### (S)：同號係數能量條件（R48 mainr/SIGNED.md §1；A00 裁定 PROOF）-/

/-- 乘 (1 − z^s)：係數 c'_n = c_n − c_{n−s}。 -/
def mulOneSub (s : ℕ) (c : List ℤ) : List ℤ :=
  List.zipWith (· - ·) (c ++ List.replicate s 0) (List.replicate s 0 ++ c)

/-- P_i(z) = ∏_{j≠i} (1 − z^{v_j})^{d_j} 的係數列（i ≥ v.length 時即全積 P）。 -/
def polyExcept (v : List ℤ) (d : ℕ → ℕ) (i : ℕ) : List ℤ :=
  (List.range v.length).foldl
    (fun c j => if j = i then c else (mulOneSub (v.getD j 0).toNat)^[d j] c) [1]

/-- P(z) = ∏_j (1 − z^{v_j})^{d_j}。 -/
def polyAll (v : List ℤ) (d : ℕ → ℕ) : List ℤ := polyExcept v d v.length

/-- 係數能量 Σ_n |[z^n]P|²。 -/
def energy (c : List ℤ) : ℤ := (c.map (fun x => x ^ 2)).sum

/-- 步長 s、起點 n、長 l 的等差列上，係數全非零且全部同號。 -/
def SignRun (c : List ℤ) (s n l : ℕ) : Prop :=
  (∀ k, k < l → 0 < c.getD (n + k * s) 0) ∨ (∀ k, k < l → c.getD (n + k * s) 0 < 0)

/-- L 為最長同號等差列的長度（單點長 1；P_i 常數項為 1，故 L ≥ 1 存在）。 -/
def IsMaxRun (c : List ℤ) (s L : ℕ) : Prop :=
  1 ≤ L ∧ (∃ n, SignRun c s n L) ∧ ∀ n l, SignRun c s n l → l ≤ L

/-- r_i = max(0, 1/N − v_i/(N q w_i))（i ∈ T），否則 1/q。 -/
noncomputable def rS (N : ℕ) (v : List ℤ) (T : List ℕ) (i : ℕ) : ℝ :=
  if i ∈ T then
    max 0 (1 / (N : ℝ) - (v.getD i 0 : ℝ) / ((N : ℝ) * ((N - 1 : ℕ) : ℝ) * (wOther v i : ℝ)))
  else 1 / ((N - 1 : ℕ) : ℝ)

/-- b_i = (f(1/q)^{d_i} + f(r_i)^{d_i})/2；紙面 f x = 4 sin²(π x)。 -/
noncomputable def bS (f : ℝ → ℝ) (N : ℕ) (v : List ℤ) (T : List ℕ) (d : ℕ → ℕ) (i : ℕ) : ℝ :=
  (f (1 / ((N - 1 : ℕ) : ℝ)) ^ d i + f (rS N v T i) ^ d i) / 2

/-- **(S)**（對 f 參數化；紙面命題為 Stmt_S (fun x => 4 * Real.sin (π * x) ^ 2)）：
    q = N−1 ≥ 3，正整數速度，非空目標集 T；若每個 i ∈ T 都不能接回，則對所有正整數冪次 d
    1 < Σ_i b_i E_i/E ≤ Σ_i b_i / λ_i^{d_i}，λ_i = f(1/(2(L_i+1)))。求和取全部位置。 -/
def Stmt_S (f : ℝ → ℝ) : Prop :=
  ∀ (N : ℕ) (v : List ℤ), GoodIn N v →
    ∀ T : List ℕ, T ≠ [] → (∀ i ∈ T, i < v.length) → (∀ i ∈ T, ¬ GIdx N v i) →
      ∀ d : ℕ → ℕ, (∀ i, 1 ≤ d i) →
        ∀ L : ℕ → ℕ, (∀ i, i < v.length → IsMaxRun (polyExcept v d i) (v.getD i 0).toNat (L i)) →
          1 < ((List.range v.length).map (fun i =>
                bS f N v T d i * (energy (polyExcept v d i) : ℝ) / (energy (polyAll v d) : ℝ))).sum ∧
          ((List.range v.length).map (fun i =>
                bS f N v T d i * (energy (polyExcept v d i) : ℝ) / (energy (polyAll v d) : ℝ))).sum
            ≤ ((List.range v.length).map (fun i =>
                bS f N v T d i / (f (1 / (2 * ((L i : ℝ) + 1)))) ^ d i)).sum

/-- **(S) 的 q ≥ 19 高度 1 推論**（SIGNED.md §4 最短讀法，d = 1，T = 全體）：全敗時有係數在
    {−1,0,1} 的關係 c·V = 0，兩側皆非空（即兩個不相交非空位置集速度和相等），係數和為奇
    （兩邊項數一奇一偶），非零項數亦為奇。 -/
def Stmt_S_q19 : Prop :=
  ∀ (N : ℕ) (v : List ℤ), GoodIn N v → 20 ≤ N → AllFail N v →
    ∃ c : List ℤ, c.length = v.length ∧ (∀ x ∈ c, x = -1 ∨ x = 0 ∨ x = 1) ∧ dot c v = 0 ∧
      (∃ x ∈ c, x = 1) ∧ (∃ x ∈ c, x = -1) ∧ Odd c.sum ∧ Odd (c.filter (fun x => x ≠ 0)).length

/-! ### (D)：指定位置的點判據（R49-E §4；A00 R49 第③步裁定 PROOF） -/

/-- ε = min((b−a)/2, 1/(2Nw))，a = 1/N，b = 1/q，w = max V。 -/
noncomputable def epsD (N : ℕ) (v : List ℤ) : ℝ :=
  min ((1 / ((N - 1 : ℕ) : ℝ) - 1 / (N : ℝ)) / 2) (1 / (2 * (N : ℝ) * (lmax v : ℝ)))

/-- β = b − ε。 -/
noncomputable def betaD (N : ℕ) (v : List ℤ) : ℝ := 1 / ((N - 1 : ℕ) : ℝ) - epsD N v

/-- C_ij = g_ij ⌊(v_i + v_j − 1)/(N g_ij)⌋，g_ij = gcd(v_i, v_j)（正整數，ℤ 除法即取整）。 -/
def CD (N : ℕ) (vi vj : ℤ) : ℤ :=
  (Int.gcd vi vj : ℤ) * ((vi + vj - 1) / ((N : ℤ) * (Int.gcd vi vj : ℤ)))

/-- **(D_i)**：q = N−1 ≥ 3，正整數速度。若位置 i 接不回（¬G(i)），則對每個實數 u，
    Σ_{j≠i} 1[y_j(u) ≤ β] + 1[y_i(u) < R_i] ≥ 1，即：某保留行 y_j(u) ≤ β，或 y_i(u) < R_i。
    R_i = max_{j≠i}(C_ij − v_i β)/v_j；「y < max」按定義展開為「∃ j≠i，y < (C_ij − v_i β)/v_j」。 -/
def Stmt_D : Prop :=
  ∀ (N : ℕ) (v : List ℤ), GoodIn N v →
    ∀ i, i < v.length → ¬ GIdx N v i →
      ∀ u : ℝ,
        (∃ x ∈ v.eraseIdx i, cdist ((x : ℝ) * u) ≤ betaD N v) ∨
        (∃ x ∈ v.eraseIdx i,
          cdist ((v.getD i 0 : ℝ) * u) <
            ((CD N (v.getD i 0) x : ℝ) - (v.getD i 0 : ℝ) * betaD N v) / (x : ℝ))

/-- (D) 對全敗的讀法：全敗 ⇒ 每個位置、每個 u 都滿足 (D_i)。 -/
def Stmt_D_AllFail : Prop :=
  ∀ (N : ℕ) (v : List ℤ), GoodIn N v → AllFail N v →
    ∀ i, i < v.length → ∀ u : ℝ,
        (∃ x ∈ v.eraseIdx i, cdist ((x : ℝ) * u) ≤ betaD N v) ∨
        (∃ x ∈ v.eraseIdx i,
          cdist ((v.getD i 0 : ℝ) * u) <
            ((CD N (v.getD i 0) x : ℝ) - (v.getD i 0 : ℝ) * betaD N v) / (x : ℝ))

end TFN.R49

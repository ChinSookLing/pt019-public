Kimi · 梅玫色

1. **pass_iff — TEST**。设 z = qd + r（r = z % d）：r = 0 时由 hz 得 q ≤ v，k = q 处 Near 成立（两式同为 Nz < Nz + d），Pass 因 min(0, d) = 0 亦假，两侧同假；r > 0 时 z = qd + r ≤ vd 迫使 q < v，故 q+1 ≤ v 合法，仅 k = q、q+1 可能 Near，¬Near 分别等价 d ≤ N·r 与 d ≤ N·(d−r)，合取即 d ≤ N·min(r, d−r)；k 越出 {q, q+1} 自动 ¬Near，N = 0 时两侧同假。

2. **clock_exists — TEST**。period [] = 1 > 0 且成员量词空虚；归纳步 v · period vs 由 Positive 与归纳假设保正，头行整除显然、尾行经 dvd 传递；重复行不影响。

3. **weight_eq — TEST**。Valid 给 x.v ∈ V，Clock 给 x.v ∣ L，Nat.mul_div_cancel' 直接得等式（x.v = 0 会迫使 L = 0，与 0 < L 矛盾，故除数实为正）。

4. **weight_pos — TEST**。由 weight_eq：x.v · w = L > 0，若 w = 0 则积为 0，矛盾。

5. **reached_valid — TEST**。对 Reach 归纳：start 的 Valid 是前提，step 的 Valid V y 是前提，Join 不进结论；两构造子方向无误。

6. **at_zero — TEST**。c = N · 0 · w = 0 纯代数，w 为全函数，无需 Clock/Valid，成立。

7. **at_one — TEST**。k = v 代入：c = N · x.v · w = N · (x.v · w) = N · L（weight_eq），仅重结合。

8. **near_iff — TEST**。w > 0（weight_pos）使乘 w 保严格不等双向；x.v · w = L 化简：第一式 ⟺ N·L·a < (c + w)·d = e·d，第二式 ⟺ c·d < N·L·a + w·d；N、a、d 无需正性（N = 0 时两侧同等价于 0 < d），核对一致。

9. **max_bounded — TEST**。{n : P n} ⊆ [0, b] 有限非空必有最大值；b = 0 分支唯一候选 n = 0，b+1 分支按 P (b+1) 成立与否取 m = b+1 或降界递归，界严格递减。Prop 值 P 无 DecidablePred，数学上为经典真，Lean 侧已编译。

10. **exit_clock — TEST**。e·(N·x.v) = (N·x.k·w + w)·N·x.v = N·L·(N·x.k) + N·L = N·L·(N·x.k + 1)，全程只用 x.v·w = L，不除 N；N = 0 时两侧皆 0。

11. **nonempty_of_size — TEST**。length = N − 1 ≥ 1（由 2 ≤ N），V ≠ [] 取头元即证；无需 Positive，空表被 hs 排除。

12. **third_control — TEST**。逐项验算：(a) 4·(1·1) = 4 < 4·0 + (1+3) = 4 假，严格交接取等即败，¬Join 成立；(b) 4 < 5 成立；(c) 16 < 12 + 7 = 19 成立；(d) v = 4 行 z = 4、r = 0，4·0 < 4，Pass 败故 ¬Safe；(e) 链 (1,0)→(4,1)→(3,1) 用 (b)(c)，各步 Valid 成立；(f) 5/12：余数 5、3、8，4·min = 20、12、16 均 ≥ 12（v = 3 行取等合法）；(g) 可达集闭包仅 {(1,0),(3,0),(4,0),(4,1),(3,1)}，无 k = v，¬Full 成立。

13. **extra_speed_control — TEST**。链 (1,0)→(2,1)：0 < 1、2 < 3 成立；(2,1)→(1,1)：1 < 2、4 < 5 成立，达 (1,1) 得 Full 2 [1,2]；length+1 = 3 ≠ 2，在 NoPermanent 定义域之外，是对照而非反例。

13 条全部 TEST，无 GAP、无 COUNTEREXAMPLE。
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
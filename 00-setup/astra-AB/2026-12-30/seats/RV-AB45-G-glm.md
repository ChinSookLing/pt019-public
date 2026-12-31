GLM · 靛藍

逐条复核（编译正确性以 Hesper 离线重放两遍 PASS 为准；以下核对陈述语义与数学内容）：

1. `pc_iff` — TEST。¬pass = ¬(d ≤ N·min) = N·min < d，严格不等；pass 含取等（d = N·min 算安全），与「永久陪伴（严格 <1/N）」等价，量化 0<a<d 覆盖全部有理时间（含未约分，冗余无害）。
2. `base_mem` — TEST。归纳步骤经 `List.mem_cons` 归到 omega，边界 h=0、h=N+1 均排除。
3. `base_info` — TEST。Nodup、长度、总和三件齐；2·sum = n²+n 即 n(n+1)，succ 情形 omega 足够。
4. `hole` — TEST。filter 成员拆解，与「0<h≤N ∧ h∉V」一致。
5. `large` — TEST。直接拆解。
6. `uniqueH` — TEST。filter 保 Nodup，引用 `base_info` 的 Nodup 分量。
7. `perm_sum` — TEST。swap 情形 y+(x+s) 与 x+(y+s) 由 omega 关闭，正确。
8. `perm_of_set` — TEST。nil 情形若 W 非空则 same x 给矛盾；cons 情形 y=x 用 du 与 not_mem_erase 双向证假，y≠x 分支改写链正确。
9. `balance` — TEST。计数：|holes|+|b|=N、|big|+|s|=N−1、|s|=|b| ⟹ |holes|=|big|+1；总和：V.sum+holes.sum = base.sum+big.sum，乘 2 即得。全部经 perm_sum 与 append 分拆，无自然数减法、无截断；只取互异正数（du、pos）、长度 N−1（len）齐备。
10. `cost_le` — TEST。2h−N ≤ h（h≤N），逐项求和 ≤ |H|·N；omega 处理截断减法正确（2h<N 时 cost=0 不妨害上界）。
11. `row_aux` — TEST。核心步骤核对：商 v/h 互异且 ≥2（h≤N<v）；m=1 时非空 H 由 v ≤ x ≤ N < v 矛盾；max 商 k+1 存在时，对 erase 用 IH，成本合并 |erase|≤k−1 与 cost_le、以及 hi（N<2h）给出的严格 k·N < 2kh = 2(v−h)，恰好补足「被移除行」的余量，严格性来源正确。below 的证明用 eq_of_mul_eq_mul_left 排除同商元素，无漏洞。空组、商 2（k=1）、h=N 边界均在 strictness 覆盖内。
12. `row` — TEST。group 是 filter，条件从 mem_filter 完整取出，m:=v 配 div_le_self 合法。
13. `charge_sum` — TEST。逐行 row 累加，L≠[] 保证尾递归基；同一 v 对多个 h 计入无碍（debit 内部求和）。
14. `sum_cons_debit` — TEST。cons 拆分与 col 定义逐项对齐，if 条件的 by_cases 完备。
15. `column_lower` — TEST。若 N<2h，存在 v 被 h 整除，其项 cost=2h−N ≥0，col ≥ 2h−N；用 perm_cons_erase 抽出该 v 的项正确。else 情形 2h≤N 平凡。
16. `all_columns` — TEST。方向核对：LHS 每个 h 只计一次 2h，RHS 允许 debit 中同一 v 被多个 h 计入——不等式方向 2·H.sum ≤ |H|·N + Σdebit 正是 B1 所需，合并 column_lower 与 sum_cons_debit 的代数无误。
17. `forced` — TEST。1<h 由 N≥2 与 N<2h 得出；v%h≠0 时由 min ≥ 1 与 h≤N 推出 pass 成立、矛盾，故 h∣v（这是 PC 第一次被实质使用，即 t=1/h 的整除强制）；v≠h ⟹ v/h ≥ 2 ⟹ v ≥ 2h > N，入 big。h=1 被 nn+high 排除，无特例遗漏。
18. `small_pass` — TEST。v(2N+1) ≡ 2Nr+v (mod 2Nh) 的恒等式正确；上界 2Nr+v ≤ 2Nh−2N+N < 2Nh 与下界 2h ≤ 2Nr+v（r=0 时用 v/h≥2、v≠h；r≥1 时用 2h≤N）均成立，min ≥ 2h ⟹ N·min ≥ d。此条只验折距；分子合法性（2N+1<2Nh 需 h≥2）在 exists_large 检查，分工与清单一致。
19. `exists_large` — TEST。反证 big=[]：先由 forced 排除 N<2h 得 2h≤N；h=1 特例用 t=1+1/(2N)（即 a=1,d=2N，mod 1 折叠），v≠1 ⟹ min ≥ 2 ⟹ pass 成立矛盾；h≥2 用 small_pass 的 t=(2N+1)/(2Nh)，前提 2N+1<2Nh 由 h≥2 保证。低缺速候选（2h≤N）覆盖完整。
20. `even_base` — TEST。N(N−1) 为偶数的标准奇偶消去，经 base_info (N−1) 得出，无截断。
21. `B1` — TEST。逐步合并核对：2E = 2N + 2·big.sum − 2·holes.sum（由 balance 与 even_base，omega 以 Nat 截断语义证明，故字面为真）；2·holes.sum ≤ |H|·N + Σdebit（all_columns）；Σdebit + 2|B|·N < 2·big.sum（charge_sum，big≠[] 由 exists_large 得）；合并得 2E > |H|·N 严格（严格性来自 charge_sum 的单行严格）。|H| = |B|+1 ≥ 2 ⟹ E > N。第四条：3·holes.sum = 2·holes.sum + holes.sum ≤ 2·holes.sum + |H|·N < 2·holes.sum + 2E = 2N + 2·big.sum，展开 3E = 3N+3·big.sum−3·holes.sum 即得 big.sum + N ≤ 3E。E 的减法：因已证 2E > N|H| ≥ 2N，excess 在 PC 假设下实际无截断。假设未要求反例极小，与注记一致。
22. `B5` — TEST（条件式）。代数链：q 由 b3、b4 合成 N(Q+2φ) < 5·big.sum；totient 乘 N、q 乘 r、cap 乘 r 三条合并得 N²d + 5rN < 5r(big.sum+N) ≤ 15rE，正确。但 b3、b4、totient 三个数值前提依赖未形式化的 B2–B4 与互质计数，本条只是条件式承接。

**B1 是否补上上一卡 GAP：是。** 上一卡的 GAP 在于旧 B1（E ≥ N|H|/2）被当作纯计数事实，而 {1,…,N−2, N+1}（E=2<N）证伪纯计数版本。本卡 B1 显式假设 PC，并经由 forced（t=1/h 的整除强制）与 exists_large 实质使用永久陪伴，得到严格更强的 2E > N|H| 与 E > N；该反例集存在公共安全时刻（¬PC），不再落在定理适用范围内。缺口已在正确的位置（PC 假设 + forced 步骤）补上。链 B 整体仍为条件式：B5 的 b3/b4/totient 与 B2–B4、互质计数尚未形式化，属 OPEN。

**总计：22 条 TEST（0 GAP、0 COUNTEREXAMPLE），其中 B5 为条件式 TEST；链 B 的 Lean 补证部分通过本次审读，B2–B4 形式化与 TF 主体维持 OPEN。**

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
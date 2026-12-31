Kimi · 梅玫色

**驗收與總和 9 條**

1. `pc_iff` — TEST。PC⇔¬∃(a,d) 純邏輯雙向，byContradiction 閉合；`pass` 用 ≤，取等算安全，與題設「取等合法」一致。備註：PC 對所有 0<a<d（含非既約）量化，因 pass 在 (a,d)→(ka,kd) 縮放下不變，與既約版等價；此橋接為紙面事實，不影響本檔（PC 僅作假設）。
2. `base_mem` — TEST。歸納 + omega，membership 兩端對齊。
3. `base_info` — TEST。Nodup／長度／2Σ=n²+n 三項同證，重寫鏈正確。
4. `hole` — TEST。filter membership 展開即得。
5. `large` — TEST。同上。
6. `uniqueH` — TEST。`Pairwise.filter` 保持 Nodup。
7. `perm_sum` — TEST。Perm 歸納四情形完備，swap 由加法交換閉合。
8. `perm_of_set` — TEST。erase 歸納標準，兩側 Nodup 均用上，無空洞。
9. `balance` — TEST。s/b 經 perm_of_set 對齊（用到正性），長度與總和兩條方程全加法、無截斷減法；|H|=|B|+1 與 2ΣV+2ΣH=N²+N+2ΣB 成立。

**單行上界 4 條**

10. `cost_le` — TEST。cost=2h−N≤N（h≤N），Nat 截斷在此方向無害。
11. `row_aux` — TEST。商互異由 `eq_of_mul_eq_mul_left` 保證；m=1 逼出空組；found 支對最大商留精確 cost、其餘用 N 高估，嚴格性來自 k·N<2kh（k≥1）；商 2、h=N、空組邊界均被 bound 覆蓋。
12. `row` — TEST。group 過濾後滿足 valid，m=v 由 `div_le_self` 給出，debit+2N<2v。
13. `charge_sum` — TEST。逐行嚴格不等式累加，L 非空保證嚴格，單例分支正確。

**全部關聯 3 條**

14. `sum_cons_debit` — TEST。filter_cons 分情形，線性恒等。
15. `column_lower` — TEST。¬(N<2h) 支由 2h≤N 直接得；另一支取出見證後 col≥2h−N；同一 v 被多列計入只放大 col，方向安全。
16. `all_columns` — TEST。對 H 歸納，sum_cons_debit 拆列後 omega 匯總，不等式方向正確。

**永久陪伴 3 條**

17. `forced` — TEST。t=1/h（h≥2 由 N≥2、N<2h 得）；v%h≠0 時 min≥1 與 fail 矛盾得 h|v；v≠h 且商≥2 推出 v≥2h>N 入 big。整除限制（forced）落實。
18. `small_pass` — TEST。折距驗證完整：v(2N+1)≡2Nr+v (mod 2Nh)，r=0 支用商≥2（v≠0、v≠h），min≥2h 成立；分子合法性確實留給 `exists_large`，與註釋一致。
19. `exists_large` — TEST。big 空 ⇒ 全 ≤N ⇒ h 低；h=1 用 (1,2N)，h≥2 用 (2N+1,2Nh)（a<d 由 4N≤2Nh），低缺速兩候選均閉合。

**結論 3 條**

20. `even_base` — TEST。經 base_info(N−1) 與 succ_mul 得 2·(N(N−1)/2)=N(N−1)。
21. `B1` — TEST。lows+highs（嚴格）+balance 合成 |H|N+2ΣH<2ΣB+2N ⟺ |H|N<2E；|H|=|B|+1≥2 給出 2N≤|H|N<2E ⇒ N<E；ΣB+N≤3E 由 ΣH≤|H|N 與恒等式推出；excess 的 Nat 減法由 omega+even_base 正確處理。嚴格式 2E>N|H| 與 E>N 均成立，且不以極小反例為前提。
22. `B5` — TEST（條件式）。b3/b4/totient 作前提：N(Q+2φ)<5ΣB、N²d<(Q+2φ)Nr<5rΣB、ΣB≤3E−N 合成 N²d+5rN<15rE；B2–B4 與互質計數未形式化，屬明示條件，不計 GAP。

**末兩行**

- B1 補上一卡 GAP：是。舊 GAP 是把 E≥N|H|/2 當純計數；新 B1 以 PC 為前提、經 `forced`（t=1/h）驅動，結論更強且嚴格。GLM 反例 {1,…,N−2,N+1}（E=2）在新框架下推出 ¬PC（N≥3 時 |H|N≥2N>4=2E），即該表必存在共同安全時刻——反例由「補證的反證」轉為「補證的印證」。此 GAP 閉合。
- 總計：22/22 TEST（B5 為條件式 TEST），0 GAP，0 COUNTEREXAMPLE。編譯層依 Hesper 離線重放兩遍 PASS、公理僅 propext／Classical.choice／Quot.sound；本席複核範圍為紙面邏輯層。勘誤（193 表最小餘量 1/58）接受，僅涉旁注數字。鏈 B 餘 B2–B4 形式化與互質計數；鏈 A 兩優先項仍屬紙面 IDEA；WHY、TF-N、TF 維持 OPEN。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
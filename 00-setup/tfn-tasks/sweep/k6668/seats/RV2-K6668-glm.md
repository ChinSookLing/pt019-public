GLM · 靛藍

## 共同區（14 條）

1. **Relay66.src** — TEST：對 Path 歸納時動機固定起點 x，nil 分支直接取出 Valid V x，step 分支由歸納假設傳遞，任意長度均覆蓋。
2. **Relay66.dst** — TEST：nil 分支 y=x 用假設，step 分支的 Valid V z 恰為終點 z 的有效性，兩個構造子各自完備。
3. **Relay66.glue** — TEST：對 r 一般化 i 歸納，succ 分支先用 h.1 得 mark a i→mark a (i+1)，再以 append 接上遞歸所得的 mark a (i+1)→b，同一 P 貫穿。
4. **Relay66.toTrace** — TEST：nil 給空 Trace 與 x.k=0 起點，step 分支以 .next 反序添邊，新邊用 f、舊邊用 mem_cons 拆分後沿用歸納假設，P 逐邊繼承成立。
5. **Relay66.half_c** — TEST：由 c 的展開得 2c=N·(2k·w)，以 he:2k=v 改寫後用 weight_eq（y.v·w=L）即得 N·L，前提僅需 Clock 與 Valid。
6. **Relay66.follow** — TEST：Reach 對 Join 邊封閉（.step ih hv j），由任意已可達起點逐邊歸納，不需額外條件。
7. **Relay67.path_iff** — TEST：正向由 Path 生成具體邊列（.next 反序，mem_cons 拆 P 條件），反向對 Leg 歸納、以 mem_cons_of_mem 限制 P 重建 Path，兩向皆覆蓋任意 P。
8. **Relay67.leg_trace** — TEST：Leg 的邊本就反序存放，nil 時 E=[]++D=D 直接取出，next 分支 (y,z)::(G++D)=((y,z)::G)++D 定義相等，任意 D 均成立。
9. **Relay67.chunks_trace** — TEST：對 r 一般化 i、E、D 歸納，succ 分支先用 leg_trace 得 K++D 的 Trace，再由 ih 得 G++(K++D)，以 append_assoc 重排為 (G++K)++D，遞歸索引 i+1 正確。
10. **Relay67.cross** — TEST：start 分支由 y.k=0 與 Positive 得矛盾；next 分支若 x.v≤q·x.k 則遞歸（Relay65.left_half 給左半圈條件），否則新邊 (x,y) 本身滿足 Across（左端 q·k<v 嚴格、右端 y.v≤q·y.k 取等合法、成員性由 :: 直接給出）。
11. **Relay67.force_at** — TEST：由 u:2b.k=b.v 與 q≥2 經 omega 得 b.v≤q·b.k，套用 cross（不需 q≤N，q 可大於 N），成員性用於 fit e he 後結論確實未明列，與簽名一致。
12. **Relay67.forget** — TEST：逐邊歸納，只把 P y z 換成 trivial（AnyEdge=True），Valid 與 Join 原樣保留。
13. **Relay68.eq_slack** — TEST：slack 定義為 Nat 減法 A·e.2.v−B·e.1.v，room（fits_id）給出 B·e.1.v<A·e.2.v，Nat.sub_add_cancel 在此前提下無截斷還原。
14. **Relay68.needs_source** — TEST：對 Fixed 三構造子歸納，one 分支對 1∈V 分情況，hard 分支直接給 Hard 見證，via 分支的第三、四析取分別沿 ih 或以當前 e 的 e.1.v∉V 給出，未假設 Half，兩個越界析取完整。

## 單席區（10 條）

15. **Relay66.split_trace** — TEST：Split 展開得 Last 與 Pieces，glue 得 mark a 0→b 的 Path，(mark a 0).k=0 使 toTrace 可用，Half 的第三分量由 hb.2.1（2b.k=b.v）供給，對任意 P 的邊列表存在性成立。
16. **Relay66.mark_lt** — TEST：2(i+1)<a 經 omega 保證 i+1≤a（兩標點均 Valid），第一嚴格式用 k 與 w>0 的雙正乘法，第二式用 weight_eq 把 a·w 換成 L 後與 2(i+1)<a 相乘（右端 N·L 取等不算嚴格，此處確為嚴格）。
17. **Relay66.parts** — TEST：對 r 一般化 i 歸納，succ 分支由 mark_lt 與 half_c 經 omega 得 c(mark a (i+1))<c b，套 cut（wide 的界 i+1≤a 由 2(i+r+1)<a 供給）分裂路徑，餘段界 2(i+1+r)<a 由同一假設 omega 得出。
18. **Relay67.at5** — TEST：手驗兩見證（9/1→5/1 與 14/2→5/1，右端 5≤5·1 取等合法、3(jv−ku)=12<14 與 12<19）；排他性上，x.v=5 被 a:5k<v 迫 k=0 後 Join 無解，其餘 (x.v,y.v,k) 組合經 Join 不等式 3(jv−ku)<v+u 全部排除，k≤6 的枚舉上界由 a 與 v≤14 經 omega 證得，窮盡成立。
19. **Relay67.at4** — TEST：手驗 5/1→14/4（3(4·5−14)=18<19、14≤16、8≤14）；y.v=5 或 9 的候選在 Join 的 3(jv−ku)<v+u 下逐一矛盾（如 (14,k)→(5,2) 需 k≥5 但 a 迫 k≤4），兩端排他。
20. **Relay67.at3** — TEST：手驗 14/4→9/3（3(42−36)=18<23、9≤9 取等合法、6≤9）；y.v=5、14 及 y=(9,4) 的組合經 Join 不等式排除（(14,3)→(9,3) 得 45<23 失敗），唯一解成立。
21. **Relay67.at2** — TEST：b、c 聯立迫 y.v=2y.k，y.v∈{5,9,14} 中僅 14 為偶數故 y=(14,7)；x.v=9 時 Join 給 3(63−14k)<23 迫 k≥4 而 a 迫 k≤4，k=4 唯一（3·7=21<23 驗證通過），x.v=5、14 分別矛盾。
22. **Relay68.forced_target** — TEST：直接對 Fixed 的三個構造子作 cases 提取終點——one 給 v=1，hard 由 slack+B≤A（B≥0）得 slack≤A，via 用 l.1，終點均為 e.2.v=v 且 e∈E，非由計數倒推。
23. **Relay68.count_subset** — TEST：對 X 歸納一般化 Y，a∈Y 後 X⊆Y.erase a（Nodup 保證 a∉X，mem_erase_of_ne 轉移成員性），length_erase_of_mem 與 omega 收尾，Y 允許重複。
24. **Relay68.W_D3** — TEST：此為對 W=[2,4,23,25,30] 在 (p,q)=(1,7) 的獨立 decide 證明，非由 2/5 改表見證推出；非作者重編已過，Pass 逐對比較左端與 d 時取等合法，與補審單要求一致。

重放認列段屬 A03 驗收事項，非本席數學條目，未計入。

總計：24 條 — TEST 24 · GAP 0 · COUNTEREXAMPLE 0。
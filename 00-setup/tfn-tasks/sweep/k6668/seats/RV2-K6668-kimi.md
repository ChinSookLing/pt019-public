Kimi · 梅玫色

重放認列：採認 logs 下兩份原版重放作委託雙遍（KEY-54 先例），雜湊不變，無異議。

## 共同區（14 條）

1. **Relay66.src** — TEST：對 Path 歸納，nil 直接給起點 Valid，step 由 ih 沿任意 P、任意長度回傳起點有效性。
2. **Relay66.dst** — TEST：cases 分治 nil（終點即起點）與 step（末步 Valid z），兩構造子終點有效性齊備。
3. **Relay66.glue** — TEST：對 r 歸納且 generalizing i，r+1 拆 h.1 與 ih h.2 後 append，r=0 末段即 Path 本身，任意 i、r 索引正確。
4. **Relay66.toTrace** — TEST：空路給空列 Trace.start（用 hx: k=0），step 以 cons 逆序添邊，mem_cons 分流新邊 P 與舊邊逐邊繼承。
5. **Relay66.half_c** — TEST：由 c=N·k·w 展開 2c=N·(2k)·w，代入 2k=v 與 weight_eq（共同倍數 v·w=L）得 N·L，刻度等式無缺口。
6. **Relay66.follow** — TEST：歸納中 ih 即前任點 Reach，step 以 Valid+Join 續走一格，任意已可達起點成立。
7. **Relay67.path_iff** — TEST：正向歸納造 Leg 並逐邊帶 P，反向對 Leg 歸納以 mem_cons 拆首邊重建 Path，雙向完備。
8. **Relay67.leg_trace** — TEST：Leg.next 在表頭 cons 與 Trace 逆序一致，[]++D 定義歸約為 D，任意前綴 D 與空段皆由歸納覆蓋。
9. **Relay67.chunks_trace** — TEST：E=G++K 經 append_assoc 改結合方向，ih 接 leg_trace 所得 K++D，遞歸索引 i+1 正確。
10. **Relay67.cross** — TEST：start 與 Positive 矛盾；回溯首個嚴格左側點即交跨邊，左嚴（lt_of_not_ge）右閉（hy），一般 q 無需 q≤N，成員性由原列表 head/cons 保證。
11. **Relay67.force_at** — TEST：Half 端點 2b.k=b.v 配 q≥2 得 b.v≤q·b.k，cross 取 e∈E 後 Fits 給 Fit；q>N 無礙，成員性雖不入結論但已足供下游。
12. **Relay67.forget** — TEST：逐構造子重造 Path，僅將 P 換 AnyEdge（trivial），Valid 與 Join 原樣保留。
13. **Relay68.eq_slack** — TEST：room（fits_id）給 B·v₁<A·v₂ 嚴格式，Nat.sub_add_cancel 還原，Nat 減法無截斷。
14. **Relay68.needs_source** — TEST：對 Fixed 歸納，one 分情形、hard 給第二析取、via 把來源越界轉成邊 e 的見證，未假設 Half 時兩個越界析取齊備。

## 單席區（10 條）

15. **Relay66.split_trace** — TEST：Split 拆 Last 與 Pieces，glue+toTrace（mark a 0 圈號為零）給整份邊列 G 且逐邊帶任意 P，Half 由 2b.k=b.v 補齊，非只核 Fit。
16. **Relay66.mark_lt** — TEST：兩式皆嚴格——i<i+1 經 N>0、w>0 兩次單調給 c 嚴增；2(i+1)<a 經同法與 a·w=L 給 2c<NL，內切條件用足。
17. **Relay66.parts** — TEST：歸納 generalizing i，mark_lt 與 half_c 給切割窗，cut 在 mark a (i+1) 切出首段，餘段界 2((i+1)+r)<a 由 omega 閉合。
18. **Relay67.at5** — TEST：3×3 標籤 rcases 後由 q·x.k<x.v 推出 x.k≤6 逐圈窮盡，omega 逐格判定，唯 (9,1)→(5,1) 與 (14,2)→(5,1) 成立，候選窮盡非改值不等式。
19. **Relay67.at4** — TEST：同法窮盡，4x.k<5 限 x.k=1、Join 3(5y.k−14)<19 限 y.k=4，唯一 (5,1)→(14,4)。
20. **Relay67.at3** — TEST：9≤3y.k 與 2y.k≤9 夾 y.k=3、14y.k−9x.k≤7 夾 x.k=4，唯一 (14,4)→(9,3)，右端取等合法。
21. **Relay67.at2** — TEST：14≤2y.k≤14 夾 y.k=7、Join 63−14x.k≤7 夾 x.k=4，唯一 (9,4)→(14,7)，取等合法。
22. **Relay68.forced_target** — TEST：cases 三構造子，hard 由 slack+B≤A 去 B、via 直取 Link 左半，皆給 e∈E 與終點等式，非計數倒推。
23. **Relay68.count_subset** — TEST：cons 時從 Y erase 單一匹配項（Nodup 保證其餘 X 仍被包含），length_erase_of_mem 收斂，Y 允許重複。
24. **Relay68.W_D3** — TEST：對 1/7 直接驗算：v mod 7 = 2,4,2,4,2，min(r,7−r)=2,3,2,3,2，6·2=12≥7、6·3=18≥7，見證列在 D3 左側成立，非由 2/5 改表推出。

總計：TEST 24 / GAP 0 / COUNTEREXAMPLE 0。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
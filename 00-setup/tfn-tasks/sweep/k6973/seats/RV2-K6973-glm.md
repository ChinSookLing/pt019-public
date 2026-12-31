GLM · 靛藍

**補審兩席區（6 條）**

1. **Relay69.fixed_iff（L39）— TEST**：正向由 Jump 的 b<t 與最小性得 back≤b<t 矛盾，逆向由 back≠t 經 back_step 造出 Jump，兩向閉合。
2. **Relay69.route_le（L95）— TEST**：start 時 b=t，more 時由 Jump 的 b<u 與歸納假設 u≤t 嚴降得 b≤t，零步含於 start。
3. **Relay69.nine_clock（L182）— TEST**：逐項驗算 1627920 = 2·813960 = 12·135660 = 15·108528 = 16·101745 = 17·95760 = 18·90440 = 19·85680 = 28·58140，八行整除皆成立，未要求最小公倍數。
4. **Relay70.sum_sub（L68）— TEST**：slnil 給 0≤ΣV，cons 用 IH 加同項，cons₂ 兩側同加表頭，空列與重複保留行均覆蓋。
5. **Relay71.unit_pos（L19）— TEST**：表頭 1>0 由 omega，尾成員由原正性繼承，空尾時尾分支為空、無缺口。
6. **Relay71.scaled_count（L49）— TEST**：以 a/(Dq) 代回：q≤k·a 乘 D 得 Dq≤k(Da)，2a≤q 乘 D 得 2(Da)≤Dq，套用假設後由 mem_map 取 u∈W，再以 lift_pass（k=0）把 Pass q (u·a) 提升為對 D·u 行的矛盾。

**已有 GLM、補另一席區（27 條）**

7. **Relay69.back_mono（L32）— TEST**：s≤back t 時用 back s≤s≤back t；否則 back t<t 為真跳，同一 Jump 滿足 b<s≤t<e，最小性給 back s≤back t，等號含於兩類。
8. **Relay69.bridge（L51）— TEST**：正向由 Near 經 near_iff 造 Jump 與無跳矛盾，逆向由 Jump 經 pass_iff 化 Near 後用 Safe 的 Pass 導出兩界矛盾，雙向均完整。
9. **Relay69.jump_covers（L73）— TEST**：由 he 得 c≤b+w，乘 d 後與 lo、hi 及 t<e 的縮放式一起交 omega，得 Near 與 Pass 不可兼，覆盖區間 bd<NL·a≤td 恰被使用。
10. **Relay69.terminates（L121）— TEST**：非固定步必嚴降，歸納得 run(i)+i≤t，故 run(t)=0 且 back 0=0，步數以刻度計、界 i≤t 成立。
11. **Relay69.run_genuine（L141）— TEST**：固定步沿用原 Route（j≤i≤i+1），非固定步以 back_step 附入 more 得 j+1≤i+1，兩分支齊全。
12. **Relay69.route_covers（L152）— TEST**：若 NL·a≤u·d 則落在本步 (b,u] 用 jump_covers，否則點在 (u,t] 由歸納承接，阻擋行允許隨段改變。
13. **Relay69.nine_other（L194）— TEST**：三步逐一驗算：⟨18,2⟩ 1627920→1537480、⟨28,3⟩ 1537480→1511640（c=1569780−w=58140）、⟨19,2⟩ 1511640→1456560，各步 b<t<e 成立，補齊兩步驗算未涵蓋的 (28,3) 支。
14. **Relay70.positive_sum（L81）— TEST**：nil 由非空假設排除，cons 由 Positive 取表首下界加進 sum_cons 得嚴正。
15. **Relay70.route_band（L131）— TEST**：按指定重核——inside（j+1≤2D）先導出 a≤q；lo（2Db<jNL）乘 q 得 2D·bq<j·NL·q，配合 l 乘 NL 得 bq<NL·a（左開嚴格）；hi（(j+1)NL≤2Dt）乘 q 配合 h 乘 NL 得 NL·a≤t·q（右閉取等合法），整個閉段 [jq,(j+1)q]/2D 落入 (b,t]，方向正確。
16. **Relay70.stop（L152）— TEST**：直接組合 no_band 與 route_band，端界三條與上條一致、包含方向無倒置（與 A00-R 勘誤後的作者 Lean 讀法相符）。
17. **Relay70.extra_route（L158）— TEST**：scaled 2 [1,2,3]=[2,4,6]，NL=36，三跳驗算 ⟨2,1⟩ 18→12、⟨6,2⟩ 12→10、⟨4,1⟩ 10→6，各步 b<t<e 成立。
18. **Relay70.extra_band（L167）— TEST**：j=1、D=2 時 2≤4、4·6=24<36、2·36=72≤4·18=72（取等合法），band 恰為 a/q∈[1/4,1/2]。
19. **Relay70.extra_full（L171）— TEST**：band_full 在 2≤N、正性、非空下得 Full 3 [1,2,3]，且 3+1=4≠3 屬實，明確不作合法三人反例。
20. **Relay71.unit_bound（L13）— TEST**：速率 1 行給 q≤M·min(a,q−a)≤M·a，用到 Safe 的 a<q 與 M·min≥q。
21. **Relay71.replace_full（L25）— TEST**：safe_half 取 r（0<r、2r≤q），unit_bound 加 M≤k 給 q≤k·r，Tail 產生 Block 後與 pass_up（M≤N）的 Pass 矛盾，M 確不必等於 S 長度加二。
22. **Relay71.count（L34）— TEST**：反設 S 長度+2≤k，則取 M=S 長度+2 套 replace_full 得 Full，再由 Minimal 與 k<N 矛盾；全程未用 S 為 V 子列。
23. **Relay71.equal_size（L43）— TEST**：Tail 閉端 k=N 直接套 replace_full（M=N），Minimal 的等長分支給 ΣV≤Σ(1::S)=1+ΣS，刪 1 行僅弱化不等式、不需嚴降。
24. **Relay71.route_tail（L89）— TEST**：左界由 q≤k·a 得 bq≤kb·a<NL·a（嚴格，來自 kb<NL 與 a>0），右界由 NL≤2t 與 2a≤q 得 NL·a≤t·q，無連續性補點。
25. **Relay71.route_count（L104）— TEST**：末跳經 no_small_endpoint（權重消去後比較 p·x.v 與 k·x.k 兩種情形）排除 kb=NL，得 kb<NL 後 route_tail＋strict 尾段界套 count 得 k≤S 長度+1。
26. **Relay71.boundary_route（L118）— TEST**：NL=24，⟨2,1⟩ 12→9、⟨3,1⟩ 9→6 驗算通過，對應 1/2→3/8→1/4 無誤。
27. **Relay71.boundary_sharp（L123）— TEST**：按指示分別核——尾段：NL=24≤2t=24（取等）、3·6=18<24 給 Tail 4 [2,3] 3；取等見證：a=1、q=4 時 v=1,2,3 給 4·min=4,8,4 皆 ≥4（v=3 處取等），整個合取兩半皆驗。
28. **Relay72.gcd_rule（L35）— TEST**：D/g=0 將使 (D/g)·g=D 化為 0=D 矛盾故 D/g>0；等式由 (D/g)·(g·(v/g))=((D/g)·g)·(v/g)=D·(v/g)，v=0 時 g=D、兩側皆 0，型別覆蓋。
29. **Relay72.by_gcd（L48）— TEST**：逐行取 h=D/g，正性與 h·v=D·u 恰為 gcd_rule 兩條，成本條件直接給出，僅為充分條件、無必要性命題。
30. **Relay72.route_stop（L96）— TEST**：與 KEY-70 共用相同三端界（j+1≤2D、2Db<jNL、(j+1)NL≤2Dt，包含方向同第 15 條重核），route_band 後 fold_stop 以 W 長度+1=M、2≤M、M<N 由 Minimal 得矛盾。
31. **Relay72.child_safe（L135）— TEST**：按 N=6 逐一驗算 v·95 mod 216：餘 138,120,180,67,84，min 取 78,96,36,67,84，6·min = 468,576,216,402,504 皆 ≥216（v=36 處取等合法），五項全過。
32. **Relay72.mixed_quarter（L137）— TEST**：pair_fold 成本 6·2=12≤12 成立，exclusion 對任意 j 經 place_half 通用，child_safe 既真則十行 pairs five 在 N=12 對每個 j 都不能成 Band。
33. **Relay72.cost_edge（L140）— TEST**：min(1,2)=1 給 3·1=3≥3；min(1,5)=1 給 5<6 不過；6·1=6≥6 過，僅示門檻邊界、未越權宣稱所有表必需 M·h≤N。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

总计：33 条 — TEST 33 · GAP 0 · COUNTEREXAMPLE 0。
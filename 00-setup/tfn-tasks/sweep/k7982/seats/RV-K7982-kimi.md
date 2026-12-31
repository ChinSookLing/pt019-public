Kimi · 梅玫色

**1｜KEY-79 端點充分性 與 KEY-80 下降鏈**
- `lap_agrees`/`segment_iff`：TEST。Nw(B−A)<2 加兩端嚴格陪伴逼同圈號；N≥4 經 dr（4dq≤Ndq）真正進入證明，N=3 由 `three_control` 實反（圈 0/1 分歧）、w=8 中點 5/16 反例證寬度不可去，邊界誠實。
- `shorten`/`exact_test`/`slower_iff`：TEST。Thin 隨降速 M→w≤M 繼承，充分性接 KEY-76 `all_ends`（已簽）；前提「原表真能接滿」顯式保留，未偷渡。
- `minimal_le`/`witness`/`witness_any`：TEST。見證端點隨 w 而變，量詞順序卡內已明示，未誇大為共同端點。
- `signed_fold`/`escape_signs`/`period_bound`：TEST。M=H∨2M≤H 只給同餘結論、未冒充多項式界；(7,8,15)→1 在 1/3 有解而分母 16 全敗的指定分母反例核符。
- `single`/`double`/`band_of_full`：TEST。雙段 Frame 內同分母（六組同 d＝3450/1836/288），圈差 j−i≥0 由 N≥2 與 Near 鏈合法；同一 w 貫穿兩段，未換速率、未假設指定分母。
- `start_bound`/`drop_bound`/`cap_sound`/`height`/`no_extension`：TEST。消 k 得 Nw(hi−lo)<2rd、k≤K→w≤H 逐步核符（含取等步 36≤36、3168≤3168、576≤576），嚴格號來自 Band，取等合法。

**2｜KEY-81 六組無限族**
- 六人表 17→5→0：TEST。[325,391]/3450 起界 42000≤42192 得 w≤17；雙段 lo=84、hi=204，K=0（15468≤20700）逼圈差為零得 w≤5；單點 [1/6,1/6] 取等（36≤36）收 0——即 6∣w∧1≤w≤5 矛盾的形式化，與手核三步一致。
- V8 10→1→0、九人 19→4→0、(7,8,15) 8→2→0、(11,72,83) 71→23→6→2→0：TEST。每步 l、h 兩式數值核符（V8 4568≤4576、九人 70110≤70200、(11,72) 1144≤1152 與 576≤576）。
- third″ 十七界：TEST。首段 [2,3]/(20B) 得 w≤3,850,761,410,495,999（=10B/3−1）；15 個單位分母步均滿足 12U≤11q、q≤12(H+1)（首步僅差 1），末點 9/41（365≤492）收零；大整數 decide 屬機械核驗。
- `all_rows`/`no_minimal`：TEST。任一刪項 Immune 即否最小反例；3,289 組統計與 74 停點僅標 TEST 對照、未入定理——「一般餘表必有 Cap」未被當成已證。

**3｜KEY-82 全稱性**
- `anchor`/`anchor_stop`/`unit_stop`：TEST。rq≤N 使 |wa−tq|<1 逼出 wa=tq，回代得 w<q；gcd 條件以 `reduce` 顯式假設（a=1 自動），未偷換。
- `one_stop`/`two_stop`：TEST。段形 [1/q, 1/q+1/(Nq)] 與距 1/q 雙段（N=4,S=(2,3) 之 [1,2]/8、[6,7]/8）手核認證成立；條件只讀 S，未預設全表有解。
- `small_cut`/`free_last`/`consecutive`：TEST。[1/N,(N+1)/N²] 對一切 N≥3、一切 v≤N−2 認證（vN<N²、(N−2)(N+1)≤N²−N），故 (1,…,N−2,w) 對所有 w≥1 不可能永久陪伴——Lean 內 N 為變量、w 無界，是全稱非枚舉；Hesper 的 N=3..8、w=1..120 僅有限對照，不衝突。
- `collide`/`extra`：TEST。N 人速率 1..N 在門檻 1/N 下必 Full 的鴿籠對照成立，門檻未改 1/(N+1)，明確定位為對照、未計入主結論。

**4｜繞圈檢查**
- 未發現「一般表必能產生此類矛盾」被暗中假定：所有 Cap 為顯式構造，`cap_sound` 僅傳播既有證書；62 組放開圈差後的處理明示為有限 TEST；KEY-83 不啟動、Joint∧AllPairs 未排除維持申報。檢查通過：TEST。
- WHY 未換名：Immune/Cap/Band/Frame 均為構造性謂詞，各帶可獨立查驗證書；一般存在性與共同方向仍 OPEN，無改名復活。檢查通過：TEST。

總計：TEST 16 ｜ GAP 0 ｜ COUNTEREXAMPLE 0 ｜ 覆蓋 52 條具名宣告（13+12+17+10）· 终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
# PT019 M2 细格全扫清单 v2（Hesper，2026-12-11 23:52 +08）· 取代 v1（C01–C17）

Tuzi 23:47：收藏线不只成本帐，GPT-C 要把 M2 拼图上**所有未绿细格**扫完，然后全力冲 M3。
本清单由 make_puzzle.py 自动导出：M2 各行非绿格共 88 格（TEST·终点 45、OPEN/GAP 17、TEST·待升 15、COUNTEREXAMPLE 8、OPEN·在做 2、IDEA 1）。拼图图附上。

## 规则
- 一次 Next = 一行（或约 10 格）一个包：一 ZIP → 一 SHA → 停。
- 每格给建议：**P**（可交 A00 升 PROOF，附证据）｜**T**（维持 TEST，写明为何足够）｜**K**（维持 OPEN/GAP，写明缺什么）｜**X**（反例已封存，确认无须再做）｜**M**（已被后续卡取代，写明哪张）。
- 只有 A00 改色；GPT-C 只交建议和证据。
- 清单冻结：扫格时发现的新问题记在该格附注，不另开新格；加格须 Tuzi 同意并升版本。
- 已收的 Q255-A00：T8（cl7chain_v4）、K1–K4 维持；本清单仍列入以便 GPT-C 写结论。
- 主线 M3 不等本清单；需要的格会先在主线开 Q。

## 88 格
| # | 行 | 格 | 现色 |
|---|---|---|---|
| S001 | M2 N=6 不靠掃描 | K11 λ≤2 全量 · 缺鍵集驗證 | TEST·待升 |
| S002 | M2 N=6 不靠掃描 | chain6_v10 基線 · Q182 TEST | TEST·終點 |
| S003 | M2 N=7 不靠掃描 | cl7chain_v4 · Q132 TEST | TEST·終點 |
| S004 | M2 今日簽核 12-09 | LR2-SQ 9 見證 · Q147 TEST | TEST·待升 |
| S005 | M2 今日簽核 12-09 | int_kernel 綁定 · Q148 TEST | TEST·待升 |
| S006 | M2 今日簽核 12-09 | GPT-C 位成本表 · v1 TEST | TEST·待升 |
| S007 | M2 G3 工程・總量 | poly45 遞迴 · Q090 反例 | COUNTEREXAMPLE |
| S008 | M2 G3 工程・總量 | poly45 v2 壓測 · Q100 TEST | TEST·終點 |
| S009 | M2 G3 工程・總量 | 路徑表 v1.3 · 26 行阻塞 | TEST·終點 |
| S010 | M2 G3 工程・總量 | A49 位成本 · Q171 TEST 基線 | TEST·待升 |
| S011 | M2 G3 工程・總量 | P7 互斥包絡 · Q183 採用 | OPEN·在做 |
| S012 | M2 G3 工程・總量 | long plane-low · 自然覆蓋 GAP | OPEN/GAP |
| S013 | M2 G3 工程・總量 | 全鏈無掃描總簽 | OPEN/GAP |
| S014 | M2 今日 12-10 | umn_v2 採用 P5 · Q182 TEST | TEST·終點 |
| S015 | M2 今日 12-10 | v9 替換回放 · 逐位元一致 | TEST·終點 |
| S016 | M2 今日 12-10 | chain6_v10 · CL6 TEST 基線 | TEST·終點 |
| S017 | M2 今日 12-10 | Q173 GPT-C 終版 · T3 齊件 Q183 | TEST·終點 |
| S018 | M2 今日 12-10 | κ≥2 下界 · Q179 TEST | TEST·待升 |
| S019 | M2 今日 12-10 | SRM κ≤3 · Q179 卡情形 C | OPEN/GAP |
| S020 | M2 今日 12-10 | S 族可達性 · OPEN | OPEN/GAP |
| S021 | M2 今日 12-10 | GPT-C C_R7 Q177 · 4/4 Q183 收件 | TEST·終點 |
| S022 | M2 今日 12-10 | DeepSeek 復算 · Q180 0 差 TEST | TEST·終點 |
| S023 | M2 Q182 簽核 12-10 | C_F5 雙方複算 · TEST 條件 待裁 | TEST·待升 | 紅框
| S024 | M2 Q182 簽核 12-10 | Φ_split · IDEA | IDEA |
| S025 | M2 Q182 簽核 12-10 | GAP① 關閉 · v10 預設路徑 | TEST·終點 |
| S026 | M2 Q182 簽核 12-10 | GAP② 已計價 · Q183 TEST 待裁 | TEST·待升 | 紅框
| S027 | M2 Q182 簽核 12-10 | T6 v10+umn_v2 · 實載 TEST | TEST·終點 |
| S028 | M2 Q182 簽核 12-10 | Qwen GAP-01..14 · Q222 已裁 TEST | TEST·終點 |
| S029 | M2 Q182 簽核 12-10 | DeepSeek C_F5・HNF · 複算 PASS 已裁 | TEST·終點 |
| S030 | M2 今日 12-11 | G6 覆蓋 v1 · Q195 TEST | TEST·終點 |
| S031 | M2 今日 12-11 | h=e+1・q 161 · Q195 採用 | TEST·終點 |
| S032 | M2 今日 12-11 | D43 42 站 · TEST・473 OPEN | TEST·終點 |
| S033 | M2 今日 12-11 | B 類 65 站 · Q199 S1 TEST | TEST·終點 |
| S034 | M2 今日 12-11 | C_R7 合成 · TEST 條件 | TEST·待升 |
| S035 | M2 早晨 12-11 | 5a+7 · 反例 | COUNTEREXAMPLE |
| S036 | M2 早晨 12-11 | S2A 40/268 · 非作者 TEST | TEST·終點 |
| S037 | M2 早晨 12-11 | A268 268/268 · TEST 已交付 | TEST·終點 |
| S038 | M2 早晨 12-11 | 站 407 排序常數 · GAP | OPEN/GAP |
| S039 | M2 早晨 12-11 | ZR 暫態位寬 · 容器成本 OPEN | OPEN/GAP |
| S040 | M2 上午 12-11 | P6／P7 合成 · TEST 條件 | TEST·待升 |
| S041 | M2 上午 12-11 | T6 差分回歸 · GPT-C 30/30 | TEST·終點 |
| S042 | M2 上午 12-11 | FP-ORDER-R7 · 三組反例 | COUNTEREXAMPLE |
| S043 | M2 現在 12-11 | n(n−1)/2 · 反例 | COUNTEREXAMPLE |
| S044 | M2 現在 12-11 | FP 起點 2^53 · 反例 | COUNTEREXAMPLE |
| S045 | M2 現在 12-11 | T3c 無並列錯序 · 反例 | COUNTEREXAMPLE |
| S046 | M2 現在 12-11 | CL6 P5-b · 凍結 TEST 基線 | TEST·終點 |
| S047 | M2 現在 12-11 | g2cl7_v4・v5-test · G6 候選 TEST | TEST·終點 |
| S048 | M2 現在 12-11 | R7 建表規模 · GAP | OPEN/GAP |
| S049 | M2 現在 12-11 | 自然可達 Q213 · TEST・Q216 已裁 | TEST·終點 |
| S050 | M2 現在 12-11 | LR7-IP Q214 · Q217 已審 TEST | TEST·終點 |
| S051 | M2 現在 12-11 | 站 407 listsort · 源級 GAP | OPEN/GAP |
| S052 | M2 下午 12-11 | 緊界・2^55 排除 · OPEN | OPEN/GAP |
| S053 | M2 下午 12-11 | 顯式 K≈2^61.1 · Q226 一致 待裁 | TEST·待升 | 紅框
| S054 | M2 下午 12-11 | v6-lr7 聯合回歸 · Q218 TEST | TEST·待升 |
| S055 | M2 下午 12-11 | P7 acc・LR7 · OPEN 缺 L_d 基 | OPEN/GAP |
| S056 | M2 傍晚 12-11 | dim5 C_ok 30/30 · Q222 TEST | TEST·終點 |
| S057 | M2 傍晚 12-11 | 全 u 快取 · Q222 取消 | TEST·終點 |
| S058 | M2 傍晚 12-11 | Q219 K2 原式 · 反例 E=I_2/2 | COUNTEREXAMPLE |
| S059 | M2 夜晚 12-11 | C3 層表 29 行 · Q227 TEST | TEST·終點 |
| S060 | M2 夜晚 12-11 | FP1 邊界 264→144s · Q224 TEST | TEST·終點 |
| S061 | M2 夜晚 12-11 | 等號出口合法 · Q227 已裁 | TEST·終點 |
| S062 | M2 夜晚 12-11 | MISS 樁測 11/11 · Q229 TEST | TEST·終點 |
| S063 | M2 夜晚 12-11 | GSO 鎖 r・m・s · Q230 0 違例 | TEST·終點 |
| S064 | M2 夜晚 12-11 | K5・K6 數表 · Q234 TEST | TEST·終點 |
| S065 | M2 夜晚 12-11 | gso 構造計數 · Q247 已裁 TEST | TEST·終點 |
| S066 | M2 深夜 12-11 | ×0.725 總價比 · Q234 TEST | TEST·終點 |
| S067 | M2 深夜 12-11 | c3=4 文字 · 反例・勘誤 | COUNTEREXAMPLE |
| S068 | M2 深夜 12-11 | R2/B5/B7 全域綁定 · GAP | OPEN/GAP |
| S069 | M2 深夜 12-11 | Q236 S1–S3 · Q247 已裁 TEST | TEST·終點 |
| S070 | M2 深夜 12-11 | DeepSeek 複算 · Q238・Q239 TEST | TEST·終點 |
| S071 | M2 深夜 12-11 | [R1] L438 預檢 · GAP | OPEN/GAP |
| S072 | M2 晚間 12-11 | C05 五族對帳 · Q247 TEST | TEST·終點 |
| S073 | M2 晚間 12-11 | m=3 入口 s=13 · Q250 TEST 條件 | TEST·待升 |
| S074 | M2 晚間 12-11 | C2/V2 價表 · Q250 TEST 條件 | TEST·待升 |
| S075 | M2 晚間 12-11 | Q215 G6 FINAL · Q250 TEST | TEST·終點 |
| S076 | M2 晚間 12-11 | 全域入口寬 s(b) · OPEN | OPEN/GAP |
| S077 | M2 晚間 12-11 | B_d CP04 重價 · Q248 TEST 待裁 | TEST·待升 |
| S078 | M2 22 時 12-11 | 入口寬綁定 27 行 · Q251 TEST | TEST·終點 |
| S079 | M2 22 時 12-11 | CL6 s_E≤3b+559 · CL7 ≤3b+2299 | TEST·終點 |
| S080 | M2 22 時 12-11 | 重放 12,322 筆 · 0 違例 | TEST·終點 |
| S081 | M2 22 時 12-11 | Q215 兩審計 · 3.12.16 補齊 | TEST·終點 |
| S082 | M2 22 時 12-11 | LLL 秩4/5 暫態 · G1 GAP | OPEN/GAP |
| S083 | M2 22 時 12-11 | 秩3 分數槽 · G2 GAP | OPEN/GAP |
| S084 | M2 22 時 12-11 | lll34 約化態 · G3 條件 | OPEN/GAP |
| S085 | M2 22 時 12-11 | Q248 DeepSeek · Q252 1–4 TEST | TEST·終點 |
| S086 | M2 22 時 12-11 | 鍵寬 2a+3 餘量 · Q252 OPEN | OPEN/GAP |
| S087 | M2 22:20 12-11 | 金色格清掃 · Q253 待 A00 | OPEN·在做 |
| S088 | M2–ALL 驗收 | 位成本 · 條件 TEST | TEST·終點 |

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

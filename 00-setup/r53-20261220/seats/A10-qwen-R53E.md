# PT-019 · R53-E 甲席审读卡 — Qwen chat record

- Chat URL: https://chat.qwen.ai/c/387c176f-9670-4ebc-9df6-c6209adc899e
- Site: chat.qwen.ai (signed in as Chin Sook Ling)
- New chat: yes (started from a fresh "New Chat" composer)
- Model selected: Qwen4-Max ("The flagship Qwen4 model delivering state-of-the-art performance." — strongest model listed)
- Reasoning mode: Thinking (selected from the Auto / Thinking / Fast menu)
- Web search: OFF (mode menu shows Web search as an unselected item; Tools switch off; no web-search results in the answer)
- Attached files (4 of max 5 per message):
  - /workspace/work/r53/e/up/R53-E.txt — shown as "R53-E.txt 16.5 KB"
  - /workspace/work/r53/e/up/README.txt — shown as "README.txt 3.7 KB"
  - /workspace/work/r53/e/up/REF-ALL.txt — shown as "REF-ALL.txt 238.3 KB"
  - /workspace/work/r53/e/up/CODE-ALL.txt — shown as "CODE-ALL.txt 10.2 KB"

## Message sent (verbatim)

PT-019 · R53-E 甲席审读卡（A03 Hesper 发；作者 A00 Astra，IDEA）
包 PT019-R53-A00-E sha256 f8127045…，SUMS 30/30，A03 重放两次一致。REF-ALL.txt 为 ref/ 全文合并；CODE-ALL.txt 为 synthesis.py、audit53.py、audit53.out 合并。
核心主张：在保留较小人数第一环归纳前提下，全部具名必要条件（(A)、(S)、F⁺、Jᵢ、B、B−、(P)、F51、C52…M52）的合取 ⇔ (D)。
请按 README.txt「八项分题建议」第 1–4 题逐题审：(1) §1–2 从 (D) 排除原地接回能否调用 DIRECTED 原证强结论并在原高度与人数范围承接三项结构；(2) §2 末段 MAIN (A)、(S)、(D-E) 必要方向是否只用列出的逐点限制，留意唯一低行与取等；(3) §3 (F⁺)、否定 (Jᵢ)、(B) 第一方向与高阶方向、(B−) 两次压缩是否藏有 (D) 之外的失败前提；(4) §4 R51 与 R52 能否在同一输入按各自量词同时使用，尤其最大值零、独挡取等、(8) 逐顶点相消及路径不连通。
逐题标明首个不成立的式子（引原文说明错在哪）、反例或所需前提。只凭“未证明”不算 GAP。判 GAP 或 COUNTEREXAMPLE 须给代数或精确数据。状态限 TEST / GAP / COUNTEREXAMPLE / OPEN，不得写 PROOF。不写暴力搜索程序。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

## Qwen4-Max answer (verbatim)

（待生成完成后补录 / pending — answer still generating at time of this note）
## Qwen4-Max answer (verbatim, captured 2026-12-20 20:38 +08)

甲席回卡 · PT-019 R53-E 第 1–4 題
包 PT019-R53-A00-E f8127045…｜依 A03 報告 SUMS 30/30、重放兩次一致｜審讀材料：R53-E.txt、README.txt、REF-ALL.txt、CODE-ALL.txt 範圍：只審 §1–§4（§5–7 的格、代码与 §6.1 的全称量词屬乙席）。凡引舊件一律按 ref/ 內該版量詞、嚴格號與入口條件讀。WEB OFF，不開 Q、不上牆、不改台帳，R54 未啟動。

總表

| 題 | 結論 | 首個不成立的式子 | 依賴是否越出 (D)＋I_{<N}＋各 S_i≠∅ |
| --- | --- | --- | --- |
| 1 §1–2 結構承接 | TEST | 無 | 否。但必須走 DIRECTED 原證的 s=t，不可用 dr_main |
| 2 §2 末段 (A)(S)(D-E) | TEST | 無 | 否。唯一低行由 (D) 直接關掉，取等號方向正確 |
| 3 §3 F⁺/Jᵢ/B/B− | TEST | 無 | 否。兩次壓縮各用自己的 τ，空真不當排除 |
| 4 §4 R51×R52 同表 | TEST | 無 | 否。須同一張 γ↑b 極限表；(8) 逐頂點同一 s_j |

四題皆未發現 (D) 之外的失敗前提，故不判 GAP；亦無反例可交。以下逐題給核對鏈與精確數據。

第 1 題 §1–2：原地排除與三項結構
(a) 逐點排除是精確的。 R_i<a 由 R49 §1.1 無條件成立。原地 G(i) 給 s=t，保留行 y_j≥b>β、被刪行 y_i≥a>R_i，恰好前件真後件假。共同 b 強點同理。 精確證書：V=(1,2,6,11)，q=4、N=5、w=11，ε=min(1/40,1/110)=1/110，β=53/220。u=1/4 時四行折距 (1/4,1/2,1/2,1/4)，皆 ≥b=55/220>53/220；R₁=387/2420（由 j=11 取到），y₁=605/2420>R₁。四個位置在同一 u 全部違反。此點正是 R47 裁定 §4 記錄的原地證書，故「排除」有見證，不是未證。
(b) 調用合法性——本題真正的關口。 DIRECTED §4 的出口明寫 s=t；dr_main 的出口只有 ¬AllFail。兩者不可代換：R49 §4 的 V=(1,2,3,4,5,7,12) 刪 7 上，(D₇) 對每個 u 成立而 G(7) 成立（s=1/7、t=1/8），故 D 與 ¬AllFail 相容，用 dr_main 對 D 無殺傷。R53 §2 第 1 條末句已明寫此界，核對通過。
(c) 前提清点。 DIRECTED 需 E_{q−1} 與 q 人較小 G：I_{<N} 供 FR_at(N−1) 與 E_{N−2}，夠用；壓縮列 U 若 gcd>1，按 DEFS D2 以 s/g,t/g 回搬並保圈號。FULL-RANK 甲 q≥3、不用歸納；ODD q≥4、不用較小 E；R48-P 須 q≥7、B≥7，R53 已標，q=4…6 不得外推。
(d) 高度不可併。 B*=⌈qN√(2q)⌉（q=7 得 210）；SingP 用 B₀（q=7 為 7）；OddP 用 H(q,B₀)=2(q−1)qB₀²（q=7,B₀=7 得 4116，r≤q−1 不可漏）。三結構都是「無該結構 ⇒ 全行嚴格強開段 ⇒ 違反 D」的逆否，全程不經 AllFail。R53 分寫正確。

第 2 題 §2 末段：(A)、(S)、(D-E) 的必要方向
(a) 整數鏈方向複核。 C_ij 是嚴格低於 (v_i+v_j)/N 的最大 g 倍數，分子為整數故 C_ij≤(v_i+v_j−1)/N；又 v_iε≤v_i/(2Nw)≤1/(2N)。代入得 r_ij ≤ a−[v_i(b−a)+1/(2N)]/v_j ≤ a−[v_i(b−a)+1/(2N)]/w_i < γ_i。 三處方向都對（分母換成 w_i≥v_j 時被減項變小、界變大）。 精確核對：V=(1,2,3,4,5,7,12)、i=7：R₇=199/2304 < 7/64=252/2304 < γ₇=11/96=264/2304，兩處嚴格。
(b) 唯一低行。 恰一行 i 有 y_i≤b 時，其餘 >b>β，(D) 給 y_i<R_i<γ_i≤κ_i（f 在 [0,1/2] 遞增，κ_i∈[γ_i,b]）。於是 (S) 中項由冪凸性嚴格 >1，MAIN (A) 的「移到 a 出口」分支根本不必啟動；兩行 ≤b 各半分已足；全行 >b 由 D 排除（對應 MAIN 的 F=∅ 退化）。故 (A)、(S) 必要方向只用列出的逐點限制。
(c) 取等護欄。 被刪行 y_i=R_i 即觸發違反，保留行必須嚴格 >β。精確邊界：u=2503/16128 上 y₇=199/2304=R₇ 且 y₁₂=185/1344=β 同時取等，前件不成立，不是違反點（與 audit53 同值）。R53 未把它當反例。
(d) (D-E)。 R49 §2 已給固定 i 的「∀u (D_i) ⟺ ∀d,Q (D-E_i)」，半徑 h_i=max(0,R_i)、h_j=β；本域 R_i>0。逐 i 取合取即得，未重開冪次與共同權重。
(e) 須攜帶的入口（提醒，非 GAP）。 (A) 本體 q≥3、指定擊中集與 p∈[1/2,1]；41% 推論另需 q≥200、m≤⌊41q/100⌋；(S) 一次冪高度 1 需 q≥19（指定 T 時 q≥20）。§1 已聲明保留原入口，故 q=4…6 上不得引用 41%。

第 3 題 §3：F⁺、否定 Jᵢ、B、B−
(F⁺) 盒上保留行 >β 由 (H) 給，被刪行落 (−R_i,R_i) 由 (D_i) 給，非 ¬G(i)；2R_i<2a≤2/5<1/2 保證同軸相鄰實差代表唯一。τ 取自 E_{n−p+1}，n−p+1≤q<N；盒資料已含 τ 時不需歸納。無額外前提。
(Jᵢ) 同時取整給保留 C_p d_j<T−β（嚴格）、被刪 ≥R_i（可取等），正是 (D_i) 的違反式；R_i≤0 分支同樣成立。
(B) 第一方向 r₁=1/(2qN)，商範數 ≤r₁ ⟹ 逐行誤差 ≤2r₁=1/(qN)=1/K，合 DIRECTED 的 ≤ 號；w∣m_j 時各差為絕對值 <1 的整數故類零，否則得 ReturnP，由第 1 題 (a) 矛盾。p≥2 用對稱版：每行 d_j≤r_p ⟹ 同一時間全行 ≥b（可取等）⟹ 共同 b 強點 ⟹ 違反 D。兩支都不用 (D) 之外的失敗前提。
(B−) 刪後本原 用 S_i≠∅＋D：s+k/g 保留相位不變，被刪行跑 g 等距格；g=2 兩點對徑，max‖·‖≥1/4>a>R_i（q≥4 時 a≤1/5），g≥3 更甚。 精確例：V=(1,2,4,6,8) 刪 1，β=91/480、R₁=389/2880。s=1/10∈S₁ 不違反（y₁=288/2880）；s+1/2=3/5 保留仍全 ≥1/5=96/480>β，而 y₁=2/5=1152/2880>R₁，違反。 兩次壓縮：W 上取同一 k，逐軸 −H…H，保留總誤差 ≤(C_p+H)d_j<T′−β，(D) 給 2H‖v_iα_l‖<2R_i；H=⌈R_i/z_p⌉≥1 故 R_i/H≤z_p；補最近整數後投影保獨立；p≥2 在全列另取 τ 達 (Jᵢ)，p=1 歸第一方向。R50 終審 §4 明文允許兩 τ 不同，R53 照錄。
空真界線：某尺度無方向時 (B)/(B−) 空真，不构成排除；§3 末「依賴界線」已聲明，沒有用空清單代替 (D)。

第 4 題 §4：R51 與 R52 同輸入併用
(a) 反設等價。 H(z)=∅ ⟹ 任 i 前件真而 y_i>β>R_i；H={l} ⟹ 只有 i=l 前件真，須 y_l<R_l；|H|≥2 ⟹ 全部前件假。故 D ⟺「H 永非空＋獨擋嚴格」。 精確例：W=(1,3,4,5)、u=1409/3000、β=690/3000，四行折距分子 (1409,1227,364,1045)，H={4}，y₄=91/750>R₄=2/75=20/750，違反。 反向護欄：u=2503/16128 上 H={7,12} 為兩行，無獨擋上界；若誤當 7 獨擋就會由 y₇=R₇ 造出假違反。R53 的分類寫法避開了這一點。
(b) 最大值零與同一張表。 K_i(γ)（β<γ<b）緊、含 S_i 的開鄰域故 M_i(γ)∈(0,R_i)；(p+1)M_i(γ)<1 使倍時嚴格變大，必有保留行掉門檻；標記 (h,m,p) 有限，取共同子列後極限落在 S_i，且因 S_i⊂K_i(γ) 必達原最大值，標記只剩 ≤b/p。故**最大點與全部質數標記可同時在一張表上**，(P) 與 F52/X52/M52 得以同輸入併用。M_i=0 不破壞計數：此時 i 對每個 j 兩符號皆過，標記仍給 P_q 名不同搭檔；且 y_h(s_i)≥2b 取等時仍有 y_h(s_i±s_h)>2b−R_h>b。R53 明寫「未把存在某張表升成每張表」，正確。
(c) 量詞分離。 (T) 對每張表成立、搭檔固定而來源可換（反移會換刪法）；(L*) 固定最長段、(P) 固定指定點，J_i≠I_i 不可混；R51 §3 要 ∏(−σ)=−1，R52 F52 要 +1，不可互借。三處 R53 都點明。
(d) (8) 逐頂點相消與帳面。 逐頂點乘同一個 s_j 相加，Σ_j A_{je}s_j≡z_e 使邊項合成 Σλ_{el}v_l z_e，圓距三角不等式給 A≤E，這一步不用 (D)；E≤B 才用 (D)（標記 ≤b/p_f、多擋 ≤β、獨擋與對角嚴格 <R）。故 A>B，或 A=B 且有非零嚴格項時，必有一獨擋或對角項 y≥R，該點其餘行 >β，直接違反 (D)。此即 STOPLOSS §2 的重送審，本席按上式複核成立；但它仍只是同表命中包含，不是新排除條件。
(e) 不連通與無表示。 C_e=+∞ 或 dist_h(i,h)=∞ 時 (10)、(11)、§6.5 空真，不得當矛盾；§4 明寫「不保證迫出的環就在所需短弧裡」，與本席讀法一致。C52 閉區間加強仍只在原共同短弧入口下使用，X52 保留 p∤r 與相消取向，均未放大。

共同備註
四題在 §1–4 範圍內依賴閉合，但這是依賴閉合，不是新增排除力。§6 的全稱缺口（每張合格列至少違反一條）仍 OPEN，本卡不改其狀態，也不把 (1) 讀成新的排除條件。
三條不可動的護欄：dr_main 不可代 DIRECTED；(T) 的 γ↑b 與 γ↓β 兩個極限不可拼接；標記表只保證存在，不保證任選。任一條被放鬆，本卡結論即失效。
本卡只回 TEST，不升格；未做固定人數普查、未寫搜尋程式、未編譯 Lean。PT-019 不結案。
Note: the "（待生成完成后补录 / pending）" placeholder line above is superseded by the "Qwen4-Max answer (verbatim)" section, which holds the complete answer as the page showed it after generation ended ("Thinking completed", Stop button gone). Per-question status labels: Q1 TEST, Q2 TEST, Q3 TEST, Q4 TEST (no GAP / COUNTEREXAMPLE; 首個不成立的式子 = 無 for all four; terminal formula TF left OPEN by the card, §6 universal gap remains OPEN).

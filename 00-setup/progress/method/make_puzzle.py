from PIL import Image, ImageDraw, ImageFont
F='/workspace/work/cchannel/NotoSansSC.ttf'
def f(s,b=False):
    ft=ImageFont.truetype(F,s)
    try: ft.set_variation_by_name('Bold' if b else 'Regular')
    except Exception: pass
    return ft
G,Y,B,R,O,I=('#2e8b57','w'),('#e0a82e','w'),('#5b8def','w'),('#d9534f','w'),('#cfd3da','k'),('#c9b8e8','k')
T=('#efe3b8','k')
GT=('#8fd19e','k')
import datetime as _dt, zoneinfo as _z
NOW=_dt.datetime.now(_z.ZoneInfo('Asia/Singapore'))
rows=[
("M0–M1 立項・釘命題",[("私庫・分工",G),("RUL-001 量詞",G),("Q002 反例封存",G)]),
("M2 N=6 不靠掃描",[("首族 Q008",G),("引理 G・平行 UM(6)\n第二族 Q019",G),("小 s 剩餘 Q021",G),("UM(6) 兩兩不平行\nQ039",G),("凍結殘餘覆蓋\nQ051",G),("ZR-D(4)・CL6 讀出\nQ054",G),("c6・PL・配對存在\nQ075",G),("K11 λ≤2 全量\n缺鍵集驗證",Y),("chain6_v10 基線\nQ182 TEST",T),("P2–P4 全域性\nQ169 條件 PROOF",G)]),
("M2 N=7 不靠掃描",[("UM(7)\nQ036・Q039",G),("G(7)・4d・秩二\nQ042",G),("K1・R12・G(7)-r\nQ046",G),("凍結殘餘 CONJ-B1′\nQ048",G),("G1 κ4 = 1/8\nQ057",G),("G2 CL7-ZR\nQ062",G),("cl7chain_v4\nQ132 TEST",T),("CL7 D0 非平面\nQ157",G),("提升高度 ≤23\nQ167 PROOF",G),("U32 之外\nQ254 PROOF",G)]),
("M2 今日簽核 12-09",[("int_kernel 界\nQ139",G),("LN・LLL・GJ・PL\nQ144",G),("MAX・D0・ext_unit\nQ149",G),("CL6 D0≤5V\nQ157",G),("6.0a/b・7.0a/b\nK1/K2 等 Q159",G),("Lean 170 證書\nQ106",G),("LR2-SQ 9 見證\nQ147 TEST",Y),("int_kernel 綁定\nQ148 TEST",Y),("GPT-C 位成本表\nv1 TEST",Y),("口徑分歧\nA00 Q166 已裁",G)]),
("M2 G3 工程・總量",[("EG-cof\nQ080",G),("a3 實作總量\nQ084",G),("cl7load v3.1\n範圍驗收",G),("poly45 遞迴\nQ090 反例",R),("poly45 v2 壓測\nQ100 TEST",T),("路徑表 v1.3\n26 行阻塞",T),("A49 位成本\nQ171 TEST 基線",Y),("P7 互斥包絡\nQ183 採用",B),("long plane-low\n自然覆蓋 GAP",O),("全鏈無掃描總簽",O)]),
("M2 今日 12-10",[("主席回 A00\nQ182-A00",G),("umn_v2 採用 P5\nQ182 TEST",T),("v9 替換回放\n逐位元一致",T),("chain6_v10\nCL6 TEST 基線",T),("Q173 GPT-C 終版\nT3 齊件 Q183",T),("κ≥2 下界\nQ179 TEST",Y),("SRM κ≤3\nQ179 卡情形 C",O),("S 族可達性\nOPEN",O),("GPT-C C_R7 Q177\n4/4 Q183 收件",T),("DeepSeek 復算\nQ180 0 差 TEST",T)]),
("M2 Q182 簽核 12-10",[("HNF ≤954²\n條件 PROOF",G),("F5-INT a<d≤5V\n條件 PROOF",G),("C_F5 雙方複算\nTEST 條件 待裁",Y,"S"),("Φ_split\nIDEA",I),("GAP① 關閉\nv10 預設路徑",T),("GAP② 已計價\nQ183 TEST 待裁",Y,"S"),("T6 v10+umn_v2\n實載 TEST",T),("Qwen GAP-01..14\nQ222 已裁 TEST",T),("DeepSeek C_F5・HNF\n複算 PASS 已裁",T),("Opus R7 定義・邊界\nQ192 PROOF",G)]),
("M2 今日 12-11",[("CL7 ZR 失敗橋\nQ193 PROOF",G),("dim1–3 R7 參數\n限域 PROOF",G),("G6 覆蓋 v1\nQ195 TEST",T),("h=e+1・q 161\nQ195 採用",T),("Δ_control 24T+25\nQ197 PROOF",G),("L62 歸 CP02 槽\nQ197 已核",G),("D43 42 站\nTEST・473 OPEN",T),("156/181 排除\n限域 PROOF",G),("B 類 65 站\nQ199 S1 TEST",T),("C_R7 合成\nTEST 條件",Y)]),
("M2 早晨 12-11",[("子式比 MR・S(r)\nQ201 PROOF",G),("7a+7 存儲界\nr=2..5 PROOF",G),("5a+7\n反例",R),("站 319 綁定\nQ201 PROOF",G),("TR 僅交叉約化\nPROOF・勘誤",G),("站 410 β=50\n9.45 億 PROOF",G),("S2A 40/268\n非作者 TEST",T),("A268 268/268\nTEST 已交付",T),("站 407 排序常數\nGAP",O),("ZR 暫態位寬\n容器成本 OPEN",O)]),
("M2 上午 12-11",[("L80 greedy\nβ≤65 PROOF",G),("ZR 出口 CM／ZD\nQ208 PROOF",G),("站 144 不可達\n限域 PROOF",G),("站 407 K1／K2\n限域 PROOF",G),("373／376／389\n限域 PROOF",G),("P6／P7 合成\nTEST 條件",Y),("T6 差分回歸\nGPT-C 30/30",T),("FP-ORDER-R7\n三組反例",R),("補丁排序定律\nQ212 PROOF",G),("族表 Ω(Q) 下界\n局部 PROOF",G)]),
("M2 現在 12-11",[("站 319 k≤B+73\nPROOF",G),("n(n−1)/2\n反例",R),("FP 起點 2^53\n反例",R),("T3c 無並列錯序\n反例",R),("CL6 P5-b\n凍結 TEST 基線",T),("g2cl7_v4・v5-test\nG6 候選 TEST",T),("R7 建表規模\nGAP",O),("自然可達 Q213\nTEST・Q216 已裁",T),("LR7-IP Q214\nQ217 已審 TEST",T),("站 407 listsort\n源級 GAP",O)]),
("M2 下午 12-11",[("XS[0]・A00 例\nLR2-SQ 限域 PROOF",G),("自然表有限界\nQ216 PROOF",G),("緊界・2^55 排除\nOPEN",O),("LR7-IP 定理 C\nQ217 PROOF",G),("RD・BA・BR・定理 T\nQ217 PROOF",G),("位成本 O((B+3)³)\nPROOF",G),("顯式 K≈2^61.1\nQ226 一致 待裁",Y,"S"),("A00 族見證\nPROOF",G),("v6-lr7 聯合回歸\nQ218 TEST",Y),("P7 acc・LR7\nOPEN 缺 L_d 基",O)]),
("M2 傍晚 12-11",[("dim5 C_ok 30/30\nQ222 TEST",T),("全 u 快取\nQ222 取消",T),("Q219 K2 原式\n反例 E=I_2/2",R),("K2 整數 Gram\nQ227 PROOF",G),("E1・G2(s)・根層\nQ227 PROOF",G),("C2 三次・V2 四次\n模型 A00 確認",G),("LLL 交換數 +Σλ\nQ234 PROOF",G),("E2 +4H・Z m=6\nQ234 PROOF",G),("Φ_C2 槽 51w²\n限域 PROOF",G),("FP1 閘 t=1/7\n限域 PROOF",G)]),
("M2 夜晚 12-11",[("C3 層表 29 行\nQ227 TEST",T),("FP1 邊界 264→144s\nQ224 TEST",T),("等號出口合法\nQ227 已裁",T),("MISS 樁測 11/11\nQ229 TEST",T),("GSO 鎖 r・m・s\nQ230 0 違例",T),("GSO 顯式界 A1–A4\n參數化 PROOF",G),("CL6 gso 函數綁定\nQ234 關閉",G),("K5・K6 數表\nQ234 TEST",T),("秩二對數輪數\nQ234 PROOF",G),("gso 構造計數\nQ247 已裁 TEST",T)]),
("M2 深夜 12-11",[("根層 b₁≤B+14\nQ234 PROOF",G),("仿射子層偏移\nJ+2 PROOF",G),("×0.725 總價比\nQ234 TEST",T),("c3=4 文字\n反例・勘誤",R),("R2/B5/B7 全域綁定\nGAP",O),("Q237 勘誤 (c)\nQ244 已裁",G),("Q236 S1–S3\nQ247 已裁 TEST",T),("DeepSeek 複算\nQ238・Q239 TEST",T),("[R1] L438 預檢\nGAP",O),("Gate⇔C_ok\nQ240 PROOF",G)]),
("M2 晚間 12-11",[("lll34 Lovász・終止\nQ244 PROOF",G),("秩二寬度・√3 速率\nQ244 PROOF",G),("主帳 sw≤19\nG_B5≤44 PROOF",G),("C05 五族對帳\nQ247 TEST",T),("m=3 入口 s=13\nQ250 TEST 條件",Y),("C2/V2 價表\nQ250 TEST 條件",Y),("最大子式位寬界\nQ250 PROOF",G),("Q215 G6 FINAL\nQ250 TEST",T),("全域入口寬 s(b)\nOPEN",O),("B_d CP04 重價\nQ248 TEST 待裁",Y)]),
("M2 22 時 12-11",[("入口寬綁定 27 行\nQ251 TEST",T),("CL6 s_E≤3b+559\nCL7 ≤3b+2299",T),("重放 12,322 筆\n0 違例",T),("Q215 兩審計\n3.12.16 補齊",T),("LLL 秩4/5 暫態\nG1 GAP",O),("秩3 分數槽\nG2 GAP",O),("lll34 約化態\nG3 條件",O),("CL7・D1 重放\nT2/T3 綠",G),("Q248 DeepSeek\nQ252 1–4 TEST",T),("鍵寬 2a+3 餘量\nQ252 OPEN",O)]),
("M2 22:20 12-11",[("金色格清掃\nQ253 待 A00",B)]),
("M2–ALL 驗收",[("M2–ALL 驗收\nQ254 覆蓋 PROOF",G),("實載跑通 T1\nQ255 綠・證據 TEST",G),("位成本\n條件 TEST",T),("gcd 覆蓋契約\nQ254 PROOF",G),("MC1 覆蓋門 T4\nQ255 綠",G),("MC2 運行門 T5\nrunner 已准",G),("MC3 成本門 T6\nQ255 綠",G),("MC4 交件 T7\nQ255 綠",G)]),
("M3 TF-8 試階",[("P7(8) 全奇\nQ034",G),("P1(8) 恰一奇\nQ034",G),("Q024 δ(A)\nℓ1≤5 TEST",Y),("Q256 ℓ1≤7 δ≤1/4\nR28-A PROOF",G),("δ≤1/4 二秩無迫零\nR28-A PROOF",G),("d=7 C_k 表",O),("TF-8 讀時規則",O)]),
("M4 固定 N 讀時器",[("終止證明",O),("成本界",O)]),
("M5 B1.1・B1.2",[("B1.1-a\n凍結定義",O),("B1.1-b\nE0(N)",O),("B1.1-c\n分派 G(N)-r",O),("B1.1-d\n總裝",O),("B1.2-a\nκ_d 一般式",O),("B1.2-b\nZR-D(r)",O),("B1.2-c\nZR-OUT(N)",O),("B1.2-d\n降秩・有限性",O),("B1.2-e\nLLL-T_d",O)]),
("M5 B1.3・B2.1",[("B1.3-a\nUMN-r(N)・W(N)",O),("B1.3-b\nK1(N)／R12(N)",O),("B1.3-c\n秩二閾上",O),("B1.3-d 閾下核\n卡死點",O),("B1.3-e\n鍵型有限",O),("B2.1-a\nNO-POS 退役",O),("B2.1-b\n引用審計",O)]),
("M5 B2.2・B2.3",[("B2.2-a\nEMPTY 不觸發",O),("B2.2-b\n緊實例分類",O),("B2.2-c\nC7 本體",I),("B2.3-a\n來源綁定",O),("B2.3-b\n統一閉合",O),("B2.3-c\n逐張閾下表",O)]),
("M5 A00 推理",[("方向 12-12 FirstValid\n邊界跑者 SMIC IDEA",I),("最後跑者修補\n12-14 IDEA",I),("min_t B≤1 抽驗\n7 例 TEST",T),("B1.1-a 起手\nR1 IDEA・複驗 TEST",T),("重複否決定位\nR2 IDEA・TEST",T),("森林批量推導\nR3 IDEA・TEST",T),("固定分割＋森林\n反例族 COUNTER-\nEXAMPLE",R),("五輪複盤 12-16\n暫停擴充計數法",T)]),
("M6 A00 推理 ①",[("安全時間為何存在\n12-14 IDEA",I),("嫌疑獵捕 N=3..10\nV=(1..N−1) TEST",T),("R1 精確判定程序\n無解證書 TEST",T),("R2 多向下降\nIDEA・文獻待查",I),("R3 短關係秩\n低秩必安全 TEST",T),("高秩≠難\n五輪複盤 TEST",T),("固定刪最快者\nN=6 反例",R),("降階：刪一人\n再加回 IDEA",I)]),
("M6 A00 推理 ②",[("R4 加人引理 (A)\nQ259 A00 PROOF",G),("R4 max u≤N 構造\nQ259 A00 PROOF",G),("R4 最早一段\nN=4 反例",R),("R5 四人最寬段\nQ260 A00 PROOF",G),("R5 快組間隔\nQ260 A00 PROOF",G),("R5 端點換人\nN=12 反例",R),("R6 梯級提升\nQ267 雙審 TEST",GT),("R6 兩奇速\nQ267 雙審 TEST",GT),("R6 兩票交長\nQ267 雙審 TEST",GT)]),
("M6 A00 推理 ③",[("R6 界線\n指定 s 反例",R),("R6 兩段合成\n61/204 等號 TEST",T),("兩奇速短零和\n一般 X OPEN",O),("最寬段能否\n同時被困 OPEN",O),("R7 max Z<N\n短零和 待審",Y),("R7 兩奇速\n小分母入口 待審",Y)]),
("M6 A00 推理 ④",[("R7 兩批精確界 ℓ(q)\nQ258 A00 PROOF",G),("R7 a/46 全敗\nq=23 反例",R),("R7 其他平移\nm≥ℓ_p+p−2 待審",Y),("R7 指定一人\n兩倍距離 反例",R),("R7 固定三步\nN=12 漏例 TEST",T),("q 倍數者\n擋第一批 IDEA",B)]),
("M6 A00 推理 ⑤",[("R9 對稱餘量加回 (G)\nA00 PROOF",G),("R9 短表示 (U)\nA00 PROOF",G),("R9 跨組關係 (X)\nA00 PROOF",G),("R9 同選 (P)+整數化\nA00 PROOF",G),("R9 指定一人 (1..q)\n最快者 反例·PROOF",R),("R9 §6 兩族\nA00 PROOF",G),("Q263 S1–S3\nPROOF（S2 附條件）",G),("連續族 (P)_w 判準\nA00 手證 PROOF",G),("整圈數加法\nn_{u+v} 判準 待審",Y),("總有一人滿足 (P)?\nOPEN",B)]),
("M6 A00 推理 ⑥",[("R10 一次小位移\nQ264 A00 PROOF",G),("R10 100 例外\n(P) 0 全敗 TEST",T),("R10 插值弧上界 (A)\nQ264 A00 PROOF",G),("R10 加回 k 人 (R)\n半數核心 TEST",GT),("R10 雙人版\nN≥11 TEST",GT),("R10 無限族\nN=5..100 TEST",T),("各半數核心\n同時表示 OPEN",B),("Q265 Opus Φ 判據\n單席 待審",Y),("Q275 Kimi 二分法\n連續族 反例",R)]),
("M6 A00 推理 ⑦",[("R11 §3 權重證書\nQ272/276 A00 PROOF",G),("R12 §6.4\nQ280 A00 PROOF",G),("R12 最小反例\n≥3 錨點 TEST",T),("Q279 N=8 緊例\nδ=1/8 TEST",T),("R13 §1–§4 三錨點\nA00 PROOF",G),("R13 §6.1\n反例 A00 PROOF",R),("R13 補記 第二類\nA00 PROOF",G),("Lean L1・L2核心\nA14・A17修訂 TEST",T),("第一類三錨點\n一般 TF-N OPEN",B)]),
("M6 A00 推理 ⑧",[("R14 §2–5 四候選\nA00 PROOF",G),("R14 §7 a=3\n同圈擴張 反例",R),("R15 單位分子判準\n正餘額二分 PROOF",G),("R16 固定相位・m*\nA00 PROOF",G),("七比值補足\nN≥36 A00 PROOF",G),("R17 質數冪・扣票\nA00 PROOF",G),("R17 測試入口\n定義域 GAP",O),("EXTRA24 核心 24\n門檻 18 PROOF",G),("EXTRA24 可變 r\nOPEN",O)]),
("M6 A00 推理 ⑨",[("R18 嚴格分組判準\nA00 PROOF",G),("R18 短組精確峰值\nA00 PROOF",G),("R18 預算<P 提升\nA00 PROOF",G),("R18 質數族\n唯一安全格 PROOF",G),("R18 最小反例\n必要條件 PROOF",G),("(1,3,16) 子時間\n選擇 反例",R),("A17 修訂件 11/11\nLean PROOF",G),("R19 兩區間・降階\n提升 A00 PROOF",G),("任意輸入全域分派\n＋Lean 全鏈 OPEN",B)]),
("M6 A00 推理 ⑩",[("R20 分母三分法\nA00 PROOF",G),("R20 互質選取\n＋空集證書 PROOF",G),("R20 偶數族\n模板全空 反例",R),("(5,17,20,24)\n兩模板皆空 反例",R),("R21 半數界\nwalk 停止 PROOF",G),("R21 恰半 N=2k\nA00 PROOF",G),("R21 換序讀出\n一次取整 PROOF",G),("R21 多一位\n單行修正無界 反例",R),("R21 前組自取時\n尾組接回 PROOF",G)]),
("M6 A00 推理 ⑪",[("R22 第一路 失手行選組\n分流 不漏解 PROOF",G),("R22 兩大整數表示\n整窗完備判定 PROOF",G),("R22 同相位分組\n否決票＋二分 PROOF",G),("R22 §4 存在性\n近半快者 PROOF",G),("R22 隔行合併\n連續分組必失手 反例",R),("R23 第三大速度\n短窗完備 PROOF",G),("R23 一次接合\n＋充分式 PROOF",G),("R23 逐前綴\n不變量 PROOF",G),("R23 逐前綴\n無限失手族 反例",R)]),
("M6 A00 推理 ⑫",[("R24 §1 全族\n最早構造 A00 PROOF",G),("R24 §2 固定重試\n重訪無界 反例",R),("R24 §3 預留後組\n步數界 A00 PROOF",G),("R24 §4 倒序分組\n正序讀出 A00 PROOF",G),("R24 §5 偶數 N\n可用族 A00 PROOF",G)]),
("M6 A00 推理 ⑬",[("R25 §1–2 分離窗\n跨窗計票 A00 PROOF",G),("R25 §3 非正餘額\n≠空集 反例",R),("R25 §4 整窗選取\nA00 PROOF",G),("R25 §5 無限族\n整窗必成 A00 PROOF",G),("R25 §5.3 R24 plan\n必失手 反例",R),("R26 重疊扣回\n精確計數 A00 PROOF",G)]),
("M6 A00 推理 ⑭",[("R26 §1 雙行交集\n格點提升 A00 PROOF",G),("R26 §2 樹界\n必命中 反例",R),("R26 §3 有號錐\n格點計數 A00 PROOF",G),("R26 §4 兩整族\n手算 A00 PROOF",G),("R26 §5 分量數\n精確判定 A00 PROOF",G),("R27 單項替換\n存在性 A00 PROOF",G)]),
("M6 A00 推理 ⑮",[("R27 §1 孤立點\n接觸對 A00 PROOF",G),("R27 §2–3 刪大x\n§3 修復 A00 PROOF",G),("R27 §4 刪小x\n三例外 A00 PROOF",G),("R27 §5 單位計票\n充分條件 A00 PROOF",G),("R27 §5.2 最小倍數\n必命中 反例",R),("R28 Prop A 二秩\nδ≤1/4 A00 PROOF",G),("R28 Prop B dim≤2\n正長度 A00 PROOF",G),("R28 Prop C\n速度和界 A00 PROOF",G),("R28 §5 三秩\n1/4 不沿用 反例",R),("第三關係限制相位\n三秩 1/5 R36 PROOF",G)]),
("M6 R29–R30 ⑯",[("R29 DEFS v1\n凍結 sha 23d79583",T),("R29 Lean\nTFN_R29 編譯 TEST",T),("R30 C19 μ 下降\nLean mu_wf A00 PROOF",G),("R30 5≤N≤72\n給定 S′ A00 PROOF",G),("R30 C14 a/b/c\nA00 PROOF",G),("R30 G3a/G3b/G4\nR31 裁 PROOF",G),("R30 E1/E2\nR31 裁 PROOF",G),("R30 S′ 子核\nOPEN",O)]),
("M6 R31–R32 ⑰",[("R31 G5 d=4\n§3 修復 A00 PROOF",G),("R31 §4 前綴二分\nA00 PROOF",G),("R31 8人 4行 gcd\n∈{1,2,3,5} PROOF",G),("R31 C23 條件 Reduce\n+Lean v4 PROOF",G),("R32 G7 兩時引理\nA00 PROOF",G),("R32 gcd 5 排除\n集合{1,2,3} PROOF",G),("R32 C24a/b\nC25/C26→G7 PROOF",G),("R32 Lean v5\nA00 PROOF",G),("R32 G6 d=5 程序\n反例",R),("子證書來源\n全域 GAP",O)]),
("M6 R33 ⑱",[("R33 GCD3 關係\nGCD2 構造 PROOF",G),("R33 C24 族\n無窮族 PROOF",G),("R33 C27 票提升\nC28 小分母閘 PROOF",G),("R33 C24c 規則\n與成本 PROOF",G),("C24c 必供子證\n反例",R)]),
("M6 R34 ⑲",[("R34-D 缺15/21/24\n直接取時 PROOF",G),("R34-U 未連結\n分支排除 PROOF",G),("只試分母 24\n反例",R),("E5・E6 存在性\nA00 PROOF",G),("C16L 判定・提取\n判空・終止 PROOF",G),("8人 C23 子證書\n依 E5・E6 PROOF",G),("Lean v6 五定理\nA00 PROOF",G),("C16L 完整成本界\nGAP",O),("C16L 單獨執行\n成本下界 PROOF",G),("三外行全連結\nR35 壓成有限",GT)]),
("M6 R35 ⑳",[("R35-L 條件平均\n取時 PROOF",G),("R35-P 交叉公因數\n限制 PROOF",G),("三個無窮族\n直接取時 PROOF",G),("R35-B 三型\n有限上界 PROOF",G),("C16R 判定・判空\nA00 PROOF",G),("C16R 完整成本界\n修訂 PROOF",G),("8人 C23 入口\n接回 PROOF",G),("Lean v7 四引理\nA00 PROOF",G),("遞迴版實作\n超限 反例",R),("有限範圍內\nR36 再收窄",GT)]),
("M6 R36 ㉑",[("否決票重疊\nR36-V PROOF",G),("52 階・9 圖樣\nR36-G PROOF",G),("R36-C/D 直接取時\nPROOF",G),("(E)(W) 必要條件\nPROOF",G),("任意 N 條件式\n完備提取 PROOF",G),("三次位成本界\nf★ PROOF",G),("Lean v8 三條\nA00 PROOF",G),("1/12 放寬\n反例",R),("Nk 遞迴超限\n反例",R),("存在性 E\nOPEN",B)]),
("R36 旁線 S1",[("三秩 δ≤3/10\n1/5 PROOF",G),("1/5 最優\nPROOF",G),("模 5 任意列數\nPROOF",G),("§9 傅立葉接回\nPROOF",G),("8人第四條\n關係 ≤17 PROOF",G),("G=4/G=8 分支\n保留原碼 PROOF",G),("雙攔截補丁\n反例",R),("四秩 1/6\nR37 PROOF",GT)]),
("M6 R37 ㉒",[("四秩 δ≤1/3\nA4 PROOF",G),("1/6 最優\nPROOF",G),("8人第五條\n關係 ≤31 PROOF",G),("L1 投影遞歸\nL2 ⇔E(r+2) PROOF",G),("模 p／模 6\n條件覆蓋 PROOF",G),("Lean v9 閉弧\n＋S5 PROOF",G),("只靠模 6\n反例",R),("G1/G2 子引理\n反例",R),("大數記錄中斷\n反例（已修）",R),("五秩 1/7\nR38 PROOF",GT)]),
("M6 R38 ㉓",[("五秩 δ≤3/7\nA5 PROOF",G),("1/7 最優\nPROOF",G),("模 p 消元\nProp P PROOF",G),("8人第六條\n關係 ≤74 PROOF",G),("Lean v10a\nPROOF",G),("h=p−1\n反例",R),("六秩 1/8\nOPEN",B)]),
("M6 R39 ㉔",[("核向量壓縮\nA_r⇔E_r+2 PROOF",G),("八人三分判別\nPROOF",G),("兩門檻判別\nPROOF",G),("Lean v11\n四引理 PROOF",G),("1/(r+2) 結構\nS7 PROOF",G),("五路同牆\nS8 IDEA",I),("否決者身分\n判據 IDEA",I),("一般 E\nOPEN",B)]),
("M6 R40 ㉕",[("同分量接回\n充要 PROOF",G),("最快行整數\n限制 PROOF",G),("倍數族失敗\n分類 PROOF",G),("兩無窮族\n取時 PROOF",G),("衝突圖判據\nPROOF",G),("Lean v12\n18 條 PROOF",G),("每個分量\n都接回 反例",R),("Neon-P2 恆等式\n雙審 TEST",GT),("至少一處接回\nOPEN",B)]),
("M6 R41 ㉖",[("共同圈號\n相容性 PROOF",G),("兩無窮族\nPROOF",G),("二維界\nPROOF",G),("Neon 八人族\nPROOF",G),("三元組\nPROOF",G),("Lean v13a\nPROOF",G),("任意輸入\n有接回 OPEN",B)]),
("M6 R42 ㉗",[("單替換族\nPROOF",G),("連續+2 速度\nPROOF",G),("GLM 半徑引理\nPROOF",G),("Neon 同行界\nPROOF",G),("Lean v14\nPROOF",G),("刪最大阻擋者\n反例",R),("Neon Prop B\n反例",R),("封閉失敗集\nR43 OPEN",B)]),
("M6 R43 ㉘",[("跨分子計票\nPROOF",G),("增益循環\n＋兩族 PROOF",G),("同步引理\nPROOF",G),("(E3)\nPROOF",G),("Neon 三點篩\nPROOF",G),("Lean v15\nPROOF",G),("全敗不可能\nOPEN",B)]),
("M6 R44 ㉙",[("R44-M/T/H/S\nPROOF",G),("兩無窮族\nPROOF",G),("Neon 修訂\nPROOF",G),("Lean v16\nPROOF",G),("DeepSeek 配對界\n反例",R),("全敗不可能\nOPEN",B)]),
("M6 R45 ㉚",[("R45-R/B/C\nPROOF",G),("R45-F/A/P\nPROOF",G),("Lean v17 鏈骨架\nPROOF",G),("Neon 局部\n反例",R),("第一環\nOPEN",B)]),
("M6 R46 ㉛",[("甲 3max≤4q\n⇒∃G PROOF",G),("Lean v18a\nPROOF",G),("w≤3q/2⇒∃G\nPROOF",G),("乙 長度判據\n反例",R),("5q/3 階梯\n棄用",O)]),
("M6 R47 ㉜",[("定向取整\nPROOF",G),("滿秩 FULL-RANK\n必要 PROOF",G),("奇支撐\n必要 PROOF",G),("單例組\n必要 PROOF",G),("e^{-2} 族極限\nPROOF",G),("π² 步\nPROOF",G),("三元組\nPROOF",G),("奇⇒a+b=c\n反例",R)]),
("M6 R48 ㉝",[("R48-P 移除\nPROOF",G),("單例下界\n3/4/7/18/60 PROOF",G),("子集和必要\nPROOF",G),("兩無窮族\nPROOF",G),("Lean v19a\n條件定理 PROOF",G),("任選單例接回\n反例",R),("奇偶頻率移除\n雙審 TEST",GT),("R48-S 一般\nOPEN",B)]),
("R48-S 補件",[("反向移動・跨分子\n容量 PROOF",G),("兩無窮族\nPROOF",G),("Neon 餘弦判據\n修正 PROOF",G),("共同整點\n等價式 PROOF",G),("三速度星形律\nBRIDGE PROOF",G),("UNIT・TWO\nPROOF",G),("MAIN (A) 41%\nPROOF",G),("(S) 同號係數\nPROOF",G),("限定 N 格接回\n反例",R),("H* 強版\n反例",R)]),
("M6 R49 ㉞",[("共同加權界線\nPROOF",G),("(D) 刪行接回\n判據 PROOF",G),("(D-E) 能量\nPROOF",G),("(1,4,5,6,7,11,39)\n36 段證書 TEST",GT),("舊 (S) 全冪次\n反例",R),("冪次・權重分支\n停損",O),("全敗不可能\nOPEN",B)]),
("M6 R50 ㉟",[("多方向回返\nF・F+ PROOF",G),("同時取整 J_i\nPROOF",G),("全列秩限 B\nPROOF",G),("刪後秩限 B−\nPROOF",G),("速度和界 V\n護欄 PROOF",G),("合格方向必有\nOPEN",B)]),
("M6 R51 ㊱",[("第三人阻擋 (P)\nPROOF",G),("符號環\nPROOF",G),("搭檔平移 (T)\nPROOF",G),("區間長度 (L)\nPROOF",G),("短分量無環\nF51 PROOF",G),("跨分量總界\nGAP",O),("全敗不可能\nOPEN",B)]),
("M6 R52 ㊲",[("環長＝既約分母\nC52 PROOF",G),("閉區間 2Δ0\nQwen PROOF",G),("強迫相消環\nF52 PROOF",G),("環時間分散\nX52 PROOF",G),("跨分量代價\nM52 PROOF",G),("低代價表示\nGAP",O),("便宜路徑終點\n已全強 IDEA",I),("R53–R55 合成\nOPEN",B)]),
("M6 R53 ㊳",[("全條件⇔(D)\n等價 PROOF",G),("整點兩盒判據\n縫隙 (3) PROOF",G),("全域歸納前提\n移除 PROOF",G),("R53-E 雙席\nTEST",GT),("逐串列 ∃i,u\n違反 (D)",B),("R54 單一命題\nOPEN",O)]),
("M6 R54 ㊴",[("Q1–Q6 局部推導\nPROOF",G),("Q7 證書原理\nPROOF",G),("w≥qM 由 R49 界\nPROOF",G),("1903 前綴證書\nTEST",GT),("強前綴圈 局部延伸\nFable 反例",R),("中段 M<w<qM\n覆蓋 GAP",O)]),
("M6 R55 ㊵",[("共同整數格＋間隔\n(1)–(3) PROOF",G),("傅立葉有限判定\n(4)–(6) PROOF",G),("正交投影界\n(8)–(9) PROOF",G),("I=359/6075\n單列 TEST",GT),("丟正項估計\nM3>Z 反例",R),("式 (7) 全稱正性\nGAP",O)]),
("M6 R56→R57 ㊶",[("有限域多項式\n方向 IDEA",I),("hS＝回程隧道?\n直攻 E_N IDEA",I),("逐行預算・跳步\n保留 TEST",GT),("只對齊緊行\n反例",R),("只查整數倍中心窗\n局部峰 反例",R),("共同比較時刻\nR57 OPEN",B)]),
("M6 R57 ㊷",[("式 (1)–(7)\n原前提 PROOF",G),("半整數切片＋倍時\n通用前提 反例",R),("某投影必含整數\n§6 GAP",O)]),
("M6 R58 ㊸",[("條件接回判據 (2)\nPROOF",G),("Lean LIFT\nrc=0・0 sorry",G),("任意子解接回\nV=1..11 反例",R),("一般存在性\nGAP",O),("R58 實數接回\nLean PROOF",G)]),
("M6 R59 ㊹",[("固定參數雙擋\n⇒下降 PROOF",G),("最早子解下降\nD=18 反例",R),("一般選參\nGAP",O)]),
("M6 R60 ㊺",[("條件式預選 §6\nPROOF",G),("k±1 補行\n雙審 TEST",GT),("N=12/13 4763 例\nA03 TEST",GT),("(T) 全稱選參\nN≥12 反例",R)]),
("M6 R61 ㊻",[("無損移除・逆序\n恢復 PROOF",G),("長度上界 (2)\nPROOF",G),("B+B+B=R/Z\nA00 PROOF",G),("N=13 18 例\nA03 TEST",GT),("單一輔助速度 h\n全域 反例",R),("條件接回・無損移除\nR61 終裁 PROOF",G)]),
("M6 R62 ㊼",[("逐行位移餘量\nIDEA",I),("R61 族一步接回\n預檢 TEST",Y),("小餘量列\nA03 關切 命中",GT),("593 列二次暫移\n四行過三 反例",R),("全域預選 (1)–(3)\nA00 終裁 反例",R),("條件逆序接回・逐行預算\nR62 PROOF",G),("引理一・二\nA03 精確 TEST",GT)]),
("M6 R63 ㊽",[("禁弧鏈・固定切點\nA00 PROOF",G),("公週期下降 μ\nA00 PROOF",G),("整鏈三條結構引理\nA00 PROOF",G),("跳步界(7)・式(8)\nA00 PROOF",G),("N=2,3,4 基底\nA00 補證",G),("同段全邊 (8)\n選段 GAP",O)]),
("M6 R64 ㊾",[("半圈配對 P64\nA03 反例 N=5",R),("返回引理 (3)(4)\nA00 保留",GT),("方向卡撤回\nNO-GO",R)]),
("M6 R64x ㊿",[("無重複行必敗\n兩種分母 PROOF",G),("含 1 首邊判據\nPROOF",G),("Kimi 失敗式 F_B\nPROOF",G),("DeepSeek 證書\n原式反例",R),("前綴＋整除不足\n局部反例",R),("末邊資訊\n待用 GAP",O)]),
("M6 R65 51",[("2≤N≤8 構造取時\n電腦輔助 PROOF",G),("七行硬分類\n＋50 列平移",G),("交替阻擋引理\n條件 PROOF",G),("B+ 補記\n紙面 PROOF",G),("第 28 列最近強點\n反例",R),("N≥9 一般\nOPEN",B)]),
("M6 R66 52",[("九人 E_9\n電腦輔助 PROOF",G),("取時器\n80/717",G),("十人對齊分支\nPROOF",G),("定理 C 同起跑\n紙面 PROOF",G),("定理 D 分母界\n紙面 PROOF",G),("定理 E 兩格\n紙面 PROOF",G),("單行偏移引理\nTEST",Y),("十人第九條\n加強版 反例",R),("十人全域\nOPEN",B)]),
("Lean TF8 53",[("M1–M5\n0 sorry",G),("L0 N=3..7\n格點 native",G),("八人格點\n23 素數 native",G),("TF8.E8 全鏈\nLean（native）",G),("九人 Lean\nOPEN",B),("TF-N 全鏈 Lean\nOPEN",B)]),
("M6 R67 54",[("定理 1 三段等差\nPROOF",G),("最佳窗口 C_L\nPROOF",G),("定理 2 同餘分組\nPROOF",G),("定理 3 森林修正\nPROOF",G),("固定選參\n反例",R),("連通分量\n草稿 TEST",Y),("一般十人列\nOPEN",B)]),
("Gate S7 55",[("四行難列分類\n電腦輔助草稿",Y),("三類錨點\n直接取時 草稿",Y),("任意 N\nOPEN",B)]),
("M6 R68–R69 56",[("根平面 ROOT\n紙面 PROOF",G),("B68 無平行≤6 行\nR68 PARTIAL",GT),("P68 N=14\n二方向救回 CE",R),("P69 全輸入\nv=(1..8,11,13) CE",R),("P69-H 硬列版\nOPEN",O),("分離平面定理 S\n（n 素）PROOF",G),("ASYM §2–5・§8.1\nPROOF",G),("ASYM §3 族 (C,B)\n未雙審 TEST",Y)]),
("COVER 57",[("C0・ψ 單位軌道\nrank≥3 ⇒ 1/(n−1)",G),("八行型排除\nPROOF",G),("五行缺口\nM=5/21 CE",R),("座位 Qwen C1-4\nKimi D1-4 TEST",GT),("§3–4 新草稿\n待 Astra 裁",Y),("R70 GO 卡\n3D 格・雙向失敗",B)]),
("N=9 格點 58",[("C++ 45 素數\nPASS TEST",T),("小吉 9 核複跑包\n待 Tuzi 轉",Y),("N=9 Lean\n卡成本 OPEN",B)]),
("M6 終點 TF-N",[("任意 N 顯式公式\n＝完整孤獨跑者猜想",O)]),
]

# Q257-A00 (2026-12-12, TSV 37e8e188): per-cell recolour; KEEP unchanged; GREEN split PROOF/TEST
import csv as _csv, os as _os
_Q=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'Q257-A00-88.tsv')
_A={r['frozen_label'].strip():r for r in _csv.DictReader(open(_Q,encoding='utf-8'),delimiter='\t')}
_hit=set()
for _i,(_lab,_tiles) in enumerate(rows):
    _new=[]
    for _tt in _tiles:
        _k=_tt[0].replace('\n',' · ').strip(); _r=_A.get(_k)
        if _r is None: _new.append(_tt); continue
        _hit.add(_r['cell']); _act=_r['A00_action']
        if _act=='GREEN': _col=G if _r['evidence']=='PROOF' else GT
        elif _act=='X': _col=R
        else: _col=_tt[1]
        _new.append((_tt[0],_col,'S') if _r['red_frame'] not in ('無','撤') and len(_tt)>2 else (_tt[0],_col))
    rows[_i]=(_lab,_new)
assert len(_hit)==88, sorted(set(_A)-set(k for k in _A if _A[k]['cell'] in _hit))
MAIN={'M2–ALL 驗收\nQ254 覆蓋 PROOF','U32 之外\nQ254 PROOF','CL7・D1 重放\nT2/T3 綠','P7(8) 全奇\nQ034','P1(8) 恰一奇\nQ034','Q024 δ(A)\nℓ1≤5 TEST','Q256 ℓ1≤7 δ≤1/4\nR28-A PROOF','δ≤1/4 二秩無迫零\nR28-A PROOF','TF-8 讀時規則','終止證明','B1.1-a\n凍結定義','任意 N 顯式公式\n＝完整孤獨跑者猜想','q 倍數者\n擋第一批 IDEA','第一類三錨點\n一般 TF-N OPEN','任意輸入全域分派\n＋Lean 全鏈 OPEN','Q215 兩審計\n3.12.16 補齊'}

TAG={}
for _k in ["兩奇速短零和 一般 X OPEN","最寬段能否 同時被困 OPEN","總有一人滿足 (P)? OPEN","各半數核心 同時表示 OPEN","第一類三錨點 一般 TF-N OPEN","任意輸入全域分派 ＋Lean 全鏈 OPEN","存在性 E OPEN","一般 E OPEN","至少一處接回 OPEN","任意輸入 有接回 OPEN","封閉失敗集 R43 OPEN","全敗不可能 OPEN","第一環 OPEN","R48-S 一般 OPEN","合格方向必有 OPEN","R53–R55 合成 OPEN","R54 單一命題 OPEN","逐串列 ∃i,u 違反 (D)","共同比較時刻 R57 OPEN","一般存在性 GAP","一般選參 GAP","同段全邊 (8) 選段 GAP","六秩 1/8 OPEN","子證書來源 全域 GAP"]: TAG[_k]="≡TF"
for _k in ["q 倍數者 擋第一批 IDEA","5q/3 階梯 棄用","冪次・權重分支 停損","跨分量總界 GAP","低代價表示 GAP","中段 M<w<qM 覆蓋 GAP","式 (7) 全稱正性 GAP","某投影必含整數 §6 GAP","C16L 完整成本界 GAP"]: TAG[_k]="停損"
for _k in ["R17 測試入口 定義域 GAP","EXTRA24 可變 r OPEN","Lean A17 原件 GAP","R30 S′ 子核 OPEN","實數→有理一步 Lean 未形式化"]: TAG[_k]="外包"
cw,ch,gx,gy,left,top=118,58,10,16,190,170
W=left+10*(cw+gx)+20; QH=150; H=top+len(rows)*(ch+gy)+115+QH
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((26,24),f"PT-019 TF-N 拼圖（{NOW:%Y-%m-%d %H:%M} +08）",font=f(26,True),fill='black')
cnt={}
d.multiline_text((26,64),'主線（藍框）：M2 交付固定 N=6,7 的構造與覆蓋 → M3 用 N=8 檢驗哪些分支規則可推廣 →\nM4／M5 把可推廣的規則整理成任意 N 的統一構造、覆蓋與終止證明，接到 M6。\n「擱」＝帳本格，留原卡追溯；經討論證明主線必要，才摘「擱」派工。M4／M5 由 M6 直攻覆蓋，全數擱置（Tuzi 12-21）。M6 灰格標籤：≡TF＝TF-N 換說法　停損＝已關方向　外包＝可派席位',font=f(15),fill='#1f4fbf',spacing=6)
for r,(lab,tiles) in enumerate(rows):
    y=top+r*(ch+gy)
    d.text((26,y+ch/2),lab,font=f(15,True),fill='black',anchor='lm')
    for c,tt in enumerate(tiles):
        t,(col,tc)=tt[0],tt[1]
        x=left+c*(cw+gx)
        d.rounded_rectangle([x,y,x+cw,y+ch],6,fill=col)
        d.multiline_text((x+cw/2,y+ch/2),t,font=f(11),fill='white' if tc=='w' else '#333',anchor='mm',align='center',spacing=3)
        if len(tt)>2: d.rounded_rectangle([x-3,y-3,x+cw+3,y+ch+3],8,outline='#c0392b',width=3); cnt['S']=cnt.get('S',0)+1
        if ((lab.startswith('M2') and lab!='M2–ALL 驗收' and col in (O[0],Y[0]) and t not in MAIN) or (lab[:2] in ('M4','M5') and lab!='M5 A00 推理')):
            d.text((x+cw-4,y+3),'擱',font=f(11),fill='#7a1f1f',anchor='ra'); cnt['P']=cnt.get('P',0)+1
        _tg=TAG.get(t.replace('\n',' '))
        if _tg:
            _tc={'≡TF':'#1f3a7a','停損':'#7a4a00','外包':'#0b6b3a'}[_tg]
            d.rounded_rectangle([x+2,y+2,x+30,y+15],3,fill='white',outline=_tc); d.text((x+16,y+8),_tg,font=f(9),fill=_tc,anchor='mm'); cnt['tag'+_tg]=cnt.get('tag'+_tg,0)+1
        if t in MAIN: d.rounded_rectangle([x-4,y-4,x+cw+4,y+ch+4],9,outline='#1f4fbf',width=4)
        cnt[col]=cnt.get(col,0)+1
    if False:
        d.multiline_text((left+cw+gx+8,y+ch/2),'① 覆蓋：N=6／7 凍結入口・分派・等號出口・例外接成全鏈證明；U32 外寫明適用範圍\n② 實際跑通：Q215 獨立重放 CL7 新配置，四項驗收；每條合法路徑終止並交證書\n③ 成本算完：全鏈位成本條件補齊；R7 自然路徑有限高度界，實際建表成本仍須交代（Q216 範圍）',font=f(12),fill='black',anchor='lm',spacing=4)
qy=top+len(rows)*(ch+gy)+10
d.text((26,qy),"Time Forge 四象限（A00 12-19，IDEA／TEST，有限樣本）　X＝直接取時　Y＝降階接回",font=f(15,True),fill='black')
qs=[("🟢 I 雙重保障","#2e8b57","A 439 · B 462"),("🔵 II 降階救回","#5b8def","A 1 · B 0"),("🔴 III 待研究","#d9534f","A 2 · B 74 → R23 前綴後 0"),("🟣 IV 直接命中","#8e5bd0","A 160 · B 388")]
for i,(a,c,b) in enumerate(qs):
    x=left+i*(2*cw+2*gx+5); d.rounded_rectangle([x,qy+30,x+2*cw+gx,qy+30+ch],6,fill=c)
    d.multiline_text((x+(2*cw+gx)/2,qy+30+ch/2),a.split(' ',1)[1]+"\n"+b,font=f(12),fill='white',anchor='mm',align='center',spacing=3)
d.text((26,qy+30+ch/2),"A 歷史 602\nB 特選 924",font=f(13),fill='black',anchor='lm')
d.text((26,qy+30+ch+12),"目標：∀N≥2，Q_III(N)=∅（OPEN）。B 剩 74 筆全含速度 7；R23 前綴有已知失手族（R23 §5）。",font=f(13),fill='#333')
leg=[(G[0],"PROOF 已簽"),(GT[0],"驗收 TEST（A00 綠）"),(Y[0],"TEST・待升 PROOF"),(T[0],"TEST・終點"),(B[0],"OPEN・在做"),(R[0],"COUNTEREXAMPLE"),(O[0],"OPEN／GAP"),(I[0],"IDEA")]
d.rectangle([26,H-88,48,H-66],outline='#c0392b',width=3); d.text((56,H-77),f"紅框＝A00 留框（Q257：S023、S053） {cnt.get('S',0)}　·　淺綠＝A00 驗收 TEST，不計入證明數",font=f(14),fill='black',anchor='lm')
x=26;y=H-50
for col,t in leg:
    d.rectangle([x,y,x+22,y+22],fill=col); s=f"{t} {cnt.get(col,0)}"
    d.text((x+30,y+11),s,font=f(14),fill='black',anchor='lm'); x+=60+int(d.textlength(s,font=f(14)))
im.save(f'PT019-puzzle-{NOW:%Y-%m-%d}.png'); print(cnt)

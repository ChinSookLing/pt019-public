from PIL import Image, ImageDraw, ImageFont
F='/workspace/work/cchannel/NotoSansSC.ttf'
def f(s,b=False):
    ft=ImageFont.truetype(F,s)
    try: ft.set_variation_by_name('Bold' if b else 'Regular')
    except Exception: pass
    return ft
G,Y,B,R,O,I=('#2e8b57','w'),('#e0a82e','w'),('#5b8def','w'),('#d9534f','w'),('#cfd3da','k'),('#c9b8e8','k')
T=('#efe3b8','k')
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
("M3 TF-8 試階",[("P7(8) 全奇\nQ034",G),("P1(8) 恰一奇\nQ034",G),("Q024 δ(A)\nℓ1≤5 TEST",Y),("Q024 ℓ1≤7\n下一格",B),("d=7 C_k 表",O),("TF-8 讀時規則",O)]),
("M4 固定 N 讀時器",[("終止證明",O),("成本界",O)]),
("M5 B1.1・B1.2",[("B1.1-a\n凍結定義",O),("B1.1-b\nE0(N)",O),("B1.1-c\n分派 G(N)-r",O),("B1.1-d\n總裝",O),("B1.2-a\nκ_d 一般式",O),("B1.2-b\nZR-D(r)",O),("B1.2-c\nZR-OUT(N)",O),("B1.2-d\n降秩・有限性",O),("B1.2-e\nLLL-T_d",O)]),
("M5 B1.3・B2.1",[("B1.3-a\nUMN-r(N)・W(N)",O),("B1.3-b\nK1(N)／R12(N)",O),("B1.3-c\n秩二閾上",O),("B1.3-d 閾下核\n卡死點",O),("B1.3-e\n鍵型有限",O),("B2.1-a\nNO-POS 退役",O),("B2.1-b\n引用審計",O)]),
("M5 B2.2・B2.3",[("B2.2-a\nEMPTY 不觸發",O),("B2.2-b\n緊實例分類",O),("B2.2-c\nC7 本體",I),("B2.3-a\n來源綁定",O),("B2.3-b\n統一閉合",O),("B2.3-c\n逐張閾下表",O)]),
("M6 終點 TF-N",[("任意 N 顯式公式\n＝完整孤獨跑者猜想",O)]),
]
MAIN={'M2–ALL 驗收\nQ254 覆蓋 PROOF','U32 之外\nQ254 PROOF','CL7・D1 重放\nT2/T3 綠','P7(8) 全奇\nQ034','P1(8) 恰一奇\nQ034','Q024 δ(A)\nℓ1≤5 TEST','Q024 ℓ1≤7\n下一格','TF-8 讀時規則','終止證明','B1.1-a\n凍結定義','任意 N 顯式公式\n＝完整孤獨跑者猜想','Q215 兩審計\n3.12.16 補齊'}
cw,ch,gx,gy,left,top=118,58,10,16,190,170
W=left+10*(cw+gx)+20; H=top+len(rows)*(ch+gy)+80
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((26,24),f"PT-019 TF-N 拼圖（{NOW:%Y-%m-%d %H:%M} +08）",font=f(26,True),fill='black')
cnt={}
d.multiline_text((26,64),'主線（藍框）：M2 交付固定 N=6,7 的構造與覆蓋 → M3 用 N=8 檢驗哪些分支規則可推廣 →\nM4／M5 把可推廣的規則整理成任意 N 的統一構造、覆蓋與終止證明，接到 M6。\n「擱」＝帳本格，留原卡追溯；經討論證明主線必要，才摘「擱」派工。',font=f(15),fill='#1f4fbf',spacing=6)
for r,(lab,tiles) in enumerate(rows):
    y=top+r*(ch+gy)
    d.text((26,y+ch/2),lab,font=f(15,True),fill='black',anchor='lm')
    for c,tt in enumerate(tiles):
        t,(col,tc)=tt[0],tt[1]
        x=left+c*(cw+gx)
        d.rounded_rectangle([x,y,x+cw,y+ch],6,fill=col)
        d.multiline_text((x+cw/2,y+ch/2),t,font=f(11),fill='white' if tc=='w' else '#333',anchor='mm',align='center',spacing=3)
        if len(tt)>2: d.rounded_rectangle([x-3,y-3,x+cw+3,y+ch+3],8,outline='#c0392b',width=3); cnt['S']=cnt.get('S',0)+1
        if lab.startswith('M2') and lab!='M2–ALL 驗收' and col in (O[0],Y[0]) and t not in MAIN:
            d.text((x+cw-4,y+3),'擱',font=f(11),fill='#7a1f1f',anchor='ra'); cnt['P']=cnt.get('P',0)+1
        if t in MAIN: d.rounded_rectangle([x-4,y-4,x+cw+4,y+ch+4],9,outline='#1f4fbf',width=4)
        cnt[col]=cnt.get(col,0)+1
    if False:
        d.multiline_text((left+cw+gx+8,y+ch/2),'① 覆蓋：N=6／7 凍結入口・分派・等號出口・例外接成全鏈證明；U32 外寫明適用範圍\n② 實際跑通：Q215 獨立重放 CL7 新配置，四項驗收；每條合法路徑終止並交證書\n③ 成本算完：全鏈位成本條件補齊；R7 自然路徑有限高度界，實際建表成本仍須交代（Q216 範圍）',font=f(12),fill='black',anchor='lm',spacing=4)
leg=[(G[0],"PROOF 已簽"),(Y[0],"TEST・待升 PROOF"),(T[0],"TEST・終點"),(B[0],"OPEN・在做"),(R[0],"COUNTEREXAMPLE"),(O[0],"OPEN／GAP"),(I[0],"IDEA")]
d.rectangle([W-330,H-50,W-308,H-28],outline='#c0392b',width=3); d.text((W-300,H-39),f"紅框＝可掃（交 A00 升 PROOF）{cnt.get('S',0)}",font=f(14),fill='black',anchor='lm')
x=26;y=H-50
for col,t in leg:
    d.rectangle([x,y,x+22,y+22],fill=col); s=f"{t} {cnt.get(col,0)}"
    d.text((x+30,y+11),s,font=f(14),fill='black',anchor='lm'); x+=60+int(d.textlength(s,font=f(14)))
im.save(f'PT019-puzzle-{NOW:%Y-%m-%d}.png'); print(cnt)

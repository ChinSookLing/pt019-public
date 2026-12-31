# PT-019 拼圖 第 3 頁：T5 全域覆蓋子樹（A00 T5 計畫 fc8fb56a，2026-12-23）
from PIL import Image, ImageDraw, ImageFont
import datetime as _dt, zoneinfo as _z
F='/workspace/work/cchannel/NotoSansSC.ttf'
def f(s,b=False):
    ft=ImageFont.truetype(F,s)
    try: ft.set_variation_by_name('Bold' if b else 'Regular')
    except Exception: pass
    return ft
NOW=_dt.datetime.now(_z.ZoneInfo('Asia/Singapore'))
G,GT,Y,B,R,O,I=('#2e8b57','w'),('#8fd19e','k'),('#e0a82e','w'),('#5b8def','w'),('#d9534f','w'),('#cfd3da','k'),('#c9b8e8','k')
rows=[
 ("假想最小反例","R1–R8\n必須同時成立",R,[("R1 本原・互異\nR2 每 q≤N 整除某行",I),("R3 Band・Anchor\nCanLift 全失效",I),("R4 短關係足夠多\nR5 滿秩（待 Lean）",Y),("R6 最大速度上界\n（待 Lean）",Y),("R7 刪行皆成功\nR8 峰頂 <1/N",O)],"目標：證八條\n不能共存"),
 ("P0｜直攻","TIGHT 卡 T\n緊列結構定理",B,[("T0 離散 8 條 A00 PROOF\n窗口構造未 Lean",Y),("緊型類 T0 判別 (6)\n質數 N 只有標準列",I),("判據失效不推出近等差\nCOUNTEREXAMPLE",R),("K1Bridge 7＋K1Arith 4\nA00 PROOF",G),("WHY-2 重排證書 Ω\n雙審 TEST・未 Lean",Y)],"Astra・Opus\nHesper"),
 ("P0｜直攻","DENSE 稠密連通\n只換少數行",B,[("DIRECTED 20 條\n質數 N 直接取時 PROOF",G),("單行分類・首分母\nLean 8＋紙面 PROOF",G),("任意 C 倍分母\n紙面 PROOF",G),("WINDOWS K2′・小比例\nLean 24＋紙面 PROOF",G),("五階式(4)・最大誤差式\nCOUNTEREXAMPLE",R)],"Astra・Opus\nFable"),
 ("P0｜直攻","FAREY 法里線\n左移判據 S-L",B,[("Sol S-L 判據\nA00 PROOF（紙面）",G),("命題 S 反例\nA00 已簽",R),("O_min 奇數 N≥7\n反例・A00 已簽",R),("前後段・SCALES・JOIN\nLean 40＋紙面 PROOF",G),("LOCK 批刪・反向 (8)\nA00 PROOF＋Lean 14",G)],"Astra・Sol\nQwen・Kimi"),
 ("P0｜直攻","SWEEP 九宮格\n全面進攻（12-25）",B,[("裁讀 (J1)(J2)・§1.4 族\n雙審 TEST・Lean 36",GT),("A2 等秩全封・B-F 降半價\nCOUNTEREXAMPLE",R),("合接 J3–J5 固定模數判據\n雙審 TEST・Lean 9",GT),("⑤ 不能併入 ⑨\n無窮反例族",R),("BOTH 兩端平移 J6・J7\n雙審 TEST・Lean 9",GT),("REUSE 跨分量取時 (13)–(15)\n雙審 TEST・Lean 5",GT)],"Astra・五席\nHesper"),
 ("P0｜直攻","SWEEP 續一\n午後（12-25）",B,[("AB 雙審 TEST\nFable・GLM",GT),("CLASH 雙審 TEST\nFable・GLM",GT),("WEAVE 雙審 TEST\nFable・GLM",GT),("ORBIT 雙審 TEST\nFable・GLM",GT),("RATIO 雙審 TEST\n第 8 條依 ORBIT",GT),("ARCS 雙審 TEST\nFable・GLM",GT)],"Astra・GLM\nFable・Puck"),
 ("P0｜直攻","SWEEP 續二\n晚間（12-25）",B,[("SPLIT 切段付長度\n雙審 TEST・Lean 4",GT),("TREE 樹界・間距 C*\n雙審 TEST・Lean 2",GT),("TREE 局部扣票 (6)\n反例族・全分母失手",R),("SIEVE 逐級秩 (1)\n雙審 TEST・Lean 2",GT),("PEEL 角色分離\n雙審 TEST・Lean 4",GT),("簽核包 14 件\n已交出・待 A00",Y)],"Astra・GLM\nFable・Puck"),
 ("P0｜直攻","SWEEP 續三\n夜間（12-25）",B,[("BENCH 兩端換人\n雙審 TEST・Lean 2",GT),("續包 B\nLean 98・待 A00",Y)],"Astra・GLM\nFable・Puck"),
 ("P0｜直攻","SWEEP 續四\n白天（12-26）",B,[("CHAIN 純整數 (Z)\n雙審 TEST・Lean 11",GT),("ZBRIDGE Lean 53\n雙審 TEST・§9 GAP",GT),("(W′) 不計行數版\nN 行 COUNTEREXAMPLE",R),("(W″) 唯一取等步 1/N\nFable・Opus 同向 GAP",O),("窗口 [0,2/N)\nSol 殘一型・Kimi 重跑",O),("K 包（7ae37170）\n暫不交・待 Tuzi",Y)],"Astra・GLM・Fable\nOpus・Sol"),
 ("P0｜直攻","SWEEP 續五\n夜間（12-26）",B,[("BOXING 雙審 TEST\nLean 98・§7 GAP",GT),("DIRECTZ 雙審 TEST\nLean 72",GT),("CROSSZ 雙審 TEST\nLean 81・(Mid) 護欄",GT),("(Mid) N 行表\nOpus 561 反例",R),("(Mid′) N−1 行\nOpus 駁斥中",O),("RISEZ 雙審 TEST\nLean 123・有界兩支",GT)],"Astra・GLM\nFable・Opus"),
 ("P0｜直攻","SWEEP 續六\n凌晨（12-27）",B,[("FREEZ 雙審 TEST\nLean 167・兩步選擇",GT),("Fable Y4–Y7\nA03 機核 0 失敗",Y),("FREEZ §7 前綴命題\nLASTZ 六人反例",R),("LASTZ Lean 198\nGLM TEST・Fable 審中",Y),("LASTZ §3 s+2h<ℓ\n無上界分支",Y),("transfer 推無上限\n繞圈（Fable 判）",R)],"Astra・GLM\nFable・Opus"),
 ("P0｜WHY","WHY 主攻\nA00 裁定（12-27）",B,[("WHY-1 有界全稱 τ_N=N\nFable・DeepSeek",O),("計數起點 N−L/3 條\nA03 核 N≤2000",Y),("WHY-2 無上限覆蓋\n降階四要件（Sol・Opus）",O),("WHY-FINAL 接回\nN<44（GLM・Kimi）",O),("Lean 全鏈・非作者重編\n雙審・A00 裁 PROOF",O)],"Astra・六席\nHesper"),
 ("P0｜WHY","KEY-12B/12C/13\n下降＋N≤6（12-27）",B,[("KEY-12B 高表下降\n四席雙審 TEST・重放×2",GT),("KEY-12C N=5 全高度\nA00 PARTIAL・GLM/Kimi TEST",Y),("N=6 全上\n七席各自試・2,433 交集",B),("KEY-13 六人定理\nHesper＋Astra-R 接受・待 Lean",Y),("N≥7 j≥6 有界盒\nOPEN",O),("「新分量必存在」\n＝改名 TF-N",O)],"Astra・GLM\nKimi・Opus・Sol"),
 ("P0｜WHY","KEY-55..59／FB-6\n局部 PROOF 583（12-28）",B,[("FB-6 首層 ν(V)\nLean 29/29・A00-R 簽",G),("K(N) 單獨層界\nCOUNTEREXAMPLE",R),("KEY-56..58 42/42\nA00-R 簽・局部",G),("通用 handoff\nthird″ s=57/131・OPEN",O),("KEY-59 最小反例 43/45\nA00-R 簽・§7 OPEN",G),("v8_check・third_scope\nDeepSeek TEST・待簽",Y)],"Astra・Fable\nA00-R・GLM・Kimi"),
 ("P0｜直攻","5E-1 刪行皆成功\n接回卻全失敗",B,[("L2 修正版 PROOF\n舊式 COUNTEREXAMPLE",Y),("單行必要條件\n只涉兩速度與公因數",I),("有向圖・循環整除\nDeepSeek",O),("找單行過雙端不過\nPuck",O),("雙端同時成立？\nAstra",O)],"Astra・DeepSeek\nPuck"),
 ("P0｜直攻","5E-2 全部失敗\n條件能否共存",B,[("滿秩・全模數否決\n無法分層",O),("雙端封鎖\n峰頂 <1/N",O),("子題全成功",O),("矛盾 ⇒ 一般存在性\nGAP",O)],"Astra"),
 ("P0｜直攻","5B-1 滿秩\n速度結構",B,[("N−2 條獨立短關係\nAV=0",I),("餘子式生成速度",O),("Fable 命題 B 九人反例\nCOUNTEREXAMPLE",R),("新算術限制",O)],"Sol・Astra"),
 ("P0｜直攻","5D-2 峰頂剛性\n取等 vs 無解",B,[("L1 φ(q)+ω(q)≤N−1\nA00 PROOF・未雙審",Y),("合數加強 CE\n一般 q≥6 GAP",R),("k≥2 多重貼邊\nGLM",O),("待 Lean",O)],"Neon・GLM"),
 ("P1","5C-1 任意層數\n分層降階",Y,[("Fable G6\n條件式解法・待覆核",Y),("壓縮空間\n≥1/(N+1−m)",I),("逐行誤差 E_i\n多層同時微移",O),("一般分層定理",O)],"Fable"),
 ("P1","5C-2 不可分層\n的結構",B,[("命題 C2\n更強最大速度界",I),("大公因數・差\n有理逼近",O)],"Fable・Opus"),
 ("P1","5D-1 跨模數\n否決",B,[("命題 K 已推翻\n碰撞引理 C 保留",R),("B_i(Q) 覆蓋全單位類",I),("Q 與 2Q・pQ・乘積",O),("跨模數必要不等式",O)],"Opus・GLM"),
 ("P1","5A-2 短關係\n相容性",B,[("共同支撐・奇偶",O),("五組條件⇒正長度\n全敗⇒>N/4 連通組",I),("傅立葉正負抵銷\nIDEA",I)],"Astra・DeepSeek"),
 ("P2","5A-1 短關係\n有效上界",Y,[("定理 A\nA00 PROOF",G),("ShortAGrid 3 條\nA00 PROOF",G),("RL 同號連段 R15\nLean 11 A00 PROOF",G),("有效貢獻上界",O)],"Opus・Astra"),
 ("P2","5B-2 滿秩降階\n再接回",B,[("飽和基・刪一條\n投影命中整數？",I),("須由矩陣證命中\n否則回到 R63",I)],"Sol・Neon"),
]
cw,ch,gx,gy=134,62,8,16
lx,tw,ow=26,170,170
left=lx+190+tw+16
top=230
W=left+6*(cw+gx)+ow+30; H=top+len(rows)*(ch+gy)+150+470+470+250
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((26,22),f"PT-019 TF-N 拼圖 第 3 頁｜T5 核心攻堅（{NOW:%Y-%m-%d %H:%M} +08）",font=f(26,True),fill='black')
d.multiline_text((26,62),"A00 Astra《T5 核心攻堅任務》（2026-12-24）＋ A03 TIGHT 卡。Box、Lean 工程、預算暫放一旁，只攻數學核心：\n假設存在人數最少的無安全時間列，證明 R1–R8 不能同時成立。各席同時進攻，不必逐項爬樓梯。",font=f(15),fill='#1f4fbf',spacing=6)
d.rounded_rectangle([26,118,26+700,118+60],8,fill=B[0]); d.rounded_rectangle([22,114,30+700,182],10,outline='#1f4fbf',width=4)
d.multiline_text((376,148),"一般存在性：任意 N、任意整數速度必有安全時間\n（第 2 頁 T5.6・T5.10；結項句 TFN_Final_named）",font=f(14,True),fill='white',anchor='mm',align='center',spacing=4)
d.rounded_rectangle([746,118,W-26,178],8,fill=I[0])
d.multiline_text(((746+W-26)/2,148),"P0：TIGHT・5E-1・5E-2・5B-1・5D-2　P1：5C-1・5C-2・5D-1・5A-2\nP2：5A-1・5B-2　｜　紙面推導記 IDEA，Lean 後才升級",font=f(13),fill='#333',anchor='mm',align='center',spacing=4)
d.text((left,top-26),"證據 ／ 缺口",font=f(14,True),fill='#555'); d.text((W-ow-14,top-26),"主責",font=f(14,True),fill='#555')
prev=None
for r,(lane,task,tc,tiles,own) in enumerate(rows):
    y=top+r*(ch+gy)
    if lane!=prev:
        d.line([20,y-gy/2,W-20,y-gy/2],fill='#dddddd',width=1)
        d.text((lx,y+ch/2),lane,font=f(15,True),fill='black',anchor='lm'); prev=lane
    tx=lx+190
    d.rounded_rectangle([tx,y,tx+tw,y+ch],8,fill=tc[0])
    d.multiline_text((tx+tw/2,y+ch/2),task,font=f(13,True),fill='white' if tc[1]=='w' else '#333',anchor='mm',align='center',spacing=3)
    d.line([tx+tw,y+ch/2,left-4,y+ch/2],fill='#999',width=2)
    for c,(t,(col,k)) in enumerate(tiles):
        x=left+c*(cw+gx)
        d.rounded_rectangle([x,y,x+cw,y+ch],6,fill=col)
        d.multiline_text((x+cw/2,y+ch/2),t,font=f(11),fill='white' if k=='w' else '#333',anchor='mm',align='center',spacing=3)
    d.multiline_text((W-ow-14,y+ch/2),own,font=f(13),fill='black',anchor='lm',spacing=3)
qy=top+len(rows)*(ch+gy)+4
d.text((26,qy),"已簽地基：定理 A・H2・DUp・CertExists・ZLow・G0/G1・RL・K1・FAREY 51 條（A00 PROOF）。缺口：一般稠密帶（強干涉⇒可用整數結構）。",font=f(14),fill='#333')
d.text((26,qy+26),"A03 責任：每張新推導做精確核查與反例護欄；每張方向卡先過繞圈檢查（R58–R62 單一預設選擇）。",font=f(14),fill='#333')
# ── 兩張九宮格疊圖（2026-12-25 07:30，Hesper 九宮格 + A00 逐格裁讀）──
y0=qy+70
d.line([20,y0-14,W-20,y0-14],fill='#999',width=2)
d.text((26,y0),"WHY 九宮格疊圖｜Hesper 看輸入結構（上游）＋ Astra 看安全集幾何（下游）",font=f(20,True),fill='black')
d.text((26,y0+32),"格色依 A00 九宮格（2026-12-25 11:25）。J7：K(X)>|Λ| ⇒ 有安全時間，⑦⑧⑨ 同一張帳；取等反例顯示只比總數不夠。缺的是兩張圖之間的對應定理：由速度的整數關係推出刪行後安全集是正長段還是只剩孤立點。",font=f(13),fill='#1f4fbf')
gw,gh,gg=200,64,8
grid=[("① 小分母門 FreeMod\nA00 已簽",G),("② 單大行橋 K1\nA00 已簽",G),("③ 少數大行 WINDOWS\n已簽範圍",G),
      ("④ 法里窗口 FAREY\n已簽範圍（撤回只查最小缺項）",G),("⑤ 密帶\n核心 OPEN\n正長段・孤立點都要考慮",B),("⑥ 批量刪行 LOCK\nA00 已簽",G),
      ("⑦ 安全分量下界（改寫）\n舊＋新分量・不重複入帳",Y),("⑧ 被困計數與方向（改寫）\n舊出口可全封・查新分量",Y),("⑨ 孤立安全點\n保留取等・全稱待證",Y)]
gx0,gy0=26,y0+92
d.text((gx0,gy0-4),"Hesper 九宮格（三層：鬆列／緊列／刪行接回）",font=f(14,True),fill='#555',anchor='lb')
sx=gx0+3*(gw+gg)+40
for i in range(3):
    d.line([gx0+1*(gw+gg)+gw,gy0+gh+gg+gh/2,sx-4,gy0+i*(gh+gg)+gh/2],fill='#1f4fbf',width=2)
for i,(t,(col,k)) in enumerate(grid):
    r,c=divmod(i,3); x=gx0+c*(gw+gg); y=gy0+r*(gh+gg)
    d.rounded_rectangle([x,y,x+gw,y+gh],8,fill=col)
    d.multiline_text((x+gw/2,y+gh/2),t,font=f(12,True),fill='white' if k=='w' else '#333',anchor='mm',align='center',spacing=3)
# ⑤ 下拆三去向
sx=gx0+3*(gw+gg)+40; sw=W-sx-26
d.text((sx,gy0-4),"⑤ 密帶的剩餘輸入 → A00 分流（另一套編號，非九宮格）",font=f(14,True),fill='#555',anchor='lb')
splits=[("有正長安全段，B≤L → A00 分流 (3)","舊段可全封（N=7 例 4/13 在新分量）→ 須找新分量",B),
        ("只有孤立點，有單位格 → A00 分流 (5)(6)","高速行能否佔滿所有單位類？單位格外的出口",B),
        ("只有孤立點，無單位格 → A00 分流 (8)(9)","反向貼邊只是必要條件；非貼邊行也能擋",B)]
for i,(a,b,(col,k)) in enumerate(splits):
    y=gy0+i*(gh+gg)
    d.rounded_rectangle([sx,y,sx+sw,y+gh],8,fill=col)
    d.text((sx+14,y+18),a,font=f(13,True),fill='white',anchor='lm'); d.text((sx+14,y+44),b,font=f(12),fill='white',anchor='lm')
ty=gy0+3*(gh+gg)+16
d.rounded_rectangle([26,ty,W-26,ty+118],8,fill=I[0])
d.multiline_text((40,ty+10),"A00 對照例（兩張都已精確整數核過，TEST；A03 另行重算吻合）\n"
 "　第一張 10,20,30,40,50,60,70,81：刪 81 後 = 標準列 1..7 的十倍 → 只有孤立安全點（九宮格 ⑨）\n"
 "　第二張 10,20,31,40,50,60,70,81：刪 81 後 x=1/27 最小折距 4/27>1/8 → 有正長安全段（A00 分流 (3)）\n"
 "　兩張母題共用 41/80，折距 1/8、9/80，皆 >1/9。速度只差 1、大行數相同，安全集性格完全不同 ⇒ 大行數不能單獨決定走 ⑦⑧ 還是 ⑨。",font=f(13),fill='#333',spacing=6)
ny=ty+132
d.text((26,ny),"A00 修正：⑦＞⑧ 只是充分條件；較小子題成立是合法歸納假設（基例＋一般步閉合即可）。A00 下一主攻 = ⑤×⑦×⑧×⑨ 交點：若每個安全分量都被困住，固定整數速度能否同時滿足全部阻擋位置與方向？",font=f(13,True),fill='#b03030')

# WHY 四格 DONE/TODO (A00 2026-12-27 03:20, Tuzi asked)
wy=ny+34
d.line([20,wy,W-20,wy],fill='#888',width=2)
d.text((26,wy+12),"WHY 最終研究框架（A00 2026-12-27，方向 FINAL・方法開放・證明 OPEN）",font=f(20,True),fill='black')
d.text((26,wy+44),"驗收只有一條：任意 N≥2、任意 N−1 條非零整數相對速度，存在 t∈(0,1) 使每行 ‖v t‖ ≥ 1/N（等號通過）。四格未改簽核。",font=f(13),fill='#1f4fbf')
cols4=[("⑤ 密帶 → 全域結構覆蓋",B,
 ["小分母・單大行・少數大行・法里窗口・批量刪行","WHY-1 有界範圍（質數界）","WHY-2 部分無上限接回","定理 B 擴大有界範圍"],
 ["剩餘速度必然的整數關係","有界全稱補齊","無上限剩餘：降階／壓縮／直解","所有分支合起來完整覆蓋"]),
 ("⑦ 安全分量 → 安全空間供給",Y,
 ["新舊分量精確判定","三種成功：只舊／只新／新舊皆有","Astra・Sol 無界族共同接回式（28 張定向測試）"],
 ["由速度結構推安全分量下界","新分量必然出現的條件","哪些分量必可利用","共同接回式雙審＋Lean"]),
 ("⑧ 阻擋能力 → 全面封鎖不可能",Y,
 ["部分阻擋上界與方向判據","J7 數量佔優為充分條件","舊分量可全封（N=7 例）","任何預先固定的有限候選表都可被封","部分動態選時接回"],
 ["同時封死全部分量的必要條件","哪些阻擋條件互相矛盾","舊分量全封後保住其他出口","由 N−1 行數量推出不能全封"]),
 ("⑨ 孤立安全點 → 零餘裕存在性",Y,
 ["1/N 取等通過","標準列 1..N−1 零餘裕","孤立點・端點精確判定","部分有／無單位格接回條件"],
 ["何種結構必產生孤立安全點","單位格全被擋的剩餘情形","無單位格・反向貼邊剩餘","無正長段時仍保住一點"])]
cw4=(W-52-3*14)//4; by=wy+72; bh=330
for i,(t,(col,k),done,todo) in enumerate(cols4):
    x=26+i*(cw4+14)
    d.rounded_rectangle([x,by,x+cw4,by+40],8,fill=col)
    d.text((x+cw4/2,by+20),t,font=f(14,True),fill='white' if k=='w' else '#333',anchor='mm')
    d.rounded_rectangle([x,by+46,x+cw4,by+bh],8,fill='#f4f6f8',outline='#ccc')
    yy=by+56
    d.text((x+10,yy),"已完成（DONE）",font=f(13,True),fill=G[0]); yy+=22
    for it in done:
        d.text((x+14,yy),"・"+it,font=f(12),fill='#333'); yy+=20
    yy+=8; d.text((x+10,yy),"待完成（TODO）",font=f(13,True),fill='#b03030'); yy+=22
    for it in todo:
        d.text((x+14,yy),"・"+it,font=f(12),fill='#333'); yy+=20
d.text((26,by+bh+14),"最終四筆未清帳：⑤ 局部結構定理 → 欠全域結構覆蓋｜⑦ 安全空間判定 → 欠普遍供給保證｜⑧ 局部阻擋限制 → 欠全面封鎖不可能｜⑨ 等號與孤立點判定 → 欠零餘裕存在保證",font=f(13,True),fill='#b03030')

# 3Q seat contributions → grid (Hesper 03:30)
qy=by+bh+48
d.text((26,qy),"3Q 席位成果 → 落在哪一格（雙審 TEST，未改簽核）",font=f(16,True),fill='black')
qrows=[("Q1 有界全稱（WHY-1）","⑤","A00 質數界 τ_N=N・Lean；GLM 全 TEST；DeepSeek：速度 p 封整段中段標籤（B≥p 卡點）；Fable：引理 X、Y13 計數止於 2N"),
("Q2 無上限覆蓋（WHY-2）","⑤ ⑦","A00 半數分支・精確計數 b_w・二分讀取；Sol R1 同一預算式（獨立）；GLM 全 TEST；Opus 放寬版反例，缺口樣本由 ① 小分母 1/4 解"),
("Q3 接回 ZBRIDGE","接合","GLM endpoint_iff・why_iff_Z；Kimi 計數起點 floor(15N/7)；A00 frozen_iff_Z（Lean）"),
("WHY-FINAL・GRID-EXIT","⑦ ⑧ ⑨","A00 漏表族已接回、N=7 舊分量全封解在新分量 4/13、定理 A/B；Sol V′ 兩例外族；Opus (Mid′) 反例；Fable (SD)・Y17・(B′)；GLM 合數 2N−1 可駁句")]
yy=qy+30
for a,b,c in qrows:
    d.rounded_rectangle([26,yy,W-26,yy+38],6,fill=GT[0])
    d.text((36,yy+19),a,font=f(13,True),fill='#123',anchor='lm')
    d.text((300,yy+19),b,font=f(13,True),fill='#b03030',anchor='lm')
    d.text((380,yy+19),c,font=f(12),fill='#222',anchor='lm')
    yy+=44
d.text((26,yy+4),"⑧⑨ 沒有對應的 Q：今晚三族反例全落在這兩格 → KEY 直攻 ⑧⑨。",font=f(13,True),fill='#b03030')
leg=[(G[0],"PROOF"),(GT[0],"TEST・已有證據"),(Y[0],"有進展・待覆核"),(B[0],"OPEN・主攻"),(R[0],"COUNTEREXAMPLE"),(O[0],"OPEN／GAP"),(I[0],"IDEA")]
x=26;y=H-46
for col,t in leg:
    d.rectangle([x,y,x+22,y+22],fill=col); d.text((x+30,y+11),t,font=f(14),fill='black',anchor='lm'); x+=60+int(d.textlength(t,font=f(14)))
out=f'PT019-puzzle-p3-T5-{NOW:%Y-%m-%d}.png'; im.save(out); print(out,W,H)

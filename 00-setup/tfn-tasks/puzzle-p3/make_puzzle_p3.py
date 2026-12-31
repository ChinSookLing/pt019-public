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
W=left+5*(cw+gx)+ow+30; H=top+len(rows)*(ch+gy)+150+470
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
d.text((26,y0+32),"格色依 A00 逐格裁讀與簽核書 sign-20261225。缺的是兩張圖之間的對應定理：由速度的整數關係推出刪行後安全集是正長段還是只剩孤立點。",font=f(13),fill='#1f4fbf')
gw,gh,gg=200,64,8
grid=[("① 小分母門\n限 2≤q≤N",G),("② K1 單大行橋\n11 條・保留原前提",G),("③ WINDOWS\nk/N≤2^-320",G),
      ("④ FAREY\n已簽範圍；一般 F、O OPEN",G),("⑤ 密帶\n須重新精確定義",B),("⑥ LOCK 批刪\nA00 PROOF・Lean 14",G),
      ("⑦ A 分量下界\n條件式 PROOF（紙面）",Y),("⑧ B 被困計數\nB3 條件式 PROOF（紙面）",Y),("⑨ C 單位類\nm=4 PROOF；質數冪 GAP",B)]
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
d.text((sx,gy0-4),"⑤ 的剩餘輸入 → Astra 九宮格去向",font=f(14,True),fill='#555',anchor='lb')
splits=[("有正長安全段 → Astra ③","可用分量能否全部被困住？",B),
        ("只有孤立點，有單位格 → Astra ⑤⑥","高速行能否佔滿所有單位類？",B),
        ("只有孤立點，無單位格 → Astra ⑧⑨","本原緊列能否具有這種結構？",B)]
for i,(a,b,(col,k)) in enumerate(splits):
    y=gy0+i*(gh+gg)
    d.rounded_rectangle([sx,y,sx+sw,y+gh],8,fill=col)
    d.text((sx+14,y+18),a,font=f(13,True),fill='white',anchor='lm'); d.text((sx+14,y+44),b,font=f(12),fill='white',anchor='lm')
ty=gy0+3*(gh+gg)+16
d.rounded_rectangle([26,ty,W-26,ty+118],8,fill=I[0])
d.multiline_text((40,ty+10),"A00 對照例（兩張都已精確整數核過，TEST；A03 另行重算吻合）\n"
 "　第一張 10,20,30,40,50,60,70,81：刪 81 後 = 標準列 1..7 的十倍 → 只有孤立安全點（Astra ⑨）\n"
 "　第二張 10,20,31,40,50,60,70,81：刪 81 後 x=1/27 最小折距 4/27>1/8 → 有正長安全段（Astra ③）\n"
 "　兩張母題共用 41/80，折距 1/8、9/80，皆 >1/9。速度只差 1、大行數相同，安全集性格完全不同 ⇒ 大行數不能單獨決定走 ⑦⑧ 還是 ⑨。",font=f(13),fill='#333',spacing=6)
ny=ty+132
d.text((26,ny),"A00 修正：⑦＞⑧ 只是充分條件；較小子題成立是合法歸納假設（基例＋一般步閉合即可）。下一主攻 = 對應定理。A00 暫不發卡、不轉他席。",font=f(13,True),fill='#b03030')
leg=[(G[0],"PROOF"),(GT[0],"TEST・已有證據"),(Y[0],"有進展・待覆核"),(B[0],"OPEN・主攻"),(R[0],"COUNTEREXAMPLE"),(O[0],"OPEN／GAP"),(I[0],"IDEA")]
x=26;y=H-46
for col,t in leg:
    d.rectangle([x,y,x+22,y+22],fill=col); d.text((x+30,y+11),t,font=f(14),fill='black',anchor='lm'); x+=60+int(d.textlength(t,font=f(14)))
out=f'PT019-puzzle-p3-T5-{NOW:%Y-%m-%d}.png'; im.save(out); print(out,W,H)

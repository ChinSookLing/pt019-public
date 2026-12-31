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
 ("P0｜直攻","FAREY 法里線\n左移判據 S-L",B,[("Sol S-L 判據\nA00 PROOF（紙面）",G),("命題 S 反例\nA00 已簽",R),("O_min 奇數 N≥7\n反例・A00 已簽",R),("前後段・SCALES・JOIN\nLean 40＋紙面 PROOF",G),("LOCK 雙審 TEST\n待簽",GT)],"Astra・Sol\nQwen・Kimi"),
 ("P0｜直攻","5E-1 刪行皆成功\n接回卻全失敗",B,[("雙端封鎖三式\n同一 ℓ・紙面",I),("單行必要條件\n只涉兩速度與公因數",I),("有向圖・循環整除\nDeepSeek",O),("找單行過雙端不過\nPuck",O),("雙端同時成立？\nAstra",O)],"Astra・DeepSeek\nPuck"),
 ("P0｜直攻","5E-2 全部失敗\n條件能否共存",B,[("滿秩・全模數否決\n無法分層",O),("雙端封鎖\n峰頂 <1/N",O),("子題全成功",O),("矛盾 ⇒ 一般存在性\nGAP",O)],"Astra"),
 ("P0｜直攻","5B-1 滿秩\n速度結構",B,[("N−2 條獨立短關係\nAV=0",I),("餘子式生成速度",O),("Fable 命題 B 九人反例\nCOUNTEREXAMPLE",R),("新算術限制",O)],"Sol・Astra"),
 ("P0｜直攻","5D-2 峰頂剛性\n取等 vs 無解",B,[("峰頂 a/q・k=1\nφ(q)+ω(q)≤N−1",I),("k=1 合數情形\nNeon",O),("k≥2 多重貼邊\nGLM",O),("待 Lean",O)],"Neon・GLM"),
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
W=left+5*(cw+gx)+ow+30; H=top+len(rows)*(ch+gy)+150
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
leg=[(G[0],"PROOF"),(GT[0],"TEST・已有證據"),(Y[0],"有進展・待覆核"),(B[0],"OPEN・主攻"),(R[0],"COUNTEREXAMPLE"),(O[0],"OPEN／GAP"),(I[0],"IDEA")]
x=26;y=H-46
for col,t in leg:
    d.rectangle([x,y,x+22,y+22],fill=col); d.text((x+30,y+11),t,font=f(14),fill='black',anchor='lm'); x+=60+int(d.textlength(t,font=f(14)))
out=f'PT019-puzzle-p3-T5-{NOW:%Y-%m-%d}.png'; im.save(out); print(out,W,H)

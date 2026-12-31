# PT-019 route map: stations on the main line to TF-N; only gate items, no time rows.
from PIL import Image, ImageDraw, ImageFont
import datetime as _dt, zoneinfo as _z
F='/workspace/work/cchannel/NotoSansSC.ttf'
def f(s): return ImageFont.truetype(F,s)
G,Y,T,O,B=('#2e8b57','w'),('#e0a82e','w'),('#efe3b8','k'),('#cfd3da','k'),('#5b8def','w')
NOW=_dt.datetime.now(_z.ZoneInfo('Asia/Singapore'))
HERE='M3'
st=[
("M0–M1","立項・釘命題",[("私庫・分工",G),("RUL-001 量詞",G),("Q002 反例封存",G)]),
("M2 ①","N=6/7 覆蓋全鏈",[("N=6 凍結鏈\n條件 PROOF",G),("N=7 凍結鏈\n條件 PROOF",G),("P2–P4 全域\n條件 PROOF",G),("U32 之外\nQ254 PROOF",G),("gcd 覆蓋契約\nQ254 PROOF",G)]),
("M2 ②","實際跑通",[("CL7 70/70 ×2\nT2 綠",G),("CL6・D1 13/13 ×2\nT3 綠",G)]),
("M2 ③","成本（不作門檻）",[("位成本\n條件 TEST 入帳",T)]),
("M2–ALL","驗收 Q254",[("覆蓋・終止 PROOF\n跑通 TEST",G),("MC1 覆蓋門\nT4 綠",G),("MC2 運行門\nT5 綠",G),("MC3 成本門\nT6 綠",G),("MC4 交件\nT7 綠",G)]),
("M3","TF-8 試階",[("P7(8) 全奇",G),("P1(8) 恰一奇",G),("δ(A) ℓ1≤5\nTEST",Y),("Q024 ℓ1≤7\n下一格",B),("d=7 C_k 表",O),("讀時規則",O)]),
("M4","固定 N 讀時器",[("終止證明",O),("成本界",O)]),
("M5","一般 N 構造",[("B1.1 凍結定義",O),("B1.2 降秩・有限",O),("B1.3 秩二閾",O),("B2 統一閉合",O)]),
("M6","終點 TF-N",[("任意 N 顯式公式\n＝孤獨跑者猜想",O)]),
]
cw,ch,gx,top,left,rh=150,62,12,110,300,96
W=left+6*(cw+gx)+170; H=top+len(st)*rh+150
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((26,26),f"PT-019 TF-N 路線圖（{NOW:%Y-%m-%d %H:%M} +08）",font=f(28),fill='black')
d.text((26,66),"只列決定每一站能否通過的關卡；其餘細節格不算進度。",font=f(15),fill='#555')
sx=46
d.line([sx,top+20,sx,top+(len(st)-1)*rh+20],fill='#999',width=4)
for i,(code,name,items) in enumerate(st):
    y=top+i*rh
    g=sum(1 for _,c in items if c==G or (c==T and code.startswith('M2'))); n=len(items)
    done=g==n
    d.ellipse([sx-14,y+6,sx+14,y+34],fill=G[0] if done else ('#5b8def' if code==HERE else 'white'),outline='#555',width=3)
    d.text((76,y+8),code,font=f(20),fill='black'); d.text((76,y+36),name,font=f(15),fill='#333')
    d.rectangle([76,y+62,276,y+74],outline='#888'); d.rectangle([76,y+62,76+int(200*g/n),y+74],fill=G[0])
    d.text((282,y+68),f"{g}/{n}",font=f(12),fill='#333',anchor='lm')
    for c,(t,(col,tc)) in enumerate(items):
        x=left+c*(cw+gx)
        d.rounded_rectangle([x,y,x+cw,y+ch],7,fill=col)
        d.multiline_text((x+cw/2,y+ch/2),t,font=f(13),fill='white' if tc=='w' else '#333',anchor='mm',align='center',spacing=3)
    if code==HERE:
        d.text((left+n*(cw+gx)+4,y+ch/2),"◀ 我們在這裡",font=f(16),fill='#c0392b',anchor='lm')
yb=top+len(st)*rh+10
d.multiline_text((26,yb),"M2 已交接（Q254 PROOF＋Q255 T1–T7 綠，證據 TEST）；HERE 移到 M3。成本帳走收藏線（C01–C17，GPT-C），主線不等。下一步：M3 用 N=8 檢驗哪些分支規則可推廣；先問箭頭卡在哪裡，再決定補哪一格\n新規則：每開一個新 Q，先寫明它解鎖哪一格；說不出就擱置。\n成本類 GAP（s(b)、G1/G2、站 407、B5/B7、鍵寬、K）留原卡，主線依賴時才派工。",font=f(15),fill='black',spacing=8)
x=26;y=H-40
for col,t in [(G[0],'PROOF'),(Y[0],'TEST・待升'),(T[0],'TEST・終點'),(B[0],'下一個開'),(O[0],'OPEN／GAP')]:
    d.rectangle([x,y,x+20,y+20],fill=col); d.text((x+28,y+10),t,font=f(14),fill='black',anchor='lm'); x+=60+int(d.textlength(t,font=f(14)))
out=f'PT019-route-{NOW:%Y-%m-%d-%H%M}.png'; im.save(out); print(out)

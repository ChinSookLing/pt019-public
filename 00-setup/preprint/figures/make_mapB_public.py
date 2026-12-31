# 圖 B 公開版：工作流程圖 + 紅旗條（2027-01-01，已移除私有協議帶）
from PIL import Image, ImageDraw, ImageFont
import math
F='/workspace/work/cchannel/NotoSansSC.ttf'
def f(s,b=False):
    ft=ImageFont.truetype(F,s)
    try: ft.set_variation_by_name('Bold' if b else 'Regular')
    except Exception: pass
    return ft
G,GT,Y,B,R,O,I=('#2e8b57','w'),('#8fd19e','k'),('#e0a82e','w'),('#5b8def','w'),('#d9534f','w'),('#cfd3da','k'),('#c9b8e8','k')
P=('#3b3f8f','w')   # 協議帶底色（深靛）
def box(d,x,y,w,h,c,t,s=13,b=False,r=10):
    d.rounded_rectangle([x,y,x+w,y+h],r,fill=c[0])
    d.multiline_text((x+w/2,y+h/2),t,font=f(s,b),fill='white' if c[1]=='w' else '#222',anchor='mm',align='center',spacing=5)
def arrow(d,x1,y1,x2,y2,col='#555',w=3):
    d.line([x1,y1,x2,y2],fill=col,width=w)
    a=math.atan2(y2-y1,x2-x1)
    for s in (2.6,-2.6): d.line([x2,y2,x2-14*math.cos(a+s/6),y2-14*math.sin(a+s/6)],fill=col,width=w)
def legend(d,y):
    x=40
    for c,t in [(G,'PROOF（A00/A00-R 裁定・Lean）'),(GT,'雙審 TEST・Lean 作者機核'),(Y,'作者交件・待審'),(B,'OPEN・主攻'),(R,'反例／紅旗'),(P,'驗證步驟')]:
        d.rectangle([x,y,x+22,y+22],fill=c[0]); d.text((x+30,y+11),t,font=f(15),fill='#222',anchor='lm'); x+=275
W,H=1700,1595
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((40,28),'圖 B｜我們怎樣工作：一輪從提案到簽核（公開版，2027-01-01）',font=f(30,True),fill='black')
d.text((40,76),'一位人類主持（Tuzi），多位 AI 各司其職；任何結論都要「別人重算、兩席審、Lean 過」才變綠。',font=f(17),fill='#1f4fbf')
# ① 主流程（保留 v1）
steps=[(I,'① 方向\nTuzi 定目標與規則\n（不鑽小例・不繞圈）'),(B,'② 交件\nA00 Astra 寫一輪\n證明＋程式＋Lean'),(Y,'③ 重算\nA03 Hesper 重放 ×2\n獨立手核・歸檔'),(GT,'④ 雙審\n一席證・一席駁\n中文席＋西方席'),(G,'⑤ 裁定\nA00／A00-R 依證據\n裁 PROOF・拼圖轉綠')]
sw=290;y=140
for i,(c,t) in enumerate(steps):
    x=40+i*(sw+40); box(d,x,y,sw,130,c,t,16,True)
    if i<4: arrow(d,x+sw+4,y+65,x+sw+36,y+65)
xr=40+4*(sw+40)+sw/2
arrow(d,xr,y+134,xr,y+185); d.line([xr,y+185,40+sw/2,y+185],fill='#555',width=3); arrow(d,40+sw/2,y+185,40+sw/2,y+136)
d.text((W/2,y+202),'下一輪：缺口（GAP）與反例回到 ① 重新定方向',font=f(15),fill='#555',anchor='mm')
# ③ 紅旗條
ry=375
d.text((40,ry),'紅旗（看見就標紅、退回或更正）',font=f(20,True),fill='black')
flags=['繞圈（換名）\nR58–R62 同一預定選擇','鑽小例\n逐個加 N・加點數','數字誇大\n張數與實際不符','作者重跑\n冒充獨立驗證','取等邊界\n端點恰好取等被丟','讀取器錯誤\nverify.cpp 取等漏讀']
fw=(W-80-5*16)/6
for i,t in enumerate(flags): box(d,40+i*(fw+16),ry+38,fw,84,R,t,15)
# ④ 席位分工（保留 v1，加 A00-R）
sy=535
d.text((40,sy),'席位分工（各自只做一件事）',font=f(20,True),fill='black')
seats=[('A00 Astra','主筆・裁定 PROOF'),('A00-R Astra-R','簽核席：只審閱、逐項簽'),('A03 Hesper','重算・審稿卡・歸檔・繞圈把關'),('A08 Puck','信差：把卡送到網頁席位並帶回'),('Fable / Kimi / Sol','證明席：嘗試證、找出最小未證命題'),('Opus / DeepSeek / GLM','反駁席：專找反例、審措辭與量詞'),('Bill・Puck（Lean）','非作者重編，確認不是作者自說自話'),('Tuzi','主席：定規則・批准對外動作')]
for i,(a,b) in enumerate(seats):
    x=40+(i%2)*820; yy=sy+40+(i//2)*80
    box(d,x,yy,250,66,B if a!='Tuzi' else I,a,16,True); d.text((x+270,yy+33),b,font=f(16),fill='#222',anchor='lm')
# ⑤ 實例（v1 早上 KEY 時間線 + KEY-6 協議實例）
ey=920
d.text((40,ey),'今天一個實例：KEY（2026-12-27 早上，約 3 小時）',font=f(20,True),fill='black')
tl=[(Y,'03:30\nHesper 起點包\n七項問題'),(Y,'07:31\nAstra 交 (B′)\n＋160 人證書'),(GT,'07:35\n重放 ×2 PASS\n手核 0 失敗'),(GT,'07:52\nGLM＋Fable 雙審\nN=11 全 646,646 張核過'),(Y,'08:12\nAstra 交 KEY-1\n跨分量整數關係'),(B,'08:18\nGLM 找出 GAP\n六席接力攻缺口')]
for i,(c,t) in enumerate(tl):
    x=40+i*275; box(d,x,ey+38,255,104,c,t,15)
    if i<5: arrow(d,x+258,ey+90,x+272,ey+90)
ky=1090
d.text((40,ky),'一輪走一遍：KEY-6（固定核心列外加兩行）',font=f(20,True),fill='black')
k6=[(P,'指紋\nfb78bfd0\nSUMS 106/106'),(P,'重放 ×2\n45 個 Lean 模組\n輸出一致'),(P,'A03 手核\n43 萬張構造\n0 失敗'),(GT,'GLM・Kimi\n各 9 項 TEST'),(GT,'Opus 反駁\n無反例'),(P,'繞圈檢查\n族＝真增量\n全稱＝TF-N'),(Y,'A00-R\n第 006 批\n待簽')]
kw=(W-80-6*14)/7
for i,(c,t) in enumerate(k6):
    x=40+i*(kw+14); box(d,x,ky+38,kw,104,c,t,15)
    if i<6: arrow(d,x+kw+1,ky+90,x+kw+13,ky+90)
d.text((40,ky+160),'本輪狀態：TEST（非作者重放＋手核＋三席審），未有 PROOF 裁定。終端公式 TF-N 仍為 OPEN。',font=f(16),fill='#555')
# ⑥ 不變的規矩（保留 v1）
gy=1300
d.text((40,gy),'不變的規矩',font=f(20,True),fill='black')
rules=['只有 A00／A00-R 能裁 PROOF；其他席位的輸出只算 TEST / GAP / 反例','綠色 = 兩席非作者審過 + Lean 通過；作者自己跑過只算黃色','反例不是失敗：它劃出方法的邊界，並記名歸功給找到的席位','全部紀錄存入私人 GitHub 檔案庫（帶時間戳），可逐輪重放；結果驚人前不公開','關網（WEB OFF）：不查文獻拼湊；外部論文永不洗白']
for i,t in enumerate(rules): d.text((60,gy+42+i*38),'・'+t,font=f(17),fill='#222')
legend(d,H-52)
im.save('PT019-figB-workflow-public-2027-01-01.png')
print('ok')

# PT-019 gantt, pure PIL (matplotlib absent in sandbox; no installs, WEB OFF)
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime as D, timedelta as T
import datetime as _dt, zoneinfo as _z
F='/workspace/work/cchannel/NotoSansSC.ttf'
def f(s,b=False):
    ft=ImageFont.truetype(F,s)
    try: ft.set_variation_by_name('Bold' if b else 'Regular')
    except Exception: pass
    return ft
INK=(29,29,31); BG=(232,232,234); MUT=(120,120,124); GRID=(214,214,218)
C={'done':'#607868','run':'#7f93c4','plan':'#dbb691','rest':'#c9a3a8','open':'#a79fb8'}
d=lambda s:D.strptime(s,'%m-%d %H:%M').replace(year=2026)
rows=[
("M0–M1 立項・釘命題","12-07 11:00","12-07 19:00",'done',"RUL-001"),
("M2 N=6／N=7 覆蓋","12-07 20:00","12-09 01:00",'done',"Q048・Q051 PROOF"),
("M2 G3 工程・總量","12-08 21:00","12-09 05:00",'done',"Q054–Q084"),
("poly45 v2 壓測（K11 Q100）","12-09 08:26","12-09 10:49",'done',"136/136 TEST"),
("Lean 170 證書（Q102）","12-09 10:28","12-09 12:34",'done',"Q106 PROOF"),
("M5 拆解樹（Q103 Opus）","12-09 11:55","12-09 12:05",'done',"22 子塊・OPEN"),
("M2 免掃描簽核鏈 Q109–Q163","12-09 13:00","12-09 20:40",'done',"多項 PROOF・chain6_v8 TEST"),
("GPT-C 位成本表 v1（Q162）","12-09 20:33","12-09 20:58",'done',"1,245 行 TEST"),
("GLM 審 Q160（Q164→Q167）","12-09 20:42","12-09 22:30",'done',"Q167 多項 PROOF"),
("Opus 6.2 全域性（Q165→Q169）","12-09 20:45","12-09 22:40",'done',"P2–P4 條件 PROOF"),
("Opus chain6_v9（Q170→Q175）","12-09 22:40","12-10 00:00",'done',"v9 = CL6 TEST 基線"),
("GPT-C Φ・HNF・F5・T3（Q173）","12-09 21:00","12-10 02:42",'done',"TEST 待 A00"),
("Hesper v10 去診斷（Q178）","12-10 00:00","12-10 00:30",'done',"TEST 待 A00"),
("Opus umn_v2・可達性（Q172）","12-09 23:01","12-10 07:51",'done',"umn_v2 TEST・可達 OPEN"),
("Opus SRM 引理（Q179）","12-10 07:58","12-10 08:20",'done',"卡住・OPEN"),
("Hesper 臨時主席（Q176-A00）","12-10 00:00","12-10 18:00",'run',"只登 TEST／OPEN／GAP"),
("GPT-C C_R7（Q177）","12-10 08:46","12-10 18:00",'run',"分段・待 next"),
("DeepSeek 復算・GLM 審","12-10 09:00","12-12 18:00",'plan',"12-12 18:00"),
("交還 A00・待簽清單","12-10 18:00","12-10 19:30",'plan',"Q175 七項・v10・umn_v2"),
("K11 最後新任務","12-10 18:45","12-10 23:59",'plan',"23:59 止"),
("實體機休息（K11・辦公室）","12-11 00:00","12-21 00:00",'rest',"12-11 至 12-20"),
("Tuzi 生日・南京","12-11 00:00","12-20 00:00",'rest',"12-11 生日；12-12–12-19 南京"),
("Kimi 額度用完（GLM 代審）","12-09 20:00","12-22 00:00",'rest',"至 12-22"),
("GPT-C T6 v9／umn_v2 回歸","12-11 00:00","12-23 00:00",'plan',"≤12-23・T4 12-15・T5 12-18"),
("M3 TF-8 試階（虛擬座位）","12-11 00:00","12-18 00:00",'plan',"提案"),
("M4 固定 N 讀時器","12-13 00:00","12-21 00:00",'plan',"提案"),
("M5-1 首攻 κ_d・ZR-D(r)・定義表","12-11 00:00","12-14 00:00",'plan',"Opus／Neon"),
("M5-2 降秩・NO-POS・EMPTY","12-14 00:00","12-18 00:00",'plan',"Neon／DeepSeek"),
("M5-3 中心 UMN-r(N)","12-17 00:00","12-22 00:00",'plan',"需 IH(N−1)"),
("M5-4 K1・鍵表・258 超平面","12-20 00:00","12-25 00:00",'plan',"N=8 重算 12-21 後"),
("M5-5 總裝（除閾下核）","12-25 00:00","12-28 00:00",'plan',"B1.3-d 留 OPEN"),
("M6 入口：B1.3-d 閾下有限核","12-22 00:00","12-28 12:00",'open',"卡死點・無期限"),
]
TITLE='PT-019 TF-N 甘特圖：umn_v2 TEST，SRM 與 S 族可達性 OPEN，18:00 交還 A00'
SUB='2026-12-07 至 12-28（+08）· 12-11 起只用虛擬座位 · 提案條待 GPT 定'
NOWD=_dt.datetime.now(_z.ZoneInfo('Asia/Singapore')); _n=NOWD.strftime('%m-%d %H:%M'); now=d(_n)
X0,X1=d('12-07 00:00'),d('12-29 00:00')
W=2080; L=430; R=W-40; top=150; rh=46; H=top+len(rows)*rh+120
im=Image.new('RGB',(W,H),BG); g=ImageDraw.Draw(im)
xp=lambda t:L+(t-X0).total_seconds()/(X1-X0).total_seconds()*(R-L)
g.text((24,22),TITLE,font=f(32,True),fill=INK); g.text((24,72),SUB,font=f(20),fill=MUT)
t=X0
while t<=X1:
    x=xp(t); g.line([x,top-10,x,top+len(rows)*rh],fill=GRID,width=1)
    g.text((x,top+len(rows)*rh+10),t.strftime('%m-%d'),font=f(18),fill=MUT,anchor='ma'); t+=T(days=2)
for i,(n,s0,e0,k,l) in enumerate(rows):
    y=top+i*rh+rh/2; a,b=xp(d(s0)),xp(d(e0)); b=max(b,a+4)
    g.text((L-16,y),n,font=f(20),fill=INK,anchor='rm')
    g.rectangle([a,y-14,b,y+14],fill=C[k])
    if l:
        if b+16+g.textlength(l,font=f(17))>W-8: g.text((a-10,y),l,font=f(17),fill=MUT,anchor='rm')
        else: g.text((b+10,y),l,font=f(17),fill=MUT,anchor='lm')
x=xp(now); g.line([x,top-20,x,top+len(rows)*rh],fill='#ff4d00',width=2)
g.text((x+4,top-22),'現在 '+_n,font=f(18),fill='#ff4d00',anchor='ls')
lx=L; ly=H-50
for k,t_ in zip(['done','run','plan','rest','open'],['已完成','在跑','排程／提案','休息','OPEN']):
    g.rectangle([lx,ly-11,lx+22,ly+11],fill=C[k]); g.text((lx+30,ly),t_,font=f(19),fill=INK,anchor='lm'); lx+=60+int(g.textlength(t_,font=f(19)))
im.save(f'PT019-gantt-{NOWD:%Y-%m-%d}.png'); print('ok')

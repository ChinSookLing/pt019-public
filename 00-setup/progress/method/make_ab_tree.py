# 圖 AB｜Astra A vs Astra B 拼圖樹（獨立於圖 A），2026-12-30
from PIL import Image, ImageDraw, ImageFont
F='/workspace/work/cchannel/NotoSansSC.ttf'
def f(s): return ImageFont.truetype(F,s)
G,GT,Y,B,R,GP,O=('#2e8b57','w'),('#8fd19e','k'),('#e0a82e','w'),('#5b8def','w'),('#d9534f','w'),('#f0ad4e','k'),('#cfd3da','k')
TITLE='圖 AB｜Astra A vs Astra B 逆向反證辯論・拼圖樹（Scene 001–170，2026-12-30 18:15）'
red={9,10,13,17,24,27,31,33,38,53,54,58,61,78,82,83,88,89,99,115,117,170}
seatce=set()
gap={1,23,57,69,71,72,74,91,95,96,98,109,110,111,120,123,124,128,131,132,133}
proof={47,51,149,151,153,154,155,156}
single={40,52}
chainA=set(range(41,46)); chainB={46,47,48,49,50,51,52}
label={89:'第二階段盤點',93:'單一閉環',96:'鏡像對稱',99:'作者反例',102:'兩位高速跑者',109:'r≥log u',112:'gcd|d',115:'判準不足',117:'(1,6,20)單色不足',124:'|B2|≤2',128:'α≤s−1',133:'|Bs|≤2(s−1)²',145:'t=5/11',149:'Lean 返回障礙',151:'Lean d=2 唯一',153:'Lean d=2 唯一',154:'Lean 時鐘整除',155:'Lean path_prime',156:'Lean m-網格',170:'分組判準反例',1:'峰值 b/q',3:'kt*,ℓt* 不相交',4:'接力鏈=1',5:'b|(cD1+aD2)',6:'r>N/2',9:'必要條件反例',10:'替換區域反例',
 12:'A_i+B_i<1/N',13:'統一餘量反例',15:'雙向折距恆等式',17:'雙向法全失手',21:'壓縮引理',22:'管道體積',23:'ε≥1/(N(a+b))',
 24:'對照反例',25:'接力轉移',26:'W*=V',27:'固定圈數反例',28:'gcd 降階',29:'轉角能量恆等式',31:'總額≠充分',33:'九人表反例',
 37:'區段分解',38:'同額異局',39:'T 相容',41:'速度重合',42:'ρ>2/(N(N−1))',43:'r 方向降階',44:'Πλ 下界',45:'S<N!(N−1)!/2^(N−1)',
 47:'B1 PROOF 2E>N|H|',48:'缺速 h<N',49:'ΣL>Nφ(h)',50:'Q≤3ΣL/N',51:'B5 PROOF(條件)',53:'(6,7,8,10,13,42)',54:'兩本帳全過',
 55:'特殊時刻不交',56:'正距離下界',57:'交接位移',58:'停止累積',60:'奇偶三角',61:'限用一次反例',62:'p,q,d 關係',65:'圈號單射',
 66:'單表證書',68:'圈數吻合',69:'鏡像圈號',70:'單表證書',71:'較小速度替換',72:'鏡像對排除',73:'M<(r+1)N^r',74:'等差圈號',
 75:'奇偶矛盾',76:'多人矛盾',77:'額外整除',78:'整除判準不足',82:'判準反例',83:'無限族反例',85:'鏡像判據',86:'全表恆等式',
 87:'g 重上限',88:'明細超額'}
W,H=1820,2600
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((40,26),TITLE,font=f(30),fill='black')
d.text((40,74),'辯題：假設存在第一組永久陪伴速度，證明它不可能存在。170 場紙面推導＋精確算術；兩席非作者審（GLM、Kimi）；Hesper 精核。',font=f(17),fill='#1f4fbf')
d.rounded_rectangle([340,110,1420,190],12,fill=B[0])
d.multiline_text((880,150),'終點　WHY（普遍矛盾）OPEN\n本卷所得均為必要條件／高度界／判準界線，尚無全稱矛盾',font=f(19),fill='white',anchor='mm',align='center')
cols=11; tw,th=150,108; gx,gy=10,14; x0,y0=40,220
for s in range(1,171):
    i=s-1; x=x0+(i%cols)*(tw+gx); y=y0+(i//cols)*(th+gy)
    c=('#7b2d8e','w') if s in seatce else G if s in proof else R if s in red else GP if s in gap else Y if s in single else GT
    d.rounded_rectangle([x,y,x+tw,y+th],10,fill=c[0],outline='#1f4fbf' if s in chainA else '#7a3db8' if s in chainB else None,width=5 if (s in chainA or s in chainB) else 1)
    col='white' if c[1]=='w' else '#222'
    d.text((x+tw/2,y+30),f'Scene {s:03d}',font=f(17),fill=col,anchor='mm')
    t=label.get(s,'')
    if len(t)>9: t=t[:9]+'\n'+t[9:]
    d.multiline_text((x+tw/2,y+72),t,font=f(14),fill=col,anchor='mm',align='center',spacing=3)
yb=y0+16*(th+gy)+10
notes=['藍框＝鏈 A（041–045）：最小反例 ⇒ 速度總和 S < N!(N−1)!/2^(N−1)。兩席 A1–A5 TEST；Hesper 193 表 0 違反；高度上界，非 WHY。',
'紫框＝鏈 B（046–052）：平方量級下界。B1 補證 Gap45.lean 22 條：兩席 22/22 TEST＋Lean 雙遍，A00-R 簽 22 PROOF（B5 條件式）。',
'紅格＝作者自判並經兩席核實的反例／判準不足（保留版圖）。橙格＝GAP。黃格＝單席 TEST（040、052）。022、077 GAP 已由 A00-R 補出。',
'綠格＝雙審＋Lean＋A00-R 簽：AB45-G 22 條＋AB170-G 15 條（Clock170.lean），累計 1238。A00-R 覆核 089–170：駁回 Kimi 151/153 機制反例；104、136、145、147–149 補核成立；Kimi 撤回機制反例。']
for k,t in enumerate(notes): d.text((40,yb+k*30),t,font=f(16),fill='#222')
ly=yb+4*30+16; x=40
for c,t in [(G,'PROOF（雙審＋Lean＋A00-R）'),(GT,'雙審 TEST（未簽）'),(Y,'單席 TEST'),(GP,'GAP'),(R,'反例／判準不足')]:
    d.rectangle([x,ly,x+22,ly+22],fill=c[0]); d.text((x+30,ly+11),t,font=f(15),fill='#222',anchor='lm'); x+=330
d.text((40,ly+44),'终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账',font=f(15),fill='#555')
im=im.crop((0,0,W,ly+80)); im.save('PT019-figAB-tree-2026-12-30.png')

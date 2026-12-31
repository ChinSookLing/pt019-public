# 兩張草圖：A 證明地圖（預印本用）、B 工作流程圖（給外人看怎樣做）
from PIL import Image, ImageDraw, ImageFont
F='/workspace/work/cchannel/NotoSansSC.ttf'
def f(s,b=False):
    ft=ImageFont.truetype(F,s)
    try: ft.set_variation_by_name('Bold' if b else 'Regular')
    except Exception: pass
    return ft
G,GT,Y,B,R,O,I=('#2e8b57','w'),('#8fd19e','k'),('#e0a82e','w'),('#5b8def','w'),('#d9534f','w'),('#cfd3da','k'),('#c9b8e8','k')
def box(d,x,y,w,h,c,t,s=13,b=False,r=10):
    d.rounded_rectangle([x,y,x+w,y+h],r,fill=c[0])
    d.multiline_text((x+w/2,y+h/2),t,font=f(s,b),fill='white' if c[1]=='w' else '#222',anchor='mm',align='center',spacing=4)
def arrow(d,x1,y1,x2,y2,col='#555'):
    d.line([x1,y1,x2,y2],fill=col,width=3)
    import math;a=math.atan2(y2-y1,x2-x1)
    for s in (2.6,-2.6): d.line([x2,y2,x2-14*math.cos(a+s/6),y2-14*math.sin(a+s/6)],fill=col,width=3)
def legend(d,y):
    x=40
    for c,t in [(G,'PROOF（A00 裁定・Lean）'),(GT,'雙審 TEST・Lean 作者機核'),(Y,'作者交件・待審'),(B,'OPEN・主攻'),(R,'反例（劃定方法界線）'),(O,'OPEN・未動')]:
        d.rectangle([x,y,x+22,y+22],fill=c[0]); d.text((x+30,y+11),t,font=f(15),fill='#222',anchor='lm'); x+=270
# ---------- A 證明地圖 ----------
W,H=1700,3170
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((40,28),'圖 A｜PT-019 證明地圖（預印本用草稿，2026-12-31 21:00）',font=f(30,True),fill='black')
d.text((40,76),'只畫邏輯鏈與證據級別，不寫席位。由下而上：地基 → 四根支柱 ⑤⑦⑧⑨ → 終點。',font=f(17),fill='#1f4fbf')
box(d,350,120,1000,90,B,'終點　一般存在性（Universal Existence）\n任意 N≥2、任意 N−1 條非零整數速度，存在同一個 t 使每行 ‖v t‖ ≥ 1/N（取等合法）→ 再接 TF-N 終端公式',17,True)
cols=[('⑤ 全域覆蓋\n剩餘輸入必落入已證分支',[(G,'(B′) 一般證明\n3N<2P<4N・v<3(P−N)\nPROOF（A00-R 001）'),(GT,'有限證書樹 N≤256（255 棵）\nB≤max(2N,floor(9N/4)−30)\n規則 PROOF・樹 TEST\n雲端非作者重跑'),(G,'小分母門・單大行・LOCK\nFAREY・WINDOWS（已簽）'),(B,'X1：表含質數 P\n無 N 倍數→1/N；行≥3→1/(3N)（紙面）\n殘餘：{1,2}×{N,2N}'),(G,'模三修正 1/3・接回（KEY-4）\n局部 PROOF；J・體積界待 Lean\n標籤存在仍 GAP'),(B,'無上限速度：LIFT-FACTOR\n翻倍因數・降階・中間帶\n條件式 TEST・全稱 GAP')]),
      ('⑦ 安全分量\n新分量何時必然出現',[(Y,'同格唯一峰頂判準\n新/舊・正長/孤立\nLean・GLM TEST・待第二席'),(GT,'new_component\n（(B′) 範圍）'),(Y,'公因數峰值計數 L0\n紙證・可為零'),(B,'一般保留列的\n分量下界')]),
      ('⑧ 阻擋能力\n同一速度能否封住全部',[(GT,'短整數關係 ⇒ q | b\n因數倍增・質數單位格\nLean・GLM＋Opus 雙審'),(G,'(B′) 行數結算 = N\nPROOF（A00-R 001）'),(Y,'同一位置不能重複記帳 (1)\n兩端阻擋相容 (2)\n紙面＋有限測試・KEY-5 主攻'),(B,'由 N−1 行推出\n不能全封（KEY-2/4）')]),
      ('⑨ 孤立安全點\n取等也算',[(Y,'全表孤立點充要條件\n同一時刻左右貼邊（KEY-1）'),(GT,'速度 1..N−1 只有 a/N\n等號不可丟'),(B,'無正長段時\n仍保一點（⑨-4）')])]
cw=370;gx=30;x0=40;y0=250
for i,(hd,items) in enumerate(cols):
    x=x0+i*(cw+gx)
    box(d,x,y0,cw,70,B,hd,16,True)
    arrow(d,x+cw/2,y0,850 if abs(x+cw/2-850)<1 else x+cw/2+(850-(x+cw/2))*0.6,212)
    y=y0+90
    for c,t in items:
        box(d,x,y,cw,92,c,t,14); y+=106
ky=1000
d.text((40,ky),'KEY-6..KEY-11 族定理帶（2026-12-27 下午）— 綠＝雙審＋Lean＋A00-R 簽（只指已簽局部聲明，其餘 TEST）',font=f(19,True),fill='black')
keys=[(G,'KEY-6 前段族\nN−3 行 ≤(N−3)g\n＋兩自由行\n三席 TEST・Lean\nSIGN-006 22 PROOF'),
      (G,'KEY-7 少一行的用處\n≤k 大行・N≥N0(k)\n滿列無解（no_full）\n三席 TEST・Lean\nSIGN-007 7 PROOF'),
      (G,'KEY-8 假前段・窄帶\n末類最大・N≥49\n閉段一次接 k 行\n四席 TEST・Lean\nSIGN-008 20 PROOF'),
      (G,'KEY-9 較小 N 接回\n(P)/(F) 切點\n殘餘 63,234 張清空\n四席 TEST・Lean\nSIGN-009 280 PROOF'),
      (GT,'KEY-10 G/H/T/D\n分組整除・菜單擴充\nGLM＋Kimi＋Opus＋Sol\nLean 重放 ×2\n未簽'),
      (GT,'KEY-11 G 由輸入定\n七・八人殘餘稽核\nGLM＋Kimi＋Opus＋Sol\nLean 重放 ×2\n未簽・止損')]
for i,(c,t) in enumerate(keys): box(d,40+i*272,ky+36,262,150,c,t,15)
ky2=ky+210
d.text((40,ky2),'KEY-12 起新路：全域降階＋逐箱閉合（2026-12-27 晚上）— 地圖第一次有全域結構',font=f(19,True),fill='black')
k2=[(R,'KEY-12 關卡卡 FAIL\n短關係秩分流方向寫反\n(B²,B²+B,B²+B+1)\n任意門檻皆越過'),
    (G,'KEY-12B 全域降階\nM>H(N)=(N(N−1)/2)^(N−2)\n→少一行・任意子解接回\n四席 TEST・Lean\nA00-R 簽 2 條 PROOF'),
    (G,'KEY-12C 五人全稱\n模 5 位置構造・全高度\n＋一般計數定理\n四席 TEST・Lean\nA00-R 簽 7 條 PROOF'),
    (G,'KEY-13 六人全稱\n30 時間位元方塊\n四點翻轉・奇環\n三席 TEST・Lean\nA00-R 簽 5 條 PROOF'),
    (GT,'八人起・Σ≤H 有限箱\n每張表須取得合格子時間\n→ 見 KEY-36..45 一列'),
    (O,'六人「全上」平行線\nNeon B0–B7 關 99.6%\n(≤40) ・與 Astra\n必要條件交集 2,433\nIDEA')]
for i,(c,t) in enumerate(k2): box(d,40+i*272,ky2+36,262,150,c,t,15)
ky3=ky2+210
d.text((40,ky3),'KEY-14..35：降階、最小反例、共同接回（2026-12-27 晚 → 12-28 早）',font=f(19,True),fill='black')
k3=[(G,'KEY-14/15 七人全稱\nN≤7 全高度 PROOF\n一般 N 資格供給 GAP\nA00-R 簽 6＋8 條'),
    (G,'KEY-16 方法邊界\n互素清單・2N 出口\n非普適覆蓋\nA00-R 簽 8 條'),
    (G,'KEY-17 讀時器\n凍結驗收・2–7 人接通\n命名代價 GAP\nA00-R 簽 15 條'),
    (G,'KEY-22 總和降階\nΣ>H(N) → 少一人\nLean 非作者編過\nKEY-24/26 簽 6 條'),
    (GT,'KEY-23–34・MC1\n最小反例形狀 C1–C9\n靜態條件可共存\nLean 全編・雙審・TEST'),
    (G,'KEY-35 共同中心接回\n整數關係強迫阻擋重合\nGLM＋Kimi＋Opus 審\nA00-R 簽 14 條')]
for i,(c,t) in enumerate(k3): box(d,40+i*272,ky3+36,262,150,c,t,15)
ky4=ky3+210
d.text((40,ky4),'KEY-36..45 與平行路線：從加出口到「全封必矛盾」（2026-12-28 早）',font=f(19,True),fill='black')
k4=[(GT,'KEY-36–38\n終止端點・交接扣長\n取等・孤立點\nLean 37 條・雙審 TEST'),
    (G,'KEY-39 / 42 替換下降\n(…,24,26)→4・28→17\n較小表每解原時刻接回\nA00-R 簽 11＋9 條'),
    (G,'TF-N 引擎 E2（Hesper）\n端點引理・F_N 停機自驗\nWHY ⇒ F_N 全成功\nA00-R 簽 5 條・D12a OPEN'),
    (G,'KEY-43–45 降階引理\n最小反例良序量\n同時封鎖→強迫關係\nA00-R 簽 19 條'),
    (G,'Fable 第二主線\nFB-2 15・FB-3 34・FB-4 42\nFB-5 17・覆蓋表 cov.py\nA00-R 已簽'),
    (O,'BS-GLOBAL 分路\nSol 格點・Neon 歸納量\nGLM 拓撲・DeepSeek Fourier\nOpus／Kimi 反駁・IDEA')]
for i,(c,t) in enumerate(k4): box(d,40+i*272,ky4+36,262,150,c,t,15)
ky5=ky4+210
d.text((40,ky5),'KEY-46..55 與 Fable：二分、奇偶、魔方證書（2026-12-28 白天）',font=f(19,True),fill='black')
k5=[(G,'KEY-46–48\n可達集・二分相交\nA00-R 簽 91/91'),
    (G,'KEY-49–51＋49S\n子題端點讀取\n兩行整數限制\nA00-R 簽 76/76'),
    (G,'KEY-52–54＋Parity\n魔方第一張合格證書\n奇偶分層\nA00-R 簽 59/59'),
    (G,'X1 最小反例畫像\nallBlocked 不能反推無解\nA00-R 簽 16 條'),
    (G,'KEY-55 奇行成對阻擋\n最小反例必有一對逃過 I\nA00-R 簽 36/36'),
    (G,'FB-6 Fable\nK(N) 不存在（反例族）\n新量 ν・地板引理\nA00-R 簽 29/29')]
for i,(c,t) in enumerate(k5): box(d,40+i*272,ky5+36,262,150,c,t,15)
ky6=ky5+210
d.text((40,ky6),'Tuzi 換方法：反證「永久陪伴」（2026-12-28 晚上）— 交接線止損，Fable 與 Hesper 續走覆蓋線',font=f(19,True),fill='black')
k6=[(G,'KEY-56–58 交接線\n窄出口 89% 失手\nA00-R 簽 42/42\n止損（Tuzi 19:29）'),
    (G,'KEY-59 兩組時刻\n同一人不能跨組接力\n條件式排除永久陪伴\nA00-R 簽 45/45'),
    (G,'KEY-60 完整接力鏈\n永久陪伴 ⇔ 完整嚴格鏈\n首孤時刻 (Nk+1)/(Nv)\nA00-R 簽 14・13 待補'),
    (B,'剩餘核心（WHY）= 原題\n(7)：每條候選鏈必斷一處\n= WHY 換名・OPEN・主攻'),
    (Y,'Farey 子鏈（Kimi IDEA）\n中間分數分母不在 V\n是難點・待攻'),
    (B,'Fable＋Hesper 覆蓋線\nq* ≤ ν＋c(N)（K-ν）\nIDEA・c(N)≥5')]
for i,(c,t) in enumerate(k6): box(d,40+i*272,ky6+36,262,150,c,t,15)
fy=ky6+220
d.text((40,fy),'地基（A00 已簽，Lean）',font=f(19,True),fill='black')
box(d,40,fy+36,1620,88,G,'定理 A・H2・DUp・CertExists・ZLow・G0/G1・RL・K1・FAREY 51 條・SWEEP 28 件・ZBRIDGE 等價式\nRISEZ…GRID-EXIT 局部 132 條（A00-R 002）・KEY-6/7/8/9 局部 22＋7＋20＋280 條（A00-R 006–009）\nA00-R 簽局部累計 1238 條（至 AB170-G，2026-12-30 18:12）・止損：KEY-6..11 族線、KEY-55..58 交接線',16,True)
d.text((40,fy+140),'劃定方法界線的反例（每個都讓路線改向，不是失敗）',font=f(19,True),fill='black')
ce=['合數 2N−1 反例族\n（GLM）','Mid′ 七人中點全敗\n（Opus）','九候選全敗・差一單位\n27719<27720（Sol）','(W′) 不計行數版\nN 行反例','單一預定選擇\nR58–R62 繞圈','整除＋寬度不足判全封\n（N=5, b=26）','(1,2,3,4) 否定\nWHY-W 最小合併版','固定刪最快兩行\nN=30038 反例',
    '窗口預測失效（KEY-9）\n連封任意多窗・Neon N=6','敵對族 (1,w,w+1,2w−1,2w)\n無 N-only 首批界（KEY-9）','八人 X 逃脫 G/H/T/D\nL=lcm(2..64)（KEY-10）','hard7 / hard8（KEY-11）\n小分母・G・計費皆不啟動',
    '六人 (1,2,3,4,5)\nKEY-8 B 通用化漏（SIGN-008）','(F) 取等不可放寬\n735/6,808 閉段被封（KEY-9）','短關係秩分流（KEY-12）\n四人反例・任意 K,H','(1,Q,Q²,…) 抽屜界已尖銳\n（Sol）','六人護欄 (4,11,13,17,30)\n計數菜單全敗・1/21 仍過',
    'F4 合併路線非普適\nN=16 表（KEY-28）','全互素側 W_N（N≥32）\n篩選全不啟動・(N+1)/(2N+1)（MC1）','全整除側 八人\n(1,11,13,45,48,56,72)・9/64（Kimi）','分母 ≤2N+1 全失手\nN=8..10 數千張可解（Opus）','KEY-41 八人 Y 表\n(24,221,…,277) 逃過三判準\n4/25・原點出口 1/192 仍過','F(N,Q) 族（Fable FB-6）\n層數不能只用 N 封頂','third″ 十二人\n無共同嚴降子表・s=57/131 全可交接','KEY-59 全域 GAP\n奇行過半（≥N/2 取整＋1）時兩數量判準必失手']
for i,t in enumerate(ce): box(d,40+(i%4)*410,fy+176+(i//4)*86,392,74,R,t,14)
legend(d,H-60)
im.save('PT019-mapA-proof-draft.png')
# ---------- B 工作流程圖 ----------
W,H=1700,1380
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((40,28),'圖 B｜我們怎樣工作：一輪從提案到簽核（草稿，2026-12-27）',font=f(30,True),fill='black')
d.text((40,76),'一位人類主持（Tuzi），多位 AI 各司其職；任何結論都要「別人重算、兩席審、Lean 過」才變綠。',font=f(17),fill='#1f4fbf')
steps=[(I,'① 方向\nTuzi 定目標與規則\n（不鑽小例・不繞圈）'),(B,'② 交件\nA00 Astra 寫一輪\n證明＋程式＋Lean'),(Y,'③ 重算\nA03 Hesper 重放 ×2\n獨立手核・歸檔'),(GT,'④ 雙審\n一席證・一席駁\n中文席＋西方席'),(G,'⑤ 裁定\nA00 依證據裁 PROOF\n拼圖轉綠')]
sw=290;y=150
for i,(c,t) in enumerate(steps):
    x=40+i*(sw+40); box(d,x,y,sw,130,c,t,16,True)
    if i<4: arrow(d,x+sw+4,y+65,x+sw+36,y+65)
arrow(d,40+4*(sw+40)+sw/2,y+134,40+4*(sw+40)+sw/2,y+190); d.line([40+4*(sw+40)+sw/2,y+190,40+sw/2,y+190],fill='#555',width=3); arrow(d,40+sw/2,y+190,40+sw/2,y+136)
d.text((W/2,y+205),'下一輪：缺口（GAP）與反例回到 ① 重新定方向',font=f(15),fill='#555',anchor='mm')
d.text((40,400),'席位分工（各自只做一件事）',font=f(20,True),fill='black')
seats=[('A00 Astra','主筆・唯一能裁 PROOF'),('A03 Hesper','重算・審稿卡・歸檔・繞圈把關'),('Fable / Kimi / Sol','證明席：嘗試證、找出最小未證命題'),('Opus / DeepSeek / GLM','反駁席：專找反例、審措辭與量詞'),('A08 Puck','信差：把卡送到網頁席位並帶回'),('Bill・Puck（Lean）','非作者重編，確認不是作者自說自話')]
for i,(a,b) in enumerate(seats):
    x=40+(i%2)*820; yy=440+(i//2)*86
    box(d,x,yy,250,70,B,a,16,True); d.text((x+270,yy+35),b,font=f(16),fill='#222',anchor='lm')
d.text((40,720),'今天一個實例：KEY（2026-12-27 早上，約 3 小時）',font=f(20,True),fill='black')
tl=[(Y,'03:30\nHesper 起點包\n七項問題'),(Y,'07:31\nAstra 交 (B′)\n＋160 人證書'),(GT,'07:35\n重放 ×2 PASS\n手核 0 失敗'),(GT,'07:52\nGLM＋Fable 雙審\nN=11 全 646,646 張核過'),(Y,'08:12\nAstra 交 KEY-1\n跨分量整數關係'),(B,'08:18\nGLM 找出 GAP\n六席接力攻缺口')]
for i,(c,t) in enumerate(tl):
    x=40+i*275; box(d,x,760,255,110,c,t,15)
    if i<5: arrow(d,x+258,815,x+272,815)
d.text((40,910),'不變的規矩',font=f(20,True),fill='black')
rules=['只有 A00 能裁 PROOF；其他席位的輸出只算 TEST / GAP / 反例','綠色 = 兩席非作者審過 + Lean 通過；作者自己跑過只算黃色','反例不是失敗：它劃出方法的邊界，並記名歸功給找到的席位','每輪先做繞圈檢查：關鍵一步是否又回到已關閉的同一個未證命題','全部紀錄（原稿、重放輸出、審稿）存入私人 GitHub 檔案庫，可逐輪重放','關網（WEB OFF）：不查文獻拼湊，所有結論由本組重算']
for i,t in enumerate(rules): d.text((60,955+i*40),'・'+t,font=f(17),fill='#222')
legend(d,H-60)
im.save('PT019-mapB-process-draft.png')

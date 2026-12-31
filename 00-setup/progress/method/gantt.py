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
NOWD=_dt.datetime.now(_z.ZoneInfo('Asia/Singapore')); _n=NOWD.strftime('%m-%d %H:%M')
d=lambda s:D.strptime({'NOW':_n,'END':'12-29 00:00'}.get(s,s),'%m-%d %H:%M').replace(year=2026)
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
("GPT-C Φ・HNF・F5・T3（Q173）","12-09 21:00","12-10 02:42",'done',"Q182 收 TEST"),
("Hesper v10 去診斷（Q178）","12-10 00:00","12-10 00:30",'done',"v10 = CL6 TEST 基線"),
("Opus umn_v2・可達性（Q172）","12-09 23:01","12-10 07:51",'done',"umn_v2 TEST・可達 OPEN"),
("Opus SRM 引理（Q179）","12-10 07:58","12-10 08:20",'done',"卡住・OPEN"),
("Hesper 臨時主席（Q176-A00）","12-10 00:00","12-10 20:39",'done',"Q182-A00 交還"),
("DeepSeek 復算（Q180）","12-10 09:20","12-10 10:06",'done',"0 差 TEST"),
("GPT-C C_R7（Q177）","12-10 08:46","12-10 20:00",'done',"4/4・Q183 收件 TEST"),
("Q182 交接（手機轉送）","12-10 18:00","12-10 20:39",'done',"主席回 A00・多項裁定"),
("Q182 派工：DeepSeek・Qwen","12-10 21:00","12-11 16:30",'done',"Q185/Q186 收件・C_F5 PASS"),
("GPT-C Q199 S2–S4・T6","12-11 07:51","12-11 09:26",'done',"30/30 一致 TEST"),
("T6 v10+umn_v2 實載（Hesper）","12-11 08:00","12-11 08:46",'done',"×2 一致 TEST"),
("FP 排序・A00 裁（Q210–Q212）","12-11 09:16","12-11 10:12",'done',"排序定律 PROOF"),
("XS[0] 可達（Q213→Q216）","12-11 10:12","12-11 11:44",'done',"限域 PROOF"),
("Opus LR7-IP（Q214→Q217）","12-11 10:12","12-11 13:48",'done',"定理 C・位成本 PROOF"),
("v6-lr7・dim5（Q218–Q222）","12-11 13:49","12-11 17:06",'done',"G6 候選 TEST"),
("Opus K1–K6（Q225→Q234）","12-11 17:08","12-11 20:26",'done',"Q234 多項 PROOF"),
("DeepSeek 複算（Q226–Q232）","12-11 17:37","12-11 20:08",'done',"TEST・無反例"),
("Hesper 綁定・計數（Q223–Q235）","12-11 17:45","12-11 20:38",'done',"TEST・餘 GAP"),
("Opus 顯式 P7（Q237）＋DeepSeek","12-11 20:39","12-11 20:54",'done',"TEST 待裁"),
("GPT-C 執行閘（Q236）","12-11 20:29","12-11 21:00",'done',"20/20 TEST"),
("Q240–Q255 A00 裁定・M2–ALL","12-11 20:55","12-11 23:23",'done',"Q254 覆蓋・終止 PROOF"),
("GPT-C 88 格清掃 R01–R17","12-11 22:37","12-12 10:26",'done',"88/88・P1 T59 K20 X8"),
("Q257-A00 裁定重上色","12-12 10:42","12-12 10:47",'done',"53 綠（1 PROOF・52 TEST）"),
("A00 方法可接受性說明","12-13 19:38","12-13 19:40",'done',"IDEA・非裁決"),
("A00 筆記三則（最後跑者・安全時間・嫌疑）","12-14 16:51","12-14 17:28",'done',"IDEA＋TEST・非裁決"),
("A00 M5/M6 草稿五份","12-15 18:56","12-15 19:55",'done',"IDEA＋TEST・Hesper 重放×2 一致"),
("A00 M6 SOLO R6–R10＋重放×2","12-16 00:04","12-16 20:37",'done',"IDEA＋TEST・一致"),
("非審 Q258–Q264（DeepSeek＋Qwen）","12-16 10:32","12-16 20:58",'done',"全收 TEST"),
("GPT-C R9/R10 驗證＋A00 R9 裁","12-16 11:39","12-16 20:55",'done',"R9 §2–6 PROOF・R10 PASS"),
("Q266 審 R10 §4–5","12-16 20:59","12-16 21:08",'done',"雙審 TEST"),
("R11–R18 驗證・Sol 複算・裁定包","12-17 00:15","12-17 15:56",'done',"重放×2 一致・Lean 算術檔編譯"),
("A00 裁 R13–R18（Astra）","12-17 15:56","12-17 17:15",'done',"25 PROOF・7 TEST・2 GAP"),
("Q282・Q283 雙審（R15・R16）","12-17 11:45","12-17 20:30",'done',"雙審 TEST"),
("A00 裁 R19–R23＋R20–R23 雙審","12-17 17:15","12-17 19:57",'done',"21 PROOF・4 反例"),
("A00 R24–R28 SOLO＋雙審 TEST","12-17 20:05","12-17 20:58",'done',"R24–R28 全雙審 TEST・Q256 無結論"),
("A00 裁 R24–R28（Astra）","12-17 20:58","12-17 21:07",'done',"全 PROOF・R27§3 修復"),
("R29 分工＋DEFS v1 凍結（A00/A02）","12-17 21:20","12-17 22:32",'done',"DEFS sha 23d79583"),
("R30 A00-E＋A02 C14/C19＋Lean v3","12-17 22:34","12-17 22:58",'done',"C19・C14・5≤N≤72 PROOF"),
("R31 A00/A02＋G5 雙審（Kimi/DeepSeek）","12-17 23:05","12-18 08:17",'done',"G5・8人 gcd{1,2,3,5} PROOF"),
("R32 G7 兩時引理＋Lean v5（A00/A02）","12-18 08:22","12-18 13:04",'done',"G7・gcd{1,2,3}・Lean v5 PROOF；G6 反例"),
("R33 聯審・止損（A00/A02＋雙審）","12-18 15:28","12-19 06:43",'done',"週期一 R29–R33 A00 12-19 裁定"),
("R34–R35 週期二（A00/A02＋雙審）","12-19 06:43","12-19 11:46",'done',"R34・R35 三族有限上界 PROOF・Lean v7"),
("R36 任意 N 條件式提取（A00/A02）","12-19 10:11","12-19 18:52",'done',"Extract_N・Lean v8 PROOF；存在性 E OPEN"),
("R36 旁線 S1 三秩 1/5（A00）","12-19 18:28","12-19 19:29",'done',"三秩 1/5 PROOF"),
("R37 四秩 1/6＋歸納（A00/A02＋旁線）","12-19 19:31","12-19 21:05",'done',"四秩 1/6・Lean v9 PROOF；第五關係 ≤31"),
("R38–R42 第二週期（A00/A02＋雙審）","12-19 21:05","12-20 01:23",'done',"R38–R42 A00 FINAL 逐輪封檔"),
("R43–R47 條件式與 Lean v18a","12-20 01:23","12-20 10:13",'done',"R43–R47 FINAL・Lean v18a／π² 步 PROOF"),
("R48＋R48-S 補件裁定（A00）","12-20 10:13","12-20 17:33",'done',"R48 FINAL・Lean v19a・MAIN(A) PROOF"),
("R49–R52 (D) 判據週期（A00＋雙審）","12-20 17:33","12-20 20:02",'done',"(D)・F・J・B・C52・X52 PROOF；低代價存在 GAP"),
("R53 合成：全條件⇔(D)（A00＋雙審）","12-20 20:02","12-20 20:55",'done',"等價・兩盒判據・歸納前提移除 PROOF"),
("R54–R57 單一命題＋預審（A00＋雙審）","12-20 20:55","12-21 09:07",'done',"R57 GAP・停損；半整數倍增入口 CE 1/8"),
("R58–R59 判據／最早時間下降（A00＋雙審）","12-21 09:07","12-21 18:29",'done',"R58 GAP；R59 CE；Lean R58 lift 檔"),
("R60 條件前選／一般 CE（N≥12）","12-21 18:29","12-21 19:13",'done',"R60 FINAL COUNTEREXAMPLE"),
("R61 無損消去＋輔助 h","12-21 19:13","12-21 20:28",'done',"B+B+B PROOF；單一 h CE"),
("R62 位移預算（A00＋雙審）","12-21 19:42","12-21 20:28",'done',"R62 FINAL CE；全域前選關閉"),
("旁線外包：R30 S′／R17／EXTRA24","12-21 20:07","12-21 20:30",'done',"DeepSeek S′ 僅 N=4–8 TEST；餘 GAP"),
("R63 條件下降（A00＋雙審）","12-21 20:30","12-21 21:52",'done',"整鏈結構引理 PROOF；選段 GAP"),
("R64／R64x 核提升＋反例","12-21 21:52","12-22 00:16",'done',"條件核提升 PROOF；P64 CE"),
("R65 N≤8 構造（A00＋A03）","12-22 00:16","12-22 07:19",'done',"N≤8 電腦輔助 PROOF；第 28 列 CE"),
("R66 E_9／十人對齊","12-22 07:19","12-22 10:11",'done',"E_9 電腦輔助 PROOF"),
("TF8 Lean 全鏈","12-22 01:22","12-22 11:48",'done',"TF8.E8 Lean 0 sorry"),
("R67 三段等差＋Gate S7","12-22 10:11","12-22 12:53",'done',"定理 1–3 PROOF；S7 草稿 TEST"),
("R68＋ROOT 根平面","12-22 12:53","12-22 16:40",'done',"ROOT 紙面 PROOF；B68 無平行≤6 行 PARTIAL"),
("R69 ASYM／P69（A00＋雙審）","12-22 16:40","12-22 20:50",'done',"P69 CE；定理 S・ASYM §2–5 PROOF"),
("COVER A00 覆蓋機制","12-22 17:00","12-22 20:52",'done',"8 行排除 PROOF；5 行 CE 5/21；§3–4 待裁"),
("N=9 格點 C++（非 Lean）","12-22 15:00","12-22 20:53",'done',"45 素數 PASS TEST；Lean 卡成本"),
("R70 GO 卡（等 Astra zip）","12-22 20:57","NOW",'run',"3D 格＋雙向同時失敗・OPEN"),
("TF-N 六任務分解＋規格 v1.0-r1 凍結","12-23 07:25","12-23 09:51",'done',"T1–T6 分工；題目凍結・全席表態"),
("Q284–Q288 任務卡＋F-v0.1–v0.4 反例","12-23 11:00","12-23 15:05",'done',"F-v0.1–v0.4 全被推翻；Box 為候選"),
("BRIDGE＋R6（Lean 骨架／OutputBox）","12-23 15:05","12-23 16:55",'done',"close⇒Final Lean TEST；Reach 仍 GAP"),
("R7 Fourier 核心攻擊＋DECISION","12-23 16:55","12-23 18:05",'done',"A00 65 項重放 PASS；短關係安全集 TEST"),
("R8 Lean：critical／thmS／R8Join","12-23 18:05","12-23 20:20",'done',"critical・thmS・After8 PROOF（A00 裁）"),
("T56 整除判據＋OVERLAP 反例","12-23 18:50","12-23 20:50",'done',"五序大樞紐聲稱 COUNTEREXAMPLE（20 人）"),
("FAREY：Sol 回覆＋A00 裁","12-24 08:24","12-24 10:36",'done',"S-L 紙面 PROOF；N=15 反例；Lean 6 PASS"),
("FAREY-FO／FRONT-BACK／SCALES／JOIN","12-24 10:36","12-24 12:56",'done',"四包重放×2＋Lean PASS；Qwen・Kimi TEST"),
("Q289 「安全時間為何必存在」卡","12-23 20:51","NOW",'run',"Qwen・GLM 回 IDEA；DeepSeek・Kimi 01:10 重試"),
("SWEEP 14 項＋BENCH 雙審（GLM＋Fable）","12-25 08:00","12-25 20:52",'done',"14 項雙審 TEST・Lean 96；BENCH 另包 Lean 98；待 A00 簽"),
("12-26 CHAIN／ZBRIDGE／STEP-4","12-26 07:39","12-26 20:50",'done',"CHAIN・ZBRIDGE Lean；(W″) 窗口 [0,2/N) 兩席同向"),
("12-27 KEY-6..13／12B 下降／12C N=5","12-27 05:30","12-27 20:57",'done',"12B 四席雙審 TEST；N=5 全高度；KEY-13 待 Lean"),
("12-28 FB-6／KEY-55..59 局部簽核","12-28 09:01","12-28 21:04",'done',"局部 PROOF 469→583；餘 2 項待簽"),
("A00 方向「一式通用」交接包","12-12 11:56","12-12 12:30",'done',"已驗・IDEA+TEST"),
("M3 Q256：Q024 ℓ1≤7 δ(A)","12-11 23:54","NOW",'run',"Hesper TEST δ=1/4・Kimi/GLM 無結論"),
("實體機休息（K11・辦公室）","12-10 17:30","12-21 00:00",'rest',"12-10 17:30 關機・至 12-20"),
("Tuzi 生日・南京","12-11 00:00","12-20 00:00",'rest',"12-11 生日；12-12–12-19 南京"),
("Kimi 額度用完（GLM 代審）","12-09 20:00","12-22 00:00",'rest',"額度 12-22 重置"),
("R54 單一命題：∀N,V ∃i,u 違反 (D)","NOW","END",'open',"待 Tuzi 第④步・無期限"),
("M2–ALL 驗收（三閘）","NOW","END",'open',"無期限・待 A00"),
("M3 TF-8 試階（虛擬座位）","NOW","END",'plan',"提案・無期限"),
("M4 固定 N 讀時器","NOW","END",'plan',"提案・無期限"),
("M5 拆解 22 子塊（Q103）","NOW","END",'plan',"提案・需 IH(N−1)"),
("M6 入口：B1.3-d 閾下有限核","NOW","END",'open',"卡死點・無期限"),
]
TITLE='PT-019 甘特圖：12-28 局部 PROOF 增至 583；KEY-59 餘 2 項待 A00-R 簽；通用接回仍 OPEN，TF-N OPEN'
SUB='2026-12-07 起（+08）· 12-11 起只用虛擬座位 · 提案條無期限，順序待 GPT 定'
now=d(_n)
X0,X1=d('12-07 00:00'),d('12-29 00:00')
W=2080; L=430; R=W-40; top=150; rh=46; H=top+len(rows)*rh+120
im=Image.new('RGB',(W,H),BG); g=ImageDraw.Draw(im)
xp=lambda t:L+(t-X0).total_seconds()/(X1-X0).total_seconds()*(R-L)
g.text((24,22),TITLE,font=f(32,True),fill=INK); g.text((24,72),SUB,font=f(20),fill=MUT)
t=X0
while t<=X1:
    x=xp(t); g.line([x,top-10,x,top+len(rows)*rh],fill=GRID,width=1)
    g.text((x,top+len(rows)*rh+10),t.strftime('%m-%d'),font=f(18),fill=MUT,anchor='ma'); t+=T(days=2)
x=xp(now); g.line([x,top-20,x,top+len(rows)*rh],fill='#ff4d00',width=2)
for i,(n,s0,e0,k,l) in enumerate(rows):
    y=top+i*rh+rh/2; a,b=xp(d(s0)),xp(d(e0)); b=max(b,a+4)
    g.text((L-16,y),n,font=f(20),fill=INK,anchor='rm')
    g.rectangle([a,y-14,b,y+14],fill=C[k])
    if l:
        if b+16+g.textlength(l,font=f(17))>W-8: g.text((a-10,y),l,font=f(17),fill=MUT,anchor='rm')
        else:
            bb=g.textbbox((b+10,y),l,font=f(17),anchor='lm'); g.rectangle([bb[0]-2,bb[1]-2,bb[2]+2,bb[3]+2],fill=BG); g.text((b+10,y),l,font=f(17),fill=MUT,anchor='lm')
g.text((x+4,top-22),'現在 '+_n,font=f(18),fill='#ff4d00',anchor='ls')
lx=L; ly=H-50
for k,t_ in zip(['done','run','plan','rest','open'],['已完成','在跑','排程／提案','休息','OPEN']):
    g.rectangle([lx,ly-11,lx+22,ly+11],fill=C[k]); g.text((lx+30,ly),t_,font=f(19),fill=INK,anchor='lm'); lx+=60+int(g.textlength(t_,font=f(19)))
im.save(f'PT019-gantt-{NOWD:%Y-%m-%d}.png'); print('ok')

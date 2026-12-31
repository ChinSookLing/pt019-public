# PT-019 拼圖 第 2 頁：TF-N 六項交付任務（A00 Astra 工作分解，2026-12-23）。第 1 頁原件擱置，日後只更新。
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
GAP=('#e0a82e','w')
ST=('#4a4f57','w')
# 每列：(工作線, 任務, 任務格顏色, [證據／缺口格...], 主責)
rows=[
 ("A 線｜成本與終止","T1 預算可計算性\nQ 算出 f、k",GAP,[("紙面完成",GT),("新 Q 任意 N\nLean qAll TEST",GT),("停｜Q 燃料上界\n已由 qAll 取代",ST),("4,123 組 Q 邊界\nA00 TEST",GT),("Q285 由 A00 qAll\n收尾 待 A00 簽",Y)],"Hesper・小吉"),
 ("A 線｜成本與終止","T2 終止與成本\nP 在預算內停機",GAP,[("推導已有",GT),("停｜≤3N^5/2 接回\nv0.4 已推翻",ST),("停｜v0.4 燃料鏈\n改由 Box 接手",ST),("D12b 多項式界\nLean 編譯 TEST",GT),("DFS・除法 Lean\n頂點枚舉 GAP",GAP),("停｜v0.2 燃料界\nv0.2 已推翻",ST),("停｜v0.3・v0.4 回跳邊\n版本已推翻",ST)],"Opus・Hesper"),
 ("B 線｜程式與安全性","T3 程式一致性\nMatches",GAP,[("Python 0 MISS\nTEST",GT),("Fable 獨立重寫\n~28 萬張 TEST",GT),("Q286 P_F01 已寫\n1,193 條 Sol",GT),("Sol 鏡像 26,853\n0 差 TEST",GT),("停｜N≤6 全量\nP_F01 屬 v0.1",ST),("Lean 原生 A03＋小吉\n5/5・50/50・CE9",GT),("v0.2 P Sol 核對\n一致・差異 GAP",GT)],"Sol・小吉"),
 ("B 線｜程式與安全性","T4 安全性\n成功分支必安全",GAP,[("推導已有",GT),("P_F01 停機前\n必過驗收門",GT),("Q287 Qwen・Kimi\n門引理 PASS TEST",GT),("Fable PASS\n界表 1,185 行 TEST",GT),("門引理 Lean 程序無關\n＋P_F01 Puck TEST",GT)],"Fable・Qwen・Kimi"),
 ("C 線｜一般數學證明","T5 全域覆蓋\n任意 N 必命中",B,[("A00 T5 計畫\nfc8fb56a 重放 PASS",GT),("八分項已展開\nT5.0–T5.9 在用",GT),("A03 壓測 123,033 張\n0 MISS TEST",GT),("Q288 A00 乙案\n反例＋修補",R),("v0.1–v0.4 各有反例\n→ 停補起點・改 Box",R)],"Astra・Neon・DeepSeek\nGLM・Puck・Grok"),
 ("C 線｜一般數學證明","  └ T5.0 統一測試\n失手證書",Y,[("A00 測試工具\n已備 TEST",GT),("失手證書 N9\n9,720 格判定 TEST",GT),("R70 3,550 張\nD 需 823 張",GT),("G=0 共 823 張\n舊測例不夠刁",GT),("X・Y・R Lean\n6＋20 條 TEST",GT),("停｜Q288 D 引理\nv0.1 已推翻",ST),("GLM GAP\n387 萬張 0 MISS",GT)],"Hesper・Fable"),
 ("C 線｜一般數學證明","  └ T5.1 排除已保證\n成功輸入",Y,[("多條保證條件\n已有",GT),("DEF §3 比≥2\n保留路走通",GT),("B 分支正確\nLean 編譯 TEST",GT),("版本繼承・B 分支\nQwen PASS TEST",GT),("20b Lean 補齊\nGAP→編譯 TEST",GT)],"Astra"),
 ("C 線｜一般數學證明","  └ T5.2 小人數\n全稱證明",Y,[("三行證明\nFable PASS TEST",GT),("(4,11,15,d)\n→ d∈{17,18,26}",GT),("三列共同\nt=17/25",GT),("三行 D-small 即\n任意 a,b,c TEST",GT)],"Astra・Neon・Fable"),
 ("C 線｜一般數學證明","  └ T5.3 主動\n找反例",B,[("停｜h_F 與 G\nv0.1 時期構想",ST),("(60,240,360,\n479,600) G=3",GT),("63 起點 33 失手\nt=1093/2160",GT),("九人反例 135 起點\n9,720 格全失手",R),("v0.2 反例 X・Y\nA03 核對成立",R),("A00 反例族 R\n9 人・1/29 安全",R),("A00 反例 Z\n53 閉窗全空 Lean",R)],"DeepSeek・GLM・Puck"),
 ("C 線｜一般數學證明","  └ T5.4 有限步\n必命中",B,[("D 引理本版\n被推翻",R),("Fable 逐步遞減\n命題",R),("反例 V=(1,4,5,6,7)\n4,4,4,3,1",R),("引理 A・B\nKimi PASS TEST",GT),("H′ 被推翻\n反例 X・Y",R),("入口命題被 R・Z 推翻\n有限平移清單皆可避",R)],"Astra・Neon・Grok"),
 ("C 線｜一般數學證明","  └ T5.5 接入\n71 輪成果",G,[("R48 v19a・MIN\nMOD・DEF",GT),("接口對照 20 行\n逐字對照 TEST",GT),("A00 簽 B・20b・DEF\nPROOF・繼承限域",G)],"Opus・Neon"),
 ("C 線｜一般數學證明","  └ T5.6 任意 N\n證明＋Lean",O,[("DUp・CertExists・ZLow\nA00 PROOF",G),("定理 A（數值條件 hA）\n格點 G0/G1 A00 PROOF",G),("RANK F0 多條短關係\nQwen・Fable 雙審 TEST",GT),("定理 S・Critical\nA00 PROOF",G),("整除判據・74 人救回\n(5N+1)/9N Lean",GT),("五階大主行全稱\n20 人反例・A00 Lean",R),("H2 21 人 thmH2\nA00 PROOF",G)],"Astra・Hesper・小吉"),
 ("C 線｜一般數學證明","  └ T5.7 候選公式\n版本修訂",B,[("F-v0.1 九人反例\nA03 核對成立",R),("F-v0.2 被推翻",R),("F-v0.3 被推翻\n反例族 R",R),("F-v0.4 被推翻\n反例 Z・1/13",R),("新形態 Box\n整數圈號 待審",Y),("R1–R4 席審\nPASS・GAP 已存檔",GT),("回歸 105 萬張\n不變 TEST",GT)],"Astra・Hesper"),
 ("C 線｜一般數學證明","  └ T5.8 Box 取時器\n存在則讀出",B,[("過歷代 6 張反例\nA03 TEST",GT),("relative Lean\nCompleteRun ⇒ 只剩存在",GT),("§5 完備性 (a)–(e)\nKimi PASS TEST",GT),("§6.1 位成本 1–3 PASS\n第 4 點 GAP",GAP),("Puck 攻 Box 1,169 組\n0 反例・重放 PASS TEST",GT),("停｜CompleteRun 5 條\n由 T5.9 四句接手",ST),("一般存在 TFN_Exists\nOPEN",O)],"Astra・Kimi・DeepSeek\nPuck"),
 ("C 線｜一般數學證明","  └ T5.9 四句驗收\nclose ⇒ Final",B,[("close 四句⇒Final\nLean TEST",GT),("InBudget 步數 Lean\n頂點費用 GAP",GAP),("Bill 264＋3 條\nA00 PROOF",G),("Reach 22 sorry\nFailureSound GAP",GAP),("CoreGoal 傅立葉加權\nFable・Qwen 雙審 TEST",GT),("秩≤3 門檻 18 人・F0\nQwen TEST・Fable 待審",Y),("coreNamed・12 硬列\nLean 10/10 TEST",GT)],"Astra・全席"),
 ("C 線｜一般數學證明","  └ T5.10 Q289 為何\n必有安全時間",B,[("11 席答卷總匯\n峰頂引理 TEST",GT),("Sol 樹法 20 人\n16.32%・判據界線",GT),("Q=4^s 反例族\n過強推論被推翻",R),("格點判據 (A)\n固定 h 無窮反例",R),("S<2N 直接取時\nQwen・GLM TEST",GT),("一行替換・小缺項\n嚴格安全 A03 TEST",GT),("G3 格點＋微移\n8 人反例 A03",R)],"Astra・Sol・Fable\nNeon・全席"),
 ("最終整合","T6 最終驗證\nTFN_Final_named",O,[("Q284 整合框架\nLean 編譯 TEST",GT),("依賴與公理核查\nCI #print axioms",GT),("Lean 骨架＋CI\nPR#1 綠 TEST",GT),("relative：CompleteRun\n⇒ Final⇔存在 TEST",GT),("全鏈 Lean\nOPEN",O)],"Astra・Hesper・小吉"),
]
cw,ch,gx,gy=128,58,8,14
lx,tw,ow=26,180,170           # 線名欄、任務格寬、主責欄
left=lx+tw+16+190
top=250
W=left+7*(cw+gx)+ow+30; H=top+len(rows)*(ch+gy)+130
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((26,22),f"PT-019 TF-N 拼圖 第 2 頁｜六項交付任務（{NOW:%Y-%m-%d %H:%M} +08）",font=f(26,True),fill='black')
d.multiline_text((26,62),"A00 Astra 工作分解（2026-12-23），三線同步，Q284–Q288 已發卡（2026-12-23）。第 1 頁原件擱置，日後只更新。\n每一輪開工前須說清：完成哪一項、消除哪個缺口、交出甚麼證據。完成五項 ≠ 數學難題完成六分之五。",font=f(15),fill='#1f4fbf',spacing=6)
# 根：凍結題目
rx=26; ry=118
d.rounded_rectangle([rx,ry,rx+560,ry+64],8,fill=G[0])
d.multiline_text((rx+280,ry+32),"終點（唯一結項句）TFN_Final_named\n題目 v1.0-r1 凍結 2026-12-23 09:51・全席表態・A00 核 26/26",font=f(14,True),fill='white',anchor='mm',align='center',spacing=4)
d.rounded_rectangle([rx+580,ry,rx+1080,ry+64],8,fill=GT[0])
d.multiline_text((rx+830,ry+32),"已完成、不再列待辦：題目定義・驗收標準・全席共識\n一般存在性由結項句推出；D12b 為更高目標，非最低門檻",font=f(13),fill='#333',anchor='mm',align='center',spacing=4)
d.rounded_rectangle([rx+1100,ry,rx+1100+min(460,W-rx-1130),ry+64],8,fill=I[0])
d.multiline_text((rx+1100+min(460,W-rx-1130)/2,ry+32),"v0.1–v0.4 各有反例・停止補起點（2026-12-23）\n→ 新形態 Box 審查中，題目不變",font=f(13),fill='#333',anchor='mm',align='center',spacing=4)
d.text((26,ry+92),"工作線",font=f(14,True),fill='#555'); d.text((lx+tw+16+190-170,ry+92),"",font=f(14)); d.text((left,ry+92),"證據 ／ 缺口",font=f(14,True),fill='#555'); d.text((W-ow-14,ry+92),"主責",font=f(14,True),fill='#555')
prev=None
for r,(lane,task,tc,tiles,own) in enumerate(rows):
    y=top+r*(ch+gy)
    if lane!=prev:
        d.line([20,y-gy/2,W-20,y-gy/2],fill='#dddddd',width=1)
        d.text((lx,y+ch/2),lane,font=f(15,True),fill='black',anchor='lm'); prev=lane
    tx=lx+190
    d.rounded_rectangle([tx,y,tx+tw,y+ch],8,fill=tc[0])
    if task.startswith('T5 '): d.rounded_rectangle([tx-4,y-4,tx+tw+4,y+ch+4],10,outline='#1f4fbf',width=4)
    d.multiline_text((tx+tw/2,y+ch/2),task.replace('  └ ',''),font=f(12 if '└' in task else 13,True),fill='white' if tc[1]=='w' else '#333',anchor='mm',align='center',spacing=3)
    d.line([tx+tw,y+ch/2,left-4,y+ch/2],fill='#999',width=2)
    for c,(t,(col,k)) in enumerate(tiles):
        x=left+c*(cw+gx)
        d.rounded_rectangle([x,y,x+cw,y+ch],6,fill=col)
        d.multiline_text((x+cw/2,y+ch/2),t,font=f(11),fill='white' if k=='w' else '#333',anchor='mm',align='center',spacing=3)
    d.multiline_text((W-ow-14,y+ch/2),own,font=f(13),fill='black',anchor='lm',spacing=3)
qy=top+len(rows)*(ch+gy)+6
d.text((26,qy),"執行次序：① T1–T5 同時開工，T6 先建整合框架　② 各線完成一項即獨立驗收，不等其他線　③ 五項通過後完成 T6 全鏈 Lean",font=f(14),fill='black')
d.text((26,qy+26),"最難：T5（承擔原猜想全部難度，並須證指定公式找得到答案）。F-v0.1 若被推翻改用 F-v0.2，重核受影響任務，題目不變。",font=f(14),fill='#333')
leg=[(G[0],"凍結・已完成"),(GT[0],"TEST／紙面證據"),(GAP[0],"紙面／推導有，待 Lean（GAP）"),(B[0],"OPEN・主攻"),(R[0],"COUNTEREXAMPLE"),(O[0],"OPEN／GAP"),(I[0],"IDEA"),(ST[0],"停（版本已推翻）")]
x=26;y=H-50
for col,t in leg:
    d.rectangle([x,y,x+22,y+22],fill=col); d.text((x+30,y+11),t,font=f(14),fill='black',anchor='lm'); x+=40+int(d.textlength(t,font=f(14)))
d.rounded_rectangle([x,y-2,x+26,y+24],5,outline='#1f4fbf',width=3); d.text((x+34,y+11),"藍框＝最難、主攻",font=f(14),fill='black',anchor='lm')
out=f'PT019-puzzle-p2-{NOW:%Y-%m-%d}.png'; im.save(out); print(out, W, H)

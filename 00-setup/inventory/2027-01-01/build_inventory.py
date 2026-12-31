#!/usr/bin/env python3
"""PT-019 Master Formula Inventory builder (A03 Hesper, first pass 2027-01-01).
Every worked example is recomputed here with exact integer D3:
  r = a*v mod D, z = min(r, D-r), Delta = N*z - D, pass iff 0<a<D and all Delta>=0.
WEB OFF. No external (work/external) content used."""
import csv, json, sys
from math import gcd
sys.path.insert(0, '/workspace/work/astraAB4/mc11')
from route import solve

def d3(N, V, a, d):
    g = gcd(a, d); a //= g; d //= g
    out = []
    for v in V:
        r = (a * v) % d; z = min(r, d - r); out.append(N * z - d)
    return a, d, out, (0 < a < d and all(x >= 0 for x in out))

def ex(N, V, a, d, note=''):
    a, d, out, ok = d3(N, V, a, d)
    s = f"N={N} V=({','.join(map(str, V))}) t={a}/{d} Δ=({','.join(map(str, out))}) → {'PASS' if ok else 'FAIL'}"
    return (s + (' · ' + note if note else '')), ok

def cube(stage, N, V):
    c = solve(N, V, terminal_only=True) if stage == 'R5' else solve(N, V, audit=[stage])
    assert c['status'] == 'YES', (stage, c['status'])
    return ex(N, V, int(c['a']), int(c['D']), f'route.py --audit {stage} 首中')

def search(N, V, d, nums=None):
    for a in (nums or range(1, d)):
        if d3(N, V, a, d)[3]:
            return a
    return None

MC = 'work/astraAB4/mc11/route.py (Magic Cube 1.1-rc1, A00 2026-12-31; Status.md)'
NS = 'needs source'
rows = []
def R(**k):
    rows.append(k)

# ---------------- Magic Cube 1.1 cells ----------------
R(id='MC-R1', name='小分母 1/q（R1）', source=MC + '; AB 336/344 (merged 301–349)',
  output='t = 1/(q·g)，q 由 N 降到 2 取第一個不整除任一標準化行 U=|v|/g 的 q',
  condition='存在 2≤q≤N 不整除任何 U 行', domain='GUARANTEED（q≤N 且餘數≥1 ⇒ N·1≥q）',
  fail='每個 q∈[2,N] 都整除某個標準化行（R1 失手的必要條件；初等推論，未單獨簽）',
  lean='逐筆 Witness.lean / All676（sound-only）；MC1.0 Distribution.lean 為判定器，不證必 YES；sorry-free',
  ledger='not signed（cube TEST）；相關已簽：AB45.forced（PROOF, AB45-G）只覆蓋 h>N/2 的缺席數',
  cube='R1', overlap='G1 同式但不標準化、由小到大（時刻可不同）；KEY-17 onGrid 2N 格不同；AB45 holes 論證', ex=cube('R1', 5, [2, 4, 6, 8]))
R(id='MC-G1', name='原速度小分母 1/q（G1，gates 模式）', source=MC + '; Fable extract (sources/Fable-extract.md)',
  output='t = 1/q，q 從 2 升到 N 取第一個不整除任何原速度的 q', condition='同 R1 但在原速度上',
  domain='GUARANTEED（同 R1 理由）', fail='每個 q∈[2,N] 整除某原速度',
  lean='只在 gates 模式逐筆證書；無具名定理', ledger='not signed（cube TEST）', cube='G1（僅 gates 模式）',
  overlap='≈R1（尺度與次序不同；Tuzi 表 R1 交 1/10，G1 交 1/5）', ex=cube('G1', 5, [2, 4, 6, 8]))
R(id='MC-R2', name='大速度 (2N+1)/(4Nm)（R2）', source=MC + '; AB 349 例點',
  output='t = (2N+1)/(4N·m)/g，m=min U', condition='m>N 且 2Nm∈U',
  domain='candidate-only（只控 m 與 2Nm 兩行；其餘行逐筆驗）', fail='none',
  lean='sound-only（逐筆證書）', ledger='not signed（cube TEST）', cube='R2',
  overlap='式樣同 AB45.small_pass 的 (2N+1)/(2Nh) 取 h=2m，但適用範圍相反（small_pass 要 2h≤N）', ex=cube('R2', 7, [176400, 2469600, 5116021, 10055641, 14995261, 19934881]))
R(id='MC-R3', name='缺席速度私有閉段（R3）', source=MC + '; AB 332/335/337/343; route.py private()',
  output='對缺席 q≤N：s=最小與 q 互質的 s∈[N−q+1,N]，c=a/q (as≡−1 mod q)，試 c±1/(2Nq)、右端 c+(N−q)/(Nqs)、段內最遠退出點',
  condition='q∉U（缺席）', domain='candidate-only（至多 4N 項，只保證回傳可靠）', fail='none',
  lean='sound-only', ledger='not signed（cube TEST）', cube='R3', overlap='段內最遠退出點 = R5/KEY-60 的 (Nk+1)/(Nv) 型端點',
  ex=cube('R3', 8, [2, 6, 7, 9, 12, 16, 20]))
R(id='MC-R4', name='分組格點 slots（R4）', source=MC + '; AB 308/309/313; route.py slots()',
  output='p∈{2,3}：A=p 的倍數/p，r=最大不整除 A 的數，基準格 [L,R]∋1/r，交段左端 (l+j)/p，j=0..p−1',
  condition='2p≤N 且存在有效基準格', domain='candidate-only（最多 5 項）', fail='none',
  lean='sound-only', ledger='not signed（cube TEST）', cube='R4', overlap='與 KEY-10 G 分組/KEY-21 同類想法（needs source 對照）',
  ex=cube('R4', 4, [1, 11, 12]))
R(id='MC-R5', name='終端逐跳最遠退出（R5）', source=MC + '; AB 316/322/344/345',
  output='x=0 起，每步跳到含 x 的開區間最遠右端 (Nk+1)/(Nv)；無覆蓋即得 t；越過 1/2 交覆蓋鏈 NO',
  condition='任何合法輸入', domain='總是終止（判定器）：YES 或 NO＋嚴格覆蓋鏈；YES 不保證（= WHY）',
  fail='NO 時給出半圈的嚴格覆蓋鏈（= KEY-60 完整接力鏈）',
  lean='MC1.0 Distribution.lean：決定器 sound＋precise（YES 帶 D3 ∨ 證明無有理時刻）；非 total-YES；sorry-free',
  ledger='判定等價已簽於 KEY-60（Relay60.full_iff_no_safe / first_exit, PROOF 27/27）及 KEY-17 Dispatch17.precise（PROOF）；cube 本身 TEST',
  cube='R5', overlap='≡KEY-60 first_exit；≡TFN-ENGINE-E2 端點規則；≈KEY-17 reader', ex=cube('R5', 8, [2, 6, 7, 9, 12, 16, 20]))
R(id='MC-C1', name='定位移 contact a/q − 1/(Nb)（C1）', source=MC + '; KEY-52 base.js contact(W,false)',
  output='q=1..N，b=最小的 q 倍數絕對速度，a 互質遞增：t0=a/q−1/(Nb)，取 min(t0,1−t0)',
  condition='存在 q≤N 的倍數行', domain='GUARANTEED 於窄表 max≤(N−1)·min（第一候選 q=a=1 = C5 的 1/(Nw)）；其餘 candidate-only',
  fail='窄表部分同 C5：max>(N−1)·min',
  lean='MC11.contactNarrow, narrowAtFirstContact（cube Lean，TEST，sorry-free）', ledger='not signed；窄表部分由 KEY-17 Meter.region 已簽覆蓋',
  cube='C1', overlap='C5≡C1 第一候選（必然重疊）；KEY-2 grid_exit「左移 1/(NM)」同型（b=M 時）',
  ex=cube('C1', 5, [1, 8, 9, 10]))
R(id='MC-C2', name='雙時鐘 TwoClocks 1/N 或 1/(2N)（C2）', source=MC + '; sources/PT019-TwoClocks.zip; work/astraAB4/twoclocks',
  output='Z/H/E = 有行 ≡0 / ≡N / ≡±1 (mod 2N)：¬Z∧¬H ⇒ 1/N；否則 ¬Z∧¬E ⇒ 1/(2N)',
  condition='讀原有號速度 mod 2N', domain='GUARANTEED（兩式各為該分數 D3 的精確充要條件）',
  fail='(Z∨H)∧(Z∨E)：有行 ≡0 (mod N)，且 有行 ≡0 或 ±1 (mod 2N)',
  lean='TwoClocks.lean firstValid, forward, arbitraryTail, bothMiss（total on 判準；sorry-free；cube TEST）',
  ledger='not signed（TEST）；1/(2N) 是 KEY-17 onGrid 2N（已簽 total）的一個格點', cube='C2', overlap='⊂ KEY-17 2N 格；1/N 同 R1 的 q=N',
  ex=cube('C2', 5, [2, 3, 5, 8]))
R(id='MC-C3', name='奇偶格點 a/D（C3, Parity）', source=MC + '; sources/PT019-PARITY-A00.zip（KEY-52..54+Parity 批）',
  output='D=2·max 2-adic 部分，試奇數 a≤D/2：t=a/D（上限 512 次）', condition='混合表；全奇表',
  domain='GUARANTEED 僅全奇表（t=1/2）；混合 candidate-only（有限額）', fail='全奇部分：有偶數行',
  lean='Parity.lean hit_lo/hit_hi/hit_third（具體實例）；sorry-free', ledger='Parity B 8 條 PROOF（KEY-52..54+Parity 批）；FB3.odd_times PROOF',
  cube='C3', overlap='全奇 1/2 = KEY-17 2N 格之一（N 偶時）', ex=cube('C3', 4, [1, 4, 9]))
R(id='MC-C4', name='奇行配對降階 Dyad（C4, KEY-55）', source=MC + '; sources/PT019-KEY-55-A00.zip; KEY-55 Dyad.lean',
  output='約化到 m=|C|+1<N 人子表（奇行 O，偶行/2→C，按 I/II/III 補項）；子時刻 s ⇒ 試 s/2、(s+1)/2',
  condition='N≥4 混合表，配對條件 I/II/III 可達且子表有證書', domain='GUARANTEED 條件式（Dyad.lift：前提成立時兩候選至少一通過）＝依子解（TI）',
  fail='none（降階失敗不推出無解）', lean='Dyad.lift, evenLift, transfer, descend, hardLift（KEY-55 36/36）；條件式 total；sorry-free',
  ledger='PROOF KEY-55 36/36（cum 列「KEY-55 36」）', cube='C4', overlap='同族降階：KEY-12B、KEY-9 cut、FB-7 primitive_lift',
  ex=cube('C4', 11, [1, 2, 4, 5, 6, 8, 16, 20, 24, 28]))
R(id='MC-C5', name='窄表 1/(N·min)（C5=G2，KEY-17 Meter）', source=MC + '; KEY-17 Meter.region / Dispatch17.total（sweep/a00-KEY17）',
  output='t = 1/(N·w)，w=min|v|', condition='max|v| ≤ (N−1)·w（精確：所有 |v| mod Nw ∈ [w, Nw−w]）',
  domain='GUARANTEED', fail='有某 |v| mod Nw ∉ [w,Nw−w]；特別地 max>(N−1)·min',
  lean='Meter.region（精確 iff）、Meter.scoped_cost、Dispatch17.total（Short 支）PROOF；MC11.narrow（cube TEST）；sorry-free',
  ledger='PROOF（KEY-17 15/15 已簽）', cube='C5', overlap='≡C1 第一候選；≡KEY-82A First(1,Nu)', ex=cube('C5', 4, [4, 5, 6]))
R(id='MC-C6', name='自由頂 free top（C6=G3）', source=MC + '; Fable extract; FB-9 free_top / FB-10 TS',
  output='刪最大 M，子表 N−1 人取 s；若頂行折距<1/N，k=round(Ms)，t=(Nk±1)/(NM)',
  condition='N≥3，M ≥ (N−1)·M2（M2=次大）且子表有解', domain='candidate＋條件式（keepRow/freeTop 證其餘行保距；母表仍逐行驗）',
  fail='none', lean='MC11.keepRow, freeTop（cube TEST；sorry-free；未形式化選端點程式）',
  ledger='not signed（cube TEST）；相關已簽 FB9.free_top（計數條件）、FB10.top_shift', cube='C6',
  overlap='(Nk+1)/(NM) 支 ≡ KEY-82B pick；36 筆中 33 筆 C1 亦可接', ex=cube('C6', 4, [5, 6, 29]))

# ---------------- Ledger constructions ----------------
R(id='KEY-1', name='跨分量接回（KEY-1）', source='sweep/a00-KEY1 zip 6c745f77; SIGN-004 §2.4',
  output='由子段及兩行整數式接回（' + NS + '：顯式 a/D）', condition='同段端點、指定整數關係',
  domain='candidate＋供給（S 類：未供給全表短關係）', fail='none', lean='SIGN-004 限域（' + NS + '）',
  ledger='SIGN-004 限域 PROOF（數量 ' + NS + '）', cube='not included', overlap='—', ex=None)
R(id='KEY-2', name='格點左移 grid_exit（KEY-2）', source='zip a929c4d2; K2.grid_exit; SIGN-003',
  output='格點 k/q 左移 1/(NM)，保留取等（' + NS + '：k 的選法）',
  condition='q≤N、唯一倍數是最大行 M、某單位類缺高速代表', domain='GUARANTEED（T 類，條件全由輸入判定）',
  fail='此格全失 ⇒ 所有單位類都有高速代表', lean='K2.grid_exit（SIGN-003 限域）', ledger='SIGN-003 限域 PROOF',
  cube='not included（形式同 C1 b=M 支）', overlap='≈C1 contact', ex=None)
R(id='KEY-3', name='核樹及尾行（KEY-3）', source='zip cfd6b12a §2.15; SIGN-003', output='核樹＋尾行接回（' + NS + '）',
  condition='給定有限證書樹或合格短關係', domain='candidate＋供給（S）', fail='none', lean='SIGN-003 限域', ledger='SIGN-003 限域 PROOF',
  cube='not included', overlap='—', ex=None)
R(id='KEY-4', name='模三修正接回（KEY-4）', source='zip 4b3c9e31 §2.3; SIGN-001', output='模三修正後接回（' + NS + '）',
  condition='相容標籤與費用前提', domain='candidate＋供給（S；label existence GAP）', fail='none', lean='SIGN-001 限域',
  ledger='SIGN-001 local PROOF', cube='not included', overlap='—', ex=None)
R(id='KEY-5', name='容量不足／兩行模板（KEY-5）', source='zip 28f1ea78; K5.shared; SIGN-005', output='兩行模板取時（' + NS + '）',
  condition='已給同段及位置覆蓋', domain='candidate＋供給（S）', fail='none', lean='K5.shared', ledger='SIGN-005 PROOF',
  cube='not included', overlap='—', ex=None)
R(id='KEY-6', name='核心列＋兩自由行族（KEY-6）', source='zip fb78bfd0; K6.initial_named; SIGN-006',
  output='按核心列 g·c_i 與兩外行直接取時；固定核心判定程序 F_N(C)（' + NS + '：顯式 a/D）',
  condition='N≥5，刪兩位置後 max A ≤ (N−3)·gcd A', domain='GUARANTEED（T 類）', fail='每一對刪除位置都有 max A > (N−3)·gcd A',
  lean='K6.initial_named, trials_iff', ledger='SIGN-006 PROOF 22', cube='not included', overlap='—', ex=None)
R(id='KEY-7', name='少數大行定理（KEY-7 Thm A）', source='zip 76bfc045; K7.main; SIGN-007', output='存在性（大 N0(k)）；' + NS,
  condition='>N 的行至多 k，N≥(64^64·4e7·k⁴)^6', domain='GUARANTEED 但實際為空域（V 類）', fail='none（域不可達）',
  lean='K7.main', ledger='SIGN-007 PROOF 7', cube='not included', overlap='—', ex=None)
R(id='KEY-8', name='一次接 k 行 2k/(NS)（KEY-8 Thm B）', source='zip ea9daadc; K8.join; SIGN-008',
  output='在長度 ≥2k/(NS) 的同圈閉段內求倖存格（' + NS + '：顯式 a/D）', condition='供給同圈閉段長≥2k/(NS)，外行≥S，4k≤N+2',
  domain='candidate＋供給（S；GLM：閉段前提 = 保留行上的 TF-N）', fail='none', lean='K8.join', ledger='SIGN-008 PROOF',
  cube='not included', overlap='—', ex=None)
R(id='KEY-9', name='較小人數切分 cut/P/F（KEY-9）', source='zip d1f36907; K9.cut/drop/drop_one; SIGN-009; COVERAGE §9',
  output='W=U++V，m=|U|+1：取 m 人子解（門檻 1/m），端點取整接回 N 人', condition='mH≤s（cut）或 P 或單刪 F（只讀輸入）',
  domain='GUARANTEED 條件於小人數 IH（TI）', fail='（在 IH 下）所有合法切分 cut/P/F 都不成立',
  lean='K9.cut, rounded, charge, drop, drop_one', ledger='SIGN-009 PROOF', cube='not included', overlap='同族：C4、KEY-12B', ex=None)
R(id='KEY-10', name='G/H/T/D 族（KEY-10）', source='zip f497f040 §3; sweep/a00-KEY10',
  output='G 分組可除；H 半整數標；T 六人 (W,2W,x,y,z) ≤3 移位；D 偶 N 帶 1/2+1/(Ng)', condition='各族條件（' + NS + '）',
  domain='candidate（S，無任意輸入選組保證）', fail='none', lean='44 K10 decls（author）', ledger='not signed（TEST）',
  cube='not included', overlap='R4 分組同類', ex=None)
R(id='KEY-11', name='G 分割讀入（KEY-11）', source='zip 7382700a §5', output='σ_d 給尺度/模數，核心提取接回（' + NS + '）',
  condition='可由輸入產生 G 組（anyG_iff 需 (m,d)=1）', domain='candidate（S；七八人倖存輸入）', fail='none',
  lean='all_splits, anyG_iff, scan_iff（author）', ledger='not signed（TEST）', cube='not included', overlap='KEY-10 G', ex=None)
R(id='KEY-12B', name='同箱餘數差降階（KEY-12B）', source='sweep/a00-KEY12B zip 25034ef8; GateB.extend/height_gate',
  output='原高 M>H(N)=(N(N−1)/2)^(N−2)：造 N−2 行子表（降一人＋降最高速），任一合格子時刻 a/d 抬回 t=a/D 嚴格 >1/N 門檻',
  condition='primitive 高度 M>H(N)', domain='GUARANTEED 條件於 IH（TI：∀N TF-N ⟺ ∀j≥4 boxTest(j)）',
  fail='最小反例 primitive 高度 ≤ H(N)（落在有限箱）', lean='GateB.extend, height_gate, remaining（author-total under IH）',
  ledger='PROOF 2（12B）', cube='not included', overlap='同族：KEY-22 Σ 降階、C4、KEY-9',
  ex=ex(4, [1, 2, 37], 38, 111, '任務卡給的 KEY-12B 例；本表只重驗 D3，未重推子表'))
R(id='KEY-12C-5', name='五人模五位置計數（KEY-12C §2）', source='sweep/a00-KEY12C zip 341dbc46; FiveC.signed_five/fifth_box',
  output='無 5 倍數 ⇒ 1/5；否則 t_j=(x+j)/5，x 依 0/1/2–3 個倍數分支構造', condition='N=5，任意高度',
  domain='GUARANTEED（N=5 全稱）', fail='none（N=5 無反例）', lean='FiveC.signed_five, fifth_box（total, N=5）',
  ledger='PROOF（12C 共 7）', cube='not included', overlap='Opus scale-separation g=5', ex=ex(5, [1, 2, 3, 4], 1, 5, '無 5 倍數支'))
R(id='KEY-12C-count', name='計數定理 a/p 或 (aNu+g)/(pNu)（KEY-12C §3）', source='sweep/a00-KEY12C §3',
  output='p=2N+g（g 奇）：若 L_p>U_p+E_p，則 a/p 或移位 (aNu+g)/(pNu) 通過', condition='某奇 g 使 L_p>U_p+E_p；§3.3：2N+1 質數時速度≤2N 全過',
  domain='GUARANTEED（計數條件由表讀出）', fail='對每個奇 g：L_p ≤ U_p+E_p',
  lean='§3 counting（12C 已簽 7 條的一部分；具名 ' + NS + '）', ledger='PROOF（12C 7 條中的計數部分；逐名 ' + NS + '）',
  cube='not included', overlap='R1 的推廣（分母 >N）',
  ex=ex(5, [1, 2, 7, 10], search(5, [1, 2, 7, 10], 11), 11, '§3.3：N=5, p=11, 速度≤2N；a 為第一個通過的分子'))
R(id='KEY-13', name='六人定理（KEY-13）', source='sweep/a00-KEY13 zip b88eda11; SixD.six/signed_six/sixth_box',
  output='無 6 倍數 ⇒ 1/6；一奇行奇偶；3–4 個 3 倍數 ⇒ x+j/3；單 3 倍數 M(6|M) ⇒ (k+jM)/(6M) 30 時刻；兩個 ⇒ 四點翻轉/四分引理',
  condition='N=6 任意高度', domain='GUARANTEED（N=6 全稱）', fail='none', lean='SixD.six, signed_six, sixth_box, through_six（total N=6）',
  ledger='PROOF 5', cube='not included', overlap='—', ex=ex(6, [1, 2, 3, 4, 5], 1, 6, '無 6 倍數支'))
R(id='KEY-14', name='七人定理（KEY-14）', source='sweep/a00-KEY14 zip 61f8bcd3; Deck.seven/signed_seven/box7',
  output='r=0 ⇒ 1/7；r=3..5 ⇒ 子時刻 s+j/7 接回；r=1,2 ⇒ t=k/(7q)（單 q∈{13,19,25,31,37}，雙 5..43）',
  condition='N=7 任意高度', domain='GUARANTEED（N=7 全稱）', fail='none', lean='Deck.seven, signed_seven, box7, seventh_box, through_seven（total N=7）',
  ledger='PROOF 6', cube='not included', overlap='KEY-15 licence 的 N=7 實例', ex=ex(7, [1, 2, 3, 4, 5, 6], 1, 7, 'r=0 支'))
R(id='KEY-15', name='逐行許可模數 k/(Nq)（KEY-15）', source='sweep/a00-KEY15 zip e9605bbf; Rows.complete_iff',
  output='licence(p|q)：A 避開 p ⇒ 共同時刻在 k/(Nq) 格', condition='存在合法逐行因數分配（有限搜尋）',
  domain='GUARANTEED iff（T*：complete_iff q=p）', fail='沒有任何合法分配（N=7 r=2 cutoff 1,110,264）',
  lean='Rows.places_iff, check_iff, force, complete_iff, seven_exact, cutoff, edge_blocked, edge_safe', ledger='PROOF 8',
  cube='not included', overlap='KEY-14 r=1,2', ex=ex(7, [7771855, 7762489, 1, 2, 3, 4], 2, 11, 'edge_safe：九個 7p 全擋，2/11 安全'))
R(id='KEY-16', name='偶 N 的 2N 出口族（KEY-16 Wall）', source='sweep/a00-KEY16 zip a433ca03; Wall.*',
  output='W=(N,1)++(2qi)++(N+2qj)：擋住所有 k/(Np)，p∈T；但 a/(2N) 通過（xq≡1 mod N，a=x 或 x+N）',
  condition='偶 N=2h≥6，T 與 N 互質，q=lcm T', domain='GUARANTEED 僅在該族（方法邊界，非覆蓋）', fail='none（邊界定理）',
  lean='Wall.*（8 條）', ledger='PROOF 8（method boundary）', cube='not included', overlap='2N 格 = KEY-17 onGrid',
  ex=ex(6, [6, 1, 10, 16, 26], 5, 12, 'h=3, T={5}, q=5, x=5'))
R(id='KEY-17', name='讀器 Meter/2N 格/Dispatch（KEY-17）', source='sweep/a00-KEY17 zip f1f23898; reply_astrar_key17_signoff.md',
  output='Meter：1/(N·min)；onGrid：k/(2N), 0<k<2N；Dispatch17 端點讀器（scanner→2N grid→endpoints）', condition='N≤7 或 Short/Fits 或 2N 格見證',
  domain='GUARANTEED 於三支聯集（Dispatch17.total）；全域讀器 sound＋precise（none ⟺ 無時刻）', fail='Meter 支：見 MC-C5；2N 格支：所有 k/(2N) 失手',
  lean='Terminal.seven/total_seven, Meter.run_all/region/scoped_cost, Dispatch17.sound/precise/total（15 PROOF）', ledger='PROOF 15',
  cube='部分：C5（Meter）、C2（2N 格點）', overlap='C5、C2、R5', ex=ex(5, [2, 3, 5, 8], 1, 10, '2N 格 k=1'))
R(id='KEY-18-20', name='八/九/十人區間模板（KEY-18..20）', source='sweep/a00-KEY18-22 zip 53251ecf; Intervals18/19/20.lean',
  output='區間寬度下界模板（' + NS + '）', condition='N=8 三模板／N=9／N=10 單模板', domain='candidate（M 類實例）', fail='none',
  lean='Intervals18/19/20：原檔 sorryAx（l.49），A03 一字補丁後通過；作者未編', ledger='not signed（TEST/IDEA）', cube='not included', overlap='—', ex=None)
R(id='KEY-22', name='總和 Σ>H 降階（KEY-22）', source='sweep/a00-KEY22-26; key22lean（A03 形式化）',
  output='Σ>H ⇒ LRC(N−1) ⇒ LRC(N)（子時刻抬回）', condition='速度和超過 H', domain='GUARANTEED 條件於 IH（TI）',
  fail='最小反例 Σ≤H', lean='A03 自行形式化（key22lean，非作者）；作者無 Lean', ledger='not signed（TEST）',
  cube='not included', overlap='KEY-12B 高度降階', ex=None)
R(id='KEY-22S1-23', name='加權箱＋共同平移格（KEY-22-S1, KEY-23）', source='sweep/a00-KEY22-26; A00K22S1/A00K23; REBUILD-19',
  output='(m−1)S+G≥(m−1)H ⇒ 兩兩近似；共同平移格接回（' + NS + '）', condition='相鄰不同比值、兩大誤差和≤4/(N(N−1))',
  domain='candidate（S：近似須外供）', fail='none', lean='A00K22S1.gaps_add/weighted（REBUILD-19 TEST）', ledger='TEST（REBUILD-19 局部）',
  cube='not included', overlap='—', ex=None)
R(id='KEY-35', name='同中心共同接回 lift_all（KEY-35）', source='sweep/a00-KEY33-35; SIGN-KEY33-35 §2.1',
  output='核心在 A/D 安全，外行 (x,d) 單位：∃j，分母 qD、分子 A+(j±1)D 兩方向都保整表',
  condition='d|q、UnitAt(q,x)、yd+xe≤N（含對角 2xd≤N）', domain='GUARANTEED 條件式（需核心解供給；S）', fail='none',
  lean='A00K35.lift_all 等 14 條', ledger='PROOF 14', cube='not included', overlap='C4/KEY-12B 降階抬回同類', ex=None)
R(id='KEY-39', name='同 N 低總和替換接回（KEY-39）', source='sweep/a00-KEY36-39; A00K39.lift/finite_cover',
  output='Cover 成立時任一子表 Safe 的同一 A/D 原樣交回母表', condition='Valid、Cover（m(N·ρ+y)≤Nb）、Smaller',
  domain='GUARANTEED 條件於 IH（TI；同 N 需 (N,ΣW) 字典序）', fail='（Minimal 下）∀Y ∃(b,k) 無 Fits（A00K39.misses）',
  lean='A00K39.lift, finite_cover, misses 等 11 條', ledger='PROOF 11', cube='not included', overlap='KEY-79 WG', ex=None)
R(id='KEY-42', name='同窗交接 transfer／28→17（KEY-42）', source='sweep/a00-KEY40-42', output='逆否接回；固定 28 窗 → 17（' + NS + '）',
  condition='同窗必要式', domain='candidate（S）', fail='none', lean='fee28, every28, transfer 等 9 條', ledger='PROOF 9',
  cube='not included', overlap='—', ex=None)
R(id='KEY-46', name='關係階梯出口 ladder/build_exit（KEY-46）', source='sweep/a00-KEY46-48', output='逐步平移得出口（' + NS + '）',
  condition='給定可行關係階梯及預算', domain='candidate（S）', fail='none', lean='A00K46.build_exit, ladder_exit', ledger='PROOF（KEY-46 18）',
  cube='not included', overlap='—', ex=None)
R(id='KEY-48', name='相位接合 phase_exit（KEY-48）', source='sweep/a00-KEY46-48', output='兩組時間逐行接回（' + NS + '）',
  condition='給定兩組時間與餘量', domain='candidate（S）', fail='none', lean='A00K48.phase_exit, family_child', ledger='PROOF（KEY-48 26）',
  cube='not included', overlap='—', ex=None)
R(id='KEY-50-51', name='加權/修正出口 raw/weighted/boosted/fine_exit（KEY-50/51）', source='sweep/a00-KEY49-51; COVERAGE §22-S1/50/51',
  output='抽象 Cell 見證 → 格點或端點（' + NS + '）', condition='同時間軸、矩條件／正權重格', domain='candidate（S；85 人表否定普適）',
  fail='none', lean='A00K50.raw_exit/weighted_exit, A00K51.boosted_exit/fine_exit', ledger='PROOF（KEY-50 14, KEY-51 12）',
  cube='not included', overlap='—', ex=None)
R(id='KEY-52', name='FirstValid 分流框架（KEY-52）', source='sweep/a00-KEY52-54; A00K52.order/stable/first_credit',
  output='規則串的第一個命中（不輸出新時刻；保前段命中）', condition='任意候選規則串', domain='框架（sound）', fail='none',
  lean='A00K52.order, stable, first_credit（PROOF 8）', ledger='PROOF 8', cube='是 cube 的分流骨架（MC11.preserve）', overlap='—', ex=None)
R(id='KEY-53', name='有效條帶共同安全格（KEY-53）', source='sweep/a00-KEY52-54', output='同座標下的共同安全格（' + NS + '）',
  condition='有效條帶', domain='candidate（S）', fail='none', lean='8 條', ledger='PROOF 8', cube='not included', overlap='—', ex=None)
R(id='KEY-56-58', name='交接/接合線 Peak56, Handoff57, Join58', source='sweep/k5658', output='開弧端點落在閉段（exit_point）等（' + NS + '）',
  condition='EdgeBound 等', domain='candidate（S；Tuzi：此線不採用）', fail='none', lean='Peak56/Handoff57/Join58 42 條', ledger='PROOF 42',
  cube='not included', overlap='—', ex=None)
R(id='KEY-60', name='首次孤獨時刻 E=(Nk+1)/(Nv)（KEY-60）', source='sweep/k60; Relay60.first_exit, no_full_gives_exit, full_iff_no_safe',
  output='無完整接力鏈時，可達右端 E=(Nk+1)/(Nv)（k<v）通過 D3 且不晚於任一合格時刻', condition='非空正表',
  domain='GUARANTEED 當且僅當無完整鏈（判定等價；YES 依 WHY）', fail='無安全時刻 ⟺ 存在完整嚴格接力鏈（full_iff_no_safe）',
  lean='Relay60.first_exit, exit_clock, no_full_gives_exit, full_iff_no_safe, no_full_iff_safe（27/27）', ledger='PROOF 27',
  cube='= R5（終端）', overlap='≡MC-R5；≡E2 端點', ex=ex(8, [2, 6, 7, 9, 12, 16, 20], 9, 128, 'v=16, k=1'))
R(id='KEY-59-73', name='最小反例接力子表抬回（KEY-59, 70, 72, 73）', source='sweep/k59, k6973',
  output='子表 Accept ⇒ Joint（subtime）；路線抬回 lift_pass／child_lifts（時間分母 NL）（' + NS + '）', condition='Minimal、Clock、路線帶條件',
  domain='條件式（S/TI）', fail='Relay68.unavoidable_descent：Minimal＋真半鏈缺 1 ⇒ 必有 Hard 高轉低', lean='Relay59.subtime, Relay70.lift_pass/descend, Relay72.same_time/child_safe, Relay73.child_lifts/descend_full',
  ledger='PROOF（各批全簽）', cube='not included', overlap='KEY-39', ex=None)
R(id='KEY-79', name='頂行替換 WG（KEY-79）', source='sweep/k79, k7982; PT019WG; Relay79.witness',
  output='0<w<M：存在端點 a/q∈[u/D,w/D]，餘表 S 與 w 同時安全而 M 失敗（頂行降為 w）', condition='N≥3、餘表非空正、強門檻時間',
  domain='條件式（不可迭代；H OPEN）', fail='KEY-78：最小反例 M ≤ (N−1)(R−1)（A00-R 註）', lean='WG 4 條＋Relay79.witness/witness_any',
  ledger='PROOF 4 (WG) + KEY-79..82 批', cube='not included', overlap='FB-10 TS、C6',
  ex=ex(5, [1, 2, 5, 6], 3, 11, 'A00-R 勘誤例：刪 5 選 j=6'))
R(id='KEY-82A', name='首窗切片 First(1,Nu)（KEY-82A）', source='sweep/k82ab; Relay82A.left_first/slice_cert',
  output='t = 1/(N·u)', condition='N≥3、0<u≤R、Bounds、Ratio', domain='GUARANTEED 於 Ratio 條件（slice_cert）', fail='none（首窗外 OPEN）',
  lean='Relay82A.first_row/first_safe/left_first/slice_cert（10）', ledger='PROOF 10', cube='≈C5（Ratio 版）', overlap='C5、Meter', ex=ex(4, [4, 5, 6], 1, 16))
R(id='KEY-82B', name='頂行窗口 pick (Nk+1)/(NM)（KEY-82B）', source='sweep/k82ab; Relay82B.pick_safe/pick_complete',
  output='t = (Nk+1)/(NM)，k 由 Sharp 窗口選', condition='N≥3、0<u≤M、Sharp（首圈窗口）', domain='GUARANTEED 於 Sharp（pick_safe）；pick_complete 為 iff',
  fail='Sharp 下排除 Full（sharp_stop）；首圈外最小反例 OPEN', lean='Relay82B.picked/pick_safe/pick_complete/sharp_stop/exit_first（17）', ledger='PROOF 17',
  cube='≈C6 的 (Nk+1)/(NM) 支', overlap='C6、KEY-60 端點式', ex=ex(4, [5, 6, 31], 9, 124, 'M=31, k=2；C6 亦交 9/124'))
R(id='FB-7', name='原始化抬升 primitive_lift（FB-7）', source='sweep/fb7; FB7.primitive_lift',
  output='表與分母同乘 g、分子不變：t → t/g', condition='g>0', domain='GUARANTEED（逐行等價）', fail='none',
  lean='FB7.primitive_lift, nonprim_4_2_lift', ledger='PROOF（FB-7 29）', cube='是 cube 標準化 g（R1–R4 的 t=z/g）', overlap='MC 標準化',
  ex=ex(4, [16, 32, 48], 1, 64, '由 (1,2,3) 的 1/4 縮放'))
R(id='FB-9', name='自由頂計數 free_top（FB-9）', source='sweep/fb9; FB9.free_top',
  output='G=range q 內 W 通過的位置；若 T 各行擋住數之和 < |G|，∃a<q 令 W++T 在 a/q 通過', condition='逐行和 < |G|',
  domain='GUARANTEED（計數條件）', fail='Σ 擋數 ≥ |G|', lean='FB9.free_top, exists_unplugged', ledger='PROOF（FB-9 16）',
  cube='not included（C6 用不同機制）', overlap='C6', ex=ex(8, [1, 2, 3, 10**20], search(8, [1, 2, 3, 10**20], 101), 101, 'free_top_example 分母 101（四行）'))
R(id='FB-10', name='頂行替換 TS top_shift（FB-10）', source='sweep/fb10; FB10.top_shift/passes_shift',
  output='分母 M+j：若 j 行在 a/(M+j) 通過，則 M 行同分子同分母也通過（頂行 M 視作 j）', condition='同 N、a、尾表 W',
  domain='GUARANTEED（化約，等價）', fail='none', lean='FB10.fold_shift, passes_shift, top_shift, top_shift_dup', ledger='PROOF（FB-10 29）',
  cube='not included', overlap='KEY-79 WG', ex=ex(3, [6, 5], 1, 9, '(3,5) 在 1/9 通過 ⇒ (6,5) 亦通過，M=6, j=3'))
R(id='E2', name='端點引擎 TFN-ENGINE-E2', source='sweep/tfn-eng; SIGN-TFN-ENGINE-E2', output='候選 = 端點 (Nk+1)/(Nw), 2(Nk+1)≤Nw；安全集非空 ⟺ 某端點通過',
  condition='任意', domain='完備判定（sound＋complete）', fail='所有端點失手 ⟺ 無時刻', lean='engine_local, engineRule（E2 5 PROOF）', ledger='PROOF 5',
  cube='= R5 端點集', overlap='KEY-60、R5', ex=ex(8, [2, 6, 7, 9, 12, 16, 20], 9, 128))
R(id='AB45-sp', name='小行通過式 (2N+1)/(2Nh)（AB45.small_pass）', source='astra-AB/2026-12-30 Gap45.lean; SIGN-AB45-G',
  output='t=(2N+1)/(2Nh)：每個 v≤N、v≠h 的行通過', condition='0<h、2h≤N（只管 v≤N 的行）', domain='GUARANTEED 逐行（>N 的行不管）',
  fail='none', lean='AB45.small_pass', ledger='PROOF（AB45-G 22）', cube='not included（式樣同 R2）', overlap='R2 式樣',
  ex=ex(5, [1, 3, 4, 5], 11, 20, 'h=2；本表全部行 ≤N'))
R(id='AB170', name='六人雙族顯式時刻（AB170.grid）', source='astra-AB/2026-12-30-b2 Clock170.lean; SIGN-AB170-G #15',
  output='a=2+7⌊m/2⌋, d=7m', condition='(1,12m,15m,16m,20m) 或 (1,6m,8m,15m,20m)，m>0，N=6', domain='GUARANTEED（兩族）', fail='none',
  lean='AB170.grid（total on family）', ledger='PROOF（AB170-G 15）', cube='not included', overlap='—',
  ex=ex(6, [1, 24, 30, 32, 40], 9, 14, 'm=2'))
R(id='AB-chainA', name='最小反例高度界 Chain A（Sc 041–045）', source='astra-AB/2026-12-30 (docx 8a44c438)', output='化約：min-CE ⇒ S < N!(N−1)!/2^{N−1}',
  condition='最小反例', domain='TEST（雙席），未簽', fail='（若成立）最小反例總和有界', lean='需 Minkowski II，未有', ledger='not signed（TEST）',
  cube='not included', overlap='KEY-12B H(N)', ex=None)
R(id='R48', name='R48 條件式 TF-N（tfn_of_R48）', source='00-setup/r48-final-20261220 (32c96e76)', output='在前提 hFullA,hOdd,hSing,hS,hC 下 TF-N',
  condition='五個前提（hS 等 OPEN）', domain='條件式；前提未全證', fail='none', lean='v19a tfn_of_R48（A00 舊裁定記為 Lean PROOF）',
  ledger='不在 A00-R 1238 台帳（狀態記 TEST）', cube='not included', overlap='—', ex=None)


FLAGS = {  # time_output, guaranteed, lean_total, cube_flag
'MC-R1':('Y','Y','sound-only','Y'),'MC-G1':('Y','Y','sound-only','Y'),'MC-R2':('Y','N','sound-only','Y'),'MC-R3':('Y','N','sound-only','Y'),
'MC-R4':('Y','N','sound-only','Y'),'MC-R5':('Y','decider','decider','Y'),'MC-C1':('Y','Y(narrow)','total(narrow, cube TEST)','Y'),
'MC-C2':('Y','Y','total','Y'),'MC-C3':('Y','Y(all-odd)','sound-only','Y'),'MC-C4':('reduction','cond(IH)','total-cond','Y'),
'MC-C5':('Y','Y','total','Y'),'MC-C6':('Y','N','sound-only','Y'),
'KEY-1':('reduction','N','needs source','N'),'KEY-2':('Y','Y','total','N'),'KEY-3':('reduction','N','needs source','N'),
'KEY-4':('reduction','N','needs source','N'),'KEY-5':('needs source','N','needs source','N'),'KEY-6':('Y','Y','total','N'),
'KEY-7':('existence','Y(vacuous)','total','N'),'KEY-8':('Y','N','sound-only','N'),'KEY-9':('reduction','cond(IH)','total-cond','N'),
'KEY-10':('Y','N','author only','N'),'KEY-11':('reduction','N','author only','N'),'KEY-12B':('reduction','cond(IH)','total-cond','N'),
'KEY-12C-5':('Y','Y','total','N'),'KEY-12C-count':('Y','Y','total','N'),'KEY-13':('Y','Y','total','N'),'KEY-14':('Y','Y','total','N'),
'KEY-15':('Y','Y(iff)','total','N'),'KEY-16':('Y','Y(family)','total','N'),'KEY-17':('Y','Y','total','EQ'),
'KEY-18-20':('Y','N','sound-only (patched)','N'),'KEY-22':('reduction','cond(IH)','A03-only','N'),'KEY-22S1-23':('reduction','N','TEST','N'),
'KEY-35':('Y','cond(supplied core)','total-cond','N'),'KEY-39':('reduction','cond(IH)','total-cond','N'),'KEY-42':('reduction','N','sound-only','N'),
'KEY-46':('Y','N','sound-only','N'),'KEY-48':('Y','N','sound-only','N'),'KEY-50-51':('Y','N','sound-only','N'),
'KEY-52':('framework','-','sound','EQ'),'KEY-53':('Y','N','sound-only','N'),'KEY-56-58':('reduction','N','sound-only','N'),
'KEY-60':('Y','decider','decider','EQ'),'KEY-59-73':('reduction','cond','total-cond','N'),'KEY-79':('reduction','cond','total-cond','N'),
'KEY-82A':('Y','Y(Ratio)','total','N'),'KEY-82B':('Y','Y(Sharp)','total','N'),'FB-7':('reduction','Y','total','EQ'),
'FB-9':('Y','Y(count)','total','N'),'FB-10':('reduction','Y','total','N'),'E2':('Y','decider','decider','EQ'),
'AB45-sp':('Y','Y(rows<=N)','total','N'),'AB170':('Y','Y(family)','total','N'),'AB-chainA':('reduction','N','none','N'),'R48':('existence','cond','A00 (pre-ledger)','N'),
}

# ---------------- write ----------------
cols = ['id','time_output','guaranteed','lean_total','cube_flag', 'name', 'source', 'output', 'condition', 'domain', 'fail_condition', 'lean_status', 'ledger_status', 'in_cube', 'overlaps', 'example_D3', 'example_pass']
out = '/workspace/work/inventory/PT019-MASTER-FORMULA-INVENTORY.csv'
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(cols)
    for r in rows:
        e = r['ex']
        led=r['ledger']+('；SIGN-001..009 早期系列，ledger-counts 的 1238 分項未逐列，待對帳' if r['id'] in ('KEY-1','KEY-2','KEY-3','KEY-4','KEY-5','KEY-6','KEY-7','KEY-8','KEY-9') else '')
        w.writerow([r['id'],*FLAGS[r['id']], r['name'], r['source'], r['output'], r['condition'], r['domain'], r['fail'], r['lean'], led, r['cube'], r['overlap'],
                    e[0] if e else 'none (needs source)', ('PASS' if e[1] else 'FAIL') if e else ''])
json.dump([{k: (v if k != 'ex' else (v[0] if v else None)) for k, v in r.items()} for r in rows],
          open('/workspace/work/inventory/inventory.json', 'w'), ensure_ascii=False, indent=1)
print(len(rows), 'rows')
assert set(FLAGS)==set(r['id'] for r in rows), set(FLAGS)^set(r['id'] for r in rows)
for r in rows:
    print(r['id'], '|', (r['ex'][0] if r['ex'] else '-')[:150])

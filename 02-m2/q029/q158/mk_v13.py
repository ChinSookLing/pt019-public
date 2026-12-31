"""PT019-Q158 (Hesper, A03) mk_v13.py -- PT019-M2-PATHTABLE v1.3 from v1.2 (q150, frozen input, read only).
Rulings applied ONLY: Q151-A00 (a)(b)(d) and Q157-A00 sec 1-3.  Row states: unchanged (no ruling changes a row state;
Q157 signs sub-items, Q157 sec 3 moves 7.13a/c/d off the M2 blocking list but keeps them OPEN).
Edits are exact, row-scoped substring replacements; every old string must occur exactly once in its scope.
A new sec 7 (M2 blocking / non-blocking split) is appended; counts are recomputed from the table rows.
usage: python3 -I -B mk_v13.py  -> PT019-M2-PATHTABLE-v1.3.md ; then diff -u v1.2 v1.3 > pathtable_v12_v13.diff"""
import os, hashlib, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'q150', 'PT019-M2-PATHTABLE-v1.2.md'); DST = os.path.join(HERE, 'PT019-M2-PATHTABLE-v1.3.md')
src = open(SRC, encoding='utf-8').read(); V12 = hashlib.sha256(src.encode()).hexdigest()
FIN = 'ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72'
R = []

def rep(old, new, scope=None):
    global src
    k = src.count(old); assert k == 1, (k, old[:80]); src = src.replace(old, new); R.append(old[:40])

def rowline(rid):
    ls = [l for l in src.split('\n') if l.startswith('| %s | ' % rid)]
    assert len(ls) == 1, (rid, len(ls)); return ls[0]

def rowrep(rid, old, new):
    """replace old->new inside the single table row rid (old must occur exactly once in that row)"""
    global src
    l = rowline(rid); assert l.count(old) == 1, (rid, l.count(old), old[:60])
    nl = l.replace(old, new, 1); assert src.count(l) == 1; src = src.replace(l, nl); R.append(rid + ':' + old[:30])

def cells(l):
    body = l[:-2]; head, obl = body.rsplit(' | ', 1); head2, st = head.rsplit(' | ', 1); return st, obl

# ---------------- title + v1.3 note ----------------
rep('# PT019-M2-PATHTABLE v1.2 · M2 无扫描全链路径表（CL6／CL7）＋ Q139／Q144／Q147／Q148／Q149 分项登记',
    '# PT019-M2-PATHTABLE v1.3 · M2 无扫描全链路径表（CL6／CL7）＋ Q151／Q157 中心分母签署与 M2 阻塞划分')
rep('2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q150-A03.md`\n',
    '2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q158-A03.md`\n'
    'v1.3 说明：上一版 = `q150/PT019-M2-PATHTABLE-v1.2.md`（v1.2，SHA-256 %s…%s，Q151-A00 §(a) 接受为 M2 现行底表）。'
    '本版只改 6.2、6.4、6.5、6.6、6.7、7.5、7.6、7.7、7.8、7.9、7.10、7.13、7.13a、7.13c、7.13d、A1、A2、A3、A4、A5 二十行的状态／义务栏文字，'
    '§0 加 v1.3 结论条、§4.7 加 v1.3 段、§5 加首条、§6 加注、新增 §7（M2 阻塞／非阻塞划分）；**行状态不变**（Q151／Q157 只签分项界、移阻塞清单，不改行状态；只有 A00 签的记 PROOF）；'
    '其余各行与 v1.2 逐字相同（生成器 `q158/mk_v13.py`，diff `q158/pathtable_v12_v13.diff`）。'
    '依据只取：Q151-A00 §(a)(b)(d)；Q157-A00 §1、§2、§3。6.5–6.7、7.7–7.10 的「待绑定／待替代分母界」已按 Q157 替换。'
    '只在沙盒运行，关网，未装任何包；未动 K11、未动办公室 PC；冻结件只读未改。以下 v1.2 原说明保留。\n'
    % (V12[:8], V12[-4:]))

# ---------------- 6.2 : Q151 (d) offline reproduction receipt ----------------
rowrep('6.2', '关网离线（无 NumPy）复现证据另追（Q147-A00 §(c)）',
       '关网离线（无 NumPy）九例逐字节复现回执 **TEST**，复现待办关闭（Q151-A00 §(d)；原 Q147-A00 §(c)）')
rowrep('6.2', '；离线复现回执附入事件记录（Q147-A00 §(c)）', '（离线复现回执已由 Q151-A00 §(d) 接受，v1.3 撤下）')

# ---------------- 6.4 : Q157 sec 1 ----------------
rowrep('6.4', '定向 2,158／2,813，0 违例）',
       '定向 2,158／2,813，0 违例）；**中心 D₀≤5V 与 0<t<1 PROOF**（Q157-A00 §1：Q152-v2，限 chain6_v7 规范化后的 F5-INT 入口及实际尺度恢复；'
       '绑定 cl7load v3.1 与 f5int.py 8ac56bce…，调用链回执关闭 Kimi A1 FIX；U3 正性及各支收尾按 Q152／Q155 补述；14,228 次重放 TEST）')

# ---------------- 6.5 / 6.6 / 7.7-7.9 : replace the v1.2 "pending denominator" clause ----------------
P3 = ('现行 F5-INT／A49-T01 中心 D₀ **待绑定／待替代分母界**（Q149-A00 §2、§4；Q150 实测 TEST：lrc_time 首中假设不适用于这两条现行路径，Q138 界不转移，见 §4.7）')
N6 = ('现行 F5-INT 中心 **D₀≤5V 与 0<t<1 PROOF**（Q157-A00 §1，限 chain6_v7 规范化后的 F5-INT 入口及实际尺度恢复；v1.2 的「待绑定／待替代分母界」由此替换；Q138 的 2V 不转移仍按 Q150 TEST，§4.7）')
N7 = ('现行 A49-T01 中心按支 **PROOF**（Q157-A00 §2；v1.2 的「待绑定／待替代分母界」由此替换）：非平面几何支 D₀≤24g‖U‖²≤120V·max(V,25)（U=S₂，g 为实际尺度因子）；'
      'finite D₀≤876g（绑 finite.json %s…）；平面支**条件界** D₀≤2g(|a|+|b|)Λ³≤5.28g‖U‖Λ³（Q087 弦插值及顶点分母前提；plane-middle Λ≤1000 按整数勘误；plane-low 限 Q075／Q087 合法入口包络）；0<t<1 沿模 1 及闭验收' % FIN[:8])
for rid in ('6.5', '6.6'): rowrep(rid, P3, N6)
for rid in ('7.7', '7.8', '7.9'): rowrep(rid, P3, N7)
rowrep('6.5', '；现行 F5-INT 中心 D₀ 的绑定或替代界（§4.7）', '（中心 D₀ 已由 Q157-A00 §1 关闭）')
rowrep('6.6', '；现行中心 D₀ 绑定或替代界 |', '（中心 D₀ 已由 Q157-A00 §1 关闭） |')
rowrep('7.7', '；现行 A49-T01 中心 D₀ 绑定或替代界（§4.7） |', '（中心 D₀ 已由 Q157-A00 §2 按支关闭；plane-low 只在 Q075／Q087 包络内） |')
rowrep('6.7', '降秩后重入的 ZR 层按 6.5／6.6 各自分项引用', '降秩后重入的 ZR 层按 6.5／6.6 各自分项引用（中心 D₀ 随之引 Q157-A00 §1）')
rowrep('7.10', '降秩后重入的 ZR 层按 7.7–7.9 引用', '降秩后重入的 ZR 层按 7.7–7.9 引用（中心 D₀ 随之按 Q157-A00 §2 各支）')

# ---------------- 7.5 / 7.6 (A49-T01 centre) ----------------
for rid in ('7.5', '7.6'):
    rowrep(rid, '| **TEST**（Q113-A00 §1） |', '| **TEST**（Q113-A00 §1）；中心 D₀ 按支 PROOF（Q157-A00 §2，同 7.7 口径；行状态随 A1–A5） |')

# ---------------- 7.13 family : Q151 (b), Q157 sec 3 ----------------
rowrep('7.13', 'A00 接入验收后本行及 7.13a–e 移出现行 M2 运行路径（Q123-A00 §3）',
       'A00 接入验收后本行及 7.13a–e 移出现行 M2 运行路径（Q123-A00 §3）；**Q151-A00 §(b)：现行 CL6／CL7 对 C45 的可达性追查关闭，登记「仅加载，现行入口无执行路径」**（含 pairs.py L18 int_kernel）')
rowrep('7.13', '| A00 接入验收 |', '| 现行链可达性已关闭（Q151-A00 §(b)）；独立调用 sub.check／sub_lattice 的算法、增幅与成本按 C45 专项 OPEN（**非 M2 阻塞**） |')
NB = '；**非 M2 阻塞**：Q157-A00 §3 移出当前 M2 阻塞清单，存为**独立 C45 读者的 OPEN 项**（依据 Q151 所签现行链无 C45 读时调用；数学依赖及归档审计证据保留）'
for rid in ('7.13a', '7.13c'):
    st, _ = cells(rowline(rid)); rowrep(rid, '| ' + st + ' |', '| ' + st + NB + ' |')
rowrep('7.13d', '**c10 对 M2 运行路径：待 A00 接入验收后不再阻塞**（Q123-A00 §3；Q126 新调用图读时 C45 调用 0）',
       '**c10 对 M2 运行路径：不再阻塞**（Q123-A00 §3；Q126 新调用图读时 C45 调用 0；Q151-A00 §(b) 可达性关闭）')
st, _ = cells(rowline('7.13d')); rowrep('7.13d', '| ' + st + ' |', '| ' + st + NB + ' |')
rowrep('7.13a', '| 预印本审定 |', '| 预印本审定（独立 C45 读者 OPEN，非 M2 阻塞） |')
rowrep('7.13c', '| 预印本审定 c7/c8 覆盖 |', '| 预印本审定 c7/c8 覆盖（独立 C45 读者 OPEN，非 M2 阻塞） |')
rowrep('7.13d', '（C45 自身条目） |', '（C45 自身条目；独立 C45 读者 OPEN，非 M2 阻塞） |')

# ---------------- shared rows A1-A5 : Q157 sec 2 ----------------
rowrep('A1', '**PROOF**（Q070-A00 §4；Q051-A00 §1）',
       '**PROOF**（Q070-A00 §4；Q051-A00 §1）；**中心 D₀≤876g PROOF**（Q157-A00 §2：C5 冻结登记 D_tab＝表项约分后最大分母＝876，绑 selector v0.1 冻结入口所载 finite.json SHA-256 `%s`；Q154 穷尽 9,789 项、时刻均在 (0,1)；换表须重算重绑；C5 关闭）' % FIN)
rowrep('A2', '**PROOF**（Q084-A00 §1 a3；Q070-A00 §1 a4–a6）',
       '**PROOF**（Q084-A00 §1 a3；Q070-A00 §1 a4–a6）；中心：非平面几何支 **D₀≤24g‖U‖²≤120V·max(V,25) PROOF**（Q157-A00 §2，按各支 δ_c 与 lift_projection 整性，U=S₂）')
rowrep('A3', '| **TEST**（代码推导＋观测',
       '| 中心：非平面几何支（rank3／rank2／rank1）**D₀≤24g‖U‖² PROOF**（Q157-A00 §2）；格点三数 **TEST**（代码推导＋观测')
rowrep('A4', '算术次数 **TEST**（§4.2：',
       '中心：平面支**条件界** D₀≤2g(|a|+|b|)Λ³≤5.28g‖U‖Λ³ **PROOF**（Q157-A00 §2，Q087 弦插值及顶点分母前提），plane-middle **Λ≤1000**（Λ²≤216×4630=1,000,080<1001²，Λ 为整数；C3 勘误，Opus 写回正式件）；算术次数 **TEST**（§4.2：')
rowrep('A5', 'D 与包络 PROOF（Q075-A00 §2）；',
       'D 与包络 PROOF（Q075-A00 §2）；中心：平面支条件界 D₀≤2g(|a|+|b|)Λ³ **限 Q075／Q087 合法入口包络**（Q157-A00 §2），分支覆盖另按原 GAP 追踪；')

# ---------------- sec 0 / 4.7 / 5 / 6 ----------------
rep('- **v1.2 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**（与 v1.1 相同；',
    '- **v1.3 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**（与 v1.2 相同，Q151-A00 §(a) 所接受的计数；无一条裁定改行状态）。'
    '分项：CL6 F5-INT 中心 D₀≤5V＋0<t<1 PROOF（限 chain6_v7 入口）；CL7 非平面几何 D₀≤24g‖U‖²≤120V·max(V,25) PROOF；平面支条件界 PROOF（plane-middle Λ≤1000；plane-low 限包络）；finite D₀≤876g PROOF（绑 finite.json）；C45 现行链可达性关闭（Q151）。'
    '**M2 阻塞划分（§7）：阻塞 26 行（TEST 21、OPEN 2、GAP 3）；非阻塞 15 行＝已签 PROOF 9＋C45 现行路径外 6（7.13a／7.13c／7.13d 为 Q157 §3 所移的独立 C45 读者 OPEN；7.13／7.13b／7.13e 为 Hesper 按 Q151 §(b) 归类，待 A00 确认）。**\n'
    '- v1.2 原结论：**v1.2 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**（与 v1.1 相同；')
rep('6.5–6.7、7.7–7.10 的中心 D₀ 记「待替代分母界」。',
    '6.5–6.7、7.7–7.10 的中心 D₀ 在 v1.2 记「待替代分母界」（v1.3 已按 Q157 替换，见本节末 v1.3 段）。')
rep('**pairs 模块被加载（模块体执行、定义 int_kernel），int_kernel 从未执行。**\n',
    '**pairs 模块被加载（模块体执行、定义 int_kernel），int_kernel 从未执行。**\n\n'
    '**v1.3 段（Q151／Q157 裁定）**：(1) C45 可达性：Q151-A00 §(b) 关闭现行冻结 CL6／CL7 对 pairs.py L18 int_kernel 的可达性追查，登记「仅加载，现行入口无执行路径」；独立调用 sub.check／sub_lattice 的算法、增幅与成本按 C45 专项 OPEN，移出 M2 阻塞。'
    '(2) CL6：Q157-A00 §1 签 Q152-v2 的 D₀≤5V 与 0<t<1 为 PROOF，限 chain6_v7 规范化后的 F5-INT 入口及实际尺度恢复；本节 14,228 次实测（最大 D₀/V＝5，等号可达）为 TEST。'
    '(3) CL7：Q157-A00 §2 签非平面几何支 D₀≤24g‖U‖²≤120V·max(V,25)（PROOF）；平面支条件界 D₀≤2g(|a|+|b|)Λ³≤5.28g‖U‖Λ³（plane-middle Λ≤1000 按整数勘误；plane-low 限 Q075／Q087 包络）；finite D₀≤876g 绑 finite.json `%s`（PROOF）。本节观测最大 D₀/V＝40,940 只作样本统计（Q151 §(c)），与 120·max(V,25) 不矛盾。'
    'Q149 的 lrc_time 条件界保留其原入口；Q154 的 17,540 条重放只作 TEST。\n' % FIN)
rep('## 5 · 阻塞项（按 Q116-A00 §4 的推进顺序）\n',
    '## 5 · 阻塞项（按 Q116-A00 §4 的推进顺序）\n\n'
    '0. **v1.3**：M2 阻塞／非阻塞逐行划分见 §7；中心分母（原第 4 项「须替代分母界」）已由 Q157 关闭；C45（原第 2 项）现行链可达性已由 Q151 关闭，7.13a／7.13c／7.13d 为独立 C45 读者 OPEN、非 M2 阻塞。以下 v1.2 各项保留作推进记录。\n')
rep('v1.2 对 v1.1（PROOF 9、TEST 24、OPEN 5、GAP 3）：',
    'v1.3 对 v1.2（PROOF 9、TEST 24、OPEN 5、GAP 3）：行状态无变化（Q151／Q157 只签分项界并移阻塞清单）；新增 §7 阻塞划分：阻塞 26、非阻塞 15。v1.2 原注：v1.2 对 v1.1（PROOF 9、TEST 24、OPEN 5、GAP 3）：')

# ---------------- sec 7 : blocking split ----------------
STATE = {}
for l in src.split('\n'):
    m = re.match(r'^\| (6\.\d+[abc]?|7\.\d+[a-e]?|A\d|L) \| ', l)
    if not m: continue
    rid = m.group(1); st, _ = cells(l)
    # row state = weakest word in the status cell, using the section tallies of v1.2 (verified below)
    STATE[rid] = st
ROWS = list(STATE)
assert len(ROWS) == 41, len(ROWS)
ROW_STATE = {  # unchanged from v1.2 (sec 6 tallies); listed explicitly, checked against sec 6 below
 '6.0a':'TEST','6.0b':'TEST','6.0c':'OPEN','6.1':'PROOF','6.2':'TEST','6.3':'PROOF','6.4':'TEST','6.5':'TEST','6.6':'TEST','6.7':'TEST','6.8':'PROOF','6.9':'TEST','6.10':'PROOF',
 '7.0a':'TEST','7.0b':'TEST','7.0c':'OPEN','7.1':'TEST','7.2':'TEST','7.3':'TEST','7.4':'PROOF','7.5':'TEST','7.6':'TEST','7.7':'TEST','7.8':'TEST','7.9':'TEST','7.10':'TEST','7.11':'PROOF','7.12':'TEST',
 '7.13':'TEST','7.13a':'OPEN','7.13b':'TEST','7.13c':'OPEN','7.13d':'OPEN','7.13e':'TEST','7.14':'PROOF',
 'A1':'PROOF','A2':'PROOF','A3':'TEST','A4':'GAP','A5':'GAP','L':'GAP'}
assert set(ROW_STATE) == set(ROWS)
def seg(r): return 'N=6' if r.startswith('6.') else ('N=7' if r.startswith('7.') else '共用')
for s, want in (('N=6', (4, 8, 1, 0)), ('N=7', (3, 15, 4, 0)), ('共用', (2, 1, 0, 3))):
    got = tuple(sum(1 for r in ROWS if seg(r) == s and ROW_STATE[r] == w) for w in ('PROOF', 'TEST', 'OPEN', 'GAP'))
    assert got == want, (s, got, want)
NONBLOCK_C45 = {'7.13a': 'Q157-A00 §3 明列', '7.13c': 'Q157-A00 §3 明列', '7.13d': 'Q157-A00 §3 明列',
                '7.13': 'Hesper 按 Q151-A00 §(b) 归类（待 A00 确认）', '7.13b': 'Hesper 按 Q151-A00 §(b) 归类（待 A00 确认）',
                '7.13e': 'Hesper 按 Q151-A00 §(b) 归类（待 A00 确认）'}
MISS = {
 '6.0a': ('验收', 'A00 验收盒登记（覆盖论证已写）'), '6.0b': ('验收', '同 6.0a'),
 '6.0c': ('证明＋绑定', '总位成本（条件位成本模型＋按入口固定 m、B、R 实例化 Q139 闭式）；Decimal 护栏改纯整数包络；可变 R 多项式界（N=6,7 固定行数下须 GPT 定口径）'),
 '6.2': ('证明', 'chain6_v7 全域实现正确性（冻结域→固定单删→辅助参数→两种秩二出口的前提传递，绑代码及总返回）'),
 '6.4': ('验收', 'A00 签 V1（v5 轮数）与 F5-INT 适配；中心已 PROOF'),
 '6.5': ('证明＋验收', '总位成本（Q144／Q149／Q157 分项合成）；Z1、K1 由 TEST 升签'),
 '6.6': ('证明＋验收', '同 6.5；LG1 升签'),
 '6.7': ('绑定＋证明', 'C1「逐行等价＋回归」认可为绑定（或改直调冻结段）；总位成本'),
 '6.9': ('随动', '随 A1–A5（A3–A5 关闭后 A00 复签）'),
 '7.0a': ('验收', 'A00 验收盒登记'), '7.0b': ('验收', '同 7.0a'),
 '7.0c': ('证明＋绑定＋验收', '同 6.0c（CL7 m≤6、提升高度 24 TEST→证明）；A00 验收 dispatch7'),
 '7.1': ('验收', 'A00 验收 E0Violation 处理器'),
 '7.2': ('验收＋覆盖', 'A00 验收处理器；dim 4 自然覆盖 0（侧记 GAP：自然见证或 GPT 改口径）'),
 '7.3': ('验收＋覆盖', '同 7.2（dim 5）'),
 '7.5': ('随动', '随 A1–A5；中心按支 PROOF（平面支为条件界）'), '7.6': ('随动', '同 7.5'),
 '7.7': ('证明＋验收', '总位成本；Z1 升签'), '7.8': ('证明＋验收', '同 7.7'), '7.9': ('证明＋验收', '同 7.7；LG1 升签'),
 '7.10': ('验收＋证明', 'Q111 实现 TEST 升签；总位成本'),
 '7.12': ('绑定＋验收', 'v3 源码绑定／表表示／读出次序 TEST 待验收；A00 接入验收（具名覆盖缺口不阻塞）'),
 'A3': ('验收＋覆盖', 'A00 验收格点三数；L146 可达见证或不可达证明'),
 'A4': ('证明＋覆盖', 'Fraction 位成本显式界；自然 rule 命中 0（GAP：自然见证／不可达证明／GPT 改口径）'),
 'A5': ('证明＋覆盖', '同 A4；长 plane-low GAP；中心界只在 Q075／Q087 包络内'),
 'L': ('工程＋覆盖', '加载器内省完备性 GAP（列举并封闭内省路径，或 GPT 认可限域工程验收）'),
}
lines = ['## 7 · M2 阻塞／非阻塞划分（v1.3 新增）', '',
         '口径：「M2 阻塞」＝ N=6 与 N=7 现行全链（CL6 chain6_v7、CL7 cl7chain_v4＋dispatch7）免扫描签署前必须由 A00 签为 PROOF（或由 A00 改口径移出）的行；'
         '已签 PROOF 的行不阻塞；C45 读者在现行链无执行路径（Q151-A00 §(b)），其行不阻塞。状态列与 §2–§4 同（行状态未改）。', '',
         '| ID | 段 | 行状态 | M2 | 依据／缺口类别 | 剩余（摘要） |', '|---|---|---|---|---|---|']
cnt = {}
for r in ROWS:
    s = ROW_STATE[r]
    if s == 'PROOF': b, why, rest = '非阻塞', '已签', '—'
    elif r in NONBLOCK_C45: b, why, rest = '**非阻塞**', 'C45 现行路径外：' + NONBLOCK_C45[r], '独立 C45 读者项' + ('（OPEN）' if s == 'OPEN' else '（TEST）')
    else: b = '**阻塞**'; why, rest = MISS[r]
    cnt[(b.strip('*'), s)] = cnt.get((b.strip('*'), s), 0) + 1
    lines.append('| %s | %s | %s | %s | %s | %s |' % (r, seg(r), s, b, why, rest))
nb = sum(v for (b, s), v in cnt.items() if b == '阻塞'); nn = sum(v for (b, s), v in cnt.items() if b == '非阻塞')
def c(b, s): return cnt.get((b, s), 0)
lines += ['', '| | PROOF | TEST | OPEN | GAP | 合计 |', '|---|---|---|---|---|---|',
          '| M2 阻塞 | %d | %d | %d | %d | **%d** |' % (c('阻塞', 'PROOF'), c('阻塞', 'TEST'), c('阻塞', 'OPEN'), c('阻塞', 'GAP'), nb),
          '| 非阻塞 | %d | %d | %d | %d | **%d** |' % (c('非阻塞', 'PROOF'), c('非阻塞', 'TEST'), c('非阻塞', 'OPEN'), c('非阻塞', 'GAP'), nn),
          '| 合计 | 9 | 24 | 5 | 3 | 41 |', '']
assert nb + nn == 41 and (nb, nn) == (26, 15), (nb, nn)
SEC7 = '\n'.join(lines) + '\n'
rep('\n终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账', '\n' + SEC7 + '\n终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账')

assert 'v1.2 原结论' in src and '待绑定／待替代分母界**' not in src
open(DST, 'w', encoding='utf-8').write(src)
print('replacements', len(R), '| v1.2', V12, '| v1.3', hashlib.sha256(src.encode()).hexdigest(), '| blocking', nb, 'nonblocking', nn, dict(cnt))

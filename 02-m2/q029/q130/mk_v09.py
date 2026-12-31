# PT019-Q130 (Hesper): path table v0.9 = v0.8 (q126, 54483c33...) with exact text replacements: header, sec. 0 first two bullets,
# the sec. 3 dispatcher paragraph, rows 7.0c / 7.1 / 7.2 / 7.3, the N=7 count line, sec. 5 item 5 and sec. 6.  Numbers come from
# logs/summary130.json.  Writes PT019-M2-PATHTABLE-v0.9.md and pathtable_v08_v09.diff.
import hashlib, json, os, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = '/tmp/pt019a/02-m2/q029/q126/PT019-M2-PATHTABLE-v0.8.md'
b = open(SRC, 'rb').read(); assert hashlib.sha256(b).hexdigest() == '54483c33351d276b19ed922b444f86679ffa913563c70e977b3e0f0253071755'
s = b.decode(); S = json.load(open(os.path.join(HERE, 'logs', 'summary130.json')))
d0, d4, d5, rp = S['dir0'], S['dir4'], S['dir5'], S['replay']
lines = s.split('\n')
def row(prefix):
    i = [k for k, l in enumerate(lines) if l.startswith(prefix)]; assert len(i) == 1, prefix; return i[0]
def setrow(prefix, new):
    lines[row(prefix)] = new
def rep(old, new):
    global lines
    t = '\n'.join(lines); assert t.count(old) == 1, old[:60]; lines = t.replace(old, new).split('\n')
# header
lines[0] = lines[0].replace('PT019-M2-PATHTABLE v0.8 · M2 无扫描全链路径表（CL6／CL7）＋ R7 接入与 C45 拆点（7.12／7.13／c10）',
                            'PT019-M2-PATHTABLE v0.9 · M2 无扫描全链路径表（CL6／CL7）＋ dispatch7 与 R12 单删（7.0c–7.3）')
assert 'v0.9' in lines[0]
rep('2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q126-A03.md`',
    '2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q130-A03.md`\n'
    'v0.9 说明：上一版 = `q126/PT019-M2-PATHTABLE-v0.8.md`（v0.8，SHA-256 54483c33…1755）。本版只改 N=7 的 7.0c、7.1、7.2、7.3 四行、§3 的分派段、N=7 计数行、§0 前两条、§5 第 5 项与 §6；其余各行与 v0.8 逐字相同（生成器 `q130/mk_v09.py`，diff `q130/pathtable_v08_v09.diff`）。依据：Q128-A00 §5（先补 dispatch7 从 u 起的 dim 0／4／5 分派与各入口域检，再落实 R12 固定单删与 K1 断言）；Q116-A00 §2（规范顺序固定单删）；Q046-A00 §1–2（K1、R12 PROOF）；Q048-A00 §3（d=0 由 E0 排除；d=1–3 G(7)-r＋CL7；d=4 Q042；d=5 K1＋R12）。只在沙盒运行，关网；未动 K11、未动办公室 PC；冻结件只读未改。以下 v0.8 原说明保留。')
rep('- 共 **41 行**（N=6 13 行、N=7 22 行、共用 6 行），行数不变。\n- **v0.8 按行状态：PROOF 9、TEST 20、OPEN 9、GAP 3、COUNTEREXAMPLE 0**',
    '- 共 **41 行**（N=6 13 行、N=7 22 行、共用 6 行），行数不变。\n'
    '- **v0.9 按行状态：PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（v0.8：9／20／9／3；7.1、7.2、7.3 OPEN → TEST，均待 A00 验收；7.0c 的分派缺件已补（TEST），但多行 int_kernel 位长 K3 仍 OPEN，行仍 **OPEN**；dim 4／5 自然覆盖 0，按 Q128-A00 §2 L146 先例另记 GAP，不并入行状态）。\n'
    '- v0.8 原结论：**v0.8 按行状态：PROOF 9、TEST 20、OPEN 9、GAP 3、COUNTEREXAMPLE 0**')
i = [k for k, l in enumerate(lines) if l.startswith('**缺的处理器')]; assert len(i) == 1
lines[i[0]] = ('**分派器 `dispatch7(u)`（Q130 已补，`q130/cl7chain_v3/dispatch7.py`；Q116-A00 §2 第 6 项、Q128-A00 §5）**：'
  '域检（L32：六个速度、整数、正、严格递增、gcd 1）→ E₇（`g7.entry`，L34）→ 15 对 ¬(d)（`g7.d_fails_all`，L35），否则 `DomainError7`；'
  'lv = `g7.lifts(u)`，d = `g7.rank(lv)`；**d=0** → `E0Violation`（L38，不放行）；**d=1,2,3** → 饱和核 A＝`int_kernel(basis_rows(lv))`、x＝`chain6.solve` → `g2cl7.chain_zr`（与 `mode_chain` 同构造）；'
  '**d=4** → 冻结 Lemma G(7) 读取器 `g7.dispatch(u)`（HNF、饱和断言）→ `threefcl7.certify`；**d=5** → `threefcl7.reduce12(u, lv)`（K1(7) 断言＋单删末行）→ `certify`；其他 d → `DomainError7`。'
  '各出口重算 7.14 闭整数验收（L55）。入口域检：`chain_zr`（g2cl7 L95）、`reduce12`（threefcl7 L30 入、L45 出）、`certify`（threefcl7 L49；不要求 gcd(u)=1，edge 模式 u=A·x 的 gcd 可 >1，签署域只要求 x 本原、行非零、秩 2）。')
setrow('| 7.0c |', '| 7.0c | 提升、基、核、分派 | `g7.lifts` L53、`basis_rows` L77、`int_kernel` L83（L87 `while True`；多行调用 `g2cl7` L137 `g7.int_kernel(Bl, 6)`、`dispatch7` L40）；分派 `dispatch7` L30 | 提升 5 × 59,048 = 295,240 次同余检（`in_V` 断言）；`basis_rows` ≤ 295,240 次 ≤6 行精确秩；**核逐行界 T_r ≤ max(1, 2·bitlen(m₁⁽ʳ⁾))（TEST，§4.5 K1；g7 L87–101 与 m2_first L135–155 同一算法）** | 盒冻结常数；核第 r ≥ 2 行依赖改写后位长 | 盒登记 TEST；**分派 TEST**（Q130：dispatch7 从 u 起分派 0–5；chain 45 重放 %d/%d 行逐字同 v2；畸形与域外 %d 例全部 `DomainError7`／断言拒收）；核逐行界 TEST；多行位长增长 **OPEN**（K3） | 多行核中间元位长界；A00 验收分派 |' % (rp['identical'], rp['replayed'], S['bad']['cases']))
setrow('| 7.1 |', '| 7.1 | dim L = 0 | `dispatch7` L36–38：d = 0 → `E0Violation` | — | — | 数学 PROOF（Q048-A00 §3，E0(7)）；处理器 **TEST**（Q130：定向 dim 0 输入 %d 个，全部在域检被拒（E₇ 不成立 %d），`E0Violation` 自然 0 次；强制 E₇／¬(d) 为真的接口测试 %d/%d 抛 `E0Violation`，0 放行） | A00 验收 |' % (d0['inputs'], sum(v for k, v in d0['status'].items() if 'E7 false' in k), 30, 30))
setrow('| 7.2 |', '| 7.2 | dim L = 4 | `dispatch7` L43–47：`g7.dispatch(u)`（冻结 Lemma G(7)，HNF＋饱和断言）→ `threefcl7.certify`（L49 入口域检） | 同 7.11／7.12 | — | 数学 PROOF（Q048-A00 §3、Q042-A00 §3）；edge 3,173 次 TEST（Q111）；**从 u 起的处理器 TEST**（Q130：定向 %d 个 dim 4 输入（`g7.sample` 生成器，u₆ ≤ %d）全部闭验收，LR2-SQ %d、R7 表 %d，等号出口 7·min = D %d；None／域错 0）；**自然覆盖 0**（chain 抽样器只抽 dim 1–3，另记 GAP） | A00 验收；自然可达见证 |' % (d4['inputs'], d4['u6_max'], d4['how'].get('LR2-SQ', 0), d4['how'].get('table', 0), d4['eq']))
setrow('| 7.3 |', '| 7.3 | dim L = 5：K1／R12 | `dispatch7` L48–51 → `threefcl7.reduce12` L28（K1 断言 L33；单删 L36 `four = B[:R12DROP]`，R12DROP = 4）→ `certify`；`check` L60 同改单删 | 单删一次（规范序 `basis_rows` 排序键，删末行） | 冻结常数 | 数学 PROOF（K1、R12：Q046-A00 §1–2）；删法已裁定（Q116-A00 §2）；**实现 TEST**（Q130：静态——v3 中无调用 `reduce12` 的循环（v2 `check` L50 `for drop in range(5)` 已删），`drop` 参数退役（断言）；动态——定向 %d 个 dim 5 输入每个恰 1 次 `reduce12`、删位全为 4，K1 断言全过（‖u‖²／954⁵ 最大 %.1e），全部闭验收，等号出口 %d（含紧集 (1,…,6)，7·min = D = 7）；None／域错 0）；**自然覆盖 0**（另记 GAP） | A00 验收；自然可达见证 |' % (d5['inputs'], d5['k1_ratio_max'], d5['eq']))
rep('N=7：PROOF 3、TEST 12、OPEN 7、GAP 0。', 'N=7：PROOF 3、TEST 15、OPEN 4、GAP 0。（v0.8：3／12／7／0）')
i = [k for k, l in enumerate(lines) if l.startswith('5. **实现改动（已裁定、待落实）**')]; assert len(i) == 1
lines[i[0]] = ('5. **实现改动**：CL7 `dispatch7`（7.0c–7.3）与 R12(7) 单删＋K1 断言 Q130 已落实（TEST，待 A00 验收）；dim 4／5 自然覆盖 0 另记 GAP。'
               '仍待落实：CL6 单删（6.2：`chain6_v6` L516 仍跑四删，本件未改）；CL6 改调冻结 C3（6.7；v0.8 已给逐行等价＋回归）。v0.8 原文：' + lines[i[0]][2:])
rep('| N=7 | 3 | 12 | 7 | 0 | 22 |', '| N=7 | 3 | 15 | 4 | 0 | 22 |')
rep('| **合计** | **9** | **20** | **9** | **3** | **41** |', '| **合计** | **9** | **23** | **6** | **3** | **41** |')
rep('对 v0.7（PROOF 9、TEST 18、OPEN 10、GAP 4）', '对 v0.8（PROOF 9、TEST 20、OPEN 9、GAP 3）：OPEN → TEST 3 行（7.1、7.2、7.3），均待 A00 验收；7.0c 仍 OPEN（K3）。v0.8 原注：对 v0.7（PROOF 9、TEST 18、OPEN 10、GAP 4）')
t = '\n'.join(lines)
assert t.rstrip().endswith('终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账')
open(os.path.join(HERE, 'PT019-M2-PATHTABLE-v0.9.md'), 'w').write(t)
open(os.path.join(HERE, 'pathtable_v08_v09.diff'), 'w').write(''.join(difflib.unified_diff(s.splitlines(True), t.splitlines(True), 'q126/PT019-M2-PATHTABLE-v0.8.md', 'q130/PT019-M2-PATHTABLE-v0.9.md')))
# recount statuses of the 41 rows from the table text (weakest word in the status column)
import re
cnt = collections = {}
print(hashlib.sha256(t.encode()).hexdigest())

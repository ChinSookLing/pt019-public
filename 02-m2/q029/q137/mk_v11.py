# PT019-Q137 (Hesper): path table v1.1 = v1.0 (q132, ec1c12bc...) with exact text replacements: title, header note, sec. 0
# count bullet, row 6.2 (CL6 R12 single deletion implemented in chain6_v7, OPEN -> TEST), a Q134-A00 note on row 7.12
# (W/I maths PROOF per Q134-A00 (a); v4 baseline TEST per (b); chain-46 obligation withdrawn), sec. 5 item 5, sec. 6 table/note.
# usage: python3 mk_v11.py V10PATH OUTDIR
import hashlib, sys, os, difflib
SRC, OUT = sys.argv[1], sys.argv[2]
b = open(SRC, 'rb').read(); s = b.decode(); H10 = hashlib.sha256(b).hexdigest()
lines = s.split('\n')
def row(prefix):
    i = [k for k, l in enumerate(lines) if l.startswith(prefix)]; assert len(i) == 1, prefix; return i[0]
def rep(old, new):
    global lines
    t = '\n'.join(lines); assert t.count(old) == 1, old[:60]; lines = t.replace(old, new).split('\n')
assert lines[0] == '# PT019-M2-PATHTABLE v1.0 · M2 无扫描全链路径表（CL6／CL7）＋ plane7 v3 族级提速与 chain 46 补跑（7.12）'
lines[0] = '# PT019-M2-PATHTABLE v1.1 · M2 无扫描全链路径表（CL6／CL7）＋ CL6 R12 固定单删（6.2）'
rep('2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q132-A03.md`\n',
    '2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q137-A03.md`\n'
    'v1.1 说明：上一版 = `q132/PT019-M2-PATHTABLE-v1.0.md`（v1.0，SHA-256 %s…%s）。本版只改 6.2 行（CL6 R12 四删改固定单删，chain6_v7）、7.12 行末加 Q134-A00 注、§0 计数条、§2 入口句、§5 第 5 项与 §6；其余各行与 v1.0 逐字相同（生成器 `q137/mk_v11.py`，diff `q137/pathtable_v10_v11.diff`）。依据：Q134-A00 §(a)(b)(d)(e)1；Q116-A00 §2（R12 按规范顺序固定单删）；Q051-A00 §1（K1、R12(6) PROOF）。只在沙盒运行，关网；未动 K11、未动办公室 PC；冻结件只读未改。以下 v1.0 原说明保留。\n' % (H10[:8], H10[-4:]))
rep('- **v1.0 按行状态：PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（',
    '- **v1.1 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**（v1.0：9／23／6／3；6.2 OPEN → TEST：chain6_v7 以规范序固定单删（删末行 drop = 3）取代四删环，Q109 七条命令重跑，非 dim 4 行逐字节同、dim 4 的 36 行按规则改写且 (路线, a, D) 同 v6 末删、全部闭验收；删位口径与 dim 4 的 LR2-SQ 出口见证待 A00，后者另记 GAP，不并入行状态）。\n'
    '- v1.0 原结论：**v1.0 按行状态：PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（')
rep('入口：u → `m2_first.entry` → `d_all_fail` → `lifts` → `chain6_v6.handle` L507 → 按 dim L 分派。',
    '入口：u → `m2_first.entry` → `d_all_fail` → `lifts` → `chain6_v6.handle` L507 → 按 dim L 分派。v1.1：dim L = 4 改由 `chain6_v7.handle` L517（q137，2a784d77…）处理，其余分支 v7 与 v6 逐行相同（只差行号平移，见 `q137/chain6_v7.diff`）；本表其余 CL6 行号仍指 v6。')
i = row('| 6.2 |')
lines[i] = ('| 6.2 | dim L = 4：K1／R12 | `chain6_v7.handle` L517–538（q137，2a784d77…）；K1 断言 L523；单删 L525 `three = Bl[:R12DROP]`，`R12DROP = 3`（L150）；v6 的 L516 `for drop in range(4)` 已删 '
  '| **单删一次**：规范序 = 冻结 `m2_first.basis_rows` L118–124（排序键 (max\\|h\\|, h) 的贪心独立前缀）；被删项 = 末行 Bl[3]（键严格最大，自然 36/36）；辅助族 = 余三行的饱和整数核，秩 2 '
  '| 冻结常数 '
  '| 数学 PROOF（Q051-A00 §1）；删法已裁定（Q116-A00 §2：规范顺序固定单删）；**实现 TEST**（Q137：静态——v7 中 R12 无循环、`drop` 变量退役，L525 断言余三行秩 3、L527 断言 A 秩 2 且 Ax = u；动态——Q109 七条命令同 argv 重跑，非 dim 4 输出逐字节同 v6，dim 4 自然 36 次（chain6／6b／6s 各 12）每次恰 1 次 R12、删位 3、辅助秩 2，(路线, a, D) 36/36 同 v6 末删且与 v6 四删各自见证相同，闭验收 36/36、等号 0；定向种子 137 另见卡）；删位口径：「删末行」= 规范序降序首条，若按升序首条（drop 0）则辅助族 36/36 不同（见证仍同），**待 A00 确认**；dim 4 自然与定向出口全部为 A49 table，**LR2-SQ 出口见证 0（GAP）** '
  '| A00 验收单删实现与删位口径；dim 4 LR2-SQ 出口见证（GAP） |')
i = row('| 7.12 |')
assert lines[i].endswith(' |')
cells = lines[i].split(' | ')
cells[5] = cells[5] + '；**Q134-A00 注**：引理 W／I 数学内容及候选／裁剪次数界 PROOF（Q134-A00 §(a)，限 N=7 秩二、闭安全条带族级预处理），v3 源码绑定、表表示与读出次序 TEST；chain 45／46×8 接受为 cl7chain_v4 的 TEST 基线（§(b)），chain 46 补跑义务撤下；8 族未比、seed 1301／1302 未重跑为具名覆盖缺口（§(c)）'
lines[i] = ' | '.join(cells)
rep('仍待落实：CL6 单删（6.2：`chain6_v6` L516 仍跑四删，本件未改）；',
    'CL6 单删 Q137 已落实（6.2 TEST：`chain6_v7` 删末行，待 A00 验收删位口径）。v1.0 原文：仍待落实：CL6 单删（6.2：`chain6_v6` L516 仍跑四删，本件未改）；')
rep('| N=6 | 4 | 7 | 2 | 0 | 13 |', '| N=6 | 4 | 8 | 1 | 0 | 13 |')
rep('| **合计** | **9** | **23** | **6** | **3** | **41** |', '| **合计** | **9** | **24** | **5** | **3** | **41** |')
rep('对 v0.9（PROOF 9、TEST 23、OPEN 6、GAP 3）：行状态无变化；',
    '对 v1.0（PROOF 9、TEST 23、OPEN 6、GAP 3）：OPEN → TEST 1 行（6.2，待 A00 验收）；dim 4 LR2-SQ 出口见证另记 GAP，不并入行状态。v1.0 原注：对 v0.9（PROOF 9、TEST 23、OPEN 6、GAP 3）：行状态无变化；')
t = '\n'.join(lines)
open(os.path.join(OUT, 'PT019-M2-PATHTABLE-v1.1.md'), 'w').write(t)
d = difflib.unified_diff(s.split('\n'), t.split('\n'), 'q132/PT019-M2-PATHTABLE-v1.0.md', 'q137/PT019-M2-PATHTABLE-v1.1.md', lineterm='')
open(os.path.join(OUT, 'pathtable_v10_v11.diff'), 'w').write('\n'.join(d) + '\n')
print(hashlib.sha256(t.encode()).hexdigest())

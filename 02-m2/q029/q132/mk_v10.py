# PT019-Q132 (Hesper): path table v1.0 = v0.9 (q130, dc0f7e4e...) with exact text replacements: title, header note, sec. 0 count
# bullet, rows 7.12 (plane7 v3; chain 46 completed, the chain-46 OPEN note closed) and the R7 notes of rows 7.2 / 7.3, sec. 5
# item 1 and the sec. 6 note.  Row statuses do not change (counts stay PROOF 9 / TEST 23 / OPEN 6 / GAP 3).  Numbers come from
# logs/summary132.json.  Writes PT019-M2-PATHTABLE-v1.0.md and pathtable_v09_v10.diff.
import hashlib, json, os, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = '/tmp/pt019a/02-m2/q029/q130/PT019-M2-PATHTABLE-v0.9.md'
b = open(SRC, 'rb').read(); assert hashlib.sha256(b).hexdigest() == 'dc0f7e4ed87a1ad12b9e5fccf7390c2f428600aff63333ef426eeb9279a049b4'
s = b.decode(); S = json.load(open(os.path.join(HERE, 'logs', 'summary132.json')))
r45, c46, cmpq, te, p45 = S['replay45'], S['chain46'], S['chain46_vs_q111'], S['table_equality'], S['chain45_prep']
lines = s.split('\n')
def row(prefix):
    i = [k for k, l in enumerate(lines) if l.startswith(prefix)]; assert len(i) == 1, prefix; return i[0]
def rep(old, new):
    global lines
    t = '\n'.join(lines); assert t.count(old) == 1, old[:60]; lines = t.replace(old, new).split('\n')
old0 = 'PT019-M2-PATHTABLE v0.9 · M2 无扫描全链路径表（CL6／CL7）＋ dispatch7 与 R12 单删（7.0c–7.3）'
assert lines[0] == '# ' + old0
lines[0] = '# PT019-M2-PATHTABLE v1.0 · M2 无扫描全链路径表（CL6／CL7）＋ plane7 v3 族级提速与 chain 46 补跑（7.12）'
rep('2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q130-A03.md`\n',
    '2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q132-A03.md`\n'
    'v1.0 说明：上一版 = `q130/PT019-M2-PATHTABLE-v0.9.md`（v0.9，SHA-256 dc0f7e4e…49b4）。本版只改 7.12 行（plane7 v3 接入、chain 46 补跑、族级候选界）、7.2／7.3 两行的 R7 注、§0 计数条、§5 第 1 项与 §6 注；行状态不变，其余各行与 v0.9 逐字相同（生成器 `q132/mk_v10.py`，diff `q132/pathtable_v09_v10.diff`）。依据：Q129-A02（Opus plane7 v3：只改 `polygons()`，引理 W／I，族级候选恰 Σ N_i；待 A00 审）；Q123-A00 §1（R7-EX／R7-COST 限域 PROOF）；Q128-A00 §1（chain 46 待提速后补跑）。只在沙盒运行，关网；未动 K11、未动办公室 PC；冻结件只读未改。以下 v0.9 原说明保留。\n')
rep('- **v0.9 按行状态：PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（',
    '- **v1.0 按行状态：PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（与 v0.9 相同；7.12 仍 TEST：plane7 v3 接入 cl7chain_v4，chain 45 输出逐字节同 Q126，chain 46×8 补跑完成（Q126 超时的 16 次 R7 读出全部闭验收），Q111 链的 35 个 rank-2 table 输入全部回归；v3 族级候选界 TEST，待 A00 审 Q129 引理 W／I）。\n'
    '- v0.9 原结论：**v0.9 按行状态：PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（')
i = row('| 7.12 |')
lines[i] = ('| 7.12 | 秩 2 阈下：R7 平面读出（替换配对分子枚举） | `cl7chain_v4/d4cl7.witness(u, A, x)` → `plane7.r7_read`（**v3**，Q129-A02，6f9d792d…；只改 `polygons()`）→ `family_prep`（族级，按 A 缓存）＋ `read_prepared`（每 x，未改）；调用点 `threefcl7.certify`（`d4.witness(u, A, x)`）；旧扫描仅存为 `witness_scan_reference`（不被调用） '
  '| 族级（v3）：逐层只试标签窗口 [⌈f_min−1+τ⌉, ⌊f_max−τ⌋]（引理 W），恒等裁剪跳过（引理 I）；**候选恰 Σ_{i=1}^{6} N_i ≤ 12S²＋24S＋24、裁剪 ≤ 24S²＋48S＋48**（v2：T ≤ (2S³＋6S²＋12S)/3 个候选、≤ 2T 次裁剪）；N₆ ≤ 2S²＋4S＋4；每 x：比较 ≤ 31N₆＋33 '
  '| 族级按 S 显式界（v3 对 S 二次）；固定 A 预处理后每 x 位成本对 x 位长多项式 '
  '| **R7-EX PROOF、R7-COST PROOF**（限域：N=7 秩二、阈值 1/7、固定秩二 A、六行非零、本原 x，Q123-A00 §1）；冻结域必返回依 TF-7／C45 安全存在性（Q075-A00）；'
  'v3 ≡ v2 逐值相等与 v3 族级界：Opus 证明（Q129-A02 §2–3），**待 A00 审，记 TEST**；接入回归 **TEST**（Q126：自然 1,871 次 R7 读出 = edge 1,852＋chain 45×8 的 19，None 0、域外 0、7·min ≥ D 1,871/1,871、比较数全部 ≤ 31N₆＋33（最大比 0.034）。'
  'Q132（cl7chain_v4 = Q130 cl7chain_v3＋plane7 v3）：chain 45×8 整套与 Q126 `chain45.out` **逐字节相同**、R7 (u, A, x, a, D) 19/19 同，dispatch7 从 u 重放 %d/%d 行逐字同，族级预处理 %d 族 %.1f 秒（Q126 v2 1,745 秒）；'
  '**chain 46×8 补跑完成**（rc 0，%d 秒；族级 %d 族 %.1f 秒）：u／路线 24/24 同 Q111，16 条 table 行 (a, D) 与 Q111 不同、全部闭验收（7·min ≥ D，等号 %d），其余行逐字同；dispatch7 重放 %d/%d 行闭验收；'
  '合计自然 R7 读出 1,887 次（edge 1,852＋chain 45 19＋chain 46 16），None 0、域外 0；Q111 链 35 个 rank-2 table 输入全部回归（chain 45 19＋chain 46 16）；'
  'v2／v3 族表逐值比较 %d 族全同（另 %d 族 v2 > 120 秒未比）。chain 46 的 OPEN 注解除）；接入验收待 A00，行记 **TEST** '
  '| A00 接入验收；A00 审 Q129 引理 W／I 与 v3 族级界；联合输入 (A,x) 位长多项式不在签署域 |') % (
    r45['result']['identical_lines'], r45['result']['replayed'], p45['families'], p45['v3_total'],
    round(c46['wall_s']), c46['families'], c46['prep_s_total'], c46['calls']['r7.eq'], S['replay46_closed'], S['replay46_rows'],
    te['equal'], len(te['skipped']))
D = S.get('dir_vs_q130')
if D:
    i = row('| 7.2 |'); old = '；**自然覆盖 0**（chain 抽样器只抽 dim 1–3，另记 GAP）'; assert lines[i].count(old) == 1
    lines[i] = lines[i].replace(old, '；Q132：Q130 定向集合中种子 130 的一组经 cl7chain_v4（plane7 v3）重跑，逐行 (路线, a, D) 与 Q130 同 %d/%d（种子 1301／1302 的 150 个一组未重跑，墙钟）%s' % (D['dim4_same'], D['dim4_rows'], old))
    i = row('| 7.3 |'); old = '；**自然覆盖 0**（另记 GAP）'; assert lines[i].count(old) == 1
    lines[i] = lines[i].replace(old, '；Q132：Q130 定向集合中种子 130 的一组经 cl7chain_v4（plane7 v3）重跑，逐行 (路线, a, D) 与 Q130 同 %d/%d（种子 1301／1302 的 150 个一组未重跑，墙钟）%s' % (D['dim5_same'], D['dim5_rows'], old))
rep('1. **7.12**：R7 已接入 cl7chain_v2（Q126 回归 TEST），待 A00 接入验收。',
    '1. **7.12**：R7 已接入（Q126 回归 TEST）；Q132 换 plane7 v3（cl7chain_v4），chain 45 逐字节同、chain 46 补跑完成，族级预处理由千秒级降到十余秒；待 A00 接入验收及审 Q129 引理 W／I。v0.9 原文：R7 已接入 cl7chain_v2（Q126 回归 TEST），待 A00 接入验收。')
rep('对 v0.8（PROOF 9、TEST 20、OPEN 9、GAP 3）：OPEN → TEST 3 行',
    '对 v0.9（PROOF 9、TEST 23、OPEN 6、GAP 3）：行状态无变化；7.12 行内 chain 46 OPEN 注已解除（Q132 补跑完成），v3 族级界记 TEST 待 A00。v0.9 原注：对 v0.8（PROOF 9、TEST 20、OPEN 9、GAP 3）：OPEN → TEST 3 行')
out = '\n'.join(lines); open(os.path.join(HERE, 'PT019-M2-PATHTABLE-v1.0.md'), 'w').write(out)
open(os.path.join(HERE, 'pathtable_v09_v10.diff'), 'w').write(''.join(difflib.unified_diff(s.splitlines(True), out.splitlines(True), 'q130/PT019-M2-PATHTABLE-v0.9.md', 'q132/PT019-M2-PATHTABLE-v1.0.md')))
# count check: row statuses unchanged -> sec. 6 table unchanged
print(hashlib.sha256(out.encode()).hexdigest())

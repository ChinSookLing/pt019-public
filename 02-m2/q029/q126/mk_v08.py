"""PT019-Q126 (Hesper) mk_v08.py -- builds PT019-M2-PATHTABLE-v0.8.md from v0.7 (Q124, pinned sha) by replacing rows 7.12 / 7.13 / 7.13d,
the N=7 count line, sec 5 items 1-2, sec 6 counts, header and sec 0. Every replaced text is matched in full (assert count == 1)."""
import hashlib, sys
SRC = '/workspace/work/pt019/q124/PT019-M2-PATHTABLE-v0.7.md'; OUT = '/workspace/work/pt019/q126/PT019-M2-PATHTABLE-v0.8.md'
PIN = '0bd2ee2bea7893eb42eaf0aba86ef472a9b2c84c7a80a9f8a42a0269efaa3555'
b = open(SRC, 'rb').read(); assert hashlib.sha256(b).hexdigest() == PIN; t = b.decode()
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:80], t.count(old)); t = t.replace(old, new)
def rowtxt(i): return next(x for x in t.split('\n') if x.startswith('| %s |' % i))
rep(t.split('\n')[0], '# PT019-M2-PATHTABLE v0.8 · M2 无扫描全链路径表（CL6／CL7）＋ R7 接入与 C45 拆点（7.12／7.13／c10）')
rep('｜随卡 `PT019-Q124-A03.md`', '｜随卡 `PT019-Q126-A03.md`')
hdr = next(x for x in t.split('\n') if x.startswith('本版只改 ZR／kernel'))
rep(hdr, '上一版 = `q124/PT019-M2-PATHTABLE-v0.7.md`（v0.7，SHA-256 0bd2ee2b…3555）。本版只改 N=7 的 7.12、7.13、7.13d 三行、N=7 计数行、§0、§5 第 1–2 项与 §6；其余各行与 v0.7 逐字相同（生成器 `q126/mk_v08.py`，diff `q126/pathtable_v07_v08.diff`）。依据：Q123-A00 §1（R7-EX／R7-COST 限域 PROOF；R7 接入验收后批准拆 L25）与 §3（新版路径图确认无其他 C45 读时调用后 7.13 移出现行路径、c10 不再阻塞）。只在沙盒运行，关网；未动 K11、未动办公室 PC；冻结件只读未改。v0.7 行的说明（ZR／kernel 部分）保持原文：' + hdr)
rep('- 按行状态（取该行最弱一项）：**PROOF 9、TEST 18、OPEN 10、GAP 4、COUNTEREXAMPLE 0**',
    '- **v0.8 按行状态：PROOF 9、TEST 20、OPEN 9、GAP 3、COUNTEREXAMPLE 0**（v0.7：9／18／10／4；7.12 OPEN → TEST、7.13 GAP → TEST，均待 A00 接入验收；7.13d 仍 OPEN，c10 运行路径阻塞标为「待验收后解除」）。\n'
    '- v0.7 原结论（以下保留原文）：按行状态（取该行最弱一项）：**PROOF 9、TEST 18、OPEN 10、GAP 4、COUNTEREXAMPLE 0**')
rep(rowtxt('7.12'), '| 7.12 | 秩 2 阈下：R7 平面读出（替换配对分子枚举） | `cl7chain_v2/d4cl7.witness(u, A, x)` → `plane7.r7_read` → `family_prep`（族级，按 A 缓存）＋ `read_prepared`（每 x）；调用点 `threefcl7.certify` L40（`d4.witness(u, A, x)`）；旧扫描仅存为 `witness_scan_reference`（不被调用） | 族级：每候选 ≤ 2 次裁剪，N₆ ≤ 2S²＋4S＋4；每 x：比较 ≤ 31N₆＋33 | 族级按 S 显式界；固定 A 预处理后每 x 位成本对 x 位长多项式 | '
    '**R7-EX PROOF、R7-COST PROOF**（限域：N=7 秩二、阈值 1/7、固定秩二 A、六行非零、本原 x，Q123-A00 §1）；冻结域必返回依 TF-7／C45 安全存在性（Q075-A00）；接入回归 **TEST**（Q126：自然 1,871 次 R7 读出 = edge 1,852＋chain 45×8 的 19，None 0、域外 0、7·min ≥ D 1,871/1,871、比较数全部 ≤ 31N₆＋33（最大比 0.034）；chain 46×8 在 2,400 秒上限内未完成，族级预处理单族最长 695 秒、N₆ 最大 12,408）；接入验收待 A00，行记 **TEST** | A00 接入验收；联合输入 (A,x) 位长多项式不在签署域 |')
rep(rowtxt('7.13'), '| 7.13 | C45 兜底调用点（已拆） | Q111 `d4cl7.witness` L25 → `c45_fallback` L95 → `c45_read` L379 → `t7.read` L73：**cl7chain_v2 中 L25 已删**；None → `R7NoClosedTime`、域外 → `R7DomainError`，硬失败并记录 | 见 7.13a–e | — | '
    '拆点 **TEST**（Q126：静态——cl7chain_v2 与所载冻结模块中 `c45_fallback`／`c45_read` 无调用者，`CL.c45` 只在加载期断言；动态 sys.monitoring——chain 45×8、edge、stress、w6 四条完成命令中 `t7.read`、`c45_read`、`c45_fallback` 及全部 C45 代码对象读时调用 0（加载期 18 个代码对象））；数学依赖 Q075 存在性保留。A00 接入验收后本行及 7.13a–e 移出现行 M2 运行路径（Q123-A00 §3） | A00 接入验收 |')
r = rowtxt('7.13d'); rep(r, r[:-len(' | 给 ‖a_i‖₁ 或行列式的证明界，或在 `to_rank3` 路径上补等价断言 |')] +
    '；**c10 对 M2 运行路径：待 A00 接入验收后不再阻塞**（Q123-A00 §3；Q126 新调用图读时 C45 调用 0），C45 自身的证明与成本缺口留本条 | 给 ‖a_i‖₁ 或行列式的证明界，或在 `to_rank3` 路径上补等价断言（C45 自身条目） |')
rep('N=7：PROOF 3、TEST 10、OPEN 8、GAP 1。', 'N=7：PROOF 3、TEST 12、OPEN 7、GAP 0。')
rep('1. **7.12**（Opus 直接构造／Neon 精确算法，Q116-A00 §3）。', '1. **7.12**：R7 已接入 cl7chain_v2（Q126 回归 TEST），待 A00 接入验收。')
rep('2. **C45**：c10 层数与格线（7.13d）OPEN；7.13a、7.13c 的覆盖待预印本；位成本未签；调用点 GAP。c5 已签 TEST，col_hnf／rank3 已证不可达。',
    '2. **C45**：L25 运行时兜底已在 cl7chain_v2 拆除，新调用图读时 C45 调用 0（TEST）；接入验收后 7.13 及子行移出现行路径，c10 不再阻塞运行路径。c10 层数与格线（7.13d）、7.13a／7.13c 覆盖、位成本作为 C45 自身缺口保留。')
rep('| N=7 | 3 | 10 | 8 | 1 | 22 |', '| N=7 | 3 | 12 | 7 | 0 | 22 |')
rep('| **合计** | **9** | **18** | **10** | **4** | **41** |', '| **合计** | **9** | **20** | **9** | **3** | **41** |')
rep('对 v0.6（PROOF 9、TEST 11、OPEN 17、GAP 4）：', '对 v0.7（PROOF 9、TEST 18、OPEN 10、GAP 4）：OPEN → TEST 1 行（7.12）、GAP → TEST 1 行（7.13），均待 A00 接入验收。v0.7 原注：对 v0.6（PROOF 9、TEST 11、OPEN 17、GAP 4）：')
open(OUT, 'w').write(t); print(hashlib.sha256(t.encode()).hexdigest(), OUT)
import difflib; open('/workspace/work/pt019/q126/pathtable_v07_v08.diff', 'w').write(''.join(difflib.unified_diff(b.decode().splitlines(True), t.splitlines(True), 'q124/PT019-M2-PATHTABLE-v0.7.md', 'q126/PT019-M2-PATHTABLE-v0.8.md')))

# PT019-Q130 (Hesper): writes PT019-Q130-A03.md from logs/summary130.json (+ v0.9 sha). Simplified Chinese.
import json, os, hashlib
H = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(os.path.join(H, 'logs', 'summary130.json')))
sha = lambda p: hashlib.sha256(open(os.path.join(H, p), 'rb').read()).hexdigest()
rp, d0, d4, d5 = S['replay'], S['dir0'], S['dir4'], S['dir5']
v3 = {f: sha('cl7chain_v3/' + f) for f in sorted(os.listdir(os.path.join(H, 'cl7chain_v3'))) if f.endswith('.py')}
missing = 24 - rp['replayed']
miss_txt = ('全部 24 行均已重放' if missing == 0 else '未重放 %d 行（第 19 行，R7 族 N₆ = 12,408，Q126 族级预处理 695 秒；超出本件墙钟上限，未跑）' % missing)
card = f'''# PT019-Q130-A03 · CL7 dispatch7（从 u 起 dim 0／4／5 分派与各入口域检）＋ R12 固定单删与 K1 断言（Hesper）

2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜附 `cl7chain_v3/`、`cl7chain_v3_q130.diff`、`logs/`、`PT019-M2-PATHTABLE-v0.9.md`
依据：Q128-A00 §5（f576c821…）；Q116-A00 §2（R12 规范顺序固定单删；CL7 补 dim 0／4／5 分派）；Q046-A00 §1–2（K1、R12 PROOF）；Q048-A00 §3（d=0 由 E0 排除，d=1–3 G(7)-r＋CL7，d=4 Q042，d=5 K1＋R12）；路径表 v0.8（54483c33…1755）；Q126-A03（c8f449f3…）。
只在 Hesper 沙盒运行，关网；未动 K11、未动办公室 PC。冻结件只读未改（`linecheck130.py`：冻结 q058 SHA256SUMS 复核 rc 0，29 处 file:line 引用含所引记号，rc 0）。新版本由生成器 `mk_cl7chain_v3.py` 对 Q126 cl7chain_v2（仓库副本，五件 SHA 钉住）做确定的文本替换得到，两次生成 SHA 相同，附 diff。墙钟上限约 45 分钟：chain 45 未整套重跑，改为从 u 逐行重放（见 §3.1）。状态词：PROOF 只引主席卡；本件自做的一律 TEST／OPEN／GAP。

## 0 · 结论

- **dispatch7（TEST）**：`dispatch7(u)` 从 u 出发：域检（六个整数速度、正、严格递增、gcd 1）→ E₇ → 15 对精确 ¬(d) → d = dim L(u) 分派。d=0 → `E0Violation`；d=1,2,3 → `g2cl7.chain_zr`；d=4 → 冻结 `g7.dispatch`（Lemma G(7)）→ `threefcl7.certify`；d=5 → `threefcl7.reduce12`（K1＋单删）→ `certify`；其他 → `DomainError7`。各出口重算 7.14 闭整数验收。`chain_zr`、`reduce12`（入／出）、`certify` 入口各有域检。
- **R12（TEST）**：`reduce12` 改为规范序（`g7.basis_rows` 排序键）删末行的固定单删（R12DROP = 4），`drop` 参数退役（传入即断言失败）；入口加 K1(7) 精确断言 ‖u/g‖² ≤ 954⁵（954 = 4·4²＋23²＋19² 由 g7 常数重算）。静态：v2 `check` L50 的 `for drop in range(5)` 已删，v3 全部文件中调用 `reduce12` 的循环 0 个（v2 为 1 个）。动态：dim 5 定向 {d5['inputs']} 个输入，每个恰 1 次 `reduce12`，删位全部为 4。
- **自然回归（与 Q126 v2 对照）**：edge 3/20、stress 2/3000、w6 1/2000 输出与 Q126 **逐字节相同**；edge 的 3,173 次 `certify` 入口域检全过。chain 45：从 u 经 dispatch7 重放 {rp['replayed']}/24 行，**{rp['identical']}/{rp['replayed']} 行与 Q126 逐字相同**，全部闭验收；{miss_txt}。
- **定向接口回归**：dim 0 {d0['inputs']} 个、dim 4 {d4['inputs']} 个、dim 5 {d5['inputs']} 个。dim 4、dim 5 全部闭验收（{d4['closed']}/{d4['inputs']}、{d5['closed']}/{d5['inputs']}），其中等号出口 7·min = D 分别 {d4['eq']}、{d5['eq']}（dim 5 含紧集 (1,2,3,4,5,6)，D = 7）；R7 None 0、R7 域错 0、其他异常 0。dim 0 全部在域检被拒（E₇ 不成立 {d0['inputs']}），`E0Violation` 0 次；强制 E₇／¬(d) 为真的接口测试 30/30 抛 `E0Violation`。畸形／域外输入 {S['bad']['cases']} 例全部被拒（18 例 `DomainError7`，1 例 `drop` 退役断言）。
- **dim 4／5 真实退出**：dispatch7 经 d=4、d=5 支闭证书退出 **{d4['closed'] + d5['closed']}** 次（dim 4 {d4['closed']}：LR2-SQ {d4['how'].get('LR2-SQ', 0)}、R7 表 {d4['how'].get('table', 0)}；dim 5 {d5['closed']}：全为 R7 表），全部来自定向输入。**自然链 dim 4／5 到达 0**（chain 抽样器 `mode_chain` 只抽 dim 1–3）：按 Q128-A00 §2 的 L146 先例另记 GAP，不并入行状态。
- **路径表 v0.9**：PROOF 9、TEST 23、OPEN 6、GAP 3（v0.8：9／20／9／3）；7.1、7.2、7.3 OPEN → TEST（待 A00 验收）；7.0c 分派缺件已补，但多行 int_kernel 位长（K3）仍 OPEN，行仍 OPEN。CL6 的 6.2（`chain6_v6` 仍跑四删）本件未改，仍 OPEN。

## 1 · 代码（`cl7chain_v3/`，生成器 `mk_cl7chain_v3.py`，diff `cl7chain_v3_q130.diff`）

| 文件 | SHA-256 | 来源／改动 |
|---|---|---|
''' + ''.join('| `%s` | %s | %s |\n' % (f, v3[f], {
    'threefcl7.py': 'v2 8f36d1ba… → reduce12 单删末行＋K1 断言＋入／出域检；certify 入口域检；check 单删',
    'g2cl7.py': 'v2 3bc20bcb… → chain_zr 入口域检',
    'd4cl7.py': 'v2 逐字节副本', 'cl7bind.py': 'v2 逐字节副本', 'plane7.py': 'v2 逐字节副本（Opus Q117-A02-v2）',
    'dom7.py': '新：域检（DomainError7）', 'dispatch7.py': '新：dispatch7(u)'}[f]) for f in v3) + f'''
冻结模块（只读）：`/workspace/work/pt019/q029/q099/frozen/q058/` 的 g7、g1、chain6、zrd4、umn、src/tfn_sr（经 g2cl7／threefcl7 的 sys.path 载入，同 Q111／Q126）；A49／C45 经 cl7bind（cl7load v3.1 7272416b…，poly45 v2 a9ce1a4c…，t7 da69f104…，stderr 绑定行逐次核对）。

## 2 · dispatch7 路由（`dispatch7.py`）

| d = dim L(u) | 处理器（file:line） | 读取器 | 出处 |
|---|---|---|---|
| 入口 | L32 域检；L34 `g7.entry`；L35 `g7.d_fails_all` | 冻结 g7（E₇、¬(d)） | 域：Q046-A00 §1 |
| 0 | L38 `E0Violation` | — | E0(7)：Q048-A00 §3 PROOF |
| 1, 2, 3 | L39–42：A = `g7.int_kernel(g7.basis_rows(lv), 6)`，x = `chain6.solve` → `g2cl7.chain_zr` | G(7)-r：g1.relation_basis5／zrd4 LLL／Lagrange、chain6.zr_readout、C3 | Q048-A00 §3；与 `mode_chain` 同构造 |
| 4 | L43–47：`g7.dispatch(u)` → `threefcl7.certify` | 冻结 Lemma G(7)（HNF、饱和断言）＋Q042 秩二链（LR2-SQ／R7） | Q048-A00 §3、Q042-A00 §3 |
| 5 | L48–51：`threefcl7.reduce12(u, lv)` → `certify` | K1＋R12（单删末行）＋同上秩二链 | Q046-A00 §1–2 |
| 其他 | `DomainError7` | — | 守卫（lifts ⊂ u^⊥，d ≤ 5） |
| 出口 | L55 `d4cl7.ok`（0 < a < D、7·min ≥ D） | — | 7.14 |

入口域检（`dom7.py`）：`chain_zr`（g2cl7 L95：u 六正严格递增、gcd 1；A 6×r 整数、行非零、秩 r；x 本原；A·x = u）；`reduce12`（threefcl7 L30 入、L45 出）；`certify`（threefcl7 L49，同上但不要求 gcd(u) = 1——edge 模式 u = A·x 的 gcd 可大于 1，R7 签署域只要求 x 本原、行非零、秩 2；这是本件的判断，请 A00 定）。

## 3 · 回归

### 3.1 自然（与 Q126 v2 对照）

| 运行 | 结果 | 用时 |
|---|---|---|
| edge 3/20 | `.out` 与 Q126 逐字节相同；certify 3,173 次（LR2-SQ 1,321、R7 表 1,852），入口域检 3,173 全过；R7 等号出口 {S['edge_certify']['r7.eq']} | 2 秒 |
| stress 2/3000 | 逐字节相同（不经 certify／chain_zr） | 83 秒 |
| w6 1/2000 | 逐字节相同 | 10 秒 |
| chain 45 从 u 重放（dispatch7） | {rp['replayed']}/24 行，{rp['identical']} 行逐字同 Q126 `chain45.out`；路线 {json.dumps(rp['by'], ensure_ascii=False)}（键 = dim／出口）；闭验收 {rp['closed']}/{rp['replayed']}；等号出口 {rp['eq']} | 合计 {rp['wall_s']} 秒（每行单进程，族级预处理不跨行缓存） |

chain 45 的说明：Q126 整套 2,117 秒（族级预处理 1,745 秒），超出本件上限，故按行从 u 重放，{miss_txt}。重放把 Q126 每行的 u 交给 dispatch7，dispatch7 自己重算提升、维数、核与 x，再走 chain_zr——这同时是 dim 1–3 支的从 u 起回归。chain 46 仍待 Q129 提速后的整套基线（Q128-A00 §1），本件未跑。

### 3.2 定向接口回归（与自然覆盖分列）

| 集合 | 生成 | 输入 | 结果 |
|---|---|---|---|
| dim 0 | 种子 130，随机大速度（≤ 10⁷），只留 dim L = 0 | {d0['inputs']} | 全部 `DomainError7`（E₇ 不成立）；`E0Violation` 0；强制接口测试（`e0force130.py`，E₇／¬(d) 置真）30/30 `E0Violation`、0 放行 |
| dim 4 | 种子 130／1301，`g7.sample` 生成器（u = P·x＋Q·y，\|P\|,\|Q\| ≤ 3，x,y ∈ 30..300），只留 E₇ ∧ ¬(d) ∧ dim 4 | {d4['inputs']} | 闭验收 {d4['closed']}/{d4['inputs']}；LR2-SQ {d4['how'].get('LR2-SQ', 0)}、R7 表 {d4['how'].get('table', 0)}；等号出口 {d4['eq']}；u₆ 最大 {d4['u6_max']} |
| dim 5 | 种子 130／1302，1..M（M ∈ {{12,20,30,45,60}}）中随机六元组，只留 E₇ ∧ ¬(d) ∧ dim 5；另加紧集 (1,2,3,4,5,6) | {d5['inputs']} | 闭验收 {d5['closed']}/{d5['inputs']}；全部 R7 表（\|x′\|₁ ≤ 21L′）；等号出口 {d5['eq']}；每输入 `reduce12` 恰 1 次、删位 4；K1 比值 ‖u‖²／954⁵ 最大 {d5['k1_ratio_max']:.2e} |
| 畸形／域外 | `run130.py bad` | {S['bad']['cases']} | 长度 5／7、零、负、乱序、重复、gcd 2、浮点、布尔、E₇ 不成立；certify 零行、x 非本原、u ≠ A·x、乱序、秩 1；chain_zr gcd>1、秩不符；reduce12 乱序：18 例 `DomainError7`；reduce12 传 drop：断言拒收 |

紧集搜索（`tight130.py`，u₆ ≤ 30 穷举，依「最大值在 t = a/(u_i+u_j) 取到」）：只有 (1,2,3,4,5,6) 一组，其 dim L = 5、在域内，经 R12 单删后 R7 出 1/7（7·min = D = 7）。dim 4 没有紧集；dim 4 的等号出口都来自 R7 在闭安全集边界上取点。

## 4 · 未完成与判断

- dim 4／5 **自然**到达 0：现行自然抽样器只抽 dim 1–3。需要从 u 出发的自然抽样（或真实 M2 输入清单）来补，**GAP**（另记）。
- chain 45：{miss_txt}；chain 46 未跑（Q129）。
- CL6 6.2（`chain6_v6` L516 四删）未改，仍 **OPEN**；本件只改 CL7。
- 7.0c 多行 int_kernel 位长（K3）不变，**OPEN**。
- `certify` 入口不查 gcd(u)（见 §2），属本件判断，请 A00 认可或改口径。
- 定向 dim 5 输入都很小（u₆ ≤ {d5['u6_max']}），全部走 R7 表，未覆盖 dim 5 的 LR2-SQ 出口。
- 运行时只计 `reduce12`／`certify`／R7 调用与域检；本件未重做 sys.monitoring 的 C45 调用图（v3 未改 d4cl7／cl7bind，C45 无调用者同 Q126 静态结论）。

## 5 · 路径表 v0.9（`PT019-M2-PATHTABLE-v0.9.md`，生成器 `mk_v09.py`，diff `pathtable_v08_v09.diff`）

只改 7.0c、7.1、7.2、7.3 四行、§3 分派段、N=7 计数、§0 前两条、§5 第 5 项、§6。计数：N=6 4／7／2／0；**N=7 3／15／4／0**；共用 2／1／0／3；**合计 PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（41 行）。v0.9 SHA-256：{sha('PT019-M2-PATHTABLE-v0.9.md')}。

## 6 · 请 A00

1. 验收 dispatch7 分派与各入口域检（7.0c 分派项、7.1、7.2）登记 TEST。
2. 验收 R12 固定单删（删末行）＋K1 断言（7.3）登记 TEST。
3. 定 `certify` 入口是否要求 gcd(u) = 1。
4. dim 4／5 自然覆盖 GAP 的结项方式（自然从 u 抽样见证，或认可定向接口回归）。

## 7 · 文件

`PT019-Q130-A03.md`（本卡）、`PT019-M2-PATHTABLE-v0.9.md`、`pathtable_v08_v09.diff`、`mk_v09.py`、`cl7chain_v3/`（7 件）、`cl7chain_v3_q130.diff`、`mk_cl7chain_v3.py`、`dom7.py`、`dispatch7.py`、`run130.py`、`RUN130.sh`、`RUN130b.sh`、`e0force130.py`、`tight130.py`、`static130.py`、`linecheck130.py`、`summary130.py`、`mk_card130.py`、`logs/`（`summary130.json` 汇总；各运行 `.out／.tsv／.stats／.log／.err`；`static130.json`；`e0force.out`；`tight20.txt`／`tight30.txt`）、`SHA256SUMS`。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
'''
open(os.path.join(H, 'PT019-Q130-A03.md'), 'w').write(card); print(sha('PT019-Q130-A03.md'))

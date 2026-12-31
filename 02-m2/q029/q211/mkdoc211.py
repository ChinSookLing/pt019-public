"""PT019-Q211 mkdoc211.py: writes PT019-Q211-A03.md (sha table filled from the files on disk) and SHA256SUMS."""
import hashlib, os, glob
H = os.path.dirname(os.path.abspath(__file__)); R = '/tmp/pt019a/02-m2/q029'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
OWN = ['swap211.py', 'mode211.py', 'test211.py', 'jobs211.txt', 'run211.sh', 'RUN211R.sh', 'cmp211.py', 'mkdoc211.py',
       'test211_run1.out', 'test211_run2.out', 'cmp211_run1.txt', 'cmp211_run2.txt']
DEP = [('q132/cl7chain_v4/g2cl7.py', '冻结 g2cl7（被 g2cl7_v4 替换，未加载）'), ('q210/g2cl7_v4.py', 'Q210 g2cl7_v4（S1）'),
       ('q172/a02/umn_v2.py', 'Q172-A02 umn_v2（S2）'), ('srczip/Q058/A/q058/umn.py', '冻结 Q058 umn.py（库内副本；运行时实际加载 /workspace/work/pt019/q029/q099/frozen/q058/umn.py，sha 相同，已在 setup 断言）'),
       ('q132/cl7chain_v4/threefcl7.py', '冻结'), ('q132/cl7chain_v4/d4cl7.py', '冻结'), ('q132/cl7chain_v4/dispatch7.py', '冻结'),
       ('q132/cl7chain_v4/plane7.py', '冻结'), ('q132/cl7chain_v4/dom7.py', '冻结'), ('q132/cl7chain_v4/cl7bind.py', '冻结'),
       ('q132/run132.py', '冻结 Q132 驱动（原样经 swap211 运行）'), ('q210/run210.py', 'Q210 runner（old 模式用于冻结对照）'),
       ('q210/test210_run1.out', 'Q210 T4 旧结果（逐项对照）')]
r1, r2 = sha(H + '/test211_run1.out'), sha(H + '/test211_run2.out')
c1, c2 = sha(H + '/cmp211_run1.txt'), sha(H + '/cmp211_run2.txt')
regs = {}
for d in ('run1', 'run2'):
    fs = sorted(f for f in glob.glob(H + '/reg/%s/*' % d) if not f.endswith('.err') and not f.endswith('rc.txt'))
    regs[d] = fs
doc = f"""# PT019-Q211-A03 · CL7-TAIL-V2：cl7chain_v5-test（g2cl7→g2cl7_v4，秩 2 尾部 umn→umn_v2）· Hesper

**状态：TEST（仅测试）。** 关网（WEB OFF），CPython 3.12.16 标准库，`python3 -I`。冻结文件一字未改；没有生成任何改动版冻结文件（全部为内存替换）。

## 1. 配置 cl7chain_v5-test（`swap211.py`，内存替换，参照 T6 hesper-run1/swap_v2.py）
- 启动时逐一核对 sha：冻结 cl7chain_v4 七个模块、g2cl7_v4（e8770642…）、umn_v2（60cd0040…）、冻结 Q058 umn（e1e0daeb…）。
- (S1) 先导入 `q210/g2cl7_v4.py`，再令 `sys.modules['g2cl7']` 指向它；dispatch7 / run132 的 `import g2cl7` 因而拿到 v4（断言 `DP.G is G`、`G.threef is threefcl7`）。冻结 g2cl7.py 在 v5 进程中从不加载。
- (S2) 冻结 umn 模块对象上把 `construct` 重新绑定为 `umn_v2.construct`（`lrc_time` 保持冻结；umn_v2 只改 construct）。读 `umn.construct` 的只有 threefcl7.certify（CL7 秩 2 尾部）与 d4cl7.main（独立命令行，链中不调用）。
- 影子诊断（只写 stderr，不影响 stdout 与返回值）：每次 construct 同时跑冻结 construct，统计失败/不同次数；每次 umn_r7 统计“浮点序≠精确序”次数；进程退出时打印 `Q211 V5 BIND …`。
- `mode211.py`：v5 / old（old 原样委托 q210/run210.py old）跑 g2cl7 各模式。
- 没有任何文件改动 → 不需要 diff；本卡无生成文件。运行中 CPython 改写了 cl7chain_v4/__pycache__ 下两个已入库的 .pyc（非源文件），提交前已用 git checkout 还原；q210/__pycache__ 已删除，未入库。

## 2. 测试 1（T4，`test211.py T4`，jobs211.txt 第 1–18 行）：Q210 T4 的 18 个下游作业
作业 = Q∈{{2^55, 2^60, 2^100}} × x∈{{XS[0], XS[1], XS[2]}} × Q210 标签∈{{umn, v2}}。标签 umn 改在 **cl7chain_v5-test** 下运行；标签 v2 保留 Q210 方法（g2cl7_v4 + `threefcl7.umn` 整模块换成 umn_v2，冻结 construct 不动）作交叉核对。每项同时打印交给 threefcl7.certify 的秩 2 尾部 (A, x)、冻结与 v2 construct 在该 A 上的结果、以及 Q210 同一作业的旧结论。
- **Q210 失败的 6 项（标签 umn，XS[0]/XS[1]）：** 秩 2 尾部 A 含近平行行 (Q−2,1)、(Q−1,1)，冻结 construct 在三个 Q 上均 AssertionError（已在输出中逐项确认），v2 construct 正常。
  - XS[1] × 3：**全部认证（PASS）**，路线 **LR2-SQ**，a/D sha16 = afdec8d2759b2425（2^55）、c84c2b330405202c（2^60）、5993f263848e4382（2^100），与 Q210 v2 测试组合结果逐一相同；7 min ≥ D 接受。
  - XS[0] × 3：越过 construct 后进入 **table 路线**（|x|₁=14 ≤ 21L）d4.witness → plane7.family_prep，**仍未完成（NOT FINISHED）**，见 §2.1。
- 标签 v2 的 XS[1]、XS[2] 与 v5 结果 sha 完全一致；XS[2] 六项 LR2-SQ 与 Q210 相同（cc59a871… / e2363e1a… / 072437bd…）。
- 合计 18 项：**12 PASS，0 FAIL，6 NOT FINISHED（全部是 XS[0] 的 table 路线，3 项 v5 + 3 项交叉核对）**。

### 2.1 table 路线（XS[0]）为什么在任何时间预算下都完不成
- 预算：时间 900 秒（SIGALRM），每进程地址空间上限 2 GB（`ulimit -v 2000000`；沙箱仅 2 核、约 5 GB 可用内存，不设上限会拖垮整个沙箱）。三个 Q 都在约 85–90 秒时 **MemoryError**（2 GB 用尽），900 秒时间预算未用到。
- 精确工作量下界（`table_work`，用冻结 plane7.polygons 算前 4 行，再按 plane7 v3 文档 Lemma W 对第 5 行 (Q−2,1) 逐多边形数窗口长度）：
  第 5 行之后 plane7 族表恰有 42891425022576156 个多边形（log2 55.25，Q=2^55）、1372525600722436878（log2 60.25，Q=2^60）、1509107857414558811305599054022（log2 100.25，Q=2^100）。
  family_prep 必须先把这张表建出来，因此 table 路线在大系数下**结构性不可行**，与 FP 修补无关；属于 Q210 §4 已提的“table 路线在超大 L 下的耗时另议”。

## 3. 测试 2：冻结回归（`RUN211R.sh`，两次）
### 3A. q132 RUN132.sh 七条命令 + RUN132b.sh 的 dir4/dir5（同 argv、同超时），冻结 `q132/run132.py` 原样经 swap211 运行，与冻结 v4 的 q132/logs 比较
（去掉墙钟字段：.tsv 的 s 列、.stats 的 wall_s/prep_s_*、.fam.tsv 的 prep_s_v3、replay/dir 进度行末尾的秒数；其余逐字节）
- replay45、replay46、edge、w6、stress、dir4、dir5、chain46、chain45：**.out / .log / .tsv / .stats / .fam.tsv / .r7.tsv 全部与冻结 v4 相同，差异 0 处。** 返回码全为 0。
- 说明：replay46 的 identical_lines 8/24、chain46 的 identical_to_ref=false 是冻结 v4 本身相对 Q111 参考的已知状况，v5 与冻结 v4 完全一致。
- 影子计数：这些输入中冻结 construct 失败 0 次、与 v2 不同 0 次；umn_r7 浮点误排 0 次。即回归集合从未触及 FP 断层，输出相同在预期之中。
### 3B. Q210 T3b 冻结模式/种子：w6 种子 1,2 ×400；stress 1,2,3 ×300；edge 1,2,3 ×4；chain 1,2,3 ×1
- old（冻结 v4）与 v5 的 stdout **11/11 逐字节相同**，sha16 也与 Q210 test210_run1.out 记录一致（例：w6/1 0e1adf8e…，chain/1 2f5565b5…）。
### 3C. 未运行 / 不适用
- RUN132b.sh 的 dir4b、dir5b：冻结 Q132 自身未运行（rc_b.txt：wall cap），无冻结参照，本卡未跑。
- q184：只有 CL6 的 RUN178.sh（chain6_v9/v10），没有 CL7 回归命令；不适用。
- run132.py 的 bad 模式：不在任何 RUN 脚本中，未跑。
- 两次结果：`cmp211_run1.txt` 与 `cmp211_run2.txt` 逐字节相同（sha {c1}{' = ' + c2 if c1 == c2 else ' ≠ ' + c2}）。

## 4. 测试 3（T5，jobs211.txt 第 19–28 行）：定向近平行秩 2 尾部，Q = 2^30, 2^53, 2^55, 2^60, 2^100，经 g2cl7.chain_zr（全 CL7 链入口）
- r3：秩 3 族 fam(Q)，x = XS[1]（ZR 失败 → C3 → 秩 2 尾部近平行 → LR2-SQ）。
- r2：秩 2 A=(1,0),(0,1),(1,1),(2,1),(Q,1),(Q+1,1)，x=(21(2Q+4)+1, 1)（|x|₁ > 21L → LR2-SQ），按 u 排序。
- 每项同时在子进程跑冻结 cl7chain_v4 作对照；v5 证书另行独立复核 0<a<D 且 7·min ≥ D。

| Q | r3 冻结 | r3 v5（sha16） | r2 冻结 | r2 v5（sha16） |
|---|---|---|---|---|
| 2^30 | ok LR2-SQ | PASS f49e34568d65fe04（同冻结） | ok LR2-SQ | PASS 0e88d3e6d6dc13ef（同冻结） |
| 2^53 | AssertionError（R7 中心 L67） | PASS c42f34735a26ec4d | consecutive-lines lemma violated | PASS 24943ff73a893c14 |
| 2^55 | AssertionError（R7 中心） | PASS afdec8d2759b2425 | consecutive-lines lemma violated | PASS 0a40bbca29b19e0a |
| 2^60 | AssertionError（R7 中心） | PASS c84c2b330405202c | consecutive-lines lemma violated | PASS f26fdac2227683d5 |
| 2^100 | AssertionError（R7 中心） | PASS 5993f263848e4382 | consecutive-lines lemma violated | PASS 61c60a1fc6640b9d |

- 10/10 PASS；Q=2^30 时 v5 与冻结证书相同；Q ≥ 2^53 冻结链全部失败（r3 败在秩 3 中心，r2 败在秩 2 尾部），v5 全部认证。
- 发现：Q=2^53 已触发两处 FP 断层（不止 Q209 记录的 2^55 起）。

## 5. 可重复性
`run211.sh` 跑两次（28 个作业，各自独立 `python3 -I` 进程）：`test211_run1.out` = `test211_run2.out`，sha {r1}{'' if r1 == r2 else ' ≠ ' + r2}。
回归两次见 §3C。没有任何步骤循环超过两次。

## 6. 结论（TEST）
- cl7chain_v5-test 修复了 CL7 链秩 2 尾部的 FP 断言：Q210 遗留的 LR2-SQ 输入（XS[1]）全部认证；定向近平行输入 Q=2^53…2^100 全链认证。
- 冻结回归（RUN132 七条 + dir4/dir5，Q210 T3b 十一组）与冻结 v4 输出完全相同，差异 0。
- 遗留：XS[0] 类小 |x|₁ 输入走 table 路线，plane7 族表规模 ≈ Q，超大系数下不可行（§2.1）；需另行设计（不在本卡）。
- 本卡未改冻结文件、台账或公开内容。

## 7. 文件及 sha256
| 文件 | sha256 |
|---|---|
""" + ''.join('| %s | %s |\n' % (f, sha(H + '/' + f)) for f in OWN) + \
''.join('| 依赖（只读）%s — %s | %s |\n' % (p, n, sha(R + '/' + p)) for p, n in DEP) + f"""
回归原始输出：`reg/run1/`、`reg/run2/`（各 {len(regs['run1'])} / {len(regs['run2'])} 个文件，sha 全列在 SHA256SUMS；.err 与 rc.txt 含墙钟时间，不参与比较）。
T4/T5 单作业输出：`t1/`、`t2/`（NN.txt 拼接即 test211_runN.out；NN.err 为 stderr）。
本文件自身的 sha 见 SHA256SUMS。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
"""
open(H + '/PT019-Q211-A03.md', 'w').write(doc)
fs = sorted(os.path.relpath(p, H) for p in glob.glob(H + '/**', recursive=True) if os.path.isfile(p) and not p.endswith('SHA256SUMS') and '__pycache__' not in p and not p.endswith('.rc'))
open(H + '/SHA256SUMS', 'w').write(''.join('%s  %s\n' % (sha(H + '/' + f), f) for f in fs))
print('wrote', len(fs), 'sums')

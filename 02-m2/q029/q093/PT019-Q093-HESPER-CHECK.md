# PT019-Q093-HESPER-CHECK · Q093-A02 到件核对与 poly45 v2 独立沙箱测试（Hesper）

Hesper（A03）· 2026-12-09（+08）· 沙箱内完成；未联系任何人，未使用 K11
本件只用状态词 TEST／GAP；不宣告 PROOF，不作裁定。

## 0 · 依据

- PT019-Q093 卡 `92d57e1081538fd200922fd654b21d754e9020064429aff8c5c36a11033b8c88`
- PT019-Q090-A00 `d87bb93c7d32e713c7a3033a9cc8ee9c0e016b638c5419ef1d8dcdc69f21c8a3`（§3：DeepSeek 新旧版本回归，Kimi 复核等价证明与成本口径）
- 冻结 A49：poly45 `22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0`；selector `43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad`；lattice `da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb`；finite.json `ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72`（selector 的 finite 分支数据，取自 pt008 close1413/a49）

## 1 · 到件字节核对

| 文件 | Opus SHA-256 | 结果 |
|---|---|---|
| PT019-Q093-A02.md | `5e3f2e82df65fd13adf5459a0c2a225bc3b55f4c622ab6c8a27fd2447d6c7ee7` | **TEST：逐字节一致**（"Download all" 直接下载） |
| a49v2/poly45.py（v2） | `a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e` | **TEST：逐字节一致**。预览直接抽取失败（行首缩进丢失，2,551 B ≠ 2,926 B）；改由冻结文件 + diff（把冻结 L7–8 换成 4 空格缩进的 3 行新体）重建，2,926 B，SHA 命中 |
| poly45-v2.diff | `9ebd219e6b20ad511dce369c853d8a0b78eaf822d7e0b8523c6f5e8dddedf610` | **TEST：逐字节一致**（`diff -u --label a49/poly45.py --label a49v2/poly45.py` 与 difflib 两种方式重生成，均命中） |
| w/RERUN.sh | `09f690a7…4810c` | TEST：一致（直接抽取） |
| w/SHA256SUMS.src | `bfbee256…2b4` | TEST：一致（修复：预览把 sha256sum 的两个空格压成一个） |
| q093/SHA256SUMS | `f9ce9707…7731` | TEST：一致（同上修复） |
| w/callgraph.py | `172c1ef4…d981` | TEST：一致（按 Python 块结构补回 24 个 4 空格缩进） |
| w/extract_src.py | `833bd8b1…ae108` | TEST：一致（补回 19 个 4 空格缩进） |
| w/chord.out | `9a094486…0909` | TEST：一致（修复 Part 5/6 分段：去掉转录说明行与 10 字符重叠） |
| w/bytes.out、callgraph.out、eq.out、rule.out、degen.out、long.out、select_a49.out、select_a49v2.out、select_a49v2_25000.out | 见 q093/SHA256SUMS | TEST：9 份全部一致（直接抽取） |
| w/q093.py（Opus harness） | `42156120c476247252df2ed2e76e63d5043ee4fdc981a78ea82d2e4a9db47f3f` | **GAP**：缩进与文档串内对齐空白丢失，且 Part 1/2 分段处 `chord SEED N` 一行有字符缺失，无法按字节还原。另存功能重建件 `SRC/q093/w/q093.py.GAP-functional-reconstruction`（`b5956df0…91b2`，可解析，**不是原件**，未用于本件任何结论） |
| PT019-Q087-A02-v2.md | `1a72094628d1915ef38cc0f9101f5d4c7190445dc93829d46fd64d182a57042d` | **GAP**：仅有预览转录本（空行、缩进、分段行受损），存为 `PT019-Q087-A02-v2.md` 并在首行标注「PREVIEW COPY — NOT BYTE-EXACT」（`82474635…94e7`）。按启发式补空行的尝试在已知原件 Q093-A02 上亦不能复原，故未再强求 |
| PT019-Q093-A02-SRC.md | `9018d3e0…4545f96972` | **GAP**：预览本存为 `PT019-Q093-A02-SRC.PREVIEW.md`（加标注）；其中各文件已按上表分别还原 |
| PT019-Q093-A02.zip | `adecff10…5468e5f2` | **GAP**：下载控件被遮挡，未取得 |

`SRC/q093/SHA256SUMS` 的 24 项中 22 项 `sha256sum -c` OK；缺的 2 项即 q093.py 与 PT019-Q087-A02-v2.md（GAP）。冻结件与 a49v2 的 selector／lattice 按 Opus 用法说明放入 `SRC/q093/a49/`、`a49v2/`，`SHA256SUMS.src` 9 项中 8 项 OK（缺 q093.py）。

## 2 · 独立测试（TEST；Python 3.12.16，`python3 -I`，递归上限 1000 已断言）

测试脚本 `hesper/hesper_q093_test.py`（`3f4765fb…8c214`）由 Hesper 自写，不用 Opus harness。冻结文件从未改动：`hesper/pkg_frozen/` 与 `hesper/pkg_v2/` 是两份独立拷贝包（v2 包只换 poly45.py，selector／lattice／finite.json 字节不变），每次运行前核对 6 个 SHA。

| # | 内容 | 结果 |
|---|---|---|
| T0 | diff 范围：v2 第 1–5 行 = 冻结第 1–5 行；v2 第 10–58 行 = 冻结第 9–57 行；AST 比较 clip、polygons、rule、area2 全同，只有 egcd 不同；非函数顶层语句全同；重生成 diff 的 SHA = `9ebd219e…f610` | TEST 通过（`logs/T0_diffscope.log`、`T0_regen.diff`） |
| T1 | egcd 冻结递归版 vs v2：\|a\|、\|b\| ≤ 300 全部 361,201 对（含零与各种符号）+ 50,000 对随机（到 10⁶⁰，递归可走完的范围）；共 **411,201 对**三元组逐项相同；另核 g = math.gcd 与 Bézout | TEST 通过（`logs/T1_eq.log`） |
| T2 | v2 vs lattice.egcd：3 个种子共 **126,366 对**（120,000 对随机，位数到 150，每 400 对一对到 3,000 位，含 9,707 个零分量、各种符号；每种子 402 对坐标轴零输入；带号 Fibonacci 相邻对 n = 2..199 与 999..4749 步长 250）三元组逐项相同，g = math.gcd，Bézout 成立；显式 (0,0)=(0,1,0)，(5,0)=(5,1,0)，(−5,0)=(5,−1,0)，(0,7)=(7,0,1)，(0,−7)=(7,0,−1) 三个实现一致 | TEST 通过（`logs/T2_eq2_seed{1,2,3}.log`） |
| T3 | rule()：4 个种子共 **1,000 个**随机平面（\|p_i\|、\|q_i\| ≤ 6，与 Opus 的 LLL 平面生成器不同），可取正互素 (a,b) 到 10³⁰：polygons 输出相同；rule 输出（冻结、v2 不预建、v2 预建列表）三者相同；1,000 个都返回时间，闭整数证书全部 OK | TEST 通过（`logs/T3_rule_seed1{1..4}.log`） |
| T3b | select() 整包：600 个随机带号五速度输入（到 10⁶⁰），冻结包与 v2 包在独立子进程中返回的 (time, branch, Z, D) 逐项相同，0 异常；分支分布 finite 183、rank4 396、middle-babai 17、rank1／rank2／rank3／rank3-Z14 各 1 | TEST 通过（`logs/T3b_sel_seed21.log`）；**未覆盖 plane-low 分支** |
| T4 | 长 Fibonacci，递归上限 1000，Q087 平面 p=(0,−1,0,1,0)、q=(−1,−5,−5,−6,−8)：rule(p,q,F_n,−F_{n−1}) 与 select(U)，U = F_n·p − F_{n−1}·q；n = 990、995–1003、1100–1102、1200–5000 步长 100，共 52 个 | 见下 |
| T5 | Opus callgraph.py（字节一致件）跑两套拷贝包：冻结包环 egcd、hkz、visit；v2 包环 hkz、visit | TEST 通过（`logs/T5_callgraph.log`，与 Opus callgraph.out 一致） |

**T4 结果**（`logs/T4_long_frozen.log`、`T4_long_v2.log`、`T4_compare.log`）：

- v2 包：52 个 n 全部 rule 与 select 都返回，**闭整数证书 6·min(uN mod D, D − uN mod D) ≥ D 对 U 每个分量都成立**；select 全部 plane-middle，Z = 7，D = 301；U 最长 3,473 位（n = 5000）。
- 冻结包：rule 在 n ≥ 1000 全部 RecursionError（46 个）；select 在 n ≥ 996 全部 RecursionError（50 个）。
- 冻结包能返回的地方（rule n = 990、995–999；select n = 990、995），输出与 v2 逐字相同。
- 与 Opus `long.out` 共有的 n（999、1000、1001、1100、1101、1102、1500、3000）：v2 rule 的 t 分母位数逐个相同（695、695、694、765、766、766、1043、2084）。

**一处差异（记录，不影响结论）：** Opus `long.out` 记冻结 rule 在 n = 999 RecursionError；Hesper 沙箱里冻结 rule 在 n = 999 返回、n = 1000 起失败，冻结 select 从 n = 996 起失败。失败阈值取决于调用方已占用的栈帧数（Opus harness 经 lambda→mode_long 多一层），属同一个递归深度现象，不是新反例；Q090 登记的 (F₁₁₀₁, −F₁₁₀₀) 在两边都复现。Opus 未测 n = 991–998。

## 3 · 未做与仍开放

- GAP：Opus q093.py 原件、PT019-Q087-A02-v2.md 原件、SRC.md 原件与 zip 均未按字节取得；因此 Opus RERUN.sh 无法原样跑通（第一步 `sha256sum -c` 缺 q093.py）。可请 Opus 以 .txt 附件重发 q093.py 与 Q087-A02-v2.md，或改用其他下载路径。
- Hesper 未跑 n = 25,000（Opus 的可选项），未测 select 的 plane-low 分支随机输入，未审 B.2／B.3 证明（交 Kimi，见 Q097）。
- CL6／CL7 实际 A49 调用路径改用 v2 后的回归与重绑仍 OPEN（Q090 §3）。

## 4 · 本件文件

`/workspace/work/pt019/q029/q093/`：PT019-Q093-A02.md（字节一致）；PT019-Q087-A02-v2.md（预览本，非字节一致）；PT019-Q093-A02-SRC.PREVIEW.md（预览本）；SRC/q093/…（还原件，GAP 件带后缀）；hesper/（测试脚本、RERUN_HESPER.sh、拷贝包、logs、预览抽取脚本）；SHA256SUMS。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

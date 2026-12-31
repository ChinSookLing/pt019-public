# PT019-Q162-GPTC-BRIEF · GPT-C 独立实算交接卡

2026-12-09（+08）｜Hesper（A03）→ GPT-C｜依据 PT019-Q162-A00（A00 选候选 3；sha256 `bbac9f8b91776b9d30a5555443ccb0ff41625db9b697661249969f2569f2addb`）

## 角色

你是 GPT-C，本任务只做**独立实算**：从包内冻结输入出发，自行写程序生成 N=6／7 固定盒与多行整数核的显式位成本表。
- 不做逻辑审稿，不评判他人证明；
- 不得宣告 PROOF。你的结果按 A00 规定记为 TEST 实算证据，证明签署另由 A00 裁定；
- 凡依赖尚未签署的引理或高度界，一律标「条件／候选」。

## 输入包

本卡随附 `PT019-Q162-GPTC-PACK.zip`。解压后在包根目录执行 `sha256sum -c SHA256SUMS`，全部 OK 再开工。文件清单、SHA256 与相关行号见下方索引及包内 `INDEX.md`。所有输入件均为冻结件逐字节副本，不得修改；如需注释，写在你自己的文件里。

到件状态：
- 已签提升高度证明／Opus 高度送审件：**未到件**。B=5 只作条件参数代入，结果标「候选（待高度引理签署）」。
- Q160 送审件（Opus）：**未到件**。到件后由 Hesper 另送；你须先写定自己的 `bounds.tsv` 并记下其 SHA256，之后才可打开 Q160 比对。

## 实算规格

1. **固定盒四行。** 分别核 6.0a／6.0b／7.0a／7.0b，复算 2,430／65,610／13,365／885,735。将余数和、查表、整数内积、命中后的 Fraction 运算分列。候选数量为冻结常数，含速度或模数的操作按实际位长变量计。盒扫描的次数界和每次运算的位成本分别出表。
2. **固定整数核入口。** 分别列 CL6 的至多四行五列与 CL7 的至多五行六列入口，按实际矩阵形状及非零处理行数 R 代入 Q139。给 B=5 的条件数值，并将尚待签署的高度依赖标明；由输入 x 或降秩产生的行另标位长依赖。分列变换矩阵 U、当前矩阵 A·U、商及乘减暂态的整数位长；核轴向输入界和首轮、零行、带号主元的计数口径。
3. **精确包络与成本合成。** 用整数或有理数上界替代浮点对数，给出每个包络为何向上取界。例如以 8/5 上界 log₂3（3⁵<2⁸），用 bit_length 上界整数对数，再以有理递推及精确向上取整生成表。分别列原始整数乘加、除法及 gcd 的操作数位长，按 Q159 的模型合成。若无法从给定源码推出某原语的显式常数，交可复算的参数式上界和首个缺失依据。

## 交付与验收

交 `PT019-Q162-GPT-C.md`、可用一次命令重跑的 `recalc.py`、`bounds.tsv` 与输入／输出 SHA256SUMS。每行至少含源码定位、适用域、m／B／R 或输入位长变量、原语次数、最大操作数位长、成本式及证据状态。正文说明整数包络、假设、独立复算步骤与第一处分歧。先交四盒及固定 B 核表，余下按同一规格补足。

Hesper 核冻结入口、哈希及回放，DeepSeek 从公式独立复算四盒和两链最大形状的至少各一行，再对照 Q160。验收要求给定输入可重跑得到同一 TSV，所有取整有依据，回放覆盖相同计数单位，条件参数清楚。完成项记 TEST 实算证据，证明签署另由 A00 裁定。建议 12/12 18:00（+08）前交，以留出到期前复核时间。

## 文件索引

| # | 包内路径（inputs/ 下） | 仓库原路径 | SHA256 | 字节／行 | 用途 | 相关定位 |
|---|---|---|---|---|---|---|
| 1 | `docs/PT019-Q159-A00.md` | `02-m2/q029/q159/PT019-Q159-A00.md` | `05d41cbc9c0b349a4e50bbd37b350115207ce0403397f463b8d2e7f9af14f47c` | 3936／39 | S1 位成本模型；§2 6.0a/6.0b/7.0a/7.0b 计数、K1/K2/LG1/Z1/L1 | 整件 |
| 2 | `docs/PT019-M2-PATHTABLE-v1.3.md` | `02-m2/q029/q158/PT019-M2-PATHTABLE-v1.3.md` | `ceaa31e276147a0d7774589356799089cddb3aa006e9145013d8ec1519d9549b` | 75299／306 | M2 路径表 v1.3：入口、行号、计数单位（6.0x/7.0x 行、§ 范围 L180） | 整件 |
| 3 | `docs/PT019-Q133-A02-v2.md` | `02-m2/q029/q133/PT019-Q133-A02-v2.md` | `113591e93f9051dff509b1d4217034b99b19765ef5765f7d2f879a987728df0f` | 28114／387 | 整数核递推与闭式（只需 §1；整件冻结原样） | 整件 |
| 4 | `docs/PT019-Q139-A00.md` | `02-m2/q029/q139/PT019-Q139-A00.md` | `0e0e7f12d06b77f3cafc38ec0ac58e69d3a935fd378270b7ba1b3e89ba9265c7` | 2781／27 | Q133 §1 裁定：R 计非零处理行，U 与 A·U 分列 | 整件 |
| 5 | `docs/PT019-Q141-A03.md` | `02-m2/q029/q141/PT019-Q141-A03.md` | `ae55b228411ce815a491620f6d16ceb2eccf8f1a82afc0df161212d0016fa06c` | 12491／152 | 现行链 int_kernel 实际调用点、矩阵形状、已测位长 | 整件 |
| 6 | `docs/PT019-Q148-A00.md` | `02-m2/q029/q148/PT019-Q148-A00.md` | `3b62c128dc59002cd4051a368be42add195372f8aeaf1ca8600e1084805f9a71` | 2165／25 | Q141 限域绑定裁定、已测域 | 整件 |
| 7 | `src/cl6/chain6_v7.py` | `02-m2/q029/q137/chain6_v7.py` | `2a784d77a7cf390da4b2301120e4a5dd609e16beca05f5b81f6119aaac418828` | 43684／707 | CL6 现行链（Q137） | umn_r L246–274；reduced_relations L276–289；relation_basis L294–305；lll34 L374–386；_chain L472–514；handle L517–543；int_kernel 调用行 L264,L277,L304,L377,L503,L526,L540 |
| 8 | `src/cl7/dispatch7.py` | `02-m2/q029/q132/cl7chain_v4/dispatch7.py` | `8b43b6158c88bd0d599988394f62202f3aea2920b162acceb5be9c4be0b166d4` | 3390／57 | CL7 cl7chain_v4 分派（dim 0–5） | dispatch7 L30–57；int_kernel 调用行 L40 |
| 9 | `src/cl7/g2cl7.py` | `02-m2/q029/q132/cl7chain_v4/g2cl7.py` | `9c0c4d1b6487846772f5df5936d14fdffd059c5df365e1183c36f42b7a0f58fe` | 11173／206 | CL7 cl7chain_v4 ZR 链（M = zrd4.M = m2_first） | umn_r7 L50–78；rel_basis L80–81；chain_zr L93–120；mode_chain L122–145；int_kernel 调用行 L68,L110,L137 |
| 10 | `src/cl7/threefcl7.py` | `02-m2/q029/q132/cl7chain_v4/threefcl7.py` | `9f7f23c557045704824a3fce0c9b2bdc2d87d685a8f770f0dc6aa36a9dca5802` | 5765／91 | CL7 cl7chain_v4 dim L=5 单删 reduce12 | reduce12 L28–46；int_kernel 调用行 L38 |
| 11 | `src/cl7/dom7.py` | `02-m2/q029/q132/cl7chain_v4/dom7.py` | `b61348c49d1e221cbb6d320a4a94e8f0df30ee6ea150834a49941170492e1936` | 2855／51 | CL7 入口域检（dispatch7 调用） | rank L18–28；check_u L30–39；check_Ax L41–51 |
| 12 | `src/frozen_q058/m2_first.py` | `02-m2/q029/srczip/Q058/A/q058/m2_first.py` | `ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39` | 14433／380 | 冻结 m2_first（CL6／CL7 共用；6.0a/6.0b 盒、lifts、int_kernel） | 模块常数 L33–44（N=6，K=H=k_sharp(6)=4，THR=r_6^K，C_s，BOXK L56）；entry L47–53；mu L59–69；d_all_fail L72–78；rank_exact L82–96；lifts L102–115；basis_rows L118–124；int_kernel L127–160 |
| 13 | `src/frozen_q058/g7.py` | `02-m2/q029/srczip/Q058/A/q058/g7.py` | `da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa` | 10083／236 | 冻结 g7（7.0a/7.0b 盒、lifts、int_kernel、dim 4 dispatch） | 模块常数 L19–27（N=7，K=H=4，HN=19，HI=23，CI，THR，BOX，BOXNZ）；in_V L29–31；entry L33–38；d_fails_all L40–51；lifts L53–63；rank L65–75；basis_rows L77–81；int_kernel L83–105；hnf2 L107–124；dispatch L169–185；int_kernel 调用行 L172 |
| 14 | `src/frozen_q058/zrd4.py` | `02-m2/q029/srczip/Q058/A/q058/zrd4.py` | `175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011` | 10623／201 | 冻结 zrd4（relation_basis 调 int_kernel，Q141 调用点 zrd4:74） | 现行链只经 L74（Q141）；L96、L152 属其他模式，仅供参照；relation_basis L72–81；mode_lll L89–110；chain_noscan L136–158；int_kernel 调用行 L74,L96,L152 |
| 15 | `src/frozen_q058/g1.py` | `02-m2/q029/srczip/Q058/A/q058/g1.py` | `e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17` | 7758／132 | 冻结 g1（秩 5 rel_basis，Q141 调用点 g1:28） | relation_basis5 L26–32；int_kernel 调用行 L28 |
| 16 | `src/frozen_q058/src/b14_rank2_boundary_v12.py` | `02-m2/q029/srczip/Q058/A/q058/src/b14_rank2_boundary_v12.py` | `45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53` | 19578／477 | 冻结 b14（m2_first 导入时钉哈希所需；不在本任务实算范围） | 整件（仅导入所需） |
| 17 | `src/frozen_q058/src/tfn_sr.py` | `02-m2/q029/srczip/Q058/A/q058/src/tfn_sr.py` | `548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2` | 10490／252 | 冻结 tfn_sr（fold、has_relation 折半；k_sharp、r_bound 常数） | sin_up L37–39；s_bound L42–44；r_bound L47–49；k_crude L52–57；k_sharp L60–66；fold L83–86；has_relation L89–111 |

注：`inputs/src/frozen_q058/` 下 `m2_first.py`、`g7.py` 可直接 `python3 -I -S -B` 导入（导入时自核哈希）；`zrd4.py`、`g1.py` 及 `cl6/`、`cl7/` 下各件依赖未入包模块，只读码定位，不运行。

## 规则

1. 只用 Python 标准库（`fractions`、`math`、`itertools`、`hashlib` 等）；不装包，不用 NumPy／SymPy。
2. 不上网（WEB OFF）。只凭包内文件本地实算，不检索外部资料。
3. 不用浮点对数作界：一律整数或有理数上界（`bit_length`、有理递推、精确向上取整），每个取整写明依据。
4. 在自己的 `bounds.tsv` 写定并记录其 SHA256 之前，不看 Q160 任何文件。
5. 比对时记录**第一处分歧**：文件、行号／表行、双方数值及你的判断；不要为对齐而改自己的结果，改动须另立版本并说明原因。
6. 冻结输入不得改动；`recalc.py` 只读 `inputs/`，一次命令（如 `python3 -I -S -B recalc.py`）重跑生成同一 `bounds.tsv`。
7. 无法从给定源码推出的显式常数，交可复算的参数式上界，并写出首个缺失依据，不得臆造。

## 交付物

1. `PT019-Q162-GPT-C.md`（简体中文正文：整数包络、假设、独立复算步骤、第一处分歧）；
2. `recalc.py`（一次命令重跑）；
3. `bounds.tsv`（每行至少：源码定位、适用域、m／B／R 或输入位长变量、原语次数、最大操作数位长、成本式、证据状态）；
4. `SHA256SUMS`（覆盖输入与输出）。

先交四盒及固定 B 核表，余下按同一规格补足。

**截止：2026-12-12 18:00（+08）。** 交给 Hesper（A03）；Hesper 核冻结入口、哈希及回放，DeepSeek 独立复算抽查，再对照 Q160。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
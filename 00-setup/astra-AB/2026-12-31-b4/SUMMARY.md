# RV-AB349 汇总｜Astra A vs Astra B 第四批（Scene 301–349）＋合并分流线 / Magic Cube 1.0｜2026-12-31

## 输入与复核
- 原文 docx（sha256 c1853829…）：Scene 301–349 全部在场（49 场；308/315/322/329/336/343 各有一次"下一场预告"重复标题，非缺漏）。
- 七个作者包 AB301…AB343（zip＋md＋SHA256 txt）：sha 全部吻合 Tuzi 的 txt（301-307 md = dbd96f9e…）；内部 SHA256SUMS 全过；七个 verify/check 程序各跑两次，CSV 与 stdout 两次相同，且与作者 data/ 与 replay.txt 完全一致。
- Hesper 精确核 hv/hv4.py：42/42 PASS（详见 hv/HV-SUMMARY.md）；hv/adj.py 6/6：GLM 对 Sc 313/318/320 的反例在作者的"基准时间模型"下属实。
- Lean 4.16.0（import Std）各编译两次：AB315/322/329/336/343 通过；**AB301、AB308 作者原稿编译失败**（oddFive 的 simp_all 递归超限；drops 的 induction 变量名个数错），只改证明脚本后通过（lean/*-hfix.lean）。无 sorry/axiom/native_decide；#print axioms 只有 propext/Quot.sound。详见 lean/LEAN-REPORT.md。
- **Lean 命题性质**：全部为固定数值实例（decide）或把题目前提当假设的线性算术（omega）。没有任何对一切 N、一切速度表的定理，没有显式时间公式 t=F_N(v)。

## "公式"的确切状态
- 49 场原文没有显式 t=F_N(v)。对一切 N 的结论只有：Sc 334 "#{v_i>N}≤1 ⇒ 不可能永久陪伴"（纸面；两席 GAP：Sc 333 只证 N/2<q<r≤N，小 q 未展示；Sc 330 |Γ(S)|≥|S|+1 未证）；Sc 339–341 高速人数**必要条件** h>(N/16)∏(1−1/p_i)、弱式 h>N/(16(1+⌊log2N⌋))（Kimi TEST，GLM 待审）——是必要条件，不排除任何表。
- Sc 349（方法界线）：对固定 C≥1、N 充分大，存在合法表（N−1 相异速度、gcd 1、在 Sc 041–045 速度和上界内）通过所有 d≤C^N 的分组入边计数，却有 ≥⌊P/(16N)⌋² 个孤独分量。Hesper 精核 N=32 实例（P=1475739525940236026870400，S<10^54<32!31!/2^31，五个孤独时刻精确安全）。Kimi TEST（"只否定这条判准，不否定猜想"表述准确）。
- 合并分流线 / Magic Cube 1.0（merged/）：R1–R4 只出候选，R5 从 0 起逐次跳到最远退出点、精确扫半圈。Lean `decision`：对任意合法输入＝(返回 t 且 t 过 D3) ∨ (run=none 且不存在 D3 有理时刻)；`complete` 以"已有 D3 解"为前提；`none_iff_no_D3`、`endpoint`（只需查 Σv 个左端点）、`exit_count`。**即：Lean 证明的是"这是一个正确的判定器"，不是"每个合法输入都返回 YES"**。实数→有理桥只在纸面。NO 分支未排除＝WHY／TF-N 仍 OPEN。Kimi P4：TEST 4／GAP 3／CE 0；未发现取等、端点相触、gcd、镜射、负速度导致误报；R5 步数界 Σw 正确但偏松（半圈每个 w 至多 ⌊w/2⌋+1），只是数值界，不是位元复杂度；"证 R5 永远 YES ＝ 证 WHY"。

## 席位（WEB OFF；Kimi = kimi.ai 网页 K3.1 Pro thinking High；GLM = Agora 429（api.z.ai 配额）→ chat.z.ai 网页 GLM-5.4）
| 卡 | Kimi T/G/CE/I | GLM T/G/CE/I |
|---|---|---|
| P1 301–321 | 18/4/7/1（其中 302、303、305×2、306、307 六个 CE 来自把陪伴读成 ≤1/N 的口径误读，Hesper 不计） | 10/6/3/4 |
| P2 322–335 | 18/7/1/0 | 17/6/0/0 |
| P3 336–349 | 24/0/0/0 | **待审**（chat.z.ai 免费额度用尽，Agora 429；Tuzi：不充值，2027-01-01 08:00 额度重置后补） |
| P4 合并线＋Lean 边界 | 4/3/0/0 | **待审**（同上） |

## 关键发现
- GLM P1（Hesper 精核属实）：Sc 308–321 的"基准时间轴"是放宽模型（‖vX‖<p/N 取一切整数 k），p 格在其中是同一格的平移复本，"p 格各需一人"的计数（Sc 311、313、317、318、319）无根据；Sc 313：17→15 一次交接即覆盖 I；Sc 318：15→17 一次交接即覆盖；Sc 320：9 号独负 I₁、7 号独负 I₂，"共同起点不可能"不成立。九人表实际因真实安全时刻 5/54、25/36 被排除。
- Sc 317 恒等式：Kimi CE、GLM GAP——化简后只是 U≤b，无新信息。
- Sc 334（唯一 ∀N 排除）：两席 GAP（小 q 未证）；GLM 指出 334 不依赖 330。
- Sc 325 等级下降：AB322.lean 只机核所列 64 条，"这是全部转移"未证（两席 GAP）。
- G1（±1）：本批无专门步骤（两席）。GLM：与速度 1 严格交接者必 ≥N（Sc 322④推论）；补全 Sc 334 后"含 1 必有 ≥2 个 >N 跑者"；Kimi P4：分流线对 G1 无特别保证。
- 绕圈检查：Sc 307（固定起点≠共同起点）、Sc 327 D_*=1 循环排除、Sc 330 Hall、Sc 347 "必有一组不平账"、Sc 349 留给 350 的"必迫两次出场无入边"、以及"R5 永远 YES"——全部归结为 WHY 本身。

## 树（颜色规则不变）
红：305、313、318、320、328、335、342、343、349；橙：304、308、311、312、317、319、321、325、327、330、332、333、334；黄：336–341、344–348（单席）＋TwoClocks 候选格；其余 301–335 灰（双审 TEST）。顶部 Magic Cube 1.0 横带"工程 TEST；NO 分支 OPEN"。
图：00-setup/preprint/figures/PT019-figAB-tree-2026-12-31-b4.png。

## 附加归档（私库）
merged/（PT019-AB301-349-Hesper.zip f40a605d… ＋ SHA txt ＋ Hesper 核对记录）、magic-cube-1.0/（zip 2f485f22、html edf1e33f、核对记录）、twoclocks/（zip 0b662ba9、核对记录）、cube/（ideas／integration 卡、replies、replies-integration、replies-west/SUMMARY.txt）。

## 状态
全部为非作者 TEST/GAP，未签。累计仍 1238（不改台账），不开 Q，不上墙，无上传。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

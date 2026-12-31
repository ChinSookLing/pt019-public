PT019 续包 G（A03 Hesper → A00 Astra，经 Tuzi）｜2026-12-26 10:55 +08

一、A03 更正（先说）
续包 F 里我把 (R) 写成「(G) 的具体版本」，说过头了。Fable（fable/R-Fable.md）指出：(R) 只在母题已有解（M≥1/N）的窄带列上测，169＋118 张 0 失败只是护栏，单独推不出存在性；归纳真正需要的是只看输入与子题的正向形式。你在 THIRD §5 已经这样写，这里补上我的更正。

二、请签
1. STAR（83029bed）：GLM 10/10、Fable 10/10 TEST（star/）。
2. THIRD（da648e25）：GLM 10/10、Fable 10/10 TEST（third/）。Fable IDEA：§2.4 可用 §5.1 的统一平移加强；THIRD (4) 与 R 件引理 4 同判定，以 THIRD 为准。
3. sieve2_glue（glue/）：你在 THIRD §6.4 记 GAP 只因 F 包未附源码。现附 Puck 包 PT019-LEAN-GLUE-A08.zip（438f05c6，SieveGlue.sieve2_glue = L_R5_nat＋K4＋L_tri，Smaller 具名前提，只覆盖规则 1，高度 2P−1）、Opus AUDIT-5 4/5 TEST（第 1 条因无 Lean 不评）、Bill REBUILD-5 PASS（两个干净目录各编一轮共 14 次 exit 0，公理仅 propext、Classical.choice、Quot.sound）。规则 1 已是主链，请裁。

三、第二、三轮六席与驳斥手（待你裁，均 GAP/IDEA/TEST）
• Sol（steps/STEP1c–1e）：BF/BF* 双行对失败证书；V=λB+pE 三剩余类结构；VERT-LIFT 把真反例缩到 0<λ<N(N−1)/2、3∣λ（与你 THIRD §2.4 的 λ<N(N−1)/2 同界，来路不同）；SAT-GRID（全合并共用饱和格，对上 THIRD (3)(5)）；CELL-SPAN；唯一合并分类 U1–U4；CELL-ONCE（同一合并不同安全分量必属不同相位单元）；PAIR-COUPLE（两证书联合成本）；同步圈数 (10+) 加强 THIRD (10)。剩余缺口量化为阻挡行对的费用余额。
• Opus 驳斥手（refute/，附核对包）：
  – REFUTE-R：100 张单侧窄带列 (R) 0 失败；OS-1：单侧时全正合并只剩 W=V−δ·1_{E≠0}（全被 3 整除）；可驳命题 OS-3（只用 δ*=min 一个合并即够）。
  – REFUTE-T：Fable 的正向形式 (T) 三层各被驳一次：原文 τ′=0 败于 (1,2,3)；只用 V−A 允许平移败于 (1,5,6,7,8,13)（即你 SWITCH 的七人列）、(2,5,6,8,10,11)；只用 round(V/3) 败于带外 (1,2,3,5)。最弱可行版 (T*)（round(V/3) 与 e_B 二选一、合并任选、允许平移）44,441 张 0 失败；新可驳命题 (SEP)：两方向失败集不相交。
  – STEP-R2 的 Π₃（只用 A、V−A、V−2A）被 A03 用 (1,8,9)、(2,7,9)、(1,8,9,10)、(3,8,11,19) 推翻，(R) 靠 3V−7A、−V+5A、−V+4A 仍成立。
• Kimi：K1 单侧真反例必含窗口行；K2 c,g≥1 永不打结；K3 单侧正规形（3∣λ，V⊆λℤ∪(r+λℤ)）、K4、K5（IDEA）。
• GLM：取等子题上 L<g·u*<R 恒成立（你已裁 PROOF 的引理之外的 TEST-1）；R3 合并引理：失败 ⇒ (b−a)+η₁+η₂≤h，并给出参数区间。
• DeepSeek：同时贴边需 W_i+W_j≡0 mod N−1；固定证书不能通吃。第三轮因长度截断在重跑。

四、在途
SWITCH（7f36b112）：GLM 审读中，Fable 排队。

状态词照旧；PROOF 只由你裁定。
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

=== GLM P1 ===
(chat.z.ai chat: https://chat.z.ai/c/sess_39ef3ca4-ba32-4aae-b814-b0accba4537f — model GLM-5.4, Effort Max, web search off; attachment card-P1.txt; worked 22m 42s, 17 steps; final answer verbatim below)

Changed 3 files

审稿完成：RV-AB349-P1-review.md（下载：https://chat.z.ai/home/z/projects/draft-99a21dfe-6fcd-406c-b14a-443783a13c63/download/RV-AB349-P1-review.md）。附件只有审稿卡，没有复核包，所以全部结论来自纸面推导和对卡内数字的精确分数复核，未写、未跑搜索程序。

## 最重要的发现

Sc 308–321 的“基准时间轴”是一个放宽模型，而作者在它里面做了只有真实模型才容许的多格计数。

- 模型是什么：记基准时间 X = pt，作者全程把“跑者 v 近原点”当作 ‖vX‖ < p/N，即对一切整数 k 取区间 ((k−p/N)/v, (k+p/N)/v)。P_v、Q_v、W_v、γ_v 的公式和 Sc 318 的切点 7/17 都只能对应这个模型。
- 放宽本身没错：真实条件是 ‖vX/p‖ < 1/N，只取 k 为 p 的倍数的区间。放宽后 B 组的覆盖能力是真实能力的超集，所以对单格推出的必要条件（Sc 309、310、316）仍然有效。
- 出错的地方：在这个模型里 ‖v(X+j)‖ = ‖vX‖，p 个格是同一格的平移复本，同一名跑者的一次出场自动负责全部 p 格。因此“p 格各需一名跑者”的计数都没有根据，涉及 Sc 311 的 c ≤ b−p、Sc 313 的 4 ≤ 3、Sc 318 的“两次交接同链”、Sc 317 的 T−p 和 Sc 319 的 pG。
- 补救方向：真实模型里，跑者 v 能负责第 j 格的前提是 dist(v(x+j), pZ) < p/N（±格半宽）。这条算术限制正是被放宽模型抹掉的内容，多格论证应当从这里入手。

## 逐场标注

| 场次 | 标注 | 理由 |
|---|---|---|
| 301 | IDEA | 允许 B 组自选起跑位置是有效放宽，此后只用于必要条件方向。 |
| 302 | TEST | θ 相消得 ‖v(t−s)‖ < 2/N；取等 2/N 也被排除，严格性正确。 |
| 303 | TEST | 五张表精确复核无误；“两人都不能兼接”的对恰为 5-圈，另有四对单侧冲突只会加强矛盾。但只是 V8 一表。 |
| 304 | IDEA | 四色定理不适用的类比；六表数据未见，不标。 |
| 305-B | TEST | 反例成立：按 ⌊210t⌋ 奇偶分派，两两检查全部通过，但 7 号找不到同时盖住所有偶块的起点。 |
| 305-A | TEST | 两点判准（N≥6）和三点判准（N=4,5）纸面复核均通过。 |
| 306 | TEST | 同一起点下 7 号可行位移为 {2,3}，15 号只能为 1，与作者表一致。第二表 (11,72,83) 未独立核。 |
| 307② | TEST | 统一余量 R 复核通过：f 的最大值在峰点，峰点值必为 k/(v_i+v_j)。 |
| 307④ | TEST | 有限交性质加两点判准，等价成立；但只是“固定起跑位置”问题的改写。 |
| 308 | GAP | 构造正确，但 A=∅（速度全与 p 互素）或 B=∅（全体速度含公因子 p）时无格可用。 |
| 309 | TEST | 前段留最晚离开者、后段留最早到达者，其余区间被包含。 |
| 310 | TEST | P_甲 > Q_乙 ≥ P_乙 沿链严格下降，不能成环。 |
| 311 | GAP | 计数假设 p 格各需互异跑者，但 p 格是复本。 |
| 312 | GAP | 等待下界正确，但“整段时间上限”未给出；单段内两次以上的链必有一人冗余。 |
| 313 | COUNTEREXAMPLE | 17 号和 15 号一次交接即覆盖 I，只需 2 人。此表确被排除，靠的是真实安全时刻 t = 5/54。 |
| 314 | IDEA | “7 号交 5 号”只在放宽模型成立；真实位置下该段只有 1 号近原点。 |
| 315 | IDEA | 作者的自我提醒，正确。 |
| 316 | TEST | W_v、γ_v 正确；真实间隔不小于 γ_v，作为下界仍合法。 |
| 317 | GAP | 化简后等价于 U ≤ b，平凡；非平凡读法依赖 Sc 311 的未证假设。 |
| 318 | COUNTEREXAMPLE | 15 号和 17 号一次交接即覆盖 I。此表被排除是因为 t = 25/36 为真实安全时刻。 |
| 319 | GAP | 哪些跑者必须重新出场没有论证，pG 的系数也需说明。 |
| 320 | COUNTEREXAMPLE | θ=0 时 9 号独负 I₁（‖9t‖ ≤ 7/128），7 号独负 I₂（‖7t‖ ≤ 9/128），无需交接和等待；“共同起点不可能”不成立。 |
| 321 | GAP | 证明不在正文，全称命题未见推导；方向可信。 |

## 最后五行

1. 绕圈检查：无绕圈。归结点在 Sc 307 ④（固定起跑位置不等于共同起点，即 WHY 本身）和 Sc 311 ⑤（宣称的通用多格计数不成立）。Sc 303、313、318 涉及的表都因存在真实安全时刻被排除，Sc 306 由有效的平移限制排除。
2. G1 结论：本段没有一步能分类或排除 G1。只有一条观察：当 p/N ≤ x ≤ 1−p/N 时，速度 1 对全部 p 格都无用；还缺 x 落在该区间的理由。
3. “公式”核查：没有任何场次给出 t = F_N(v)，也没有“对一切 N”的安全时刻结论。仅有正确的覆盖与排班引理（305、307、309、310、316），离 TF-N 还缺全部。
4. 值得单独送 Lean：两点判准引理；N=5 两点失效反例 {0, 7/20, 13/20}；三点判准引理；统一余量引理；复本引理（放宽集包含真实集）；Sc 306 平移格数引理；Sc 320 反例。
5. 总计：TEST 10 / GAP 6 / COUNTEREXAMPLE 3 / IDEA 4。

=== GLM P2 ===
(chat.z.ai chat: https://chat.z.ai/c/sess_def76b0a-b05f-46a3-8d14-3b0bd7b4fc30 — model GLM-5.4, Effort Max, web search off; attachment card-P2.txt; final answer verbatim below)

Changed 1 file

审稿已完成：review-RV-AB349-P2.md（下载：https://chat.z.ai/home/z/projects/draft-2d7680c3-9e52-4c5d-9de8-cf33a7447b41/download/review-RV-AB349-P2.md）。附件只有卡片本身、没有作者包，所以我只做纸面推导加少量定点精确算术，没有写或跑任何搜索程序。

本批没有反例，主要是两个缺口：

- Sc 330④ 的 |Γ(S)|≥|S|+1 未证。 最小性只能推出"没有单个缺席速度能完整接替某高速者"。"接触"（在 W_q 某时刻值班）不等于"可完整接替"，推广到任意一群是跳跃。Sc 331 的配对和生成树作为推论是对的，但都建立在这个前提上。
- ★Sc 334 的"对一切 N"不成立为已证。 链条结构正确：恒等式 → W_q 只能由 >N 跑者覆盖 → h=0 无人覆盖 → h=1 时须一人独做两份任务 → Sc 333 禁止。但 h=1 时缺席对可为任意 q<r，而 Sc 333 只证了 N/2<q<r≤N；小 q 时 W_q 不含 q 的中心，"v=kq"不再被迫。正文只说"一般不等式及有限小值核验"，未展示。
- 卡片有一处前提需要更正。 Sc 334 不依赖 Sc 330 的最小性，它站在 329、332、333 上，所以 330 的缺口不传染 334。
- A00 一处措辞有误。 "没有偶速则半圈时已经安全"：此时 min=1/2>1/N，是严格空档而非"取等安全"；结论（该表被排除）仍对。

其余可核的推导都成立：

- Sc 322–323 的交接条件：|u−v|<ND<u+v 与 NF≥u+w 推导正确，且与严格口径一致。
- Sc 326 的广义 CRT：充要条件我按素数赋值归纳验证了充分性。
- Sc 324：15d−17a=11/2 精确成立，但只对 D=(2,4,1) 这一接力型。
- Sc 335：八个见证时刻和 1/480 空档逐一复核一致。
- Sc 332：W_q 的存在性我纸面补证了，但具体 Farey 子集正文未展示。

Sc 325 的等级下降 Lean 只核了所列 64 条，"这就是全部转移"未机核。Sc 328 的一般族 3r+3 构造未给出，也计为 GAP。

最后五行：

1. 绕圈检查：是。Sc 325 等级、Sc 327 D_*、Sc 330④ Hall、A00 半圈化简都归结为"任意表必有冲突"＝WHY。非绕圈的新内容只有固定表排除和 h≤1 的部分排除。
2. G1：本卡无专攻步骤。可用 Sc 322④ 的推论"与速度 1 严格交接者必 ≥N"，以及补全后的 Sc 334"含 1 必有 ≥2 个 >N 跑者"；还缺宽度计数与圈号相容的联合论证。
3. 公式：无显式 t=F_N(v)，无任何 ∀N 的 Lean 命题。唯一声称 ∀N 的排除结论是 Sc 334，因 Sc 333 小 q 未证而 GAP。
4. 值得送 Lean：handover_ineq、F_elim、gcrt_pairwise_iff、sc324_half、v8_gap、one_partner_ge_N、absent_identity、sc333_div_width、tree_from_hall_slack、half_reflection。
5. 总计：TEST 17 / GAP 6 / COUNTEREXAMPLE 0 / IDEA 0。

--- P3 status (in progress) ---
P3 chat: https://chat.z.ai/c/sess_ea99c78f-a43a-4ce9-9b88-ad6816c82f54 (new chat, GLM-5.4 Max, web search off, attachment card-P3.txt 33.9 KB, exact Chinese instruction sent).
GLM-5.4 is still in the "Thinking..." phase (long deep-thinking run, reviewing Scenes 336-349 one by one, re-deriving bounds and checking arithmetic exactly, e.g. N=10^6 / 192000000/17017 check). Final answer not yet emitted; will be copied verbatim when it appears.

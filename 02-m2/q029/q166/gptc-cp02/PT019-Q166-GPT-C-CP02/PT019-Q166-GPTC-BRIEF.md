# PT019-Q166-GPTC-BRIEF · GPT-C 第二项任务交接卡（A49-T01 非平面支显式位成本合成）

2026-12-09（+08）｜Hesper（A03）→ GPT-C｜依据 PT019-Q166-A00（sha256 `b02e59baa482d8d66a602c476a7ede8cba23ff7fe676576dba139865994f564b`）

## 角色

你是 GPT-C，本任务只做**独立实算**：从包内冻结输入出发，自行追调用、写程序生成 A49-T01 非平面支的显式位成本表与 P₆ 非平面分项。
- 不做逻辑审稿，不评判他人证明；
- 不得宣告 PROOF。你的结果按 A00 规定记为 TEST 实算证据，证明签署另由 A00 裁定；
- 凡依赖尚未签署的引理或界（如 Q160 的 LH、BC 仍为送审），一律标「条件／候选」，并写明其签署状态与入口映射。

## 两处口径（Q166-A00 §1，原文照录）

- **α 的取值。** GPT-C v1 保留 α=m(2^B−1)，其中 m 为列数。这是按盒高取得的通用行绝对值和包络。Q160 的 LH 若在对应入口证明行绝对值和 ≤46／58，即可在该入口用较紧的 α。引用时列明 LH 的签署状态和入口映射。1,383／5,160 与 1,016／3,790 还使用了各自的向上取整与对数包络。对照须统一 m、B、R 及取整口径后逐项复算，原 TEST 表保留。
- **CL6 形状。** chain6_v7 L540 的真实入口按 dim L=1–3，最大 3×5、R≤3 录入该行。dim L=4 经固定单删后，L526 的辅助核另列 3×5、R≤3。4×5、R≤4 可留作通用保守对照，实际调用成本按各入口形状计算。v8 绑定须用其实际行号及哈希。

**本包对 §1 的行号映射**：chain6_v7 L503／L526／L540 在 chain6_v8（`inputs/src/cl6/chain6_v8.py`，`c54ee376…3d50`）中为 **L515／L538／L552**，三行文本与 v7 逐字相同（v8 在前方插入 12 行 L146 守卫，见 `chain6_v8.diff`）。dim L=1–3 的真实入口 = v8 L552；dim L=4 固定单删后的辅助核 = v8 L538。v8 绑定一律引用这些行号与上列哈希。

## 任务、输入、交付与验收（Q166-A00 §2–4，原文照录）

## 2 · 第二项选择

选候选 2，交 GPT-C **A49-T01 非平面支的显式位成本合成**，直接补 Q160 §5.3。任务从实际入口到闭证书追完整调用，并给可复算的 P₆ 非平面分项。CL7 的 W6 若重用同一冻结模块，另给从规范化到尺度恢复的外层代入表。Opus 的 Q165 继续专攻 CL6 全域实现证明。

## 3 · 输入包

由 Hesper 附完整 SHA256SUMS，提供获准转入公司账户的最小冻结包：

| 输入 | 用途 |
|---|---|
| Q159-A00、Q160-A02 §5.3 与 P₆ 定义、Q166-A00 | 位模型、接口缺口与计数口径 |
| Q084-A00 §1、Q070-A00 §1 与 Q144-A00、Q157-A00 | 消元、HKZ／LLL、Fraction 位长及中心分母的已签上界 |
| Q122-A03、Q161-A03 与 L146 链级见证、当前路径表 | 网格候选计数及实际执行分支 |
| 现行 A49-T01 冻结包（selector.py、lattice.py、finite.json、poly45 及清单）、cl7load v3.1 和实际 CL6／CL7 包装器片段 | 静态调用追踪、负例与差分复算 |
| Q109／Q111／Q161 中与非平面相关的样例及证书日志 | 绑定回放与闭端点验收 |

WEB OFF，Python 标准库，本地只读冻结件。

## 4 · 实算、交付与验收

1. 逐出口追 finite、rank4、rank3-Z14、middle-babai 及 low_relation 的 rank3／rank2／rank1。给一次调用中 HKZ 各级、LLL、SVP、补全、三组 centre_grid、time_at 投影与闭验收的次数。平面出口标明与非平面共有的前缀及移交位置。
2. 以规范化输入最大位长 b 为变量，给整数、Fraction 存储值与未约分暂态的位长上界。固定表的读取、位掩码运算和最低公共位读出按冻结表大小计量，并标明一次加载与每次调用的成本。显式合成各非平面出口的 P₆ 分项，区分固定常数与随 b 增长的项。任一界仍欠证明时保留条件式并指出第一条缺口的行号、入口与所需引理。
3. 交 `PT019-Q166-GPT-C.md`、`a49_cost.tsv`、`recalc.py`、回放日志和输入／输出 SHA256SUMS。每行须有冻结定位、调用最大次数、最大操作数位长、原语成本及证据级别。脚本单命令重建确定性表。插桩记录可用于发现漏项，签界以推导为据。
4. Hesper 核版本、可达调用与基线回放；DeepSeek 独立复算网格三数、至少一条 HKZ／LLL 重路径及 finite 位掩码成本；GLM 审合成与入口覆盖，A00 裁签。允许以具名缺口交部分成果，现有运行证据记 TEST。

**交期（+08）**：12/12 18:00 交调用计数与首个完整分支；12/19 18:00 交整包；12/23 18:00 前补独立复算发现的差异，留在 12/26 重置到期前完成复核。

## 输入包

本卡随附 `PT019-Q166-GPTC-PACK.zip`。解压后在包根目录执行 `sha256sum -c SHA256SUMS`，全部 OK 再开工。文件清单、SHA-256 与相关行号见下方索引及包内 `INDEX.md`。所有输入件均为冻结件逐字节副本，不得修改；如需注释，写在你自己的文件里。

基线已核（Hesper，TEST）：在 `inputs/a49/` 目录用 `python3 -I -S -B` 直接导入 `selector`，`select((111,166,238,277,336))` 得 `218909/858438`、rank2，`select((69,102,104,183,254))` 得 `39148/61993`、rank3，与 `logs/q161/run/chain6.a49.tsv` 前两行逐字一致。可在此基础上自做插桩（计数用），签界以推导为据。

### 关键入口定位（速查）

| 项 | 文件 | 行 |
|---|---|---|
| A49 入口 `select`（finite 判定 L193，补位、归一化） | `a49/selector.py` | L182–197 |
| finite 查表 `short_input`／`finite_table`（表 = `a49/finite.json`） | `a49/selector.py` | L44–52／L39–41 |
| 非平面出口 `geometric`：rank4 L160、rank3-Z14 L167、middle-babai L175（plane-middle L179 移交平面） | `a49/selector.py` | L153–179 |
| `low_relation`：rank3 L128、rank2 L141、rank1 L149；网格 L135／L144／L146（plane-low L150 移交平面） | `a49/selector.py` | L122–150 |
| `centre_grid`（三组网格 G1／G2／G3） | `a49/selector.py` | L85–103 |
| `time_at` 投影与取模 | `a49/selector.py` | L63–68 |
| `centred`／`first_center`／`safe`（闭验收） | `a49/selector.py` | L55–60／L71–82／L29–35 |
| `hkz`（含 `shortest_coeff` 枚举 L140–166，`visit` L147–163） | `a49/lattice.py` | L169–188 |
| `lll` | `a49/lattice.py` | L118–137 |
| `kernel`／`affine_integer`／`bezout`／`egcd` | `a49/lattice.py` | L72–73／L41–69／L32–38／L22–29 |
| `image_basis`／`gso`／`project`／`dual`／`nearest`／`lift_projection` | `a49/lattice.py` | L95–115／L76–86／L89–92／L195–205／L208–213／L216–220 |
| 加载器 `CL7.a49_select`（finite 表一次加载 L363） | `loader/cl7load.py` | L373–377（CL7 L343–390；MANIFEST["a49"] L36–45） |
| CL6 包装 `certify2` → `CL.a49_select` | `src/cl6/chain6_v8.py` | L236–253（调用 L246；闭验收 L252） |
| CL7 W6 外层：`w6_time`（规范化 → `a49_w6` → 尺度恢复） | `src/cl7/cl7bind.py` | L72–93（`a49_w6` L61–70） |
| CL7 调用点 | `src/cl7/g2cl7.py`／`src/cl7/threefcl7.py` | `w6` L33–48（L44）、`umn_r7` L75／`certify` L50 |

### 文件索引

| # | 包内路径（inputs/ 下） | 仓库原路径 | SHA256 | 字节／行 | 用途 | 相关定位 | 原 SUMS |
|---|---|---|---|---|---|---|---|
| 1 | `docs/PT019-Q159-A00.md` | `02-m2/q029/q159/PT019-Q159-A00.md` | `05d41cbc9c0b349a4e50bbd37b350115207ce0403397f463b8d2e7f9af14f47c` | 3936／39 | S1 位成本模型（整数原语计价）；逐项签署 | §1 S1–S6 L7–17；§2 L18–34 | q159/SHA256SUMS OK |
| 2 | `docs/PT019-Q160-A02.md` | `02-m2/q029/q160/PT019-Q160-A02.md` | `79de618b0cfd6428d3ed84df734812d9c608dd2abc4e064f7138f77fca25d1e2` | 22211／360 | BC 合成引理、Φ(β)、P₆／P₇ 定义与数值；A49 非平面缺口 | §2.2 Φ(β) L113–133；§3 BC L134–162；§4.6 L232–247；§5 L248–285（P₆ L261；§5.3 L277–285） | q160/SHA256SUMS OK |
| 3 | `docs/PT019-Q166-A00.md` | `02-m2/q029/q166/PT019-Q166-A00.md` | `b02e59baa482d8d66a602c476a7ede8cba23ff7fe676576dba139865994f564b` | 3716／39 | 本任务裁定：两处口径、第二项选择、输入包、交付验收 | §1 L7–10；§2 L12–14；§3 L16–28；§4 L30–37 | q166/SHA256SUMS OK |
| 4 | `docs/PT019-Q084-A00.md` | `02-m2/q029/q084/PT019-Q084-A00.md` | `043b556a6536b7963e3943f579c33350b6a889144dabcd53f62e3cd2fe47d78c` | 2859／34 | a3 冻结实现 PROOF；加载器 v3.1 工程验收 | §1 L7–17；§2 L18–21 | —（见说明） NOSUMS |
| 5 | `docs/PT019-Q070-A00.md` | `02-m2/q029/PT019-Q070-A00.md` | `4b4352fa9473831253ee3acb8fdf3a456806ac3d9c5505ede8208fa3f26bc544` | 4513／41 | G3 迭代上界（HKZ／LLL／c6 扫描口径）、加载裁定 | §1 L7–14；§2 L15–20；§4 L25–34 | —（见说明） NOSUMS |
| 6 | `docs/PT019-Q144-A00.md` | `02-m2/q029/q144/PT019-Q144-A00.md` | `896be4ec762aea3e4f828e755ba2f8f9c0f9242c37effbe26644fb69fad6ade4` | 2086／21 | LN／LLL／GJ／PL 分项 PROOF（含 Fraction 位长） | L7–10 | q144/SHA256SUMS OK |
| 7 | `docs/PT019-Q157-A00.md` | `02-m2/q029/q157/PT019-Q157-A00.md` | `88260645141862d296c6845ae33c4d1db8b8b9c7c4d754d322c78c3b4fa7583b` | 2338／27 | 现行中心分母按支签署（非平面 D₀≤24g‖U‖²；finite D₀≤876g） | §1 L7–10；§2 L11–18 | q157/SHA256SUMS OK |
| 8 | `docs/PT019-Q122-A03.md` | `02-m2/q029/q122/PT019-Q122-A03.md` | `e2a430c3b13542fdbd4e447fa6870b70b5614ad92525aa097110d9fc5f23f6c7` | 7255／47 | A49 真实调用图；centre_grid 三数 G1–G3 依据 | §1 L8–17；§2 L19–25 | q122/SHA256SUMS OK |
| 9 | `docs/PT019-Q161-A03.md` | `02-m2/q029/q161/PT019-Q161-A03.md` | `c67498b599c257865974b4d796d28d2db9c23fe2c3677a6a080f56e14ec6e5a6` | 14541／138 | L146 可达见证（A49 接口 200/200、链层 6/6）；chain6_v8 绑定 | §0 L7–14；§4 L95–121；§6 L130– | q161/SHA256SUMS OK |
| 10 | `docs/PT019-M2-PATHTABLE-v1.3.md` | `02-m2/q029/q158/PT019-M2-PATHTABLE-v1.3.md` | `ceaa31e276147a0d7774589356799089cddb3aa006e9145013d8ec1519d9549b` | 75299／306 | 当前路径表 v1.3（6.9／7.5 A49 入口；§4 A1–A5、G1–G4、P1–P4） | 6.9 L48；7.5 L68；7.7–7.9 L70–72；§4 L130–177（A1 L134、A4 L137、L 加载器 L139、§4.1 L143–149、§4.2 G1–G4 L155–158）；§4.7 L209–227 | q158/SHA256SUMS OK |
| 11 | `docs/PT019-Q122-A49-CALLGRAPH.tsv` | `02-m2/q029/q122/PT019-Q122-A49-CALLGRAPH.tsv` | `d2a55f01fcecea9e8358f58d07405d82748f97b77b63dbb452735fd060c711c0` | 5544／43 | A49 调用图全表（Q122） | 整件 | q122/SHA256SUMS OK |
| 12 | `a49/selector.py` | `02-m2/q029/q093/hesper/pkg_v2/selector.py` | `43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad` | 7002／214 | A49-T01 selector v0.1（入口） | Selection L22–26；safe L29–35；finite_table L39–41；short_input L44–52；centred L55–60；time_at L63–68；first_center L71–82；centre_grid L85–103；plane_time L106–112；reduced_plane L115–119；low_relation L122–150（rank3 L128、L135 网格、rank2 L141、L144／L146 网格、rank1 L149、plane-low L150）；geometric L153–179（rank4 L160、rank3-Z14 L167、middle-babai L175、plane-middle L179）；select L182–197（finite 判定 L193） | q093/SHA256SUMS OK |
| 13 | `a49/lattice.py` | `02-m2/q029/q093/hesper/pkg_v2/lattice.py` | `da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb` | 6846／220 | A49 格算法 | egcd L22–29；bezout L32–38；affine_integer L41–69；kernel L72–73；gso L76–86；project L89–92；image_basis L95–115；lll L118–137；shortest_coeff L140–166（visit L147–163）；hkz L169–188；coordinates L191–192；dual L195–205；nearest L208–213；lift_projection L216–220 | q093/SHA256SUMS OK |
| 14 | `a49/poly45.py` | `02-m2/q029/q093/hesper/pkg_v2/poly45.py` | `a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e` | 2926／58 | poly45 v2（a9ce1a4c…，迭代 egcd；平面支，仅作前缀／移交参照） | egcd L6–9；clip L10–26；polygons L27–41；rule L42–56 | q093/SHA256SUMS OK |
| 15 | `a49/finite.json` | `02-m2/q029/q093/hesper/pkg_v2/finite.json` | `ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72` | 450183／1 | 冻结有限表（finite 支；D_tab=876） | 单行 JSON，450,183 字节 | q093/SHA256SUMS OK |
| 16 | `a49/zip/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip` | `02-m2/q029/q109/run/zips/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip` | `a67b381d087f3cf3ea6fbede520390f6fdd0c45fff6e956de06cd4507ab7bff6` | 48881／212 | 现行 A49 包原 zip（cl7load 载入时核 zip 成员） | 成员 5：selector／lattice／poly45／finite.json／Q109-NOTE.txt | q109/SHA256SUMS OK |
| 17 | `loader/cl7load.py` | `02-m2/q029/g3/q067v3/cl7load.py` | `7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0` | 23379／390 | cl7load v3.1（7272416b…）：完整 SHA＋zip 成员＋AST 闸＋能力代理 | MANIFEST["a49"] L36–45；_read_pinned L94–110；Package L113–331（_gate L163–193）；_cert L334–340；CL7 L343–390（__init__ L345–371，finite_table 预载 L363；a49_select L373–377） | g3/q067v3/SHA256SUMS OK |
| 18 | `src/cl6/chain6_v8.py` | `02-m2/q029/q161/chain6_v8.py` | `c54ee37608a73ef8285758ae22bab20b8e80c9ed0e4ff3efcc01d17f8a773d50` | 44769／719 | CL6 现行链（Q161，c54ee376…）：A49 调用包装 | A49 重绑 L103–122（cl7load 钉 L103–104；_RELOC L108–112；poly45 v1→v2 内存改钉 L113–122）；certify2 L236–253（CL.a49_select L246；闭验收 L252）；_chain L481–（int_kernel L515）；handle L529–556（dim L=4 单删辅助核 L538；dim L=1–3 主核 L552） | q161/SHA256SUMS OK |
| 19 | `src/cl6/chain6_v8.diff` | `02-m2/q029/q161/chain6_v8.diff` | `08b1bf01e92104948c10bd9e0723ff9a2e61ac7440ac5d44294bd080a584e755` | 2663／34 | chain6_v7 → v8 差异（L146 守卫；行号 +12） | 整件 | q161/SHA256SUMS OK |
| 20 | `src/cl7/cl7bind.py` | `02-m2/q029/q132/cl7chain_v4/cl7bind.py` | `d0d86517118ffd5e22557ae248a949c8d522725f5de0c44d8c5f2fe727f5a822` | 6176／98 | CL7 W6 绑定：a49_w6／w6_time（规范化→A49→尺度恢复） | 加载与 v2 改钉 L22–51；a49_w6 L61–70（域检 L63–65；CL.a49_select L66）；w6_time L72–93（|v|、去重 L77、/gcd L82–83、补位 L84–86、排序 L87、闭证书 L90、t=t′/g L91、原值 1/6 验收 L92） | q132/SHA256SUMS OK |
| 21 | `src/cl7/g2cl7.py` | `02-m2/q029/q132/cl7chain_v4/g2cl7.py` | `9c0c4d1b6487846772f5df5936d14fdffd059c5df365e1183c36f42b7a0f58fe` | 11173／206 | CL7 ZR 链 W6 中心调用点 | w6 L33–48（CLB.a49_w6 L44）；umn_r7 L50–78（w6 L75）；mode_w6 L194– | q132/SHA256SUMS OK |
| 22 | `src/cl7/threefcl7.py` | `02-m2/q029/q132/cl7chain_v4/threefcl7.py` | `9f7f23c557045704824a3fce0c9b2bdc2d87d685a8f770f0dc6aa36a9dca5802` | 5765／91 | CL7 dim L=5 单删／rank-2 UMN 中心调用点 | certify L48–59（CLB.w6_time L50；d4.witness L56） | q132/SHA256SUMS OK |
| 23 | `src/cl7/d4cl7.py` | `02-m2/q029/q132/cl7chain_v4/d4cl7.py` | `91d2f18acf1fb00a98635155b594c1a1ab9343d6cb65c18a15bef57e5ca07807` | 4806／76 | CL7 table 支 witness（R7，平面；非 A49，仅移交参照） | witness L26–32 | q132/SHA256SUMS OK |
| 24 | `src/cl7/dispatch7.py` | `02-m2/q029/q132/cl7chain_v4/dispatch7.py` | `8b43b6158c88bd0d599988394f62202f3aea2920b162acceb5be9c4be0b166d4` | 3390／57 | CL7 分派入口 | dispatch7 L30–57 | q132/SHA256SUMS OK |
| 25 | `src/q160/bc160.py` | `02-m2/q029/q160/bc160.py` | `7dec989d7bd302098208161082f29b54e3445adfae2e4cdeaf877c501b945263` | 25991／488 | Q160 位成本合成脚本（P₆／P₇ 生成；comp_a49_plane 等） | PHI L68；comp_centre L192；comp_a49_plane L222；chain L275；mode_bc L292 | q160/SHA256SUMS OK |
| 26 | `src/q160/bc.out` | `02-m2/q029/q160/bc.out` | `b5b028c35b85c98a3649a389c48e0d45173e2cea7bbbb8ccd710f0b43ef3ed2b` | 4936／86 | bc160.py bc 输出（P₆／P₇ 系数与数值） | 整件 | q160/SHA256SUMS OK |
| 27 | `logs/q109/run/out/chain6.a49.tsv` | `02-m2/q029/q109/run/out/chain6.a49.tsv` | `eb48b8568d76284236617a421b459218f7cac35133e7ad6d6b68b36f83b4f269` | 2158／55 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 28 | `logs/q109/run/out/chain6b.a49.tsv` | `02-m2/q029/q109/run/out/chain6b.a49.tsv` | `d76d81158ea2c7a9cd63ac8abec2cacbbba34d2340490a045cbb5c711ee3e271` | 1951／50 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 29 | `logs/q109/run/out/chain6s.a49.tsv` | `02-m2/q029/q109/run/out/chain6s.a49.tsv` | `13379f845343f16ed5f517de317d1056f97da5de0a31cb075263719dc8ccfd97` | 2206／56 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 30 | `logs/q109/run/out/edge.a49.tsv` | `02-m2/q029/q109/run/out/edge.a49.tsv` | `359f5f890084015d2058f60f50dc7602b9a22a79ac9120f5e75b913e982fc6ff` | 5156／144 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 31 | `logs/q109/run/out/chain6.out` | `02-m2/q029/q109/run/out/chain6.out` | `1373e62f5741cedc06940037c14596237a07c6f9f0c426e19e487eccc5469b9f` | 10522／59 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 32 | `logs/q109/run/out/chain6b.out` | `02-m2/q029/q109/run/out/chain6b.out` | `89c8d3f558c865f57bf3ae74defc3b2fee1846365fc63a2bb1c3d2ea5cf731e5` | 9473／59 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 33 | `logs/q109/run/out/chain6s.out` | `02-m2/q029/q109/run/out/chain6s.out` | `efaeee28592ea5cc7f7012262f1a9db79c6f7f88a5fbc21cf8c05fb8912ecbfc` | 11790／69 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 34 | `logs/q109/run/out/edge.out` | `02-m2/q029/q109/run/out/edge.out` | `d9dd22808176f6504a310eeb31a65dc3824e7e7addd42e2b716cc985cfa2f883` | 667／4 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 35 | `logs/q109/run/out/e0.out` | `02-m2/q029/q109/run/out/e0.out` | `22dced5739d35b9168ed8e9c6d38f64feedbfdfc85306bba4096f5d2aa381174` | 109／1 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 36 | `logs/q109/run/out/chain6.fchk.tsv` | `02-m2/q029/q109/run/out/chain6.fchk.tsv` | `b2075fd7ce1b46f78cf5518bfdaf80759eb511b132675ea05c99a0ddba375361` | 1964／22 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 37 | `logs/q109/run/out/chain6b.fchk.tsv` | `02-m2/q029/q109/run/out/chain6b.fchk.tsv` | `e2873a6acb485f2398aba355a01aa182ba08ceb8a308c91e2ca2af9df179431b` | 1439／16 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 38 | `logs/q109/run/out/OUT.sha256` | `02-m2/q029/q109/run/out/OUT.sha256` | `2eb51fda1615858eeb1ba685424154fd6491d9ac53f3b6306d2d971d9b5a03ab` | 2144／27 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 39 | `logs/q109/run/out/rc.txt` | `02-m2/q029/q109/run/out/rc.txt` | `da201b7fc076f3a6729cf55e03db33794674df0c560cb033959b9ceeba0a82a7` | 145／8 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 40 | `logs/q109/logs/cl7_45.tsv` | `02-m2/q029/q109/logs/cl7_45.tsv` | `4d73078c67dcaa7baa9eafb4e5e136eee411deff635c4599eb8896c97d052bb1` | 2235／37 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 41 | `logs/q109/logs/cl7_46.tsv` | `02-m2/q029/q109/logs/cl7_46.tsv` | `35238866c0eb0dd30022c8692316bb1aa15ee555f4e59f120e3b2bfb72bbb257` | 2239／37 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 42 | `logs/q109/logs/cl7_45.tsv.stdout` | `02-m2/q029/q109/logs/cl7_45.tsv.stdout` | `f7fa715869745f2f03358959a492b325494c8df9741513b033461c931128200e` | 2913／14 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 43 | `logs/q109/logs/cl7_46.tsv.stdout` | `02-m2/q029/q109/logs/cl7_46.tsv.stdout` | `88b6806ea8aa7326ac884ce65595728cd87aa62c48234a807a8e6340c8258c2f` | 2946／14 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 44 | `logs/q109/logs/cl7sum109.out` | `02-m2/q029/q109/logs/cl7sum109.out` | `25d5c346517b4e2a71f6c289652464211c99ddfd891f3836d035aabe625f7991` | 690／3 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 45 | `logs/q109/logs/compare109.out` | `02-m2/q029/q109/logs/compare109.out` | `5142ed1a2f04d82f0935f8b35f03c18d73e7b758ca0ffbe636a5c6708711b8d9` | 1995／35 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 46 | `logs/q109/logs/rc_cl7.txt` | `02-m2/q029/q109/logs/rc_cl7.txt` | `77951f00b93752f865ca58e305673b669d90167076279aff2923818fd32994a1` | 51／3 | Q109 回放（CL6 chain6_v6 + CL7 cl7_45／46；A49=poly45 v2） | 整件 | q109/SHA256SUMS OK |
| 47 | `logs/q111/chain45.calls.tsv` | `02-m2/q029/q111/logs/chain45.calls.tsv` | `c99febaeb5d6b68d31277312ad590ffdf2710c3648b107f671abbfcc06b9eb58` | 2748／72 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 48 | `logs/q111/chain45.stats` | `02-m2/q029/q111/logs/chain45.stats` | `6c799965d2e5eaaa903435bd1eb03b28863f8452b1656701713b4064611012cb` | 1215／41 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 49 | `logs/q111/chain45.out` | `02-m2/q029/q111/logs/chain45.out` | `b2dbfdc9361fa66c45bbcf7d17df806a2fe5f56925a83f470fed820016fc0d55` | 5512／26 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 50 | `logs/q111/chain46.calls.tsv` | `02-m2/q029/q111/logs/chain46.calls.tsv` | `1b2be9e62f35032768c1a8b085ca65ddf212dba73c318219aa08459e8b2ce250` | 2661／71 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 51 | `logs/q111/chain46.stats` | `02-m2/q029/q111/logs/chain46.stats` | `045a7e6c965b013b6dcb41332952238bd86656f145153b9ca87d0f615de05f21` | 1141／38 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 52 | `logs/q111/chain46.out` | `02-m2/q029/q111/logs/chain46.out` | `b663f719f7ced5bdd580e6a26b52693cbdf5a8dd4c66148c1b8c08e9b43e1853` | 5500／26 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 53 | `logs/q111/w6.calls.tsv` | `02-m2/q029/q111/logs/w6.calls.tsv` | `a19adab462f8e2627ea27aefdfdb6806d024bd28689358e50695bc895b44bc2c` | 75946／2002 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 54 | `logs/q111/w6.stats` | `02-m2/q029/q111/logs/w6.stats` | `817e999cd9849db21d585a19a8651e777b2cc539ee7bf23c38f9b2e532996860` | 1027／33 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 55 | `logs/q111/w6.out` | `02-m2/q029/q111/logs/w6.out` | `8ce711255f5b13c8056e30b27d3fc8e5dc110353c3ce10da73c88761c224e3c7` | 152／1 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 56 | `logs/q111/edge.calls.tsv` | `02-m2/q029/q111/logs/edge.calls.tsv` | `f6054919f3209453182c0fc84ba307c3b074d139d1ae15cf1017b4fe0d939f2b` | 98543／3175 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 57 | `logs/q111/edge.stats` | `02-m2/q029/q111/logs/edge.stats` | `f9e6205aba2b3f7aa4240d0ee783058bb92541e78d42d98873192d92800d8e5b` | 941／29 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 58 | `logs/q111/edge.out` | `02-m2/q029/q111/logs/edge.out` | `f58392c0a57bb5bbe1a62e341bf97e6233b38ff7806e55742a9c9cfe2d21cfb1` | 211／1 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 59 | `logs/q111/stress.stats` | `02-m2/q029/q111/logs/stress.stats` | `dca956d4901f91ab996e607c794908c12f6ddd0178ba6865864b23f752098cf8` | 1018／33 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 60 | `logs/q111/stress.out` | `02-m2/q029/q111/logs/stress.out` | `e7e3d65058c946752a6644f2338b36c0b6b9f39aa0ac23cf9cf0194e27894323` | 590／3 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 61 | `logs/q111/compare111.out` | `02-m2/q029/q111/logs/compare111.out` | `fd419a60e61345bd284b1307480d82c9ec6b28a3dae9e0dc766acfed5a08de1e` | 5787／22 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 62 | `logs/q111/rc.txt` | `02-m2/q029/q111/logs/rc.txt` | `be3d1059880267c28ea196b8b8f02c25eeb58bc9ad4d8a5ebbeed33dd6cb8f6a` | 90／5 | Q111 CL7 真实 a49_select 调用记录（chain45／46、w6、edge、stress 统计） | 整件 | q111/SHA256SUMS OK |
| 63 | `logs/q161/run/chain6.a49.tsv` | `02-m2/q029/q161/logs/run/chain6.a49.tsv` | `04bf0af7891b671dd690c0f0bd27a9b3ed8935aee1e1cc67b56fac9783aab9fc` | 802／19 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 64 | `logs/q161/run/chain6b.a49.tsv` | `02-m2/q029/q161/logs/run/chain6b.a49.tsv` | `6b7b82778789f0e04e355b6e8b4911950ea4f5f22c19c9c502f1f2e75082acd9` | 562／14 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 65 | `logs/q161/run/chain6s.a49.tsv` | `02-m2/q029/q161/logs/run/chain6s.a49.tsv` | `8bb3ae5ba4afe144c9b56b721eb41d71826f4ab15a6130555920358641570f86` | 850／20 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 66 | `logs/q161/run/edge.a49.tsv` | `02-m2/q029/q161/logs/run/edge.a49.tsv` | `359f5f890084015d2058f60f50dc7602b9a22a79ac9120f5e75b913e982fc6ff` | 5156／144 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 67 | `logs/q161/run/chain6.out` | `02-m2/q029/q161/logs/run/chain6.out` | `0646d885402e6428e7fe71b803b70058e49e82b140f1990fe458a239ae1cb372` | 10934／59 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 68 | `logs/q161/run/chain6b.out` | `02-m2/q029/q161/logs/run/chain6b.out` | `7750c326803347b002fae8a112cfbeef75c79bda4c66314454f38dbe67984f24` | 9891／59 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 69 | `logs/q161/run/chain6s.out` | `02-m2/q029/q161/logs/run/chain6s.out` | `94e2dfd1b3ee5b691bd77587cc4b16b2650d7b7b8b821795492f5a32f751cdb1` | 12198／69 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 70 | `logs/q161/run/edge.out` | `02-m2/q029/q161/logs/run/edge.out` | `d9dd22808176f6504a310eeb31a65dc3824e7e7addd42e2b716cc985cfa2f883` | 667／4 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 71 | `logs/q161/run/e0.out` | `02-m2/q029/q161/logs/run/e0.out` | `22dced5739d35b9168ed8e9c6d38f64feedbfdfc85306bba4096f5d2aa381174` | 109／1 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 72 | `logs/q161/run/chain6.fchk.tsv` | `02-m2/q029/q161/logs/run/chain6.fchk.tsv` | `b2075fd7ce1b46f78cf5518bfdaf80759eb511b132675ea05c99a0ddba375361` | 1964／22 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 73 | `logs/q161/run/chain6b.fchk.tsv` | `02-m2/q029/q161/logs/run/chain6b.fchk.tsv` | `e2873a6acb485f2398aba355a01aa182ba08ceb8a308c91e2ca2af9df179431b` | 1439／16 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 74 | `logs/q161/run/chain6.err` | `02-m2/q029/q161/logs/run/chain6.err` | `d29b31f49e1fd186bf744b2392401603f21b610eae0567401be895f791d172d5` | 315／2 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 75 | `logs/q161/run/OUT.sha256` | `02-m2/q029/q161/logs/run/OUT.sha256` | `5b36c827039c89f71db76cd27c4fc9c632a447749f407bc3ad505496093de738` | 2389／30 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 76 | `logs/q161/run/rc.txt` | `02-m2/q029/q161/logs/run/rc.txt` | `9dcbc601b40e79eeff660f59f81cd9fd023b94a8833e3427871be546b5ff19b3` | 146／8 | Q161 chain6_v8 七条命令中 A49 相关输出（a49.tsv、out、fchk 闭验收、OUT.sha256） | 整件 | q161/SHA256SUMS OK |
| 77 | `logs/q161/l146/chainwit161.err` | `02-m2/q029/q161/logs/l146/chainwit161.err` | `a314a743edfcfc1bbb5b1109a560212fae91cfcfa179d6beaac768552a5fa8f3` | 313／2 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 78 | `logs/q161/l146/chainwit161.out` | `02-m2/q029/q161/logs/l146/chainwit161.out` | `ae5999ebdfd833d1521698a1fd3adfbbdea9917e05c9bff37802b2550b3ad945` | 836／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 79 | `logs/q161/l146/reach_s2.json` | `02-m2/q029/q161/logs/l146/reach_s2.json` | `3d2bef47c8fc58ff70fb7fda67f97f8ada1ff7bfe0cec58f665ad4091614cfe3` | 4171／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 80 | `logs/q161/l146/reach_s3.json` | `02-m2/q029/q161/logs/l146/reach_s3.json` | `729a44e18191db00aaa0c24cd09c31aba0a2f63b977673fc6bde88c2e9c9b3d2` | 4054／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 81 | `logs/q161/l146/realize161.out` | `02-m2/q029/q161/logs/l146/realize161.out` | `c74e24e7c1f6029febf150b7c00124a43121807568b92b1813e8a4c0eebe81e7` | 147／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 82 | `logs/q161/l146/resid161.out` | `02-m2/q029/q161/logs/l146/resid161.out` | `58259d4215e0d418e42f0442a93132bbf98ec8e79a74aa3ffef9e2d828315bff` | 1174／5 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 83 | `logs/q161/l146/rs_s2.out` | `02-m2/q029/q161/logs/l146/rs_s2.out` | `9138460cbfd650cbb2be914e963cbe7b0b92e6a07081e969f3ee0e9cfb4ae2e8` | 1207／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 84 | `logs/q161/l146/rs_s2_small.out` | `02-m2/q029/q161/logs/l146/rs_s2_small.out` | `34c106ec430124aba1564d7aadbe4bf1a0efa244bc12f4ab35cde20d9d2612f6` | 41751／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 85 | `logs/q161/l146/sel_plane5_12.out` | `02-m2/q029/q161/logs/l146/sel_plane5_12.out` | `992d7103f645a0c6db0d8db78209b79c421b773cde632e507a87cec4c6ab52a9` | 389／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 86 | `logs/q161/l146/sel_plane5x_13.out` | `02-m2/q029/q161/logs/l146/sel_plane5x_13.out` | `bb974cc0e49928815e80957abb1b92689c42c971da0b8f6a946c0f0cda9da5e9` | 393／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 87 | `logs/q161/l146/sel_plane_11.out` | `02-m2/q029/q161/logs/l146/sel_plane_11.out` | `9182ea6ee86f8f015dceaca1d7d0c83ec89c23a985aa6168e157c3cb9414920a` | 389／1 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 88 | `logs/q161/l146/torus161.out` | `02-m2/q029/q161/logs/l146/torus161.out` | `c5226c2c2a54b19f52ae92952c0ce586310e9a78eeecbb1d04fcda4c7b1f1191` | 371／4 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 89 | `logs/q161/l146/witreplay161.out` | `02-m2/q029/q161/logs/l146/witreplay161.out` | `8c1188b01d2d4f756b5a1de3d32fbd01e93f23aa7843e9e824001e598524ab57` | 1357／7 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 90 | `logs/q161/l146/witv161.out` | `02-m2/q029/q161/logs/l146/witv161.out` | `145a4224f7efd2785f841e1da3b7e0d90a538dfcfe0af67a6d3caaa59bb39dc7` | 55081／201 | Q161 L146 见证记录 | 整件 | q161/SHA256SUMS OK |
| 91 | `src/q161wit/witv161.py` | `02-m2/q029/q161/witv161.py` | `48adcc36b8918926e7bf6b3c4316f99699c8f210ad3e7daf948e9a274684ddfa` | 2487／35 | Q161 L146 见证脚本（读码／重放参照） | 整件 | q161/SHA256SUMS OK |
| 92 | `src/q161wit/chainwit161.py` | `02-m2/q029/q161/chainwit161.py` | `ca7d101deab35a2839abf9b71d262576e44d05c49a3a55b16b1eae8473e389d5` | 1927／31 | Q161 L146 见证脚本（读码／重放参照） | 整件 | q161/SHA256SUMS OK |
| 93 | `src/q161wit/witreplay161.py` | `02-m2/q029/q161/witreplay161.py` | `b05bd7117087133dafb52c0c6c889540aca3aaeefcbc0cc6d6f49bb0084e51c7` | 1901／25 | Q161 L146 见证脚本（读码／重放参照） | 整件 | q161/SHA256SUMS OK |
| 94 | `src/q161wit/reachsel161.py` | `02-m2/q029/q161/reachsel161.py` | `9d2d28a664d19735129bf3e51654cdf0ec058398c7e9c342b517f05ef47c175d` | 1806／30 | Q161 L146 见证脚本（读码／重放参照） | 整件 | q161/SHA256SUMS OK |
| 95 | `a49/Q109-NOTE.txt` | zip 成员（#16） | `35e9d23b3317dfbb0cfef158deffd2176c2c633ee5065beed84f8f8096a622cd` | 237／3 | Q109 包说明（现行 A49 包的来源注记） | 整件 | zip 成员 OK |

### 核对说明

- **原目录无 SHA256SUMS 的两件**：`PT019-Q084-A00.md`（`q084/` 无 SUMS）与 `PT019-Q070-A00.md`（`q029/` 根目录无 SUMS）。已改与仓库内其他冻结登记交叉核对：Q084-A00 `043b556a…d78c` 与 `q087/MANIFEST.txt` L18 及 `q087/PT019-Q087.md` L4 相同；Q070-A00 `4b4352fa…c544` 与 `g3/q067v3/PT019-Q078-DEPS-v3.tsv` L32 相同。
- **A49 包绑定**：`a49/` 四件 = zip `a67b381d…bff6` 的成员逐字节（已核），selector `43310791…`、lattice `da729a71…`、finite.json `ac9e2b95…` 与 cl7load v3.1 MANIFEST L40–43 所钉一致；poly45 为 v2 `a9ce1a4c…`。**注意**：cl7load.py 文件本身静态钉的是 poly45 v1 `22fa8940…` 与原 PT008 zip `f2a09e12…`；现行链由 `chain6_v8.py` L113–122 与 `cl7bind.py` L33–47 **在内存中**改钉为 v2 zip／poly45（cl7load 文件不变，仍核完整 SHA、zip 成员、AST 闸）。包内无单独的 A49 清单文件：清单 = cl7load MANIFEST["a49"] L36–45 ＋上述内存改钉 ＋ `Q109-NOTE.txt`。
- **CL6 形状口径行号（Q166-A00 §1）**：chain6_v7 L503／L526／L540 在 v8 中为 **L515／L538／L552**（v8 在其前插入 12 行守卫；三行文本逐字相同，可对 `chain6_v8.diff` 核）。dim L=1–3 主核 = v8 L552；dim L=4 单删辅助核 = v8 L538。
- **可运行性**：`a49/` 可直接用 `python3 -I -S -B` 在该目录导入 `selector`（selector 读同目录 finite.json；lattice、poly45 同目录）。`loader/cl7load.py`、`src/cl6/`、`src/cl7/`、`src/q161wit/` 依赖未入包的冻结树（q052／q058 m2_first、zrd4、umn、chain6、C45 读取器、F5-INT 包等）及其 MANIFEST 路径，**只供读码定位，不要运行**。`src/q160/bc160.py` 的 `bc` 模式为纯计算，可参照。
- **日志为代表性子集**（控制包体）：纳入 A49 相关的 `*.a49.tsv`、`.out`、`fchk`（闭验收）、`OUT.sha256`、`rc.txt`、Q111 `*.calls.tsv`／`.stats`、Q161 `l146/` 全部。**未纳入**：zr7／zr8 的 `f5.tsv`／`fchk.tsv`（F5-INT 中心，最大 541 KB，非 A49）；Q111 `stress.calls.tsv`（231 KB，只纳入 `stress.stats`／`stress.out`）；Q111 `c45force.tsv`（C45，非 A49）；Q161 `logs/d0/`（中心分母记录，压缩 jsonl）；Q122 `logs/*.a49in.tsv`。全量在仓库原目录，SHA 见原 SUMS，需要时由 Hesper 另送。
- **个人信息**：未纳入任何邮件、台账或个人文件。`docs/PT019-Q166-A00.md` L3 抬头含收件人代称（原件字节，按逐字节复制要求保留）。
- **未到件／缺项**：无（Q166-A00 §3 所列各项均已找到）。Q162 GPT-C 首项交付（含原 TEST 表）不在本包；GPT-C 以自己的 v1 为准。
- 全包校验：在包根目录执行 `sha256sum -c SHA256SUMS`。

## 规则

1. 只用 Python 标准库（`fractions`、`math`、`itertools`、`hashlib`、`json`、`sys.monitoring` 等）；不装包，不用 NumPy／SymPy。
2. 不上网（WEB OFF）。只凭包内文件本地实算，不检索外部资料。
3. 不用浮点对数作界：一律整数或有理数上界（`bit_length`、有理递推、精确向上取整），每个取整写明依据。α、m、B、R 与取整口径按上列 §1 统一后再与 Q160 对照。
4. 冻结输入不得改动；`recalc.py` 只读 `inputs/`，一次命令（如 `python3 -I -S -B recalc.py`）重跑生成同一 `a49_cost.tsv`。
5. 插桩只用于发现漏项；签界以从源码推导为据。现有运行证据记 TEST。
6. 无法从给定源码推出的显式常数，交可复算的参数式上界，并写出首个缺口的行号、入口与所需引理，不得臆造。
7. 比对时记录**第一处分歧**：文件、行号／表行、双方数值及你的判断；不要为对齐而改自己的结果，改动须另立版本并说明原因。

## 交付物

1. `PT019-Q166-GPT-C.md`（简体中文正文：调用追踪、各出口原语次数、位长上界、P₆ 非平面分项、假设与缺口、第一处分歧）；
2. `a49_cost.tsv`（每行至少：冻结定位、出口／入口、调用最大次数、最大操作数位长（以 b 为变量）、原语成本、固定常数／随 b 增长项、证据级别）；
3. `recalc.py`（一次命令重建确定性表）；
4. 回放日志（基线回放与插桩计数，注明命令与 Python 版本）；
5. `SHA256SUMS`（覆盖输入与输出）。

**交期（+08）**：
- **2026-12-12 18:00**：调用计数与首个完整分支；
- **2026-12-19 18:00**：整包；
- **2026-12-23 18:00**：补独立复算（DeepSeek／GLM）发现的差异。

交给 Hesper（A03）；Hesper 核版本、可达调用与基线回放，DeepSeek 独立复算网格三数、至少一条 HKZ／LLL 重路径及 finite 位掩码成本，GLM 审合成与入口覆盖，A00 裁签。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
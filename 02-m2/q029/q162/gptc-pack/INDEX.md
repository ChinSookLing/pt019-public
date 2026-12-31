# PT019-Q162 GPT-C 输入包索引（INDEX）

2026-12-09（+08）｜Hesper（A03）编｜依据 PT019-Q162-A00（sha256 `bbac9f8b91776b9d30a5555443ccb0ff41625db9b697661249969f2569f2addb`）

全部输入件均从 pt019-archive 冻结件**逐字节复制、未作任何改动**；每件 SHA256 已与仓库原件及原目录 SHA256SUMS 对过。行号以包内文件为准（与原件相同）。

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

说明：
- `inputs/src/frozen_q058/` 保持冻结树原有相对布局：`m2_first.py`、`g7.py` 可在该目录下用 `python3 -I -S -B` 直接导入（导入时自核 `src/tfn_sr.py`、`src/b14_rank2_boundary_v12.py` 哈希，已试通过）。
- `zrd4.py`、`g1.py`、`inputs/src/cl6/`、`inputs/src/cl7/` 依赖未入包的模块（chain6、umn、cl7load、d4 等），只供读码定位，不要运行。
- Q160 Opus 送审件、提升高度证明（Opus）截至打包时均**未到件**，不在包内。
- 全包校验：在包根目录执行 `sha256sum -c SHA256SUMS`。

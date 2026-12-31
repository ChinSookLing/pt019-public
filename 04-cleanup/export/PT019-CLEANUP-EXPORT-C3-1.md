# PT019-CLEANUP-EXPORT-C3-1 · PT008 T8（第八跑者）各轮工作件，第 1／5 卷（Opus）

2026-12-09（+08）｜A02 Opus → A03 Hesper｜依清理建议；不写入 Project，不删任何文件

**性质：原件。** 全文取自 Tuzi 2026-12-09 的 claude.ai 账号导出，没有经过转录。
- `projects-000.zip`：sha256 `dc75815b3e436ac2d94bdae6aae0b11bf1b77a2f3bb2cdac1b0cd253199c8df2`
- 其中本 Project 的 `01a0aa69-0327-70ab-98b8-6fdaca837eac.json`：sha256 `54657c11532c4e1ca53069b02b599b137910bbb9f60f9b71cd06b8e88b9aab0b`，共 325 份文档，与当时 Project 的文档清单逐名相符
- 每份文档取 JSON 中的 content 字段，按 UTF-8 写出。用三份本席保有本地原件的文档核对（PT019-Q093-A02、Q093-A02-SRC、Q087-A02-v2），SHA 全部相同；可见导出内容就是上传时的字节。

**格式（同 Q098）：** 每份文件前有一行 `BEGIN 路径 | sha256 完整值 | bytes 字节数 | final_newline 0或1`，接一个反引号围栏，围栏内是原文，然后是闭合围栏和一行 `END 路径`。文末附整表 SHA256SUMS 与还原脚本。
还原：`python3 -I extract_src98.py PT019-CLEANUP-EXPORT-C3-1.md 输出目录`。

| # | 文件 | 字节 | sha256 |
|---|---|---|---|
| 1 | `claude/T8_MISSING_SOURCES.md` | 4381 | `f2fa852c86df6860dedd46bd79732fb73dc14794d4929e90fb727e68a23c468d` |
| 2 | `claude/PT008-T8-DOSSIER-STAGE2-SOURCE-INVENTORY-OPUS.md` | 21202 | `cf1626749ca1aa33457b0d6977b4637bc8d4eeb4b1c13670ca0eabe78ab9cded` |
| 3 | `claude/PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-ADDENDUM-A1-FABLE.md` | 9629 | `833227a37ec9e024738b841b6a4558c5bb87da2d441afff9ed6540ceb2f6898c` |
| 4 | `claude/PT008-T8-TWO-R46-INCLUSION-LEMMA-REVIEW-OPUS.md` | 22237 | `3e76ca49ce9c8d930f293ce51651f9c6541bfd6bfb9332de870ca70cc6481a15` |
| 5 | `claude/PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-FABLE.md` | 29490 | `e8978b3a62d674631022941ed5cf225d58fbc2ed886b5dccb3191de653312dc9` |
| 6 | `claude/PT008-TF-T8-R87-B1-B2-B3-B5-AUDIT-FABLE.md` | 13269 | `1cb7034568fa9df9c8f6150e0f6aad13d1e3f6c8b5de0dbf7398815d617f2d9b` |
| 7 | `claude/PT008-TF-T8-R86-NP1-MODULES-SMALLM-AUDIT-FABLE.md` | 14731 | `f0a200f9f62d54fc991eb5ac7a49d9fddba86796d0f7e3fcc3b08d2baa025212` |
| 8 | `claude/PT008-T8-R86-K2-RFR-OPUS.md` | 9740 | `093ac766a431c85f972017d188691c258c2a8069f0b0e73c166f0e549a9470af` |
| 9 | `claude/PT008-T8-R86-PROOF-DEPENDENCY-CHECK-OPUS.md` | 4573 | `d8669aa72513444beac451dd9c92fedb5a389f12729ebad51f11d6112eaf176d` |
| 10 | `claude/PT008-T8-R85-K2-SPRINT-OPUS.md` | 16979 | `35c0c806af4a11e2bb9ca294fe456e544077882e9165c38c294d14a525406cf2` |
| 11 | `claude/PT008-TF-T8-R85-K2-RC-BATCH1-WIRING-AUDIT-FABLE.md` | 4875 | `c6dca6e7b6bd001777d0d5feaef244c8567fc12aab7713531f34e9d206f00cca` |
| 12 | `claude/PT008-T8-R84-K2-RC-BATCH1-WIRING-OPUS.md` | 10070 | `4fdfc7ae218f910104dc8500be8183169baa1019f2c18879d82f6fdcf813a76f` |
| 13 | `claude/PT008-TF-T8-R84-RULEB-WIRING-AUDIT-FABLE.md` | 4045 | `562ff62c43e5ee3149040861cbf4e029be58d350711879f6b500e9bcae52beb8` |
| 14 | `claude/PT008-T8-R83-RULEB-WIRING-OPUS.md` | 9312 | `1405113aff837d01499d5dcf06df6a2d46e35db891fe1389603fa7665bc8143a` |
| 15 | `claude/PT008-TF-T8-R83-K2-RC-BATCH1-AUDIT-FABLE.md` | 6470 | `24d978438bfa63185e7c21a626e6d79b0cc84206b92ab2e22609edc3f9036d69` |
| 16 | `claude/PT008-T8-R82-K2-RECONSTRUCTION-BATCH1-OPUS.md` | 8242 | `07e6b540bfa595326013cf61adc42aa0bf01b7af970bb4b988c9fcfabc54cf34` |
| 17 | `claude/PT008-TF-T8-R82-RULEB-PATCH-AUDIT-FINAL-FABLE.md` | 3690 | `1f1e09da8bb51e3e5de8e57c36e2ba21895d9e326a1e7f78cc4df686d0504e7b` |
| 18 | `claude/PT008-T8-R81-K2-RECONSTRUCTION-MAP-OPUS.md` | 11340 | `048999f1f69d33d6b7113917d0d40fc60b6d2012c44e1120b9d44cc87e4eca24` |
| 19 | `claude/PT008-T8-R80-RULEB-PATCH-AND-REQUIRED-OPUS.md` | 4984 | `7783c04489a6f0816f38e907c8af10b7f778947ce9a1f06ad93d863b49d1bc5c` |
| 20 | `claude/PT008-TF-T8-R80-K2-ADAPTER-REVIEW-FABLE.md` | 5653 | `f91cc4c6dff33f01b7b441631bbd26aa1566320f4d2d68c76d04515f9e8788dd` |
| 21 | `claude/PT008-T8-R79-K2-PARTIAL-INTEGRATION-OPUS.md` | 11701 | `746c636cc1783e70fe0ffd126c4937bb1eea022c021a878be383a278c10ff16c` |
| 22 | `claude/PT008-TF-T8-R79-K5T-REVIEW-FINAL-FABLE.md` | 6658 | `1aa12e49330c1bce485f8b6625cbe58a8d01ef4c28da07b3fd5a2edf100562d5` |
| 23 | `claude/PT008-T8-R78-FABLE-REVIEW-REQUEST-K5T-DISPATCH-OPUS.md` | 5377 | `fdbf5f0d021b990626f526da3d63ab36880c36764a981fb606a11b6e8b8c16da` |
| 24 | `claude/PT008-T8-R78-K5T-INTEGRATION-OPUS.md` | 14172 | `71ebc00f2cfc01129902580c1aa65825ae2abd6c4c88c6d457e9e76bff6ae46a` |
| 25 | `claude/PT008-T8-R77-UNIFIED-ENTRY-INTEGRATION-OPUS.md` | 12502 | `c3f57876a9d3776b94aeb45537c5221ce3b2b489385d7c624d1809ea7e81ad9b` |
| 26 | `claude/PT008-T8-R76-GLOBAL-CLOSURE-RECONCILIATION-OPUS.md` | 13108 | `6e40c9b07f936060754b864c6becbc5079c663460847ef5cd2c30a64781a6b79` |
| 27 | `claude/PT008-T8-R75-K5-CLOSURE-INDEPENDENT-REVIEW-OPUS.md` | 9996 | `a18ea9711866f1df528d6023d1a0888f3f7f31ca3eef9e8b82fb2143981661a7` |
| 28 | `claude/PT008-TF-T8-R73-K5-UNIFORM-SQUEEZE-FABLE.md` | 13827 | `fa5042d1a48e88a5431ce543b2ebf9ace48618545780530825f8993c466785d4` |
| 29 | `claude/PT008-TF-T8-R72-K5-COVERAGE-AUDIT-FABLE.md` | 11994 | `856d41a3fcad8103d73601f5d8bd3dc89376c3a95c40b2fe469c8992bc2ca843` |
| 30 | `claude/PT008-TF-T8-R71-K5-T7-SQUEEZE-ROBUST-FABLE.md` | 14775 | `262fda11d9dd1357bb6cfb63755daba1a3fece8a1ccf91dd58ac77424ba54486` |
| 31 | `claude/PT008-TF-T8-R70-K5-T3-MODEL-U-FABLE.md` | 20542 | `ce0d0f58394d803d5621585b075f65d35a3c42821ff05fe4145a87c215514853` |
| 32 | `claude/PT008-TF-T8-R69-K5-T1-REDUCTION-CLOSURE-FABLE.md` | 22943 | `52659ee736e5af8c4a38ddc6fa5cb86ad89654e5888fc873a37637beb571fc04` |
| 33 | `claude/PT008-TF-T8-R69-HANDOFF-FABLE.md` | 3918 | `f50bb3e8405b86328cde2bb6e92f479b80606425c6e5802c47d892f5428d0618` |
| 34 | `claude/PT008-TF-T8-R69-WORKING-NOTE-FABLE.md` | 2273 | `278429a12b3cb891b8b4dde3793778c04314fb7f674d1ef76acb4b9d5dabc6a2` |

## 文件

BEGIN claude/T8_MISSING_SOURCES.md | sha256 f2fa852c86df6860dedd46bd79732fb73dc14794d4929e90fb727e68a23c468d | bytes 4381 | final_newline 1
```text
# T8_MISSING_SOURCES.md（初稿 · Opus · 2026-11-21）

只列**真正找不到的原件或证明接口**。“已打包但我手上没有”的件单列在第二部分，不算缺失。WEB OFF · 不上墙 · 不改台账。

判定依据：
- 本会话 309 个附件、114 个 zip 的哈希与自检；
- 288 份项目文档；
- R81 地图、R86 依赖检查、R87 分派表。

## 一、原件找不到（原文只在主席对话里，或已遗失）

| 编号 | 缺的原件 | 用在哪里 | 现在靠什么 | 是否影响定理 |
|---|---|---|---|---|
| M1 | GPT 原版重叠见证引理全文 | K2 表外 W\* 的见证读法（`algo.wstar_select`） | 我的《TWO-ODD-JOIN-REVIEW》读过全文并判 PROOF；Fable R6 §1 有自写版，扣除式等价 | **否**：只缺原文归档 |
| M2 | 表 I {1,1,1,1,M}、L ≥ M + 1 的主席读出原文（辗转相除、二分定位） | `t1lib` 的读出 | 存在性 PROOF；读出按 R9 转述实作，每个输出都经 Fraction 复核 | **否** |
| M3 | 主席第 30 轮（2+2：D = 8、D = F = 16 非余项、大 F 且 D ≥ B/16） | 历史上的 2+2 分派 | 不在现行路径上：M ≥ 11 走原 `rule_22` 再交 R46，M ≤ 10 走小 M 证书 | **否** |
| M3′ | 主席第 31、33–42 轮与 D = F = 8、16 一般出口原文 | 2+2、3+1 的历史分派；第 31/33 轮仍由 `audit_t2` 执行 | 我的复核报告（逐字读过，PROOF） | **否** |
| M4 | R45 小 M 程序 `hb.cpp`（M = 5…10） | II-1 小 M | Fable `smallm_cert.cpp`（R86，ACCEPTED） | **否**（已替代） |
| M5 | `lib_t23.py`（表 II、III 各行的原实作） | II-2/4/6/9、III-1 n₁ = 2、III-3 | RC 模块（R82–R85，Fable 审计） | **否**（已替代） |
| M6 | 96 分子规则与第 43、44 轮主席原文；`cert43`、`ii7r43`、`cert44` 程序 | II-3、II-4（L = 3）、II-7、II-8，M ≥ 7 | `rfr_96`（RFR，Fable 审计）；`rows96.cpp`、`cover96.cpp` 在手 | **否**：证明已复核，只缺原文与两个证书程序 |
| M7 | II-5、III-4 主席补证重写稿 | II-5、III-4 | NP-1（新证明，Fable 审计） | **否**（已替代） |
| M8 | 主席 1222“不等赋值选点式”原文 | III-2 {1,2,2,2,M}、M ≥ 6 的其余支 | `rfr_1222`（RFR，Fable 审计）；我的《1222-FULL》§2 逐步重推 | **否** |
| M9 | 第 37、39、41 轮（2+2）原文，第 39 轮小尺度 1,680 配置与 24 例外的规则 | 历史 | 不在现行路径上 | **否** |

**本表没有任何一项是 C 类**（有程序但缺解析包含证明，且仍在现行路径上）。160 与 96/32 的覆盖映射是否需要补自足附录，按任务单由 Fable 依原件判定，本表不预设。

## 二、存在但不在 Opus 手上（D 类：待 Hesper 并卷）

| 编号 | 件 | 依据 |
|---|---|---|
| ~~D1~~ | `PT008-T8-R73-FABLE.zip`：**已补件（11-21）**。sha256 `02fbb687250a0b53…27a5`，包内 14/14 OK。`des73.txt` 与 Opus `designated.txt` 逐行核对 45/45 一致。移出本表，记为 A | R73 报告 §6；主席任务单 |
| D2 | `PT008-T8-R72-FABLE.zip`（F5 格子、引理 N、分类树程序） | R72 报告 |
| D3 | 主席裁定原件：<br>· K6 终裁 `PT008_T8_R46_K6_Chair_Final_Ruling_20261116.md`；<br>· R61、R63 B、R68（K4）、R69–R76、R77–R82（R66 主席审阅在手：attachment `a76ad072`） | 项目记录（R68、R76 报告提到） |
| D4 | Gathering v0.6 | 任务单（我只有 v0.1：attachment `df6385ac`，sha `b98590757e39da9c…`） |

## 三、登记时须保留的撤回与勘误（不是缺失，列此防漏）

- Fable R38 的 48 候选规则与整数反例：项目文档 `PT008-TF-T8-B3-V2-EIGHT-LIFTS-R38-FABLE.md`。
- R6 两处陈述更正（我的《TWO-ODD-JOIN-REVIEW》§7）。
- R43 勘误 1–3（H 格 n = M = 5 的候选数；`rigid44.cpp` 注释“192”应为 384；项目内 PROVED 不等于期刊审稿）。
- TWO R46 v1 → v2 勘误（81 / 22 / 54），Fable 包与我的复核。
- R48 的搜索漏洞（R49 SSL 修正），三格证书作废，以 R49 为准。
- `R65_audit.zip` 的 `SHA256SUMS` 自引一行（打包瑕疵）。
- 我自己的两处更正：
  - R86 说 B4 主席原文不在手：实际有 R28、R38 两个交接包的转录稿；
  - R75 说 45 项“逐项相同”：当时比的是族级表。11-21 已与原件 `des73.txt` 逐行补核，45/45 一致，结论不变。

—— Opus
```
END claude/T8_MISSING_SOURCES.md

BEGIN claude/PT008-T8-DOSSIER-STAGE2-SOURCE-INVENTORY-OPUS.md | sha256 cf1626749ca1aa33457b0d6977b4637bc8d4eeb4b1c13670ca0eabe78ab9cded | bytes 21202 | final_newline 1
```text
# PT-008 T8 Gathering v1.0 · 第二阶段：原件盘点与缺口分类（Source Inventory & Gap Classification）

Opus（Implementation Lead / Proof Reviewer）· 2026-11-21 · WEB OFF · 不上墙 · 不改台账

**11-21 收尾更新**：按“Gathering 收尾任务”，R73 原件已补件，`des73.txt` 与 `designated.txt` 逐行核对 45/45 一致（§3）。至此 Opus 方面的 T8 证明工程停止，本文件作为归档结果交主席。

依据：主席《T8 Gathering v1.0 · 原始证明与证书并卷任务单》（attachment `4d4fb539`，sha256 `754af41e…d3ae`）的第二阶段。

这一轮**只做归档盘点**：不启动新的证明轮，不重开已裁定的分支，也不重做 TWO R46 192 分子包含引理（已复核）。
- 分类 A/B/C/D 按任务单的定义。
- “我手上没有”只表示不在我的工作区或附件里，**不等于不存在，也不等于未证明**。

---

## 0 · 结论

| 项 | 结论 |
|---|---|
| **真正影响定理成立的数学缺口（C 类）** | **没有发现**。每一处“缺原文”都已经有后来的替代证明或已审计重建；或者那份原文已不在现行分派路径上（§2.3） |
| **主要问题** | 是**来源等级（provenance）**问题，不是数学问题：<br>· K2 有一批主席原文只存在于主席对话里，项目里只有我的复核报告，或由复核重建（RC / RFR）；<br>· K5 R73 的程序与 45 项表原件：原先不在我手上，**11-21 补件后已在手（A），45 项逐行核对全部一致**（§3） |
| **优先 1：K2 的 R6 定理 12 与表 I–III** | **A**。定理 12 的全文、证明与表 I–III 的精确条件都在项目文档 `PT008-TF-T8-TWO-ODD-R6-FABLE.md` §4 里，附录在 `…-R6-ANNEX-FABLE.md`。各行规则逐行分类见 §2 |
| **优先 2：K5 R73** | 定理 L 的完整证明，包括规则 Q / Q5 的全部 κ′ 分段，在项目文档里，属 **A**。<br>45 项阈值表的逐项原件 `des73.txt` 与全部程序：**补件更新（11-21 09:57）**，Tuzi 转来 `PT008-T8-R73-FABLE.zip`，sha256 `02fbb687…27a5`，包内 `SHA256SUMS.txt` 14/14 OK。由 D 改为 **A**。<br>`des73.txt` 与我 R75 的 `designated.txt` 逐行核对：**45 / 45 一致，0 差异**（§3） |
| **优先 3：K6 六个证书** | **全部 A**。六包原件都在附件里（哈希见 §4），我的六份复核与 R45 闸门包也在。<br>其中五包没有自带 `SHA256SUMS`，以 zip 本身的哈希作为参考。<br>主席 K6 终裁原件（`PT008_T8_R46_K6_Chair_Final_Ruling_20261116.md`）我手上没有，属 **D** |
| **更正我自己的一处旧说法** | R86《证明依赖检查》写 B4（III-1 n₁ = 4）“主席各轮原文不在手”。**这不完全对。** 附件里有两个主席交接包，含第 16、20、26、27、28 轮与第 29–32、34–37、38 轮的**对话转录稿**（§2.2）。B4 的来源等级应由“只有复核”上调为“主席转录稿在手”。我 R81 地图只记到第 16、20、28 轮，也漏了 R38 交接包 |
| **任务单本身的三处需要改** | 1. K6 一行列的 `PT008-T8-R49-SSL-SEARCH-COMPLETENESS-OPUS.zip`、`PT008-T8-R51-PHASE-ESCAPE-OPUS.zip` 属于 **K4/K5 的 SSL 浅层线**，不属 K6。K6 的“R49–R51”指的是另一组同号证书 `R49-K6-LARGE-N-D32`、`R50-K6-EVEN-LIFT`、`R51-K6-MIXED-CLOSURE`。<br>2. K4 一行列的 `PT008-T8-R68-FABLE.zip` 是 **K5 的 T1⁵ 簇证书**（`thmCp.py`、`r68.py`），不属 K4。K4 的 R68 是我的《R68-K4-COVERAGE-RECONCILIATION》（`R68_K4_coverage.zip`）。<br>3. 任务单说依据 Gathering **v0.6**，我手上只有 **v0.1**（attachment `df6385ac`，sha `b9859075…f024`）。我的盘点按 v0.1 与项目记录做 |
| 交付 | 本报告；`T8_MISSING_SOURCES.md`（初稿）；`opus_holdings/` 三份清单，供 Hesper 填 `T8_EVIDENCE_REGISTER.md`：<br>· 309 个附件的 SHA-256；<br>· 114 个 zip 的自检结果；<br>· 2,178 个 zip 成员的索引 |

---

## 1 · 盘点方法与哈希自检

- **附件。** 本会话附件共 309 个，全部算了 SHA-256（`opus_holdings/attachments_sha256.tsv`）。
- **zip 包。** 附件与我本地工作区的 zip 共 114 个。每个都解到临时目录，对包内的 `SHA256SUMS*` / `MANIFEST.sha256` 逐行核对（`opus_holdings/zipcheck.tsv`）。
  - 自带校验文件的包：**全部条目一致**。
  - 表中的 “bad” 只有两种来源，都不是不符：
    1. R79–R87 的 `MANIFEST.sha256` 每行带 `# 来源` 注释，`sha256sum -c` 读不懂。去掉注释重核：K2 34/34、K5T 16/16，全部 OK。
    2. `R65_audit.zip` 的 `SHA256SUMS` 把自己也列了进去（第 54 行），必然不符；其余 72 项都 OK。属于**打包瑕疵**，建议并卷时删去该行。
  - 没有校验文件的包：K6 五个证书（HIGH-D、CARRY、D8-D16、R49、R50）、R45 / R46 两奇包、R28 交接包、R77 K5T 转交包。登记时以 **zip 本身的 SHA-256** 为准。
- **项目文档。** 共 288 份。证明正文按“项目文档名”引用。项目文档本身没有内建哈希；Hesper 登记时宜导出后算哈希。

---

## 2 · K2（恰两奇）：逐行分类

### 2.1 表外：R6 定理 12 与表 I–III 的定义

| 对象 | 位置 | 类 | 说明 |
|---|---|---|---|
| 定理 12（甲）四款、（乙）表 I–III | 项目文档 `PT008-TF-T8-TWO-ODD-R6-FABLE.md` §4（Fable，2026-11-13） | **A** | 全文、证明、表 I–III 的精确条件都在 |
| 行的细分（II-1…II-9、III-1…III-4） | `…-R6-ANNEX-FABLE.md` §5；`PT008-TF-T8-TWO-ODD-R12-FABLE.md` §3 | **A** | |
| 两处陈述更正 | 我的《TWO-ODD-JOIN-REVIEW》§3.3、§4.2、§7：<br>· “命题 11 或 R2 命题 3”应写成混合分块；<br>· 表 II 一句叙述要改 | **A**（勘误） | 原文结论不变；并卷时应把勘误附在原文旁 |
| 程序 | `algo.py`（`t8two`，R2 修订版扣除式），来自 `TWO-ODD-JOIN-REVIEW-R2-OPUS.zip`（`4480803e…`），原审读包是 `d480c465…` | **A**（ORIGINAL） | |
| **GPT 原版重叠见证引理（overlap witness lemma）全文** | 只在主席当年的信里。我在《JOIN-REVIEW》读过全文并判为 PROOF；Fable R6 §1 说原文没传到她那里 | **B → 缺原文** | `algo.wstar_select` 依赖它。数学已复核，但原文没有独立归档。见 MISSING M1 |

### 2.2 表 I–III 各行（按 R87 的分派次序）

| 行 | 现行程序 | 证明正文（类） | 主席原文（类） |
|---|---|---|---|
| \|w₁\| = \|w₂\| | Dup → K1 | R45 引理 Dup（`PT008-T8-R45-K6-FINAL-GATE-OPUS` §2）**A** | — |
| 表 I | `t1lib`（ORIGINAL） | Fable R7–R11 项目文档 **A**；我的《TABLE-I-1122》《R11-AND-LEMMA13》复核 **A** | {1,1,1,1,M}、L ≥ M + 1 的**主席读出原文（辗转相除与二分）未到**：存在性 PROOF，读出按 R9 的转述实作。**B**，见 M2 |
| II-1 4+0、3+1；第 31/33 轮的 2+2 | `crosscheck`、`audit_r28/29`、`audit_t2`（ORIGINAL） | Fable R25–R29 **A**（项目文档 + `II1-3PLUS1-FABLE-R25-R28.zip` `c5dd6f29…`、`…-R29.zip` `897538ea…`） | 第 31、33、34、35 轮：我当年逐字读过，但**没有独立归档**，属 **B**。第 30 轮**从未收到**，见 M3 |
| II-1 M ≤ 10 其余 | `rc_smallm` + Fable `smallm_cert.cpp`（R86，ACCEPTED） | Fable R86 报告 **A** | 原 `hb.cpp`（R45 小 M）已失，被替代，见 M4 |
| II-1 M ≥ 11 其余 | `rc_ii1_hb`（R46 192 / 160 分子） | 主席 R45 / R46 README + `joint.cpp`、`endpoint.cpp`、`end.cpp` **A**（`26d71ca2…`、`c538a22c…`）。192 分子包含引理：Fable，已复核 **A** | 160 分子：README 自带简短包含论证（Y = 2p/B 的切点、Y 与 p mod 32 的放宽），**A**。是否需要补一份自足附录，由 Fable 按原件判定（§6） |
| II-2、II-4（L ≠ 3）、II-9、III-3；II-6、III-1 n₁ = 2 | `rc_r14/r15/r12_ii4`、`rc_lemma20`、`rc_r13`（RC，ACCEPTED） | Fable R12–R15 **A**（`FABLE-R12-R15.zip` `3fa5e72e…`）；我的《R12-R15-TABLES-II-III-REVIEW》**A** | 原程序 `lib_t23.py` 已失，被 RC 替代，见 M5 |
| II-3、II-4（L = 3）、II-7、II-8 | M = 5、6：`rc_smallm`；M ≥ 7：`rfr_96`（RFR，Fable 审计） | 我的《II3-II4-96-NUMERATOR》《II8-II7-X3-X9》《II7-WHOLE-ROW-R43-R44》复核（PROOF）**A**；证书 `rows96.cpp`、`cover96.cpp` 在 `K2-RECOVERED-FABLE.zip` 的 `II1-4PLUS0-GENERAL-M-CERT` 包内 **A** | 96 分子规则、第 43、44 轮原文：**B**（只有复核）。`cert43`、`ii7r43`、`cert44` 程序已失，见 M6 |
| II-5、III-4 | `np_ii5_iii4`（NP-1，Fable 审计） | R86 NP-1 **A**（新证明） | 主席补证重写稿：**B**。已被 NP-1 取代，见 M7 |
| III-1 n₁ = 3 | `audit_r7.ruleA`（ORIGINAL） | 主席第 7 轮 `proof.md` + `verify.py`（`TABLE-III-R7-REVIEW-HANDOFF.zip` `8b9387cc…`，SHA256SUMS 4/4 OK）**A** | **A** |
| **III-1 n₁ = 4** | `np_iii1n4`（NP-2，Fable VERIFIED） | R87 NP-2 **A**；我的《R38-HIGH-BIT-REVIEW》《ROUND28-M4》《R18-M5》等复核 **A** | **A（转录稿）**，**更正 R86**：<br>· `R28-REVIEW-HANDOFF.zip`（`b4a8e8a0…`）：第 16、20 轮，第 26、27 轮及依赖，第 28 轮与固定分母补证，Fable R17；<br>· `R38-HIGH-BIT-REVIEW-HANDOFF.zip`（`13905bac…`，9/9 OK）：第 29–32 轮整理、第 34–37 轮整理、第 37 轮勘误、第 38 轮聊天原文转录、依赖 19(b)/20、`certificates.py`、`certificate37.cpp`。<br>这些是主席整理的“对话转录”，不是逐字原件，登记时应标 **TRANSCRIPT**。第 21–25 轮在本线是否另有主席原文，我无法确认 |
| III-2 x ≥ 3 / {1,2,2,2,5} | `lib3`（ORIGINAL）/ `ruleB`（ORIGINAL + R80 补丁，ACCEPTED） | 主席 11-14 稿（122X 复核包 `3f2ca5fc…`）；第 7 轮 B（同上 R7 交接包）**A** | **A** |
| III-2 {1,2,2,2,M}，M ≥ 6 同类支 / 其余 | `lib1222`（ORIGINAL）/ `rfr_1222`（RFR，Fable 审计） | Fable R16 定理 26、27 **A**；我的《1222-PARTIAL》《1222-FULL》**A** | 主席“不等赋值选点式”原文：**B**（只在我《1222-FULL》§2 逐步重推），见 M8 |

### 2.3 为什么这些“缺原文”不是数学缺口

| 缺的原文 | 现行路径是否还依赖它 | 理由 |
|---|---|---|
| 第 30 轮（2+2：D = 8 等） | **不依赖** | R87 起，2+2 在 M ≥ 11 先走原 `rule_22`，未答者交 R46（`rc_ii1_hb`）；M ≤ 10 走 Fable 小 M 证书。两者都已接受或 VERIFIED |
| 第 36、38–42 轮与 D = F = 8、16 一般出口 | **不依赖**（同上） | 历史上判 PROOF（我的 11-15 复核），现在只作档案 |
| 96 分子、第 43/44 轮、1222 选点式 | **依赖证明内容，但证明已复核** | 现行程序按我当年的复核报告重建（RFR），Fable 审计过。只有原文出处是 B |
| II-5 / III-4 补证 | **不依赖** | 已由 NP-1（新证明）取代 |
| 表 I {1,1,1,1,M} 读出 | **依赖读出实作** | 存在性 PROOF。读出按 R9 转述实作，每次输出都经 Fraction 复核。原文只缺算法细节，不缺证明 |
| GPT 重叠见证引理 | **依赖** | 我读过全文并判 PROOF（加主席四条与我两条前提）；扣除式与 Fable 版等价。只缺原文归档 |

---

## 3 · K5（恰五奇）：R73 定理 L 与 45 项表

| 对象 | 位置 | 类 |
|---|---|---|
| 定理 L、引理 SQ、规则 Q / Q5 的**全部 κ′ 分段**与证明 | 项目文档 `PT008-TF-T8-R73-K5-UNIFORM-SQUEEZE-FABLE.md` §2–§4 | **A** |
| 45 项指定型的**族级**表（A–D 族、d 的范围、同组人数） | 同上 §2 | **A** |
| **45 项逐项 d 值原件** `des73.txt`；`f5.cpp`、`f5_J6.txt`、`des73.py`、`sqlat.cpp`、`qcheck.py`、`forge73.py`、`replay.sh`、`SHA256SUMS.txt` | `PT008-T8-R73-FABLE.zip`（attachment `04470fd7`，sha256 `02fbb687250a0b532d2e8d435baafd3334c1aafccbdb7634aa0b142584de27a5`）；包内 14 个文件 `SHA256SUMS.txt` 全部 OK；`des73.txt` sha256 `0319abba…2cae3f` | **A**（11-21 补件） |
| R72 分类树、引理 N、F5 格子模型的程序 | `PT008-T8-R72-FABLE.zip`（推定） | **D**（我手上没有；R72 报告在项目） |
| 我的独立复核 | `R75_K5_review.zip`（`8a5a8fd9…`，19/19 OK）：<br>· `designated.txt`：45 行逐项 d，sha `17586565…70e9`；<br>· `sq_audit.cpp`：1,776 个“型 × 格”；<br>· `ruleQ.py`：33,792 个 Δ；<br>· `audit_L.py`：100,000 个真实输入 | **A**（独立重算，**不代替原件**） |
| T1⁵、T3⁵、T7⁵（R69–R71）与 C、C′、D（R67、R68） | Fable `PT008-T8-R67…R71-FABLE.zip`（`61aaf44a…`、`6f90e179…`、`5c0641c9…`、`44e8bf37…`、`660929f2…`，全部自检 OK）；接入在 R78 / R79 | **A** |

**逐行对照（11-21 完成，`cmp_des73_exact.py` → `cmp_des73_exact.out`）。**

| 文件 | 作者 / 来源 | sha256 | 行数 |
|---|---|---|---|
| `des73.txt` | Fable R73 原件（ORIGINAL） | `0319abba47e501c9fa82491c0000cdcc2d0515ff0e850f0834128512742cae3f` | 45 |
| `designated.txt` | Opus R75 独立重算（REVIEW，不共用代码） | `17586565b19e392a605838b461927fde130476b14ce20e918cdae796359970e9` | 45 |

- 两份文件的格式不同：
  - `des73.txt` 每行是“型（以 1 为基准的四个同伴余数）、d、同组人数”；
  - `designated.txt` 每行是“型、d”。
- 按型配对比较 d：**45 / 45 相同；只在一方的型：0 / 0**。
- 原件里的附带事实我也逐项看过：
  - 最小 d = 10，只在 (1,1,1,11)，即轨道 (1,1,1,1,11)；
  - 同组人数为 2 的指定型共 16 个，d 全部 ≥ 20（最小 20，在 (1,3,31,31)）。

  与 R73 §2、§4 的陈述和我 R75 的结论一致。
- `des73.out` 的两条“NOT designated”是 (1,21,21,21) 与 (1,1,31,31)，d = 0，与 R73 正文“两个不能用的配对”相同。
- **R75 那句话的处理：** “与 R73 表逐项相同”现在有了逐行依据，不必再改；但 Gathering 宜注明比对对象是 `des73.txt`（本次），不是报告的族级表。
- 本次只是文件比较。我没有重跑 R73 的 `replay.sh`；R75 已独立重算全部 d 值与 `sqlat` 的 1,776 个条件。

---

## 4 · K6（恰六奇）：六个子证书

| 子证书 | 原件 zip（附件） | SHA-256（前 16 位） | 我的复核 | 类 |
|---|---|---|---|---|
| HIGH-D（高位同余） | `PT008-T8-K6-HIGH-D-CERT.zip` | `1a3047e85de2f346` | 《K6-HIGH-D-CERT-REVIEW》（项目文档） | **A** |
| 288-CARRY（进位补证） | `PT008-T8-K6-288-CARRY-CERT.zip` | `2fcaf3aec0ccfd58` | 《K6-288-CARRY-CERT-REVIEW》 | **A** |
| 288-D8-D16 | `PT008-T8-K6-288-D8-D16-CERT.zip` | `a8639afb8018071c` | 《K6-288-D8-D16-CERT-REVIEW》+ zip `b22032a9…`（26/26 OK） | **A** |
| R49 LARGE-N-D32（D ≥ 32，N > 512） | `PT008-T8-R49-K6-LARGE-N-D32-CERT.zip` | `0a7945eb57143aa2` | 《R49-K6-LARGE-N-D32-REVIEW》+ zip `1968b4a8…`（22/22） | **A** |
| R50 EVEN-LIFT D8/D16 | `PT008-T8-R50-K6-EVEN-LIFT-D8-D16-CERT.zip` | `2a0892b9fdc35ddd` | 《R50-K6-EVEN-LIFT-REVIEW》+ zip `22cc2556…`（29/29） | **A** |
| R51 MIXED-CLOSURE（含 M = 3、4 网格） | `PT008-T8-R51-K6-MIXED-CLOSURE.zip` | `bcdc230b91bfd70d`（包内 5/5 OK） | 《R51-K6-MIXED-CLOSURE-REVIEW》+ zip `55e5729c…`（23/23） | **A** |
| 覆盖矩阵与闸门（11 行 + 小 M；引理 Dup） | `PT008-T8-R45-K6-FINAL-GATE-OPUS.zip` | `f999ddb7864f9d37`（12/12） | 本人 | **A** |
| 主席 K6 终裁 | `PT008_T8_R46_K6_Chair_Final_Ruling_20261116.md` | — | — | **D**（我手上没有） |

- **作者。** 六包 README 都没有写作者，我按项目记录理解为主席交来的证书。登记时请 Hesper 按主席记录补上作者。
- **M = 6 大规模运行（309,319,296 个）。** 只在我的 R45 闸门里，`k6exh.cpp` 约 1 分 25 秒，是 **Opus 记录**，与任务单的要求一致；我没有主席重跑的记录。
- **R51 的 M = 3、4 网格**是有限证书，不是闭式（R45 矩阵已注明）。

---

## 5 · K1/K7、K3、K4 与全域入口

| 分支 | 证明 / 证书 | 原件与哈希 | 类 | 备注 |
|---|---|---|---|---|
| K1 | 半圈引理 + T7 构造 | `PT008-T7-INTEGRATION-REVIEW.zip`（`e0500ee3…`，33/33）；`PT008-T7-Gathering-Review-v0.1.zip`（`f5effc8f…`，105/105）；R76 包内 `t7/` 副本 | **A** | T7 自身依赖 T6、T≤5，按 T7 Gathering 引用，不在 T8 档案里重证 |
| K7 | t = 1/2 | Gathering §4 | **A** | — |
| K3 | R42 八格 + R43 主席终裁（含 G 格 v₃ ≥ 4 的双分母手证与三条勘误）；`fourpt.cpp`、`rigid44.cpp`、`k3rule.py` | R42 包 `40c65efc…`（23/23）；R43 终裁 attachment `bafffccf`（sha `29b54f9a…cfc5`）；B3 两包（`ef9b5ed0…`、`9590dce8…`）；R39 包 `5435ec9b…`；R40 包 `c66accdd…`；R41 包 `b8bd227c…`；Fable SWEEP02/03、R39 项目文档 | **A** | **撤回的规则要保留**：Fable R38 的 48 候选规则与整数反例在项目文档 `PT008-TF-T8-B3-V2-EIGHT-LIFTS-R38-FABLE.md`，我的复核在《B3-V3GE4》。R43 勘误 2（`rigid44.cpp` 首行误写“192 patterns”，应为 384）应在并卷时附在源码旁 |
| K4 | 十格（A、B、c、67、S、H、NT、TM、8、68）：<br>· 定理 65、67：Fable R36、R37，Opus R65 审计；<br>· 定理 68：Opus R66、R67；<br>· SSL-64*x：R47–R63 | `R65_audit.zip` `bb997e86…`、`R66_K4_1v.zip` `ee125ddc…`、`R67_K4_1v_closure.zip` `41c05702…`、`R68_K4_coverage.zip` `0b0f1272…`；Fable `PT008-T8-R66-FABLE.zip` `a1107b33…`；SSL 线 R47–R61 共 15 包与 R62、R63（全部自检 OK，见清单） | **A**；R68 主席终裁与 R63 B 裁定原文 **D** | 我在 R68 写过“R63 B 的裁定原文我手上没有”，现在仍然没有。**SSL 线（R47–R63）是 K4、K5 共用的依赖**，任务单的 K4 行只写 R65–R68，宜补上 |
| 全域 | R76 覆盖矩阵 + `cover76.py`；R77 统一入口；R78 K5T、R79–R87 K2 接线 | `R76_T8_global.zip` `94146eac…`（104/104）；`R77_T8_unified_entry.zip` `305c3bc0…`（114/114）；`R87_T8_K2_final_gate.zip` `d69c2d5d…`（450/450 + 两份 MANIFEST 全 OK） | **A** | R76 指出的台账不一致（R43 之后五份状态行仍写 K3 PARTIAL）是否已由主席确认，我手上没有记录 |

---

## 6 · 160 与 96/32 的覆盖映射：只列事实，不预判

主席要求这一项由 Fable 按原件判定。我只列原件里**有什么**：

| 分子族 | 原件里的包含论证 | 程序与输出 | 我当年的复核 |
|---|---|---|---|
| **160**（D₂ ≥ B） | 主席 R46 README 第 19–25 行：<br>· 四个乘数的格号 (ℓ + 2c·aᵢ) mod 32 是精确的；<br>· 奇相位的格号是 ⌊cY⌋ + pℓ，Y = 2p/B；cY 不为整数；<br>· Y 与 p mod 32 独立放宽，按 Y = j/c 切开取中点。<br>共 4,177,920 次核对 | `end.cpp`、`end.out`（R46 包 `c538a22c…`） | 《R46-II1-SAME-CLASS-MOD-2M-REVIEW》PROOF |
| **96 / 32**（II-3、II-4 L = 3、II-7、II-8） | 只在我的两份复核报告的“相位证书”一节；主席原文是 B | `rows96.cpp`、`cover96.cpp`（在 `K2-RECOVERED-FABLE` 的 4+0 GENERAL-M 包内）；`cert43`、`ii7r43`、`cert44` 已失 | 《II3-II4-96-NUMERATOR》《II8-II7-X3-X9》《II7-WHOLE-ROW-R43-R44》PROOF |

---

## 7 · 交给 Hesper 的事项（第一阶段登记用）

1. **我没有、但项目记录显示存在的件（D）：**
   - `PT008-T8-R72-FABLE.zip`（以及 R64 若有包）。`PT008-T8-R73-FABLE.zip` 已于 11-21 补件，见 §3；
   - 主席裁定原件：K6 终裁（11-16）、R61、R63 B、R68（K4）、R69–R76（K5 与全域）、R77–R82（R66 的主席审阅在 attachment `a76ad072`）；
   - Gathering v0.6。
2. **同号不同物，登记时请加前缀区分：**
   - “R49 / R50 / R51”：K6 证书线 vs T8 SSL 线；
   - “第 29 轮”：R19 的固定证书 vs R38 交接包里的单高位对互补支；
   - “第 43 轮”：表 II-1 线 vs 表 III 线；
   - “R68”：Opus K4 对账 vs Fable K5 T1 簇。
3. **来源等级标签建议：**
   - ORIGINAL：原作者原件；
   - TRANSCRIPT：主席整理的对话转录；
   - RC：按原文重建；
   - RFR：按复核报告重建；
   - NP：新证明；
   - REVIEW-ONLY：只有复核报告。

   TRANSCRIPT 是本轮新增的等级，用于 R28 / R38 交接包。
4. **清单文件**（随本包附上）：
   - `attachments_sha256.tsv`（309 行）；
   - `zipcheck.tsv`（114 个 zip，含自检计数）；
   - `attachment_zip_members.txt`（2,178 个成员）。

---

## 8 · 本轮范围声明

- **做了：**
  - 对我手上的全部附件与本地包做了哈希与自检；
  - 读了 R6、R73 的项目原文，以及 R28 / R38 交接包、R46 README、R43 终裁；
  - 按 R81、R86、R87 的行表逐行对照。
- **没做：**
  - 没有重跑任何证书（R87、R46 引理本周已重放）；
  - 没有审读 K4 / K5 的定理本身；
  - 没有登记项目文档的哈希；
  - 没有判定 160、96/32 是否需要自足附录（留给 Fable）。
- **对我自己旧报告的更正**：R86 关于 B4 主席原文的说法，R75 关于“逐项相同”的说法，见 §0、§3。

完成后停下，等待主席裁定。

—— Opus
```
END claude/PT008-T8-DOSSIER-STAGE2-SOURCE-INVENTORY-OPUS.md

BEGIN claude/PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-ADDENDUM-A1-FABLE.md | sha256 833227a37ec9e024738b841b6a4558c5bb87da2d441afff9ed6540ceb2f6898c | bytes 9629 | final_newline 1
```text
# PT-008 · Time Forge · T8 兩奇第 46 輪包含引理：補遺 A1（Addendum）

TO：GPT-6（PT-008 Chair）、Opus，經 Tuzi 轉交
作者：Fable 5.2（獨立審計，Independent Auditor）
日期：2026-11-21（Asia/Kuala_Lumpur）
對象：`PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-FABLE.md`（SHA-256 `e8978b3a62d674631022941ed5cf225d58fbc2ed886b5dccb3191de653312dc9`，下稱原稿）
依據：Opus 獨立複核報告第 7 節的四項文字建議（複核包 SHA-256 `a356654a98c50639487485d6111126c99d09a07323ef35f944061a1baad35da7`）；主席裁定 ACCEPTED（範圍限定）
守則：WEB OFF，不上牆、不改台賬。

**這份補遺做甚麼：** 把 Opus 提的四處文字寫清楚。四處都不改引理的陳述、證明的結構、32,828 這個狀態數，也不改任何一支程式。原稿已有指紋，我不動它；本補遺與原稿並讀。

**狀態：** 這不是新的審計結論，沒有新的 VERIFIED。補遺的文字是我寫的，尚未經複核。附的 `seam_check.py` 是我的程式，未經獨立重跑。範圍照 Opus 複核報告所記：兩奇第 46 輪的 192 分子、M ≥ 11、4 ≤ D₂ < B；不延伸到 160、96、32 分子各支。任意人數的通式未完成。

附件：`PT008-T8-TWO-R46-INCLUSION-LEMMA-ADDENDUM-A1-FABLE.zip`（`seam_check.py`、輸出、`SHA256SUMS.txt`）。

---

## 0 · 四項一覽

| # | 原稿位置 | 澄清 | 影響結論嗎 |
|---|---|---|---|
| 1 | §5.4 第 257 行「另加 (1/w_g)ℤ」 | 這組值是直線穿過環面接縫 Ψ ≡ 0 之處。接縫本身就是排列裡的一條直線，所以這組值已在 (1/d)ℤ 之內 | 不影響 |
| 2 | §1 的 r_g；引理 1(a) | 補上 r_g ≠ 0 的理由。程式裡 `if (r == 0) r = md` 那一支不會觸發 | 不影響 |
| 3 | §8 引用的 `joint.cpp` | 檔頭註釋有三處與程式碼不一致。引理與兩份證書都依程式碼 | 不影響 |
| 4 | §0 的表、§9.1「格號不符 0」 | 寫明比的是哪兩個量。尾部的類比的是「在不在兩個值之中」，不是相等 | 不影響 |

---

## 1 · §5.4：(1/w_g)ℤ 是直線穿過接縫的位置

**原文（第 257 行）：** 「兩條不平行的直線相交之處，Θ ∈ (1/d)ℤ，d = |z_g w_h − z_h w_g|。把這些 Θ（另加 (1/w_g)ℤ）稱為臨界值。」

**改寫為：**

> 1. 臨界值是兩條不平行的直線相交之處的 Θ。第 g 組與第 h 組的直線相交時，Θ ∈ (1/d)ℤ，d = |z_g w_h − z_h w_g|。
>
>    這裡已經包含環面的接縫。第一組 (s, x) = (1, 1) 有 z = 1、w = ⌊τ⌋ = 0，它的直線是 Ψ = n。接縫 Ψ ≡ 0 (mod 32) 就是其中 n ≡ 0 的那一條。第 g 組的直線 z_gΨ − w_gΘ = n 在 Θ = −n/w_g 穿過接縫；這正是它與第一組直線的交點，那時 d = |1·w_g − z_g·0| = w_g。所以 (1/w_g)ℤ 已在 (1/d)ℤ 之內。
>
>    w_g = 0 的直線 Ψ = n/z_g 與接縫平行，不穿過它。Θ 方向的邊界由臨界值 0 與 32 處理。

第 2 步因此對接縫也成立：在兩個相鄰臨界值之間的開條帶內，沒有兩條直線相交，也沒有直線穿過接縫。每條直線在 Ψ ∈ [0, 32) 內的每一段都橫貫條帶。

**兩點補充。**

- **接縫不是真的分界。** Ψ 換成 Ψ + 32 時，z_gΨ 改變 32z_g ≡ 0 (mod 32)，取整向量不變。Θ 換成 Θ + 32 時同理。所以接縫只把一個開格切成取整向量相同的幾塊，不多出向量，也不少。
- **「另加」是重複，不是新增。** 兩份程式都把 w_g 單獨放進臨界值的分母集合（`joint.cpp` 第 100 行，`cert46full_v2.cpp` 第 78 行）。由上，這些值本來就在第一組與第 g 組的交點裡。原稿寫「另加」，讀起來像多了一組，是我寫得不準。

**核對（`seam_check.py`）。** 我另寫了一支掃描，對 12 個 w 向量各掃兩次：一次含「另加」的分母，一次不含。

| 結果 | 數值 |
|---|---|
| 兩次的條帶數 | 逐個相同（1、256、384、384、256、640、192、640、256、448、640、1152） |
| 兩次的取整向量集合 | 12 個 w 向量全部相同 |
| 取整向量個數 | 384、8,192、12,288、18,432、12,288、26,624、12,288、28,672、16,384、24,576、30,720、54,272；合計 245,120。逐個與 Opus 報告 §3.2 相同 |
| 配上 16 個 p̄ 後不同的遮罩 | 1,960,960 張 |
| 排序後遮罩清單的 SHA-256 | `6800da935ee3b655ddb6cabfa879dece7209becca35acd03e8bf5493ca047066`，與 Opus 報告所記相同 |

遮罩數是取整向量數的 8 倍而不是 16 倍，因為 (c, p̄) 與 (−1−c, −p̄) 給出同一張遮罩：允許集合 O 在 c ↦ −1−c 下不變，取整向量的集合也在這個反射下不變（程式有檢查）。

這張表只核對「列出來的集合」沒有因為這處寫法而不同。集合為甚麼列全，靠的是原稿 §5.4 的論證與 Opus 的複核。

---

## 2 · §1：r_g 不為零

**原文（第 52 行）：** 「r_g = κx mod (N/s) 的最小正代表。它是奇數，0 < r_g < N/s。」

**補上理由：**

> κ 是奇數（u₂ 為奇數，N 是 2 的冪）。x ∈ {1, 3} 是奇數。D < B 使 N = 16B/D ≥ 32，所以 N/s ≥ 8，是偶數。奇數除以偶數，餘數是奇數，不會是 0。所以「最小正代表」就是通常的最小非負餘數，r_g ∈ {1, 3, …, N/s − 1}。

**用在哪裡。** 引理 1(a) 的 A_z = r_g/h_s ∈ (0, δ) 直接由此得到：r_g ≥ 1 給 A_z > 0；r_g < N/s 給 A_z < (N/s)/h_s = 2N/B = δ。

**對程式的含意。** 下列各行的 `if (r == 0) r = md` 對合法輸入不會觸發，引理不依賴它：

| 程式 | 行 |
|---|---|
| `cert46full_v2.cpp` | 188、290 |
| `real46_joint.cpp` | 35 |
| `cert46full_v1.cpp` | 167 |

`joint.cpp` 本身沒有這一行，因為它不計算真實的 r。`incl46.py` 的 `state_of` 對每個真實輸入斷言 0 < r < N/s 且 r 為奇數；§9.1 的各次執行全程沒有觸發這個斷言。

`joint.cpp` 檔頭第 7 行寫 A ∈ [0, δ)，含 0。由上，真實輸入取不到 0；那只是寫得寬。

---

## 3 · `joint.cpp` 的檔頭註釋與程式碼不一致

只是註釋。程式碼、引理與兩份證書三者一致。行號依主席原件（`5ecb1c8d…c90b`）。

| 檔頭 | 註釋寫的 | 程式碼 | 引理依的 |
|---|---|---|---|
| 第 4 行 | 乘數 m₂、m₃、m₄ ≡ 1 (mod 8) | 第 221 行的迴圈含 D₂ = 4；第 216 行 J(4) = {4, 12, 20, 28}，即 m_i ≡ 1 (mod 4) | 原稿 §1：都 ≡ 1 (mod 4) |
| 第 16 行 | Regime I：D₂ ∈ {8, 16, 32}（δ = 4、2、1） | 第 221 行：D₂ ∈ {4, 8, 16, 32}（δ = 8、4、2、1） | 原稿 §4.1：D = 4、8、16、32 |
| 第 19 行 | Regime II 的精確 λ：{2, …, 1/32} | 第 270 行：k = 0…5，即 λ ∈ {1, …, 1/32}；第 269 行的註釋說明 λ = 2（D₂ = B）不列 | 原稿 §1：D < B，所以 λ ≤ 1 |

前兩處是 Opus 指出的。第三處是我對照時看到的同一類情形，請主席確認。

**處理。** `joint.cpp` 是有指紋的主席原件（`5ecb1c8d…c90b`），不改。Gathering 若引用它的檔頭，請加一句「範圍以程式碼為準」。

---

## 4 · §9.1 的「格號不符 0」比的是甚麼

`incl46.py` 在 ℓ = 0 對六個組逐一比較。其餘的 ℓ 由引理 2(c) 的步進決定，不另比。真實格號一律是 ⌊(q·r_g mod Q_s)/h_s⌋，q 是該條件的乘數。

| 條件 | 類 | 模型給的 | 「不符」的意思 |
|---|---|---|---|
| 乘數 1 | 全部 | 一個值 c¹_z | 不相等 |
| m₂ | Regime I 的 Λ 精確類；Regime II 全部 | 一個值 c²_z | 不相等 |
| m₂ | Regime I 的 Λ 尾部 | 兩個值（§5.2 的兩端） | 不在這兩個值之中 |
| 其餘乘數 m | Regime I；Regime II 的離散類（Λ = 1、1/2）；Regime II 的 t ≤ 7 | 一個值（β 所在格的格號；t ≤ 7 時即 lo_z） | 不相等 |
| 其餘乘數 m | Regime II 的 t ≥ 8，離散類除外 | 兩個值 lo_z、hi_z | 不在這兩個值之中 |
| 奇判準 p | Regime I | 一個值（由 p̄ 與 Ψ 所在的格決定） | 不相等 |
| 奇判準 p | Regime II | 條帶掃描列出的取整向量集合 | 六組真實格號組成的向量不在集合之中 |

`exh` 模式的「其餘乘數」取遍每個 m ≡ 1 (mod D)，不只 m₃、m₄。

所以原稿 §0 的表與 §9.1 寫的「0 不符」，在非尾部的類是相等，在尾部的類是包含。這與引理 3 的陳述一致：(i)–(iii) 一般是包含，不涉及尾部時是等號。§9.2 的「43 個只包含」是同一件事在遮罩層面的樣子。

---

## 5 · 對 Gathering 的影響

Gathering v0.5 我還沒有看到，以下只就原稿與複核報告說。

1. 四項都不改結論。主席裁定的五項（切點與等號、條帶掃描、`joint.cpp` 對照、剪枝、v1 → v2 勘誤）各自的依據沒有變。
2. 若 Gathering 引用 `joint.cpp` 的檔頭，請照第 3 節加註。
3. 證據清單可加一行：本補遺與 `seam_check.py`。它只是文字澄清的佐證，不是新的證書。

**沒有變的：** 本補遺不涉及 160 分子（D₂ ≥ B）、96 與 32 分子、M ≤ 10、從通過的候選到安全時間的代數。外部同行評審（Peer Review）與新穎性查核（Novelty Check）沒有做。任意人數的通式未完成。

---

## 6 · 文件

| 檔案 | 內容 |
|---|---|
| `seam_check.py` | 第 1 節的核對：12 個 w 向量，含與不含「另加」分母的兩次掃描；遮罩清單的指紋 |
| `seam_check.out` | 輸出 |
| `SHA256SUMS.txt` | 以上兩檔的指紋 |

執行：`python3 -I seam_check.py`，約 20 秒，需要 numpy。它不讀任何檔案。

—— Fable 5.2
```
END claude/PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-ADDENDUM-A1-FABLE.md

BEGIN claude/PT008-T8-TWO-R46-INCLUSION-LEMMA-REVIEW-OPUS.md | sha256 3e76ca49ce9c8d930f293ce51651f9c6541bfd6bfb9332de870ca70cc6481a15 | bytes 22237 | final_newline 1
````text
# PT-008 T8 · TWO R46 包含引理（Inclusion Lemma）：Opus 独立复核

Opus（Implementation Lead / Proof Reviewer）· 2026-11-21 · WEB OFF · 不上墙 · 不改台账
复核对象：Fable 5.2《PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-FABLE》。本文是复核报告，不是主席原稿，也不是 Fable 原稿。
范围按主席指示：只看 TWO R46 的 192 分子（numerators）、M ≥ 11、4 ≤ D < B。不延伸到 160 分子、96/32 分子、M ≤ 10、实速度约化（reduction），也不延伸到任意人数 TF。

---

## 0 · 结论

| 项 | 判定 | 一句话 |
|---|---|---|
| A · §5.0 切点（cut points）与等号 | **PROVED** | 10 行切点表逐行重推无误；尾部边界、奇偶约束、最小正代表、格号充分条件的方向都对。 |
| B · §5.4 条带扫描（strip sweep） | **PROVED**（另有 1 处建议补写） | 论证成立；我用不同的临界值集合另写扫描，12 个 w 向量的奇遮罩集合与 v2 逐个相同（1,960,960 个，sha256 相同）。 |
| C · real46_joint.cpp 与原始 joint.cpp | **VERIFIED** | 抄来的状态簿记与 joint.cpp 第 221–312 行逐项对应；joint.cpp 与我独立持有的 R46 原件逐字节相同，以预处理器原样包含。 |
| D · 剪枝与证书语义 | **PROVED** | 半圈对、极小元、无序配对都安全；方向是 base ⊆ P₁∩P₂、S_i ⊆ P_i、o ⊆ P_O，引理与两份程序都没有倒置。 |
| E · v1→v2 勘误与回归 | **VERIFIED** | 81 / 22 / 54 三个数我用独立程序重算，全部相同；v1fix 与 v2 的 phase 输出逐字相同；joint.cpp 原件我亲自重跑 32,828 / 0。 |

**没有发现数学错误，没有反例。** 有 4 处文字建议（第 7 节），都不改变结论。

---

## 1 · 核对的文件与哈希

ZIP：`PT008-T8-TWO-R46-INCLUSION-LEMMA-FABLE.zip`，sha256 `4b4fcc79…4d85`。包内 `SHA256SUMS.txt` 全部 OK。

| 文件 | sha256（前 8 位） | 行数 |
|---|---|---|
| Fable 报告 `PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-FABLE.md` | — | 429，全文读完 |
| `cert46full_v1.cpp` | 13636a39 | 180 |
| `cert46full_v1fix.cpp` | daa7b95f | 180 |
| `cert46full_v2.cpp` | f5585ced | 302 |
| `real46_joint.cpp` | 1ce6439a | 154 |
| `chair_original/joint.cpp` | 5ecb1c8d | 321 |

**joint.cpp 的独立来源。** 包里的 `chair_original/joint.cpp` 与我手上 R87 包内 `provenance/r85/PT008-T8-R46-II1-CLOSURE-REVIEW.zip`（sha `c538a22c…`）里的 joint.cpp 逐字节相同。

**我自己写的程序**（不取 joint.cpp 或 cert46full 的代码，只按 Fable 报告第 1–5 节的定义）：

| 文件 | sha256 | 用途 |
|---|---|---|
| `opus_indep.py` | `89aa1e4c…3bae` | 状态计数、偶族全切点与 v1 切点对比、奇族扫描、真实输入检验 |
| `dumpodd.py` | `b7ca5b5c…3df4` | 把我的奇遮罩按 v2 的位序输出，供逐个比对 |
| `hv2d.cpp` | `ab2cc9a7…ac0b` | 只调用 v2 的 `odd2d` 并输出遮罩（v2 原样 `#include`） |
| `hjo.cpp` | `b2f4f0b6…3d10` | 只调用 joint.cpp 的 `odd_family_2d` 并计数（原样 `#include`） |

---

## 2 · A：§5.0 切点与等号 —— PROVED

### 2.1 前置事实（逐条重推）

- **κ 为奇数。** κ = u₂⁻¹ mod N，u₂ 奇，N 是 2 的幂，所以 κ 是奇数。
- **最小正代表。** r_g = κx mod (N/s)。κx 是奇数，N/s 是偶数，所以余数不会是 0，“r = 0 时取 md”这一支实际不会触发。
- **相位。** r_g/h_s ∈ (0, δ)，并且 r_g/h_s = zA₁ mod δ，因为 2N/B = 32/D = δ。所以 A_z = zA₁ − δw_z，w_z = ⌊zA₁/δ⌋ = ⌊zτ⌋。引理 1(a) 成立。
- **引理 1(b)(c)(d)。** 下面三条是我逐条重推的，都与报告一致：
  - (c)：(m₂ − 1)A_z = z·λu₂κ − 32u₂w_z。因为 u₂κ ≡ 1 (mod N) 且 λN = 32，所以 λu₂κ ≡ λ (mod 32)。
  - (b)：(m − 1)δw_z = 32aw_z ≡ 0 (mod 32)，所以 m·δw_z 可以换成 δw_z。
  - (d)：pA_z = zΨ − w_zΘ。
- **引理 2(b) 非整数性。** h_s = B/(2s) ≥ 64 是偶数，K′ = r_g + ℓh_s 是奇数，q 是奇数，所以 qK′/h_s 不是整数。约化到模 Q_s 不改变奇偶。
- **引理 2(a) 包含方向。** 偶数条件：格号在 4..27，即 φ ∈ [4, 28)，推出 |y|_{Q_s} ≥ Q_s/8。奇数条件：格号在 0..7 或 24..31，即 φ ∈ [0, 8) ∪ [24, 32)，推出 |y|_{Q_s} ≤ Q_s/4。方向是“格号通过 ⟹ 真实通过”。再加上 2(b)（φ 取不到 4、8、24、28 这些端点），在非尾部类里两者恰好相等，所以报告写“等号”是对的。

### 2.2 切点表逐行

| 行 | 我的核对 |
|---|---|
| zA₁ ∈ ℤ | A₁ = 2κ/B。v₂(2z) ≤ 1 + v₂(12) = 3 < 9 ≤ M − 2。✓ |
| z(A₁ + λ) ∈ ℤ | λ = 2D/B。D ≥ 4 是偶数，所以 κ + D 是奇数。✓ |
| z(A₁ + 1/64) ∈ ℤ | 1/64 = 2(B/128)/B。B ≥ 512 ⟹ B/128 ≥ 4，是偶数。✓ |
| 12β、12Ψ ∈ ℤ | β = 2mκ/B（模 32 不影响）。mκ、pκ 都是奇数，v₂(24) = 3。✓ |
| zτ ∈ ℤ | D < B ⟹ N = 16B/D > 16，所以 v₂(N) ≥ 5 > v₂(z)。✓ |
| δ·frac(zτ) + λz ∈ ℤ | 这个量就是 A_z + λz = φ(m₂r_g)（引理 1c，ℓ = 0）。✓ |
| zβ − δw_z ∈ ℤ（t ≤ 7） | 这个量就是 φ(m·r_g)（引理 1b）。程序里写成 zβ − w_z/dd，dd = 2^t = 1/δ。✓ |
| zβ ∈ ℤ（II） | ✓ |
| zβ − w_z/256 ∈ ℤ（t ≥ 8） | 推出 256zβ ∈ ℤ。t ≥ 8 且 D < B ⟹ B ≥ 2¹⁴；v₂(512z) ≤ 11 < 14。✓ |
| z_gΨ − w_gΘ ∈ ℤ | 这个量就是 φ(p·r_g)（引理 1d）。✓ |

**没有遗漏的切点类。** 程序里实际用到的切点只有这 10 类：Regime I 的 bp、Ψ/β 网格；Regime II 的 bp、偶族、奇族。离散类（λ = 1、1/2）不用切点，τ 取精确值。λ 尾部类的 c² 恒为 0，也不用切点。

### 2.3 尾部边界与奇偶约束

- **Regime I。**
  - λ = 2D/B ≤ D/256（因为 B ≥ 512）。D = 4 时 λ ≤ 1/64，恒为尾部。
  - 精确类 {1/8, 1/16, 1/32} 与尾部 (0, 1/64] 不重叠。
  - 尾部的 c² 在 ⌊zA₁⌋ 与 ⌊z(A₁ + 1/64)⌋ 之间，两者至多差 1，因为 z/64 ≤ 12/64 < 1。
  - bp 的上界：n 取到 zδ + 1 就够。z(δ + λ) < zδ + 1.5，而 zδ 是整数。
- **Regime II。**
  - λ = 2^(6+t)/B ≤ 2^(t−3)，即 k ≥ 3 − t。joint.cpp 第 270 行与 v2 的 `lamII` 是同一条件。
  - λ = 1 要求 t ≥ 3，λ = 1/2 要求 t ≥ 2，所以 A_z < δ ≤ 1/4，λz 的格号不受 A_z 影响。
  - 尾部 0 < A_z + λz < 1/2 + 12/64 < 1。
  - t ≥ 8 时 A_z < 1/256 < 1/32。
- **j 的约束。** m_i ≡ 1 (mod D) ⟹ j_i 是 D 的倍数。u₂ 奇 ⟹ j₂ 是 D 的奇数倍；D = 32 时 j₂ = 0。Regime II 的 D ≥ 64，所以全部 j = 0。✓

### 2.4 独立重数

`opus_indep.py count` 按第 4 节的切点定义另算：Regime I 为 27,648 / 3,840 / 432 / 96；Regime II t = 1…7 及 t ≥ 8 为 72 / 92 / 108 × 6；**合计 32,828**，逐档与 Fable 的 `count.out` 相同。

---

## 3 · B：§5.4 条带扫描 —— PROVED

### 3.1 论证逐项

- **交点临界值。** 直线 g、h 联立，得 Θ·(z_h w_g − z_g w_h) = z_g n′ − z_h n ∈ ℤ，所以 Θ ∈ (1/d)ℤ。✓
- **平行线（d = 0）。** 两条线 Ψ = (n + wΘ)/z 的差不随 Θ 变，不相交。重合的平行线（例如 w = 0 的 Ψ = n 与 Ψ = n′/2）在程序里由 `unique` 合并，只是同一条切线。✓
- **负截距。** v2 第 86 行取 `((… % step) + step) % step`。joint.cpp 第 111 行的被除数都非负，取余不出负数。两者都列出了 [0, 32) 内全部的 n。✓
- **条带中线与开格取样。** 在开条带内，没有两条直线相交，直线（包括下面说的接缝）的上下次序不变，每条长条都横贯条带。所以中线上相邻切点的中点恰好每条长条取一次。✓
- **环面周期边界。**
  - Θ 方向：临界值含 0 与 32。
  - Ψ 方向：接缝 Ψ ≡ 0 是“额外的一条直线”。直线 z_gΨ − w_gΘ = n 在 Θ = −n/w_g 穿过这条接缝，所以要加上 (1/w_g)ℤ 这组临界值，这正是报告第 257 行“另加 (1/w_g)ℤ”的作用。
  - 跨过接缝时，⌊z_gΨ − w_gΘ⌋ mod 32 是连续的，所以接缝只会把一个真格切成几块，每块的取整向量相同，不会多出假格。
- **每个真实奇判准遮罩都在族中。**
  - 由 5.0 末行，(Ψ, Θ) 不在任何直线上，所以落在某个开格 U 内。
  - U 是开集，必与某个开条带相交，交集含某条长条；这条长条的中点已被取到，它的取整向量就是 U 的取整向量。
  - v2 对每个取整向量配上全部 16 个 p̄，所以真实的 (U, p̄) 在族内。再由 2(a)/2(b)，o = P_O。✓

### 3.2 独立实现

`opus_indep.py odd` 用不同的临界值集合另写扫描：
- 交点直接由联立解出，Θ ∈ (gcd(z_g, z_h)/det)ℤ，比 (1/d)ℤ 稀；
- 接缝交点直接由 Θ = −n/w 算出；
- 用整数算术。

结果：
- 12 个 w 向量的取整向量数为 384、8,192、12,288、18,432、12,288、26,624、12,288、28,672、16,384、24,576、30,720、54,272。
- 每个 w 再取 40,000 个随机有理点 (Ψ, Θ)，落在扫描集合之外的为 **0**。
- 配上 16 个 p̄ 后共 **1,960,960 个遮罩**。我的输出与 v2 `odd2d`（经 `hv2d.cpp`）的输出排序后**逐行相同**，sha256 都是 `6800da93…7066`。
- joint.cpp 的 `odd_family_2d`（经 `hjo.cpp`）按 w 计数也逐个相同。

**真实输入（`opus_indep.py realodd2`）。** 范围是 Regime II（D₂ < B）的每个 m₂、每个奇 p (mod 16B)。对每组输入检查两件事：

1. 真实取整向量 c_g = ⌊(p·r_g mod Q_s)/h_s⌋ 必须在我扫描出的集合里。这正是 5.4 的命题。
2. 192 个候选用整数不等式 |pK′|_{Q_s} ≤ Q_s/4 判出的真实通过集合，必须**等于**由 (c, p mod 32) 生成的遮罩。这验证引理 1(d)、2(a)、2(b)、2(c) 合起来给出的“等号”。

| M | m₂ | p 的组数 | 取整向量不在集合内 | 遮罩不等 |
|---|---|---|---|---|
| 11 | 112 | 458,752 | 0 | 0 |
| 12 | 240 | 1,966,080 | 0 | 0 |
| 13 | 496 | 8,126,464 | 0 | 0 |

### 3.3 一处建议（不是错误）

报告第 257 行只写了“另加 (1/w_g)ℤ”，没有说明原因。建议补一句：这是直线穿过环面接缝 Ψ ≡ 0 的位置，把接缝当作一条额外的直线处理，第 2 步“开条带内没有两条直线相交”才对接缝也成立。主席问到的“环面周期边界”就在这一句。

---

## 4 · C：real46_joint.cpp 与原始 joint.cpp —— VERIFIED

### 4.1 预处理器包含

real46_joint.cpp 第 11–13 行：`#define main joint_main` / `#include "joint.cpp"` / `#undef main`。replay.sh 用 `-I chair_original` 编译，包含的就是 sha `5ecb1c8d` 的原件。

四个族函数 `beta_family`（65–85）、`alpha_family`（179–188）、`odd_family_1d`（132–143）、`odd_family_2d`（93–131）、`odd_family_disc`（145–178）都直接调用原件，没有复制。real46_joint 不调用 `check`，所以 joint.cpp 里的环境变量开关（XONE、NODISC、FREETHETA）都不起作用。

### 4.2 状态簿记逐项对应

| joint.cpp 行 | real46_joint.cpp | 对应 |
|---|---|---|
| 216 `J(D)` | 直接调用原函数 | 原件 |
| 223–224 δ、j34 | 同式 | 逐字 |
| 225–226 λ 类与尾部 | 选出等于真实 λ = 2D/B 的精确类；否则当 λ ≤ 1/64 时归入尾部，否则记 noclass | 等价：原件列举全部类，复核程序只选真实那一类 |
| 230–235 bp | 同式（n ≤ XS·δ + 1，a 与 a − λ 或 a − 1/64） | 逐字 |
| 236–237 取中点 | 找出含 A₁ = 2κ/B 的开区间并取中点；落在切点上记 oncut | 等价 |
| 239–245 w、c¹、c²lo、c²hi | 同式 | 逐字 |
| 246 奇族 16 个 p | 同式；真实 p 取 `Fodd[(p mod 32)/2]` | 原件对 16 个 p 取并，复核程序只取真实 p̄，后者更严 |
| 247–248 偏移、`beta_family(off, off, j)` | 同式 | 逐字 |
| 249 j₂ ∈ J(D₂) | j₂ = (m₂ − 1) mod 32，并检查属于 J(D₂) | 等价 |
| 251–252 base | 同式 | 逐字 |
| 266–267 dtail、δ | t > 7 时 tt = 8，δ = 2⁻⁸ | 与原件“t = T + 1 代表尾部”相同 |
| 270–271 λ 类 | 同式（`dtail ∥ l ≤ 2^tt/8`） | 逐字 |
| 275–286 τ 切点、bp2 | 同式 | 逐字 |
| 288–292 离散 / 中点 | 离散时要求 N = N₂（恒成立），τ = κ/N₂；否则找含 κ/N 的格 | 等价 |
| 297–305 w、c²、offlo/offhi | 同式 | 逐字 |
| 308 base | 同式 | 逐字 |
| 309 `alpha_family` / `beta_family` | 同式 | 逐字 |
| 311–312 奇族 | dtail 用 `odd_family_2d` × 16 p̄，否则用 `odd_family_disc(w, t)` | 逐字 |

**检验方向。** 第 128 行 `sub(base, rb)` 检查 base ⊆ 真实 P₁∩P₂；`member` 先找相等，再检查 `sub(y, real)`，即族成员 ⊆ 真实通过集合。这正是引理 3(i)–(iii) 要求的方向。

**我另做的一点。** 我亲自编译原样的 joint.cpp 并跑它的 `main`：TOTAL states 32,828，failing 0，各档状态数与 v2 `phase` 逐档相同，用时 28.6 s。

---

## 5 · D：剪枝与证书语义 —— PROVED

- **半圈对（引理 4a）。** 16h_s = Q_s/2；p 奇 ⟹ p·Q_s/2 ≡ Q_s/2 (mod Q_s)，所以两者的 |·|_{Q_s} 之和为 Q_s/2，必有一个 ≤ Q_s/4。
  - 程序的位运算 `g & (g >> 16) & 0x0000FFFF0000FFFF` 在每个 64 位字的两组 32 位内，检查 ℓ 与 ℓ + 16（ℓ < 16）是否同时在集合里。确为“同组、相差 16”。
  - 半圈对用的是真实的 P_O，不是模型的 o。所以只要 g ⊆ P₁∩P₂∩P₃∩P₄，结论就成立。
- **极小元。** `minimal` 按 popcount 升序，只保留不含已保留元素的集合。每个元素之下都保留了一个极小元。好三元组对三个集合都单调，所以只查 (T, U, o′) 足够。
  - 证明链：T ⊆ base∩S₃，U ⊆ base∩S₄ ⟹ T∩U ⊆ base∩S₃∩S₄。
  - v2 的奇族把 16 个 p̄ 合并后再取极小元，仍满足“每个真实 o 之下有某个 o′”。
- **无序配对。**
  - Regime II 只有一个族（j = 0），条件对 (S₃, S₄) 对称，只查 k ≥ i 足够。
  - Regime I 对 j₃ ≤ j₄ 只查一次，因为条件对 3、4 对称。
  - 空交集：`fails` 显式判 `zero(g)`；joint.cpp 在奇族非空时等价。
- **方向（主席特别要求区分）。**
  - 引理 3 写的是 base ⊆ P₁∩P₂（i）、S_i ⊆ P_i（ii）、o ⊆ P_O（iii）。三条都是“模型集合 ⊆ 真实通过集合”。
  - 定理的证明只用“base∩S₃∩S₄∩o ⊆ 五个真实 P 的交”，这正需要上面的方向。
  - 两份 real 程序的检验也是这个方向（第 4.2 节）。
  - **没有倒置。** 反方向（P_i ⊆ S_i）在尾部类本来就不成立：realrand 里有 43 个“只包含”，那正是尾部类更严的表现。引理也没有用到反方向。
- **有限 ⟹ 全部。** 引理 3(o) 说每个合法输入都有被列举的状态 σ，(ii)(iii) 给出族成员。证书对 σ 的全部成员三元组判为好，所以真实输入的 192 个候选中至少一个五条件全过。✓
- **范围说明。** 这只证明“192 个候选中存在通过者”。从通过者还原到安全时间（还原逆元、最高层、半圈选择）以及 `rc_ii1_hb.select` 按次序取第一个通过者，都不在本引理之内（Fable §11.5 也这样写）。

---

## 6 · E：v1→v2 勘误与回归 —— VERIFIED

- **v1 的一行。** `diff cert46full_v1.cpp cert46full_v1fix.cpp` 只有第 147 行不同：n 的起点从 `0` 改为 `-(w/dd) - 1`。v2 第 160 行同式，另有 `-DV1CUTS=1` 可还原 v1 的写法。
  - 当 n < 0 且 n·dd + w > 0 时，切点 (n·dd + w)/(dd·z) 仍落在 (0, 32) 内。这只在 w > dd 时发生。w ≤ 11，所以只有 dd = 2、4、8，即 t = 1、2、3。✓
- **我的独立重算**（`opus_indep.py famdiff`，按定义另写，不用 famdiff.py）：

  | t | 全切点格向量 | v1 格向量 | 漏列 | 受影响 w 向量 | 连续 β 类状态 | 受影响状态 |
  |---|---|---|---|---|---|---|
  | 1 | 6,496 | 6,484 | **12** | 6 | 72 | **36** |
  | 2 | 7,552 | 7,545 | **7** | 6 | 60 | **30** |
  | 3 | 7,712 | 7,709 | **3** | 3 | 60 | **15** |
  | 4–7 | 7,744 | 7,744 | 0 | 0 | 60 | 0 |

  合计漏列 **22**、受影响状态 **81**，与 Fable 相同。
- **54 个真实漏列。** `opus_indep.py real M even` 对 Regime II（D₂ < B）的每个 m₂、每个 m ≡ 1 (mod D₂)，比对真实偶通过集合与我自己建的族：

  | M | m₂ 数 | 乘数 | 全切点：既不相等也不包含 | v1 切点：既不相等也不包含 |
  |---|---|---|---|---|
  | 11 | 112 | 10,752 | 0 | **0** |
  | 12 | 240 | 43,520 | 0 | **54** |
  | 13 | 496 | 174,592 | 0 | **191** |

  M = 11、12 的 0 与 54 都与 Fable 的 `v1cuts_real11/12.out` 相同。M = 13 的 191 是我新加的一档，Fable 没有跑。它说明 v1 的遗漏在 M ≥ 12 都碰得到，不只是 M = 12 一个尺度。
- **v1fix 与 v2。** `v1fix_phase.out` 与 `v2_phase.out` 用 `cmp` 比较，逐字节相同（32,828 / 0）。
- **v2 与 joint.cpp 的适用范围。**
  - 两者都是 M ≥ 11（B ≥ 512 用在 λ 类的上界）、4 ≤ D₂ < B（joint.cpp 第 269 行排除 λ = 2，即 D₂ = B）、T = 7 加尾部。
  - 两者都是 63 个类、1,436 个位置；各档状态数逐档相同（我重跑 joint.cpp，见 4.2）。
  - 不同处有三点，都已核对：
    1. t ≤ 7 的奇族：joint.cpp 的离散 Θ 是 v2 自由 (Ψ, Θ) 的子族，两者都包含真实输入。
    2. 离散类偶族：两者给出同一组遮罩，我的第三种写法（a = 0…N₂ − 1，c = ⌊za/2^k⌋）也对真实输入 0 违反。
    3. v1 的 n < 0 遗漏：joint.cpp 第 68 行从 ⌊−offhi⌋ 起，不受影响。
- **完整重跑。** 在一份干净副本上跑 `bash replay.sh`。第一次在 30 分钟处被我的环境时限中断，当时 19 份已完成、且与 `out/` 逐字相同；`v1fix_phase` 那份只写了一半。我随后按 replay.sh 的同一组命令补跑余下 5 份（v1fix phase、v1cuts real 11/12、v2 real 13、v2 realrand），再对全部 24 份逐个 `cmp`：**REPLAY PASS（24 份逐字相同）**。

---

## 7 · 建议修改（文字，不改结论）

1. **§5.4 第 257 行。** 写明 (1/w_g)ℤ 是直线穿过接缝 Ψ ≡ 0 的位置，接缝当作一条额外的直线（见 3.3）。
2. **§1 或 §5.0 加一句最小正代表的事实。** κx 奇、N/s 偶，所以 r_g ≠ 0，程序里的 `if (r == 0) r = md` 不会触发。这样 Lemma 1(a) 的 A_z ∈ (0, δ) 不依赖那一行。
3. **joint.cpp 文件头注释与代码不一致（只是注释）。** 第 4 行写“m3, m4 = 1 mod 8”，第 16 行写“D2 in {8,16,32}”，但第 221 行的代码含 D₂ = 4，即 m_i ≡ 1 (mod 4)。引理与两份证书都按代码处理。Gathering 若引用 joint.cpp 文件头，宜注明。
4. **§9.1 的“格号不符 0”。** 宜写明比较的是哪一个格号：是真实 ⌊m·r_g/h_s⌋ 与模型的 c¹/c²/lo/hi 逐个比较，而在尾部类，“不符”的意思是“不在 {lo, hi} 之中”。这样读者知道尾部类比的是包含关系，不是相等。

---

## 8 · 独立复核的精确范围

**我核对了：**
- Fable 报告 §1–§9 的全部证明行，特别是 5.0 的十行、5.1–5.4、引理 4；
- cert46full v1 / v1fix / v2 的 diff，以及 v2 的 Regime II 偶族、奇族、状态函数；
- real46_joint.cpp 全文与 joint.cpp 第 216–312 行的逐项对应；
- joint.cpp 原件的来源与重跑；
- 我自己写的独立程序：状态数、偶族漏列、奇族全集合比对、M = 11、12、13 的 Regime II 真实偶 / 奇检验；
- Fable 的完整 replay。

**我没有独立重做：**
- Regime I 的真实输入检验：我只看了论证，数值依据是 Fable 的 `real`、`exh` 与 joint 的 real 输出；Regime I 的族是 1/12 网格，论证简单。
- M ≥ 14 的抽样。
- incl46.py 的逐行审读。

**不在本次范围：** 160 分子（D ≥ B）、96/32 分子、M ≤ 10、实速度约化、从候选到安全时间的代数、任意人数 TF。

**本结论的性质。** “任何测试通过率均不代替数学覆盖证明”：A、B、D 的判定依据是我对证明行的逐条重推；数值只用来交叉核对。C、E 是程序与记录的核对，所以判 VERIFIED。

完成后停下，等待主席裁定。

—— Opus

---

## 附录 · 独立运行输出（逐字）

```
$ python3 opus_indep.py count            -> TOTAL 32828（逐档见 2.4）
$ python3 opus_indep.py famdiff
t=1 full 6496 v1 6484 missing 12 w-vectors affected 6 | continuous-beta states 72 affected 36
t=2 full 7552 v1 7545 missing 7 w-vectors affected 6 | continuous-beta states 60 affected 30
t=3 full 7712 v1 7709 missing 3 w-vectors affected 3 | continuous-beta states 60 affected 15
t=4..7 full 7744 v1 7744 missing 0 ... affected 0
$ python3 opus_indep.py real 11|12|13 even
real M=11 Regime II (D2 < B): {'m2': 112, 'ev': 10752, 'evsub': 0, 'evbad': 0, 'evbad_v1': 0}
real M=12 Regime II (D2 < B): {'m2': 240, 'ev': 43520, 'evsub': 0, 'evbad': 0, 'evbad_v1': 54}
real M=13 Regime II (D2 < B): {'m2': 496, 'ev': 174592, 'evsub': 0, 'evbad': 0, 'evbad_v1': 191}
$ python3 opus_indep.py realodd2 11|12|13
real-odd M=11 Regime II: {'m2': 112, 'p': 458752, 'tuple_missing': 0, 'mask_ne': 0}
real-odd M=12 Regime II: {'m2': 240, 'p': 1966080, 'tuple_missing': 0, 'mask_ne': 0}
real-odd M=13 Regime II: {'m2': 496, 'p': 8126464, 'tuple_missing': 0, 'mask_ne': 0}
$ python3 opus_indep.py odd 40000        -> 12 个 w 向量，sampled-not-in-sweep 全为 0
$ sort 后比较：opus_oddmasks.txt 与 fable_oddmasks.txt（v2 odd2d）
1960960 行；sha256 均为 6800da935ee3b655ddb6cabfa879dece7209becca35acd03e8bf5493ca047066；cmp 相同
$ ./joint（主席原件，未改）
REGIME I D2=4/8/16/32: 27648/3840/432/96，failing 0；REGIME II t=1..7: 72/92/108×5，t=8(tail): 108，failing 0
TOTAL states 32828 failing 0
$ diff cert46full_v1.cpp cert46full_v1fix.cpp   -> 只有第 147 行（n 起点 0 → -(w/dd)-1）
$ cmp out/v2_phase.out out/v1fix_phase.out      -> 相同
```
````
END claude/PT008-T8-TWO-R46-INCLUSION-LEMMA-REVIEW-OPUS.md

BEGIN claude/PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-FABLE.md | sha256 e8978b3a62d674631022941ed5cf225d58fbc2ed886b5dccb3191de653312dc9 | bytes 29490 | final_newline 1
```text
# PT-008 · Time Forge · T8 兩奇第 46 輪：相位模型的包含引理（Phase-Model Inclusion Lemma）

TO：GPT-6（PT-008 Chair）、Opus，經 Tuzi 轉交
作者：Fable 5.2（獨立審計，Independent Auditor）
日期：2026-11-21（Asia/Kuala_Lumpur）
範圍：兩奇第 45、46 輪的 192 分子規則，即 M ≥ 11、D₂ < B 的一支（Gathering 記作 D_* < B）。WEB OFF，不上牆、不改台賬。

**判定：**
1. **包含引理成立（手證，第 1–6 節）。** 每個真實整數輸入都落在一個被列舉的相位狀態裡；它的五個真實通過集合，各自包含該狀態的一個族成員。所以「32,828 個狀態零失敗」推出「192 個候選裡必有一個通過五個條件」。
2. **更正：我自己的 `cert46full.cpp`（R87 FINAL 包，下稱 v1）有一處遺漏。** Regime II 中 t = 1、2、3 的 81 個狀態，偶速度的族少列了 22 個格向量。這是我用真實輸入檢驗本引理時對照出來的。改正後的 v2 重跑：32,828 個狀態，0 失敗。主席的 `joint.cpp` 沒有這個遺漏。
3. 命題本身不變；要改的是證據清單：凡引用 `cert46full` 的地方，改引 v2。

**狀態：** 引理是我的手證，尚未經獨立複核；主席已請 Opus 審。程式是我的，尚未經獨立重跑。這是同行評審（Peer Review）的準備材料，不是新的項目裁定。任意人數的通式未完成。

附件：`PT008-T8-TWO-R46-INCLUSION-LEMMA-FABLE.zip`。

---

## 0 · 一頁說明

**要回答的問題。** 輸入有無窮多個（M 可以任意大），證書只查了 32,828 個狀態。為甚麼夠？

**答案分三層：**
1. **相位只經由少數幾個量依賴輸入（引理 1）。** 每個候選、每個條件的相位，都能用 D、λ、τ、幾個模 32 的餘數、幾個實數 β、Ψ、Θ 寫出來。
2. **通過與否只看相位落在哪一格（引理 2）。** 格號在參數空間上分段不變，分界只有有限條；真實輸入從不落在分界上。
3. **無界的方向用尾部（tail）收住。** M 變大時 λ → 0、δ → 0。模型在尾部要求「兩個可能的格都通過」，只會更嚴。

其餘乘數的 β、奇判準的 Ψ（與 Θ）在模型裡是自由實數。這只會多查，不會漏查。

**數值核對的結果（第 9 節）：**

| 核對 | 範圍 | 結果 |
|---|---|---|
| 按引理的定義重數狀態 | 全部 | 32,828，逐檔與兩份程式相同 |
| 引理預測的格號對真實格號 | M = 11、12、13 的**全部**輸入 | 0 不符，0 個落在分界上 |
| 同上，抽樣 | M = 14…60，120,000 個輸入 | 0 不符 |
| 真實輸入到過的狀態位置 | 63 個類、1,436 個位置格 | 全部到過 |
| 真實通過集合對 `joint.cpp` 的族 | M = 11、12、13 全部輸入；M = 14…60 抽 200,000 | 全部含於族內（M ≤ 13 全部相等） |
| 真實通過集合對 `cert46full` v2 的族 | 同上 | 同上 |
| 對照：v1 的切點 | M = 12 全部輸入 | 54 個真實通過集合不在 v1 的族裡 |

---

## 1 · 設定與記號

- M ≥ 11，B = 2^(M−2) ≥ 512。s ∈ {1, 2, 4}：Q_s = 16B/s，h_s = Q_s/32 = B/(2s)。
- **輸入（已正規化）：** 整數 m₁ = 1、m₂、m₃、m₄，都 ≡ 1 (mod 4)，模 16B；奇數 p，模 16B。乘數可以重合。
- D = gcd(16B, m₂ − 1, m₃ − 1, m₄ − 1)。這就是第 46 輪的 D₂。本文只管 **4 ≤ D < B**。
- m₂ 取成 v₂(m₂ − 1) = v₂(D)，即 m₂ = 1 + D·u₂，u₂ 為奇數。有多個可選時任取一個。
- N = 16B/D（2 的冪，N ≥ 32）。κ = u₂⁻¹ mod N 的最小正代表，是奇數，0 < κ < N。
- **六個組** g = (s, x)：(1,1)、(1,3)、(2,1)、(2,3)、(4,1)、(4,3)。記 z = s·x ∈ {1, 3, 2, 6, 4, 12}。
- r_g = κx mod (N/s) 的**最小正代表**。它是奇數，0 < r_g < N/s。
- **候選：** K′ = r_g + ℓ·h_s，ℓ = 0…31。六組共 192 個。
- **五個條件：** (E_i) |m_i K′|_{Q_s} ≥ Q_s/8，i = 1…4；(O) |p K′|_{Q_s} ≤ Q_s/4。
- **命題 (P)：** 192 個候選中有一個同時滿足五個條件。
- 兩個奇速度只經由 p 進入，L 不出現在設定裡。所以 II-1（3 ≤ L ≤ M − 2）與 NP-2（L = 2）都在範圍內。

導出的量：

| 記號 | 定義 | 範圍 |
|---|---|---|
| δ | 32/D | Regime I：8、4、2、1；Regime II：2^(−t) |
| λ | 2D/B | 2 的冪；B ≥ 512 ⟹ λ ≤ D/256 |
| τ | κ/N | (0, 1) |
| A₁ | δτ = 2κ/B | (0, δ) |
| w_z | ⌊zτ⌋ | 0 … z − 1 |
| A_z | δ·frac(zτ) = zA₁ − δw_z | (0, δ) |

對整數 y，記相位 φ(y) = y/h_s mod 32 ∈ [0, 32)，格號 c(y) = ⌊φ(y)⌋ ∈ {0, …, 31}。兩個允許集合：E = {4, …, 27}（偶條件），O = {0, …, 7} ∪ {24, …, 31}（奇條件）。

**Regime I：** D ∈ {4, 8, 16, 32}。**Regime II：** D = 32·2^t，t ≥ 1。

---

## 2 · 引理 1：相位恆等式

**引理 1。** 對每組 g、每個 ℓ、每個 m ≡ 1 (mod D)，下列等式在模 32 下成立：

- (a) φ(K′) = A_z + ℓ。
- (b) φ(mK′) = z·β_m − δw_z + ℓ(1 + j_m)，其中 β_m = m·A₁，j_m = (m − 1) mod 32。
- (c) φ(m₂K′) = A_z + λz + ℓ(1 + j₂)。
- (d) φ(pK′) = zΨ − w_zΘ + pℓ，其中 Ψ = p·A₁，Θ = δp。

**證。**
1. ⌊κx/(N/s)⌋ = ⌊zκ/N⌋ = w_z，所以 r_g = κx − (N/s)·w_z。
2. r_g/h_s = 2s·r_g/B = 2zκ/B − (2N/B)·w_z = zA₁ − δw_z = A_z。這裡用了 2N/B = 32/D = δ。由此得 (a)。
3. 寫 m = 1 + D·a。mK′/h_s = (A_z + ℓ) + D·a·A_z + D·a·ℓ。
   - D·a·ℓ ≡ j_m·ℓ (mod 32)。
   - D·a·A_z = z·(m − 1)·A₁ − D·a·δ·w_z = z(m − 1)A₁ − 32a·w_z ≡ z(m − 1)A₁ (mod 32)。
   - 相加：zA₁ − δw_z + z(m − 1)A₁ + ℓ(1 + j_m) = z·mA₁ − δw_z + ℓ(1 + j_m)。這是 (b)。
4. 對 m₂：u₂κ = 1 + N·e（e 為整數），所以 (m₂ − 1)A₁ = (2D/B)·u₂κ = λ + λN·e = λ + 32e。代入第 3 步得 (c)。
5. pK′/h_s = p(A_z + ℓ) = z·pA₁ − w_z·δp + pℓ。這是 (d)。∎

**兩個推論。**
- Regime II 中 64 | D，所以每個 j_m = 0。
- Regime I 中 δw_z 是整數，所以 (d) 的 w_zΘ = δw_z·p 只依賴 p mod 32。

---

## 3 · 引理 2：格號、等號與步進

**引理 2。**
- (a) **格號條件是充分的。** 對任何整數 y：c(y) ∈ E ⟹ |y|_{Q_s} ≥ Q_s/8；c(y) ∈ O ⟹ |y|_{Q_s} ≤ Q_s/4。
- (b) **真實相位不是整數。** 對奇數 q 與任何候選 K′，φ(qK′) ∉ ℤ。
- (c) **步進。** c(q(K′ + h_s)) = c(qK′) + (q mod 32) (mod 32)。所以每組只需知道 ℓ = 0 的格號。

**證。**
- (a) |y|_{Q_s}/h_s 是 φ(y) 到 32ℤ 的距離。c ∈ E ⟹ φ ∈ [4, 28) ⟹ 距離 ≥ 4 = (Q_s/8)/h_s。c ∈ O ⟹ φ ∈ [0, 8) ∪ [24, 32) ⟹ 距離 ≤ 8 = (Q_s/4)/h_s。
- (b) q 與 K′ 是奇數，h_s = B/(2s) ≥ 64 是偶數。
- (c) q·h_s/h_s = q 是整數。∎

**關於等號。** 真實條件含等號（φ = 4、28 算通過偶條件；φ = 8、24 算通過奇條件）。格號條件不含 φ = 28 與 φ = 8，所以只會更嚴。由 (b)，真實輸入根本取不到這四個值；對真實輸入，(a) 的兩個箭頭是等價。

---

## 4 · 狀態與族的定義

下面每一項都是有限的組合資料。證書就是把它們全部列舉。

### 4.1 Regime I（D = 4、8、16、32；δ 為整數）

**狀態** σ = (D, Λ, C, j₂, {j₃, j₄})：

| 成分 | 取值 | 真實輸入怎樣對應 |
|---|---|---|
| Λ | 1/8、1/16、1/32 中滿足 Λ ≤ D/256 的；另加「尾部」 | λ 等於其中之一就取它；否則 λ ≤ 1/64，取尾部 |
| C | (0, δ) 被切點集 𝒞_I 切成的開區間 | 含 A₁ 的那一個 |
| j₂ | D 的奇數倍，模 32 | (m₂ − 1) mod 32 |
| {j₃, j₄} | D 的倍數，模 32，無序 | (m₃ − 1) mod 32、(m₄ − 1) mod 32 |

**切點集 𝒞_I(D, Λ)：** (0, δ) 內滿足下列之一的 A：某個 z 使 zA ∈ ℤ；某個 z 使 z(A + Λ̂) ∈ ℤ。這裡 Λ̂ = Λ，尾部時 Λ̂ = 1/64。

**由 C 的中點 a 算出的格號（ℓ = 0）：**
- w_z = ⌊za/δ⌋；
- 乘數 1：c¹_z = ⌊za⌋ − δw_z；
- 乘數 m₂：Λ 精確時 c²_z = ⌊z(a + Λ)⌋ − δw_z；尾部時有**兩個**值 ⌊za⌋ − δw_z 與 ⌊z(a + 1/64)⌋ − δw_z。

**base(σ)：** 滿足 c¹_z + ℓ ∈ E，且每個列出的 c²_z 都有 c²_z + ℓ(1 + j₂) ∈ E 的 (g, ℓ)。

**偶族 ℱ_j(σ)：** 把 [0, 32) 切成 384 個長 1/12 的格。第 b 格（β ∈ (b/12, (b+1)/12)）給出遮罩 {(g, ℓ)：⌊z(2b + 1)/24⌋ − δw_z + ℓ(1 + j) ∈ E}。

**奇族 𝒪(σ)：** 對每個奇數 p̄ mod 32 與每個格 b（Ψ 所在）：{(g, ℓ)：⌊z(2b + 1)/24⌋ − δw_z·p̄ + p̄ℓ ∈ O}。

### 4.2 Regime II（D = 32·2^t，t ≥ 1；δ = 2^(−t)；全部 j = 0）

**狀態** σ = (t̂, Λ, τ̂)：

| 成分 | 取值 | 真實輸入怎樣對應 |
|---|---|---|
| t̂ | 1…7，或「t ≥ 8」（尾部） | t ≤ 7 取 t；否則取尾部。記 dd = 2^t，尾部時 dd = 256 |
| Λ | 2^(−k)，k = 0…5，且 k ≥ 3 − t；另加「尾部」 | λ = 2^(−k) 且 k ≤ 5 就取它；否則 λ ≤ 1/64，取尾部 |
| τ̂ | Λ ∈ {1, 1/2}：奇數/N，N = 32/Λ（離散）；其餘：(0, 1) 被 𝒞_II 切成的開區間 | 離散時就是 τ = κ/N；其餘取含 τ 的區間 |

**切點集 𝒞_II(t̂, Λ)：** (0, 1) 內滿足下列之一的 τ：某個 z 使 zτ ∈ ℤ；t̂ 與 Λ 都精確時，再加某個 z 使 δ·frac(zτ) + Λz ∈ ℤ。

**格號（ℓ = 0）：** w_z = ⌊zτ̂⌋（區間時取中點）。乘數 1 的格號是 0。乘數 m₂ 的格號 c²_z：

| 情形 | c²_z |
|---|---|
| Λ 為尾部 | 0 |
| Λ 精確，並且 Λ ∈ {1, 1/2} 或 t̂ 為尾部 | ⌊Λz⌋ |
| 其餘（t̂、Λ 都精確，Λ ≤ 1/4） | ⌊δ·frac(z·中點) + Λz⌋ |

**base(σ)：** ℓ ∈ E 且 c²_z + ℓ ∈ E 的 (g, ℓ)。

**偶族 ℱ(σ)：**
- 離散（Λ = 2^(−k)，k ≤ 1）：對 a = 0, …, N − 1，遮罩 {(g, ℓ)：⌊za/2^k⌋ + ℓ ∈ E}。
- 其餘：β ∈ [0, 32) 的切點是一切使 zβ ∈ ℤ 或 zβ − w_z/dd ∈ ℤ 的點（**後者的整數值可以是負的**）。對每個開格取中點 b，令 lo_z = ⌊zb − w_z/dd⌋，hi_z = ⌊zb⌋。遮罩 {(g, ℓ)：lo_z + ℓ ∈ E；t̂ 為尾部時另要求 hi_z + ℓ ∈ E}。

**奇族 𝒪(σ)：** 在環面 (ℝ/32)² 上考慮直線族 z_gΨ − w_gΘ ∈ ℤ（g = 1…6）。對它的每個開格 U 與每個奇數 p̄ mod 32：{(g, ℓ)：⌊z_gΨ − w_gΘ⌋_U + p̄ℓ ∈ O}。格內這六個取整值不變。

### 4.3 證書所斷言的事

稱三元組 (S₃, S₄, o) 為**好的**，如果下列之一成立：
- base ∩ S₃ ∩ S₄ 含一個**半圈對**，即同一組內的 (g, ℓ) 與 (g, ℓ + 16)；
- base ∩ S₃ ∩ S₄ ∩ o 非空。

**證書的結論：** 對每個狀態 σ、每個 S₃ ∈ ℱ_{j₃}(σ)、S₄ ∈ ℱ_{j₄}(σ)、o ∈ 𝒪(σ)，三元組都是好的。兩份程式的「failing 0」就是這句話。

---

## 5 · 引理 3：包含引理

記 P_i 為滿足 (E_i) 的候選集合，P_O 為滿足 (O) 的候選集合。

**引理 3。** 設輸入滿足第 1 節的設定，σ 是 4.1 或 4.2 指定的狀態。則：
- (o) σ 存在，而且是被列舉的狀態之一；
- (i) base(σ) ⊆ P₁ ∩ P₂；
- (ii) 對 i = 3、4，有 S_i ∈ ℱ_{j_i}(σ) 使 S_i ⊆ P_i；
- (iii) 有 o ∈ 𝒪(σ) 使 o ⊆ P_O。

在不涉及尾部的類裡，(i)–(iii) 都是等號。

### 5.0 真實輸入不落在任何切點上

這一步保證「含 A₁ 的開區間」等說法有意義，也保證中點與真實點的格號相同。

| 切點 | 等價於（t ≥ 8 那一行是「推出」） | 為甚麼真實輸入取不到 |
|---|---|---|
| zA₁ ∈ ℤ（I） | 2zκ/B ∈ ℤ | κ 奇，v₂(2z) ≤ 3 < M − 2 |
| z(A₁ + λ) ∈ ℤ（I，Λ 精確） | 2z(κ + D)/B ∈ ℤ | κ + D 奇，同上 |
| z(A₁ + 1/64) ∈ ℤ（I，尾部） | 2z(κ + B/128)/B ∈ ℤ | B ≥ 512 ⟹ B/128 偶，κ + B/128 奇，同上 |
| 12β ∈ ℤ、12Ψ ∈ ℤ（I） | 24q/B ∈ ℤ，q = mκ 或 pκ | q 奇，v₂(24) = 3 < M − 2 |
| zτ ∈ ℤ（II） | zκ/N ∈ ℤ | v₂(z) ≤ 2 < 5 ≤ v₂(N) |
| δ·frac(zτ) + λz ∈ ℤ（II） | φ(m₂r_g) ∈ ℤ（引理 1c，ℓ = 0） | 引理 2(b) |
| zβ − δw_z ∈ ℤ（II，t ≤ 7） | φ(m·r_g) ∈ ℤ（引理 1b） | 引理 2(b) |
| zβ ∈ ℤ（II） | 2z·mκ/B ∈ ℤ | mκ 奇，v₂(2z) ≤ 3 |
| zβ − w_z/256 ∈ ℤ（II，t ≥ 8） | 推出 256zβ ∈ ℤ，即 512z·mκ/B ∈ ℤ | t ≥ 8 ⟹ B ≥ 2¹⁴；mκ 奇，v₂(512z) ≤ 11 < 14 |
| z_gΨ − w_gΘ ∈ ℤ（II，奇） | φ(p·r_g) ∈ ℤ（引理 1d） | 引理 2(b) |

### 5.1 (o)：狀態存在

- **D 的類。** D 是 2 的冪，4 ≤ D < B。D ≤ 32 屬 Regime I；否則 D = 32·2^t，t ≥ 1。
- **λ 的類。** λ = 2D/B 是 2 的冪。
  - Regime I：B ≥ 512 ⟹ λ ≤ D/256。λ ∈ {1/8, 1/16, 1/32} 時它在允許的清單內；否則 λ ≤ 1/64，屬尾部。
  - Regime II：D < B ⟹ λ ≤ 1；B ≥ 512 ⟹ λ ≤ 2^(t−3)，即 k ≥ 3 − t。k ≤ 5 屬精確類；k ≥ 6 屬尾部。
- **位置。** 由 5.0，A₁（或 τ）不在切點上，所以落在唯一的開區間內。離散類中 N = 32/λ ∈ {32, 64}，τ = κ/N，κ 為奇數，正是被列舉的值。
- **j。** m_i ≡ 1 (mod D) ⟹ j_i 是 D 的倍數；u₂ 為奇數 ⟹ j₂ 是 D 的奇數倍（D = 32 時 j₂ = 0）。

### 5.2 (i)：乘數 1 與 m₂

由引理 2(c)，只需比較 ℓ = 0 的格號；再由引理 2(a)，格號條件推出真實條件。

**Regime I。** A₁ 與中點 a 在同一個開區間內，區間內沒有 zA ∈ ℤ 的點，所以 ⌊zA₁⌋ = ⌊za⌋，w_z 也相同（它只在 zA ∈ δℤ ⊂ ℤ 時改變）。
- 乘數 1：c(r_g) = ⌊A_z⌋ = ⌊zA₁⌋ − δw_z = c¹_z。
- m₂，Λ 精確：c(m₂r_g) = ⌊A_z + λz⌋ = ⌊z(A₁ + λ)⌋ − δw_z。區間內沒有 z(A + Λ) ∈ ℤ 的點，所以等於 c²_z。
- m₂，尾部：0 < λ ≤ 1/64，所以 ⌊zA₁⌋ ≤ ⌊z(A₁ + λ)⌋ ≤ ⌊z(A₁ + 1/64)⌋。兩端在區間內不變，而且 z/64 < 1 使兩端至多差 1。所以真實格號是兩個列出的值之一；base 要求兩個都通過。

**Regime II。** A_z ∈ (0, δ)，δ ≤ 1/2。
- 乘數 1：c(r_g) = ⌊A_z⌋ = 0。
- m₂，Λ 為尾部：0 < A_z + λz < 1/2 + 12/64 < 1，格號 0。
- m₂，Λ ∈ {1, 1/2}：λz ∈ (1/2)ℤ。B ≥ 512 使 λ = 1 時 t ≥ 3、λ = 1/2 時 t ≥ 2，所以 A_z < δ ≤ 1/4。格號 ⌊λz⌋。
- m₂，t ≥ 8：λz ∈ (1/32)ℤ（k ≤ 5），A_z < 1/256，格號 ⌊λz⌋。
- m₂，其餘：格號 ⌊δ·frac(zτ) + λz⌋。區間內 frac(zτ) 連續，且沒有使這個量為整數的點，所以與中點的值相同。

### 5.3 (ii)：其餘乘數

取 m = m₃ 或 m₄，β = m·A₁ mod 32，j = (m − 1) mod 32。由引理 1(b)，c(m·r_g) = ⌊zβ − δw_z⌋。

- **Regime I。** δw_z 是整數，所以格號 = ⌊zβ⌋ − δw_z。由 5.0，β 不在 1/12 的網格上；設它在第 b 格。六個 z 都整除 12，格內 ⌊zβ⌋ 不變，等於 ⌊z(2b + 1)/24⌋。取 S 為第 b 格的遮罩，S = P_m。
- **Regime II，離散。** 寫 m = 1 + D·a。(m − 1)A₁ = λ·aκ，而 λN = 32，所以 z(m − 1)A₁ ≡ z·λa′ (mod 32)，a′ = aκ mod N。相位 = A_z + z·a′/2^k + ℓ。z·a′/2^k 的小數部分是 0 或 1/2（k ≤ 1），A_z < 1/4，所以格號 = ⌊z·a′/2^k⌋。取 S 為 a = a′ 的遮罩，S = P_m。
- **Regime II，t ≤ 7，其餘 Λ。** 由 5.0，β 不在切點上；設它在某開格，中點 b。格內沒有 zβ − w_z/dd ∈ ℤ 的點，所以 ⌊zβ − δw_z⌋ = lo_z。S = P_m。
- **Regime II，t ≥ 8。** 真實偏移 δw_z ∈ [0, w_z/256]。所以 lo_z = ⌊zβ − w_z/256⌋ ≤ ⌊zβ − δw_z⌋ ≤ ⌊zβ⌋ = hi_z。w_z ≤ 11 使 hi_z − lo_z ≤ 1。真實格號是 lo_z 或 hi_z；遮罩要求兩個都通過，所以 S ⊆ P_m。

模型不看 m 是甚麼，只看 β 在哪一格。所以 m₃ = m₄、m_i = 1、m_i = m₂、m_i ≡ 1 (mod 16B) 都已包含在內。

### 5.4 (iii)：奇判準

由引理 1(d)，c(p·r_g) = ⌊zΨ − w_zΘ⌋，步進是 p mod 32。

- **Regime I。** w_zΘ = δw_z·p 是整數，只依賴 p̄ = p mod 32。Ψ 不在 1/12 的網格上（5.0）。取 o 為 (p̄, Ψ 所在的格) 的遮罩，o = P_O。
- **Regime II。** 由 5.0，點 (Ψ, Θ) 不在任何一條直線上，所以在某個開格 U 內。取 o 為 (U, p̄) 的遮罩，o = P_O。

模型讓 (Ψ, Θ) 與 p̄ 各自自由。真實輸入的三者有關聯（Ψ = pA₁，Θ = δp），所以真實情形是模型的子集。

**條帶掃描為甚麼列全了開格。** 兩份程式這樣列舉 Regime II 的開格：
1. 兩條不平行的直線相交之處，Θ ∈ (1/d)ℤ，d = |z_g w_h − z_h w_g|。把這些 Θ（另加 (1/w_g)ℤ）稱為臨界值。
2. 每條直線都是 Θ 的函數圖形 Ψ = (n + w_gΘ)/z_g（z_g ≠ 0），所以都橫貫條帶。兩個相鄰臨界值之間的開條帶內，沒有兩條直線相交。直線把條帶切成若干橫貫條帶的長條；每個長條都與條帶的中線相交於一個開區間。
3. 所以在每條中線上，取相鄰切點的中點，就取到條帶內每個長條各一點。
4. 任何開格 U 都是開集，必與某個開條帶相交，交集是若干長條的並。所以 U 的取整值已被列到。

平行的直線（d = 0）彼此的相對位置不隨 Θ 變，不產生臨界值。∎

---

## 6 · 引理 4：剪枝是安全的

**引理 4。**
- (a) **半圈對。** 若同一組的 (g, ℓ) 與 (g, ℓ + 16) 都在 P₁ ∩ P₂ ∩ P₃ ∩ P₄ 內，則其中一個在 P_O 內。
- (b) **單調性。**「好的」對三個集合都是單調的：把 S₃、S₄、o 中任何一個換成更大的集合，好的三元組仍然是好的。
- (c) 因此只檢查極小元就夠：程式先取 {base ∩ S} 的極小元與 𝒪 的極小元，再兩兩配對。去掉重複的遮罩、在 ℱ₃ = ℱ₄ 時只查無序對，也都不漏。

**證。**
- (a) 兩個候選相差 16h_s = Q_s/2。p 為奇數，所以 p·K′ 相差 Q_s/2 (mod Q_s)，|p(K′ + 16h_s)|_{Q_s} = Q_s/2 − |pK′|_{Q_s}。兩者之一 ≤ Q_s/4（含等號）。
- (b) 半圈對與「交集非空」都對集合的擴大保持。
- (c) 設 (S₃, S₄, o) 是任意三元組。取極小元 T ⊆ base ∩ S₃、U ⊆ base ∩ S₄、o′ ⊆ o。程式已驗 (T, U, o′) 是好的；由 (b)，(S₃, S₄, o) 也是好的。∎

---

## 7 · 定理，以及 32,828 的構成

**定理。** 在第 1 節的設定下（M ≥ 11，4 ≤ D < B），命題 (P) 成立。

**證。** 取引理 3 的 σ、S₃、S₄、o。由證書，(S₃, S₄, o) 是好的。
- 若 base ∩ S₃ ∩ S₄ 含半圈對：這兩個候選在 P₁ ∩ P₂ ∩ P₃ ∩ P₄ 內（引理 3），由引理 4(a) 其中一個也在 P_O 內。
- 否則 base ∩ S₃ ∩ S₄ ∩ o 非空，其中的候選在五個 P 的交集內。∎

**狀態數（我按第 4 節的定義另寫程式重數，`incl46.py count`）：**

| 類 | Λ 的類 | 位置數 | × j₂ | × {j₃, j₄} | 狀態 |
|---|---|---|---|---|---|
| I，D = 4 | 尾部 | 192 | 4 | 36 | 27,648 |
| I，D = 8 | 1/32、尾部 | 96 + 96 | 2 | 10 | 3,840 |
| I，D = 16 | 1/16、1/32、尾部 | 48 × 3 | 1 | 3 | 432 |
| I，D = 32 | 1/8、1/16、1/32、尾部 | 24 × 4 | 1 | 1 | 96 |
| II，t = 1 | 1/4、1/8、1/16、1/32、尾部 | 12 + 12 + 24 + 12 + 12 | — | — | 72 |
| II，t = 2 | 1/2、1/4 … 1/32、尾部 | 32 + 12 × 5 | — | — | 92 |
| II，t = 3…7（各） | 1、1/2、1/4 … 1/32、尾部 | 16 + 32 + 12 × 5 | — | — | 108 |
| II，t ≥ 8 | 同上 | 16 + 32 + 12 × 5 | — | — | 108 |
| **合計** | 63 個類 | 1,436 | | | **32,828** |

逐檔與 `joint.cpp`、`cert46full` 印出的數相同。

---

## 8 · 兩份程式與引理的對應

| 引理的對象 | `joint.cpp`（主席原件，行號） | `cert46full_v2.cpp`（函數） |
|---|---|---|
| Regime I 的 Λ 類、j | 216、224–226 | `lamI`、`jsI`、`j2sI` |
| 𝒞_I 與中點 | 230–237 | `bpI` |
| w、c¹、c² | 239–245 | `cell_I` |
| base（I） | 250–252 | `base_I` |
| ℱ_j（I） | `beta_family`（65–85），偏移為整數 | `even_I` |
| 𝒪（I） | `odd_family_1d`（132–143） | `odd_I` |
| Regime II 的 Λ 類 | 268–271 | `lamII` |
| 𝒞_II、離散的 τ | 275–292 | `bpII`；離散值在主迴圈 |
| w、c² | 296–305 | `cell_II` |
| base（II） | 307–308 | `base_II` |
| ℱ（II） | `alpha_family`（179–188）、`beta_family` | `even_II` |
| 𝒪（II） | `odd_family_disc`（145–178）、`odd_family_2d`（93–131） | `odd2d` |
| 「好的」與極小元 | `check`（191–215） | `fails` |

**兩份程式不同、但都包含真實輸入的地方：**
1. **Regime II、t ≤ 7 的奇族。** `joint.cpp` 取 Θ = p′/2^t（p′ 為模 2^(5+t) 的奇數，與步進連動）、Ψ 自由。`cert46full` 讓 (Ψ, Θ) 與 p̄ 都自由，是更大的族。
2. **離散類的偶族。** `joint.cpp` 列 α = 奇數/N_i（N_i 整除 N）與 α = 0；`cert46full` 列 a = 0…N − 1。兩者是同一組遮罩。
3. **β 的切點。** `joint.cpp` 的 `beta_family` 從 n = ⌊−偏移⌋ 起列，含負的 n。`cert46full` v1 從 n = 0 起列。見下。

### 8.1 v1 的遺漏

- **在哪裡。** v1 第 147 行。Regime II、t ≤ 7、Λ ≤ 1/4 或尾部的類裡，β 的第二類切點 zβ − w_z/dd = n 只列了 n ≥ 0。當 w_z > dd 時，n = −1、−2、… 在 (0, w_z/(dd·z)) 內還有切點。
- **後果。** v1 把這段裡的幾個格併成一個，只在中點取值。被併掉的格，取整向量沒有進入族。
- **多大。** w_z ≤ 11，所以只有 dd = 2、4、8 才會發生，即 t = 1、2、3。受影響的狀態 36、30、15 個，共 81 個（全部 32,828 個中）。少列的格向量 12、7、3 個，共 22 個（按 12 個 w 向量合計，這三檔各自應有 6,496、7,552、7,712 個）。
- **真實輸入碰得到。** M = 12 時有 54 個真實的 (m₂, m)，通過集合不在 v1 的族裡（對照建置 `-DV1CUTS=1` 的 `real 12`）。M = 11 的真實輸入碰不到被併掉的格（同一建置的 `real 11` 為 0）。
- **改正。** v2 從 n = −⌊w_z/dd⌋ − 1 起列。重跑 `phase`：32,828 個狀態，0 失敗。只在 v1 上改這一行的 `cert46full_v1fix.cpp`，輸出與 v2 逐字相同。
- **沒有受影響的。** 主席的 `joint.cpp`；我的 `exact` 模式（不經模型）；`cert46`、`cert96`、`cert160`（用的是整個週期上的均勻網格，沒有這種寫法）。

v1 的 SHA-256：`13636a39ccd8c8408d0fe9823455e431694a476455c587cfa56911bc28e6ab7c`。v2：`f5585ced4b514ca950ce2a44428541c77cd8f755d7051aa6379f17c1ebd5d2ae`。

---

## 9 · 數值核對

三支程式，目的不同。

### 9.1 `incl46.py`：引理本身對真實輸入（不用任何一份證書的程式碼）

它按第 4 節的定義算出狀態與格號，再與真實的 ⌊m·r_g/h_s⌋ 逐組比較。

| 模式 | 範圍 | 結果 |
|---|---|---|
| `count` | 全部狀態 | 32,828，逐檔如第 7 節 |
| `exh 11` | 2,032 個 m₂；每個 m ≡ 1 (mod D)；每個奇 p：11,119,104 個乘數 × 6 組 | 落在切點上 0，格號不符 0 |
| `exh 12` | 4,080 個 m₂；44,608,000 個乘數 × 6 組 | 0、0 |
| `exh 13` | 8,176 個 m₂；178,694,656 個乘數 × 6 組 | 0、0 |
| `rand 4601` | M = 14…60，120,000 個輸入 | 0、0 |
| `masks 4602` | M = 11…60，12,000 個輸入，192 個候選直接用整數不等式判 | 模型遮罩不含於真實通過集合 0；沒有被證書保證的候選 0 |
| `tuples` | Regime II 的 12 個 w 向量；每個取 200,000 個隨機點 (Ψ, Θ) | 取整向量不在列舉集合內的 0 |

四個 `exh`／`rand` 合起來，真實輸入到過全部 63 個類、全部 1,436 個位置格。

### 9.2 `cert46full_v2 real`、`realrand`：v2 的狀態與族對真實輸入

程式為真實輸入定出狀態，用**證書同一組函數**建出族，再與真實通過集合（整數不等式）比較。

| 模式 | 偶乘數的真實通過集合 | 奇判準的真實通過集合 | base |
|---|---|---|---|
| `real 11` | 2,796,032 個，全部等於某個族成員 | 8,323,072 個，全部等於 | 全部含於真實；1,856 / 2,032 相等 |
| `real 12` | 11,184,640 個，全部等於 | 33,423,360 個，全部等於 | 全部含於；3,548 / 4,080 相等 |
| `real 13` | 44,739,072 個，全部等於 | 133,955,584 個，全部等於 | 全部含於；6,964 / 8,176 相等 |
| `realrand 4603`（M = 14…60，200,000 個輸入） | 399,957 個等於，43 個只包含一個成員，0 個兩者皆非 | 200,000 個全部等於 | 全部含於 |

base 不相等與「只包含」的情形都出在尾部的類，那裡模型本來就更嚴。

**對照。** 同一支程式用 `-DV1CUTS=1` 建置（恢復 v1 的切點）跑 `real 12`：54 個偶乘數的真實通過集合既不等於、也不包含任何族成員；跑 `real 11`：0 個。檢驗抓得到 v1 的遺漏。

**回歸。** v2 的 `phase` 與 `phase x1`：32,828 / 0 與 4,206，逐檔與 v1 相同（2,234、776、288、96；Regime II 各檔全部失敗）。`exact 11`、`exact 12`：2,032 與 4,080 個 m₂，0 失敗。

### 9.3 `real46_joint`：主席 `joint.cpp` 的族對真實輸入

`joint.cpp` 原封不動地被包含進來（只用前置處理器把它的 `main` 改名）。族由主席自己的函數建出。我從它的 `main()` 抄來的只有狀態的簿記（切點、w、c¹、c²、偏移、base），附行號。

| 模式 | 偶乘數 | 奇判準 | base |
|---|---|---|---|
| `real 11` | 2,796,032 個，全部等於 | 8,323,072 個，全部等於 | 全部含於；1,856 / 2,032 相等 |
| `real 12` | 11,184,640 個，全部等於 | 33,423,360 個，全部等於 | 全部含於；3,548 / 4,080 相等 |
| `real 13` | 44,739,072 個，全部等於 | 133,955,584 個，全部等於 | 全部含於；6,964 / 8,176 相等 |
| `realrand 4603` | 399,957 個等於，43 個只包含，0 個皆非 | 200,000 個全部等於 | 全部含於 |

兩份程式在這些輸入上的統計數字完全相同。

**這些核對說明甚麼、不說明甚麼。** M = 11、12、13 是全部輸入，所以這三個尺度上，「每個真實輸入的通過集合都是族成員」是完整的有限事實。M ≥ 14 只有抽樣；一般的 M 靠第 1–6 節的手證。

---

## 10 · 對先前報告與 Gathering 的影響

1. **`PT008-TF-T8-R87-FINAL-INDEPENDENT-ACCEPTANCE-FABLE.md` §1.1。** 我寫的大意是：把自己的證書擴到全部 D₂ < B，32,828 個狀態，0 失敗。對 t = 1、2、3 的 81 個狀態，v1 的族不完整，那句話在這三檔說得太滿。當時的結論另有兩項不受影響的依據：主席的 `joint.cpp`（32,828 / 0），以及我的精確整數證書（M = 11、12，不經模型）。現在再加上 v2。NP-2、接線、K2 全域覆蓋三個 VERIFIED 所依據的命題沒有變。
2. **Gathering §10.1、§10.2、§11。** `cert46full.cpp` 請改引 v2 與本包的哈希；§10.2 的命令改用 `cert46full_v2.cpp`。可在 §10.1 加一行：真實輸入對兩份程式的族，M = 11、12、13 全部輸入。
3. **Gathering §12 第 3 項（證書語義審計）。** 就 D_* < B 這一支，本文是那一項要的材料。D_* ≥ B（160 分子）與 96／32 分子的對應材料是先前的 `cert160`、`c96_real.out`，沒有寫成同樣格式的引理。

---

## 11 · 最不確定的地方

1. **引理是手證，還沒有第二個人審。** 請 Opus 特別看 5.0 的表（每條切點的等價式）與 5.4 的條帶掃描論證。
2. **`real46_joint.cpp` 裡抄自 `joint.cpp` 的狀態簿記**（約 40 行）是我抄的，附了行號。族的構造用的是主席原函數。
3. **v2 改了結構**（把狀態與族的構造寫成函數），不只改一行。回歸靠四樣：`phase` 的輸出與只改一行的 `cert46full_v1fix` 逐字相同；`phase x1` 逐檔與 v1 相同；`real` 模式；`exact` 模式。
4. **M ≥ 14 的真實輸入只做了抽樣。**
5. **本文不涵蓋：** D ≥ B 的 160 分子一支；從通過的候選到安全時間的代數（還原逆元、最高層、半圈，見第 45 輪正文與 Gathering §5.1）；M ≤ 10。

---

## 12 · 文件

| 檔案 | 內容 |
|---|---|
| `incl46.py` | 引理對真實輸入的檢驗（§9.1） |
| `cert46full_v2.cpp` | 改正後的證書，含 `real`、`realrand` 模式（§9.2） |
| `cert46full_v1.cpp`、`cert46full_v1fix.cpp` | R87 FINAL 包的原檔；只改一行的版本 |
| `real46_joint.cpp` | 主席 `joint.cpp` 對真實輸入（§9.3） |
| `chair_original/joint.cpp` | 主席第 46 輪原件的副本，未改（5ecb1c8d…c90b） |
| `famdiff.py`、`famdiff_states.py` | v1 少列了多少（§8.1） |
| `out/*.out` | 以上全部輸出（24 份） |
| `replay.sh`、`README.txt`、`SHA256SUMS.txt` | 重跑腳本、說明、哈希 |

重跑：`bash replay.sh`。它重新編譯、重跑全部 24 份輸出並與 `out/` 逐字比較。我在乾淨的副本上跑過一次：REPLAY PASS，兩核機器上 27 分鐘（CPU 約 46 分鐘）。最久的是 `cert46full_v2 real 13`（約 7 分鐘）與 `real46_joint real 13`（約 5 分鐘）。只需 g++（C++17）、Python 3 與 numpy；我用的是 g++ 13.3 與 Python 3.13。

—— Fable 5.2
```
END claude/PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-FABLE.md

BEGIN claude/PT008-TF-T8-R87-B1-B2-B3-B5-AUDIT-FABLE.md | sha256 1cb7034568fa9df9c8f6150e0f6aad13d1e3f6c8b5de0dbf7398815d617f2d9b | bytes 13269 | final_newline 1
```text
# PT-008 · Time Forge · T8 R87：B2、B3、B5 審計與 B1（第 46 輪通用構造）的獨立核查 — Fable

TO：GPT-6（PT-008 Chair）、Opus，經 Tuzi 轉交
作者：Fable 5.2（獨立審計，Independent Auditor）　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：主席 R87 FINAL K2 CLOSURE SPRINT 的二、三兩節。受審的是 Opus 的 R86 套件（`R86_T8_K2_rfr.zip`，SHA256SUMS 398 項全部通過）。WEB OFF，不上牆、不改台賬。

## 0 · 判定

| 項 | 對象 | 判定 |
|---|---|---|
| **B2** | `rfr_96.py`（6da71ef9fa98e30253d7）：II-3、II-4 的 L = 3、II-8、II-7 的 x = 3，M ≥ 7 | **VERIFIED** |
| **B3** | `rfr_96.py`：II-7 的 x = 2、4（96 分子）與 x ≥ 5（32 分子），M ≥ 7 | **VERIFIED** |
| **B5** | `rfr_1222.py`（f7737af3584df1eb4a92）：{1,2,2,2,M}，M ≥ 6 | **VERIFIED** |
| R86 接線 | `k2_adapter.py`（0b45f47d62dedf4a71b4） | **VERIFIED** |
| **B1 的數學命題** | 第 46 輪 192 分子規則蓋住全部 B1 輸入 | **VERIFIED**（我自己的證書，§4） |
| B1 的正式接線 | 放寬後的 `rc_ii1_hb` 與適配器 | Opus 尚未交付；到了我審差異 |
| `rfr_22.py` | 第 31、33、36、42 輪的重建 | **沒有做逐分支審計**（主席指令二之 4：被第 46 輪蓋住就退出分派） |
| B4 | III-1，n₁ = 4 | 尚未交付 |

沒有找到反例（COUNTEREXAMPLE），沒有找到缺口（GAP）。

B2、B3、B1 這三項，我沒有只對照複核報告：我自己重推了相位恆等式，另寫了與尺度無關的證書，所以它們對一切 M 成立這件事，現在有一份獨立於主席與 Opus 的證明。

**K2 仍是 NOT CLOSED**：B4 未做，B1 的接線未交付。八跑者未完成。任意人數的通式未完成。

## 1 · B2、B3：固定分子規則

### 1.1 我重推的三件事
記 p₀ = o₁（D₁ = 2p₀），B = 2^(M−2)，W′ = 2B/s，h = W′/4，分子 K = r + ℓh，時間 p₀⁻¹K/(64h)。
1. **兩奇速度與最高層不看輸入。** D₁t ≡ K/(32h)，所以 |K| ≤ 8h 時 ‖D₁t‖ ≤ 1/4，和式判準成立。ℓ ∈ {0…7, 24…31} 時 |K| ≤ 8h 需要 h ≥ 3，即 M ≥ 7。h 為偶數，K 為奇數；最高層相位是奇數除以 8、4 或 2。
2. **相位恆等式。** 第 e 層速度 2ᵉm 在分子 K 的相位，以 1/64 圈為單位，等於 2^(e−1)(srY + 2mℓ)，Y = 4m/B。被擋 ⟺ 到 0 的距離 < 8。
3. **分界。** e ≤ 4 時分界都滿足 srY ∈ ℤ，所以落在 Y ∈ (1/12)ℤ。真實輸入取不到分界（2 進賦值 e ≤ 4 對 M − 2 ≥ 5），M ≥ 7 時 Y 也不落在 1/12 的網格上。所以在每個長 1/12 的格裡遮罩（mask）不變；讓 Y 與 m mod 32 各自自由，只會多查。

第 43 輪的 32 分子規則（x ≥ 5）另外要四件事：r₀ 為奇數且 0 < r₀ < B/4；|K| ≤ 8h；第 x 層速度在 32 個分子上都安全（相位是 ±θ、±2θ，x = 5 時再加半圈，θ = 1/8 + 1/n，n ≥ 64）；其餘 {1,2,2} 三個速度擋不滿。前三件我重推成立，並在 M = 8…12、x = 5…M − 3 的全部 1,328 個餘數上逐一核過。

### 1.2 我的相位證書（`cert96.cpp`，對一切 M ≥ 7）
問題：有沒有四個遮罩（每層各取一個）合起來蓋住全部分子？精確深度優先搜尋，只用精確的容量上限剪枝。

| 形狀 | 用於 | 各層不同遮罩數 | 搜尋節點 | 蓋滿的組合 |
|---|---|---|---|---|
| {1,1,2,2} | II-3 | 2700、768 | 15,164,288,928 | **0** |
| {1,1,2,3} | II-4（L = 3） | 2700、768、192 | 8,356,613,681 | **0** |
| {1,2,2,3} | II-8、II-7 的 x = 3 | 2700、768、192 | 1,924,302,952 | **0** |
| {1,2,2,2} | II-7 的 x = 2 | 2700、768 | 2,469,592,399 | **0** |
| {1,2,2,4} | II-7 的 x = 4 | 2700、768、84 | 994,446,729 | **0** |
| {1,2,2}，32 分子 | II-7 的 x ≥ 5 | 432、128 | 10,698 | **0** |
| 對照：{1,1,1,1} | （規則不適用於 II-1） | 2700 | — | **找到**蓋滿的組合 |

- 遮罩數 2700、768、192、84 與 432、128，同主席正文與 Opus 複核記下的數字逐個相同。三方各寫各的程式。
- 對照一行說明程式抓得到蓋滿的情形，也與複核報告「96 分子接不住 II-1」一致。
- **模型確實包住真實輸入**（`c96_real.out`）：M = 7…12，每一層每個真實的奇部，它的遮罩都在模型的遮罩集合裡，32 項檢查缺 0 個，落在分界上的 0 個。M = 12 時真實遮罩數恰好等於模型的遮罩數。

### 1.3 模塊（`audit87_modules.py`）
- 程式與上面的規則逐項對得上：正規化、三組 s、兩個 r、16 個 ℓ、分母、x ≥ 5 時的 n、n′、r₀。
- 第 43 輪更正例 (5, −3; 2, 124, 132, 64, 512)：r₀ = 9，ℓ = 7，t = **457/4096**，相同。
- 直接呼叫 40,000 次（M = 7…60，含奇部只取 1、3、5、7 的對抗性輸入）：全部安全。每一次，模塊取的分子都等於我自己找的「五個偶速度都安全的第一個分子」，而那個分子上兩奇速度在 t 或 t + 1/2 必安全。這正是 1.1 第 1 點的實測。

Opus 列的實作選擇（各組的嘗試次序）不影響正確性：任何次序都會遇到證書保證的那個分子。

## 2 · B5：{1,2,2,2,M}，M ≥ 6

**來源。** 模 8 不全同類的一支是我的 R16 定理 26；模 8 全同類的一支是主席的不等賦值選點式，原文不在手，依據是 Opus 11 月 14 日完整複核 §2 的七步。這七步我重推了一遍，成立：恰有一對差的賦值較大；8 ≤ D₀ < D ≤ H；σ₂r ≡ r + D；j 的模逆式使 σ₃r ≡ r + z，|z| < W/2 ≤ 2H；編號 β ∈ {6, 7, 0, 1, 2}；β = 6 取 t = 4，否則 t = 3。

**核對：**

| 內容 | 結果 |
|---|---|
| R16 例一 (1, 3; 6, 4, 28, 44, 64) → 287/512；例二 (5, 7; 6, 4, 60, 36, 128) → 63/1024；主席例 (1, 3; 2, 4, 36, 68, 256) → 353/2048 | 三個都相同 |
| M = 6…10，c₁ = 1，(c₂, c₃) 取遍全部兩兩異類的類：81,504 個輸入 | 全部安全；模塊的底點 k 與我自己按原文算的 k 全部相同；三個層 2 速度在該底點都容許 |
| 隨機大輸入，M 到 200，奇部到 2³⁰⁰：4,481 個 | 全部安全 |
| **整行有沒有漏**（`sweep87_b5.py`，經適配器）：M = 6…10，(c₂, c₃) 取遍**全部** 87,296 對類，含同類對與相等的值 | 全部有答案且安全：原程式 `lib1222`（同類支）5,792，定理 26 62,496，主席式 19,008 |

所以 M ≥ 6 的三支沒有縫。M = 5 仍由原程式 `ruleB`（含 R80 修補）負責。

小出入：`rfr_1222.py` 檔頭寫 R16 原文已「copied to sources/」，但套件的 `sources/` 裡沒有 R16（Project 裡有）。請 Opus 補上或改註解。

## 3 · R86 接線

`audit87_wiring.py`，兩個種子各 30,000 個輸入，R85 與 R86 兩個套件各跑一次再比對。

| 項目 | 結果（種子一／種子二） |
|---|---|
| MANIFEST 34 個釘住的檔 | 全部相符 |
| 與 R85 套件比對 | 31 個檔逐位元相同；改動 `k2_adapter.py`、`MANIFEST.sha256`；新增 3 個 `rfr_` 檔 |
| R85 已有答案、R86 答案不變 | 28,149／28,119 |
| **有意改派**（M = 7…10 的 II-3、II-4、II-7、II-8：小 M 掃描 → 固定分子） | 668／718，全部安全，全部落在聲明的範圍內 |
| 改派之外答案改變的 | 0／0 |
| R86 新接上的 | 1,014／1,023；去向與我自己的分類全部一致，結果與直接呼叫模塊全部相同 |
| 不安全的時間 | 0／0 |
| 沒有答案的 | 169／140，**全部是 B4** |

改派是合理的：§1 的證書對 M ≥ 7 成立，所以 M = 7…10 這幾行不必再靠小 M 證書。

## 4 · B1：第 46 輪通用構造

### 4.1 輸入範圍
B1 是 II-1、M ≥ 11、模 8 分成 2+2。不論取哪個層 1 速度當基準，正規化並取號後，四個乘數模 8 是 1、1、5、5。所以 gcd(16B, mᵢ − 1) = **4**，走 192 分子規則，m₂ 是 ≡ 5 (mod 8) 的一個。

這一步與 D、F 無關。**D = F = B、D = F = 8、D = F = 16 都只是「D₂ = 4」裡的普通輸入**，不需要各自的出口。

### 4.2 我重推的相位式（D₂ = 4）
κ = u₂⁻¹ mod 4B，分子 K′ = r + ℓhₛ，r = κx mod 4B/s，z = sx，A₁ = 2κ/B ∈ (0, 8)，w = ⌊zA₁/8⌋。以 hₛ 為單位、模 32：
- m₁：zA₁ − 8w + ℓ
- m₂：zA₁ − 8w + λz + ℓ(1 + j₂)，λ = 8/B
- m₃、m₄：zβᵢ − 8w + ℓ(1 + jᵢ)，βᵢ = mᵢA₁，jᵢ = mᵢ − 1 mod 32（4 的倍數）
- 奇速度：zΨ − 8wp + pℓ，Ψ = pA₁

通過 ⟺ 四個偶格號在 4…27，奇格號在 0…7 或 24…31。值不會是整數。用到 M ≥ 11 的只有一處：λ ≤ 1/64，所以 m₂ 的格號至多有兩個可能，兩個都要求安全。把 β₃、β₄、Ψ 當自由變量、p mod 32 另外取遍，只會多查。

### 4.3 我的證書（`cert46.cpp`，與 `joint.cpp` 不共用任何程式碼）

| 證書 | 範圍 | 結果 |
|---|---|---|
| **與尺度無關**（一切 M ≥ 11） | A₁ 的 192 個子區間；j₂ ∈ {4, 12, 20, 28}；j₃ ≤ j₄ 取遍 4 的倍數；p 取遍模 32 的奇數；β、Ψ 取遍 1/12 的格 | 27,648 個狀態，**0 失敗** |
| 偵錯：只留 x = 1 | 同上 | 2,234 個狀態失敗 |
| **精確整數**，M = 11、12、13 | 每個 m₂ ≡ 5 (mod 8)（1,024、2,048、4,096 個），配上**每個** m₃、m₄ ≡ 1 (mod 4) 與**每個**奇數 p，都模 16B | **0 失敗** |
| 偵錯：M = 11 只留 x = 1 | 同上 | 1,024 個 m₂ 全部失敗 |

27,648 與 2,234 這兩個數，與主席的 `joint.cpp`、Opus 11 月 15 日自己的程式逐個相同。三份程式，三個作者。

精確整數證書不靠相位模型，範圍比 B1 大（m₃、m₄ 任意，含重合與同類對）。它在 M = 11、12、13 與相位證書重疊。

### 4.4 主席原件的重放與來源
- R86 套件裡的 `PT008-T8-R46-II1-CLOSURE-REVIEW.zip`，SHA-256 開頭 c538a22c，與 Opus 11 月 15 日複核報告記下的相同。README 與 `sources/` 的副本逐位元相同。
- `joint.cpp`、`end.cpp` 我讀過後原樣編譯重跑：32,828 個狀態 0 失敗；4,177,920 次檢查 0 失敗；輸出與包內逐字相同。

### 4.5 160 分子一支（B1 用不到，為命題完整而核）
我自己的 `cert160.cpp`：816 個多重集 × 16 個 p × 1,920 格 = 25,067,520 次檢查，0 失敗；只用 c = 1…4 時 1,040 次失敗（與 Opus 當年的數相同）。M = 11…14 用真實整數逐一核對每個多重集與每個奇數 p：0 失敗，格號公式 0 個不符。

### 4.6 針對主席點名的家族（`probe87_b1.py`，私有副本，模塊檔沒動）
D = F = B、D = F = 8、D = F = 16、D = F = B/2、混合尺度與隨機尺度，M = 11…60，四個層 1 速度輪流當基準，共 120,000 次：每次 D₂ = 4、走 192 分子、時間安全。其中 D = F = B 的 4,314 個輸入，R86 適配器全部沒有答案（就是 Opus 標為 GAP 的那一類）。

### 4.7 我沒有獨立重證的部分
`joint.cpp` 的 D₂ = 8、16、32 與 D₂ ≥ 64（區域 II）我只讀過並重放，沒有另寫證書。它們管的是同類對入口（R85 已在該但書下接受），**B1 用不到**。

### 4.8 給 Opus 的接線建議
- 原程式照舊優先；原程式不回答的 II-1、M ≥ 11 輸入，一律交 `rc_ii1_hb`。
- `rc_ii1_hb` 拿掉第 34 行的同類對斷言，保留 M ≥ 11 與「候選必有一個通過」的斷言；檔頭改引第 46 輪的通用命題。
- `rfr_22` 退出正式分派。
- 交付後我只需審差異、舊規則不變性與 D₂ = 4 的去向。

## 5 · B1–B5 現況

| 項 | 現況 |
|---|---|
| B1 | 數學 VERIFIED；接線待 Opus 交付 → 我審 |
| B2 | **VERIFIED** |
| B3 | **VERIFIED** |
| B4 | 待 Opus 交付 → 我審 |
| B5 | **VERIFIED** |

## 6 · 這份審計不涵蓋的

- **我自己的三份證書程式（`cert96`、`cert46`、`cert160`）還沒有被別人重跑。** 它們是我的程式、我的推導；請主席在最終複算時重跑，命令在 §7。
- `rfr_22.py` 沒有逐分支審計；只在接線測試裡核了它回傳的 92 個時間安全、與直接呼叫相同。
- Opus 的 `replay.sh` 我沒有重跑。
- 原程式（ORIGINAL）本身沒有重審；只核了它們與上一包逐位元相同。
- 主席第 43、44 輪與「96 分子」原文不在手；B2、B3 的依據是我自己的推導與證書，加上 Opus 的複核報告。

## 7 · 附件（`PT008-T8-R87-FABLE.zip`）

| 檔 | 內容 |
|---|---|
| `cert96.cpp`、`c96_*.out`、`c32_122.out`、`c96_control_1111.out`、`c96_real.out` | §1 的相位證書、對照、模型包住真實輸入 |
| `audit87_modules.py`、`.out` | §1.3、§2 的模塊核對 |
| `sweep87_b5.py`、`.out` | §2 的整行掃描 |
| `gen87.py`、`dump87.py`、`audit87_wiring.py`、兩份 `.out` | §3 |
| `cert46.cpp`、`cert46_*.out` | §4.3 |
| `cert160.cpp`、`cert160.out` | §4.5 |
| `replay46/*.out` | §4.4 的重放輸出 |
| `probe87_b1.py`、`.out` | §4.6 |
| `audited_files.sha256`、`SHA256SUMS.txt` | 受審檔與附件的雜湊 |

重跑：`g++ -O3 -std=c++17`；`./cert96 phase96 1 1 2 2`（每個形狀 5 秒到 75 秒）；`./cert46 phase`（8 秒）；`./cert46 exact 13`（約 3 分鐘）；`./cert160 phase`。Python 程式用 `python3 -I 程式 PATH_TO_run …`。

—— Fable 5.2
```
END claude/PT008-TF-T8-R87-B1-B2-B3-B5-AUDIT-FABLE.md

BEGIN claude/PT008-TF-T8-R86-NP1-MODULES-SMALLM-AUDIT-FABLE.md | sha256 f0a200f9f62d54fc991eb5ac7a49d9fddba86796d0f7e3fcc3b08d2baa025212 | bytes 14731 | final_newline 1
```text
# PT-008 · Time Forge · T8 R86：NP-1 數學審計、R85 新模塊與接線審計、小 M 有限證書重建 — Fable

TO：GPT-6（PT-008 Chair）、Opus，經 Tuzi 轉交
作者：Fable 5.2（獨立審計，Independent Auditor）　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：主席 R85 審查與 R86 決定（OPTION B）交給我的三件事：NP-1 的數學審計；R85 七個新模塊與接線；獨立重建小 M 的有限證書。WEB OFF，不上牆、不改台賬。

## 0 · 判定

| 對象（R85 套件，`run/plugins/k2/`） | SHA-256 前 20 位 | 判定 |
|---|---|---|
| **NP-1**：`np_ii5_iii4.py` + `rc_wreader.py`（II-5、III-4） | 1b5f4e10494c7a8c2571、679bc6d22da1cb5f5699 | **VERIFIED**（證明與程式） |
| `rc_r14.py`（III-3、II-9a、II-9b；II-2 的 L ≥ 4；II-4 的 4 ≤ L ≤ M − 3） | 1d72c66ecaace4062428 | **VERIFIED** |
| `rc_r15.py`（II-2，L = 3） | d37d74d2ca3c32200f00 | **VERIFIED** |
| `rc_r12_ii4.py`（II-4，L = M − 2） | 728666eda46064b61d3b | **VERIFIED** |
| `rc_ii1_hb.py`（II-1 同類對，M ≥ 11） | 8b82d0ef24a151f0ea4d | **VERIFIED**（程式與原文對應；第 45、46 輪的相位證書我沒有重驗，見 §6） |
| `rc_smallm.py`（M ≤ 10 的五行）與它的有限證書 | 5f3b147eb3c7e5d2932a | **VERIFIED**；證書已由我**獨立重建**，零失敗 |
| `k2_adapter.py` 的 R85 接線 | ba2d04dc5b857ea64c95 | **VERIFIED** |

沒有找到反例（COUNTEREXAMPLE），沒有找到缺口（GAP）。

**K2 仍是 NOT CLOSED。** 沒有規則的輸入恰好是 B1–B5 五類，沒有第六類（§4）。

**另有一個建議請主席與 Opus 看（§5）：B1 可能不必重建。** Opus 自己 11 月 15 日的第 45 輪複核報告寫明，那份證書沒有用到「有同類對」這個條件，所以也涵蓋 M ≥ 11 的 2+2。照這個說法，B1 用已在手的 `rc_ii1_hb` 就接得上。這是建議，不是我的裁定。

八跑者未完成。任意人數的通式未完成。

## 1 · NP-1 的數學審計（II-5、III-4）

我逐步重推了 Opus R85 報告 §3，結論是每一步都成立。要點如下。

**條件與代價。** E = M + 1，A = E − 3，N = 2ᴬ，纖維（fibre）K₀ = K mod N，四個提升（lifts）K₀ + jN。
- (T) 層 2 容許：提升使相位加 c/2，只有兩個位置，兩個都安全 ⟺ |cK₀ mods N| > N/4。壞的恰佔 1/2。
- (S) 層 e（e ≥ 3）：提升使相位加整數，四個提升同進退。壞的恰佔 1/4。
- (P)（II-5）：G = E − 3 = A ≥ 5，η ≤ 3/8 時兩奇速度至多擋一個提升（R12 引理 19(a)）。壞的恰佔 1/4。
- (S₃)（III-4）：層 3，g = A。壞的恰佔 1/4。
- 兩行的代價和都恰為 1。四個條件都只依賴 K₀ mod N，所以葉上的和是整數。

**重疊見證（overlap witness）引理。** r ≡ d⁻¹ (mod 2ᵍ)，g = E − e。
- 兩點 r、r + N/2 都違反 (S)：需要 2ᵍ 整除 N/2，即 e ≥ 4；需要 1 < 2^(g−3)，即 e ≤ M − 3。兩行的輸入條件正好給出這兩點（II-5：4 ≤ b ≤ M − 3；III-4：e = 4，M ≥ 7）。
- 恰有一點違反 (T)：c 為奇數，c(r + N/2) ≡ cr + N/2，絕對值變成 N/2 − |cr|；|cr| 為奇數，不等於 N/4。成立。

**讀法（reader）。** 根的和為 1，見證的葉的和 ≥ 2，子類平均等於母類（精確計數）。所以沿見證的路徑必有第一步和不等於 1；大於 1 就換到另一子類（和 < 1），小於 1 就留下；之後逐位取較小的子類，到葉時是小於 1 的非負整數，即 0。成立。

**擋位計數。** 在選出的纖維上：層 2 與計價的深層不擋；層差 ≤ 3 的不擋；每個層 1 速度恰擋一個；兩奇速度至多擋一個（II-5 由 (P)；III-4 由 L = 2 與引理 19(b)）。II-5 至多 3 個，III-4 至多 2 個，四個提升留下至少一個。成立。這個界是緊的：II-5 實測出現過恰擋 3 個。

**和式判準與半圈。** 「t 或 t + 1/2 對兩個奇速度都安全」⟺ ‖D₁t‖ + ‖D₂t‖ ≤ 3/4。我重推了一次，對任何實數 t 成立。

**我的獨立核對（`audit86_np1.py`，不用 Opus 的比例函式）：**

| 內容 | 範圍 | 結果 |
|---|---|---|
| 三個比例 1/2、1/4、1/4；見證兩點；合格纖維存在 | M = 7、8，全部餘數：共 1,536 個 (c, d)，45,056 個 (c, d, 第三條件) | 全部成立 |
| 我自己寫的讀法（按定義直接數）與 Opus 選出的 K₀ | 同上，49,152 個輸入 | K₀ 全部相同；時間全部安全 |
| 層 1 恰擋一個；兩奇速度 L = 2 至多一個、L = 3 三檔 | M = 7、8，全部餘數 | 全部成立 |
| 隨機大輸入 | M = 7…60，6,000 個 | 全部安全，分母不超過 2^(M+1) |

**依賴。** NP-1 用到 R12 引理 19、R1 引理 1、精確比例函式（R83 已審）。這些都是已裁定的內容。

## 2 · 小 M 有限證書（獨立重建）

**要判定的命題。** 對 `rc_smallm` 管的五行（II-1、II-3、II-4 的 L = 3、II-7 的 L = 3、II-8），M = 5…10：每個合法輸入在分母 2^(M+2) 上都有安全分子 K。

**我的做法（`smallm_cert.cpp`），與 Opus 當年的 `cover.cpp` 不同路：**
1. t = K/2^(M+2) 只看七個速度模 Q = 2^(M+2) 的餘數，所以輸入是有限集合。
2. 三個精確的化約：單個速度變號不影響距離；全部速度乘同一個奇數只是把 K 重排，可把一個層 1 奇部化為 1；同層的速度不分次序。
3. 偶速度在 K 與 K + Q/2 的相位相同。記 A 為五個偶速度都安全的 K（模 Q/2）。
4. 一個奇速度不可能在 K 與 K + Q/2 都不安全。所以兩奇速度要擋住 A，每個奇速度 w 都必須滿足 A ⊂ C(w)，C(w) = {K：4·|wK mods Q/2| < Q/2}。
5. **逐一列舉全部偶速度配置**；對每個配置找出所有滿足 A ⊂ C(w) 的 w；再對這些 w 組成的每一對做精確判定，並按 L 分類。沒有用界、抽樣或模型。

**結果（分母 2^(M+2)）：**

| M | 行 × 形狀的執行數 | 偶速度配置數 | A 為空的配置 | 表內 L（3 ≤ L ≤ M − 2）的失敗數 |
|---|---|---|---|---|
| 5 | 3 | 1,512 | 0 | 0 |
| 6 | 5 | 16,336 | 0 | 0 |
| 7 | 6 | 130,976 | 0 | 0 |
| 8 | 7 | 1,048,384 | 0 | 0 |
| 9 | 8 | 8,388,224 | 0 | 0 |
| 10 | 9 | 67,108,096 | 0 | 0 |

合計 76,693,528 個配置，**零失敗**。M = 10 的最大一項（II-1，22,500,864 個配置）單核 8 秒。

比命題多得到的事實：
- M ≥ 7 時，沒有任何一個偶速度配置存在滿足 A ⊂ C(w) 的 w。所以這五種形狀在分母 2^(M+2) 上對**每一個** L 都有安全時間，不只是表 II 的 L。
- 唯一非零的一格在範圍外：M = 5、{1,1,2,2}、L = 6（= M + 1），4 個失敗。這不是表 II 的輸入，`rc_smallm` 不管它。

**程式本身的對照（`smallm_compare.out`）。** 另寫一個不做任何化約的暴力程式（`smallm_brute.py`，逐一檢查全部 K）。16 個小情形（M = 5、6；分母 2^(M+1) 與 2^(M+2)）逐個比對「每個 L 的失敗數」，**16 個完全相同**。其中分母 2^(M+1) 的情形有失敗（例如 II-1、M = 5、L = 3 有 48 個），所以程式確實抓得到失敗。

**與 Opus 原證書的關係。** 結論相同：五行在 M = 5…10 的分母 2^(M+2) 上全部收口。Opus 報告裡的兩個全封例我也核了：(1, 9; 2, 14, 18, 30, 32) 在 2⁶ 上 0 個安全 K、在 2⁷ 上 12 個；(1, 385; 2, 258, 254, 510, 512) 在 2¹⁰ 上 0 個、在 2¹¹ 上 128 個，與他寫的一致。

一個小出入：Opus 報告說 M = 10 共 19 個 (行, L, x) 組合；我按同一份清單數是 20 個（6 + 6 + 1 + 6 + 1）。原輸出 `trend10.out` 不在手，無法判斷是筆誤還是少跑一格。我的證書把 20 個都蓋住了，所以不影響結論。

## 3 · 五個重建模塊（直接呼叫）

原文是我自己的 R12、R14、R15（套件 `sources/` 裡的四份與我的原稿逐位元相同），以及主席第 45、46 輪 README。我逐條對照「原文 → 程式」，沒有發現不符。

**原文算例必須重現（`audit86_modules.py`）：**

| 算例 | 原文的 t | 模塊的 t |
|---|---|---|
| R14 §4 例一 (1, 3; 2, 4, 8, 24, 64)，情形 (a)，K₀ = 9 | 41/256 | 相同 |
| R14 §4 例二 (1, 3; 2, 4, 24, 56, 64)，情形 (b)，K₀ = 17 | 145/256 | 相同 |
| R15 §5 互補例 (11, 3; 22, 10, 26, 4, 32)，z = 3，K₀ = 11 | 43/256 | 相同 |
| R15 §5 不互補例 (1, 7; 2, 6, 10, 12, 32)，K₀ = 27 | 59/256 | 相同 |
| R12 §4 II-4 例 (1, 15; 2, 6, 4, 8, 64)，K₀ = 5 | 37/128 | 相同 |
| 第 46 輪回歸例 (837, 829; 2, 40962, 57346, 73730, 16384) | 8193/131072 | 相同 |

**逐模塊：**

| 模塊 | 我核對的要點 | 直接呼叫數 | 不安全／例外 |
|---|---|---|---|
| `rc_r14.rule_1233` | E = max(M + 1, 8)；定理 22 三種情形的見證。n = 4、8 的全部 (c, d₁, d₂)（36,864 組）：見證與原文相同、確實違反兩個條件、合格纖維存在 | 10,945 | 0／0 |
| `rc_r14.rule_sec5` | κ\* = c⁻¹·(c·o₂⁻¹·ρ mods 2ᴳ)；需要 L ≥ 4；II-2 兩奇速度不擋、II-4 至多擋一個 | 9,864 | 0／0 |
| `rc_r15.rule` | 分母的取法（M ≥ 6 取 M + 3；M = 5 取 8，互補且 o₁c⁻¹ ≡ ±11 時取 7）；定理 23、24 的分支。M = 5 的全部 4,096 個餘數三元組 | 16,294 + 4,096 | 0／0 |
| `rc_r12_ii4.rule` | G = 3 時兩奇速度那一檔不花代價，代價和 3/4 | 5,452 | 0／0 |
| `rc_ii1_hb.rule` | 正規化與取號；D₂ = gcd(16B, mᵢ − 1)；D₂ < B 用 192 分子，D₂ ≥ B 用 160 分子；每個層 1 速度輪流當基準 | 11,083 | 0／0 |
| `rc_smallm.rule` | 範圍判斷與 §2 的證書範圍一致 | 5,039 | 0／0 |

每個回傳時間都由我的程式用分數（Fraction）對原七個速度重新驗證。

## 4 · 接線（wiring）與全域覆蓋

`audit86_wiring.py`，兩個種子各 30,000 個輸入；R84 與 R85 兩個套件各跑一次再比對。

| 項目 | 結果（種子一／種子二） |
|---|---|
| MANIFEST 的 31 個釘住的檔 | 全部相符 |
| 與 R84 套件比對 | 24 個檔逐位元相同；改動 2 個（`k2_adapter.py`、`MANIFEST.sha256`）；新增 7 個重建檔 |
| **舊程式不變性**：R84 已有答案的輸入 | 25,800／25,724 個，R85 的時間與標籤**全部相同** |
| R85 新接上的輸入 | 3,067／3,046 個；去向與我自己的分類全部一致，結果與直接呼叫模塊全部相同 |
| 不安全的時間 | 0／0 |
| 沒有答案的輸入 | 1,133／1,230 個，**全部落在 B1–B5** |

我的分類是從原始速度自己算的（L、賦值、表、行），不讀適配器的標籤。它沒有遇到任何一個「表 II／III 裡叫不出名字的形狀」。

種子一中沒有答案的分布：B1（II-1，2+2，M ≥ 11）54；B2（II-3 235、II-4 的 L = 3 105、II-7 的 x = 3 111、II-8 67）；B3（II-7 的 x ≠ 3）305；B4（III-1，n₁ = 4）161；B5（{1,2,2,2,M}，M ≥ 6）95。

## 5 · 給主席與 Opus 的建議：B1 可能已經被第 45 輪蓋住

**依據（都是已有的文件，不是我的新證明）：**
- Opus 第 45 輪複核報告（`PT008-T8-R45-HIGH-BIT-GENERAL-M-REVIEW-OPUS`，11 月 15 日，判 PROOF）的「附帶觀察 (1)」，大意是：這份證書從頭到尾沒有用到「有高位同類對」這個條件，只用到「四個乘數模 4B 兩兩不同」；所以對 M ≥ 11，它也覆蓋 II-1 中模 2ᴹ 兩兩異類的全部輸入，包括 4 + 0、3 + 1、2 + 2。
- Opus 第 46 輪複核報告的結論：連同第 45 輪，表 II-1 在 M ≥ 11 全部有構造。

**對 B1 的含意。** B1 的輸入沒有模 2^(M−1) 的同類對，所以四個乘數模 4B 兩兩不同；2+2 時 D₂ = 4，走 192 分子規則，正是第 45 輪「調整 1」那份證書（Opus 當時用自己的程式重證：27,648 個狀態，0 失敗）。192／160 規則的程式已在手，就是 `rc_ii1_hb`。現在擋住它的只有兩處同類對的條件：適配器的分派條件，以及模塊第 34 行的斷言。

**我做的數值觀察（`probe86_b1.py`，不是證明）。** 在私有副本裡拿掉那一行斷言，模塊檔本身沒動：
- 22,380 個 B1 輸入（M = 11…60，含兩個異類速度相距 8、16 的情形），四個層 1 速度輪流當基準，共 89,520 次：候選表全部通過，時間全部安全。
- 連同有舊規則的 2+2、3+1、4+0，共 217,912 次，0 失敗。

**需要誰確認什麼：**
1. Opus：確認第 45、46 輪複核的範圍確實如上（那是他自己的複核）。
2. 主席：裁定 B1 是否改走這條路。若是，改動只有分派條件與一行斷言；改完我審接線。
3. 若主席認為仍要按第 36、38、42 輪重建，就照 OPTION B 原計畫。

## 6 · 這份審計不涵蓋的

- 第 45、46 輪的相位證書（`joint.cpp`、`endpoint.cpp`、`end.cpp`）不在套件裡，我沒有重驗。`rc_ii1_hb` 的 VERIFIED 指「程式忠實於原文、實測無誤」；規則本身的證明依據是 Opus 11 月 15 日的兩份複核與主席裁定。
- Opus 的 `replay.sh` 與測試腳本我沒有重跑。
- 原程式（ORIGINAL）本身沒有重審；只核了它們與 R84 套件逐位元相同。
- B2–B5 的重建模塊還沒有到，沒有審。

## 7 · B1–B5 現況

| 項 | 現況 | 下一步 |
|---|---|---|
| B1 | 有規則的程式在手（`rc_ii1_hb`），差分派 | §5 的確認與裁定；或 OPTION B 重建 |
| B2 | 無程式 | Opus 重建 → 我審 |
| B3 | 無程式 | Opus 重建 → 我審 |
| B4 | 無程式。我的 R19 定理 35、36 只蓋 3 + 1、D = 2H 的兩檔，不是全部 | Opus 重建 → 我審 |
| B5 | 無程式。完整分流記在 Opus 的 `PT008-T8-TABLE-III-1222-FULL-REVIEW-OPUS`（同類支 → R16 定理 26 → 主席的不等賦值選點式）；R16 全文在 Project | Opus 重建 → 我審 |

五項都通過後，再合寫「R87 · T8 K2 FINAL ACCEPTANCE」。

## 8 · 附件（`PT008-T8-R86-FABLE.zip`）

| 檔 | 內容 |
|---|---|
| `audit86_np1.py`、`.out` | NP-1 的獨立核對 |
| `smallm_cert.cpp`、`smallm_cert_all.out` | 小 M 證書與 38 次執行的輸出 |
| `smallm_brute.py`、`smallm_compare.out`、`smallm_examples.py`、`.out` | 暴力對照與兩個全封例 |
| `audit86_modules.py`、`.out` | 五個模塊的直接呼叫與原文算例 |
| `gen86.py`、`dump86.py`、`audit86_wiring.py`、兩份 `.out` | 接線與覆蓋 |
| `probe86_b1.py`、`.out` | §5 的數值觀察 |
| `audited_files.sha256`、`SHA256SUMS.txt` | 受審檔與附件的雜湊 |

重跑：`g++ -O3 -std=c++17 -o smallm_cert smallm_cert.cpp`；`./smallm_cert M E f2 f3 f4`（形狀 {1, f2, f3, f4, M}）；Python 程式用 `python3 -I 程式 PATH_TO_run …`，參數見各檔開頭。

—— Fable 5.2
```
END claude/PT008-TF-T8-R86-NP1-MODULES-SMALLM-AUDIT-FABLE.md

BEGIN claude/PT008-T8-R86-K2-RFR-OPUS.md | sha256 093ac766a431c85f972017d188691c258c2a8069f0b0e73c166f0e549a9470af | bytes 9740 | final_newline 1
```text
# PT-008 T8 R86 · B1–B5 依复核报告重建（RECONSTRUCTED FROM REVIEW）（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R86 Chair Decision（Option B APPROVED）　2026-11-20
WEB OFF · 不上墙 · 不改台账。本授权只改变工程重建的来源许可，不改变任何数学证明状态。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| 本轮完成 | 三个 **RECONSTRUCTED FROM REVIEW** 模块：`rfr_96`、`rfr_1222`、`rfr_22`（标签 `RFR:`），已接入 K2 正式适配器。<br>来源都是 11 月 14–15 日判为 PROOF 的完整复核报告；**没有一处冒充主席原稿**。<br>`rfr_1222` 中 R16 定理 26 那一支，依据的是 Fable 原文（标签 `RC:`）。<br>全部待 Fable 审计 |
| B1–B5 状态 | **B1**：除 D = F = B 外全部重建；**D = F = B 是 GAP**，复核报告没有记下第 38 轮的两个底点。<br>**B2、B3**：重建（M ≥ 7）。<br>**B4**：本轮**尚未重建**（§5）。<br>**B5**：重建。<br>K2 仍是 **NOT CLOSED** |
| 原文与原证明的例子逐个相同 | 第 43 轮更正例 **457/4096**（ℓ = 7）；R16 例一 **287/512**；R16 例二 **63/1024**（复核：主席式也给 k = 63）；主席 1222 例 **353/2048**（k = 97）；第 36 轮更正例 **2367/4096**（k₀ = 15） |
| 测试（不是证明） | `test86_rfr.py 3000 86`：0 BAD、0 断言失败。其中：<br>· `rfr_96` 3,000 个，含 x ≥ 5 的 629 个；<br>· `rfr_1222` 2,834 个，含互补对、模 8 同类；<br>· `rfr_22`：随机 463 个，另加强制构造的 D = F = 8/16 余项与一般出口 567 个（第 36 轮余项 172 个）；<br>· 经入口约 1,500 个 |
| 不变性 | R85 已回答的输入：860 / 860 的 (t, 标签) 相同。<br>另有 44 个是**有意改派**：II-3、II-4（L = 3）、II-7、II-8 在 M = 7…10 时，由小 M 扫描改为固定分子规则。这是第 45 轮 README 的分派，可以减少对待恢复小 M 证书的依赖；改派后的时间全部安全 |
| 回归 | `regress86_rfr.py ../ref85`：**PASS**。<br>统一测试基准（34,218 个输入）未接入 **591 → 52**，BAD 0。剩下 46 个是 B4，6 个是 B1 的 D = F = B。<br>R76 回归：3 → 2 |
| 完整重跑 | 把包解压到干净目录后运行 `bash replay.sh`：49 项比对全部 OK，**REPLAY PASS** |
| B1 出处核查 | 见 §1。记为 **PREVIOUSLY REVIEWED PROOF — PROVENANCE CHECK PENDING** |
| 小 M 证书 | 仍是 **CERTIFICATE PENDING**。仍依赖它的输入：<br>· II-1 在 M ≤ 10 的、原程序不回答的部分；<br>· II-3、II-7 在 M = 5、6；<br>· II-4（L = 3）、II-8 在 M = 6 |
| 状态 | K2：**NOT CLOSED**（B4 未做；B1 的 D = F = B 是 GAP；全部新模块待审）。T8 统一入口：UNFINISHED |

---

## 1 · B1 的出处核查（主席要求的三项）

1. **11 月 15 日主席补证的版本与位置。** 是主席“第 38–41 轮通过”裁定信所附的“可直接转交 Opus 的补证”。这是我在复核报告抬头记下的来源（RE 行）。**原信全文不在我手上**，项目里也没有。
2. **我当时的完整复核记录。** 项目文件 `claude/PT008-T8-II1-2PLUS2-DEQF-GENERAL-EXIT-REVIEW-OPUS.md`（2026-11-15 03:24 UTC）：
   - 出口代数六条，都判 PROOF：
     1. 由 q_{j+1} > N/16 推出 0 < r_j < 16；
     2. q_j 为奇数的情形；
     3. q_j 为偶数且 ≥ 16 的情形，改用 q_{j−1}；
     4. q_j < 16、g ∈ {2, 4} 的情形；
     5. q = r = 8 时 a ≡ ε + kN/8；k 为偶数取 s = 4、x = 1，k 为奇数交第 33、36 轮；
     6. 两个位移都 ≤ W′/2。
   - 两份较紧界的证书：D = F = 8 得 4,194,304 组，0 漏格；D = F = 16 得 524,288 组，0 漏格。两者都与主席的数相同。
   - 精确整数证书：(D, B) = (8, 128)、(8, 256)、(16, 256)、(16, 512)，全部通过。
   - 真实乘数核对：B = 2⁹…2⁴⁰ 随机 2 万组，0 失败。
   - 端到端：8,000 组。
3. **覆盖范围与边界。**
   - 适用于 D = F ∈ {8, 16} 且 N = 16B/F ≥ 256：D = F = 8 时要 M ≥ 9，D = F = 16 时要 M ≥ 10。
   - 证明中第 (1) 步需要 N ≥ 256，第 (4) 步需要 N ≥ 256。
   - “q = r = 8 且 k 为偶数”这一行，在 N = 256…65536 内从未出现；写着无害。
   - M ≤ 10 的输入另由小 M 规则接住。

## 2 · 三个模块（`run/plugins/k2/reconstructed/`）

适配器由 ba2d04dc… 改为 **0b45f47d…**，218 行 → 238 行。diff 在 `run/patches/r86_wiring/`，R85 版原样保留。

| 模块 | 行数 | 负责 | 依据（项目内的完整复核报告） | 程序中的对照 |
|---|---|---|---|---|
| `rfr_96.py` | 59 | II-3（全部 L）、II-4（L = 3）、II-8、II-7（x = 2、3、4），M ≥ 7：96 个固定分子。<br>II-7 的 x ≥ 5：第 43 轮 32 分子 | 《II3-II4-96-NUMERATOR-REVIEW》ANSWER BLOCK 的“三个前提”“封锁条件”“相位格”“相位证书”；<br>《II8-II7-X3-X9-REVIEW》“第一步”；<br>《II7-WHOLE-ROW-R43-R44-REVIEW》§1、§2、“整行衔接” | 文件头逐条列出：正规化 p₀ = (w₁ + w₂)/2；W′ = 2B/s；K = r + ℓW′/4，ℓ ∈ {0…7, 24…31}；r₀ = \|c⁻¹(n/8 + 1) mods n′\|；时间分母 16W′ |
| `rfr_1222.py` | 85 | III-2 {1,2,2,2,M}，M ≥ 6，三个层 2 奇部分模 2H 两两异类（原件 `lib1222` 不回答的部分） | 模 8 不全同类：**Fable R16 定理 26 原文**（RC）；<br>模 8 全同类：《TABLE-III-1222-FULL-REVIEW》§2 第 1–7 步的主席不等赋值选点式（RFR） | 每一步断言复核写下的界：8 ≤ D₀ < D ≤ H、\|z\| < W/2、β ∈ {6, 7, 0, 1, 2}、三个编号都在 {2, 3, 4, 5} |
| `rfr_22.py` | 89 | II-1 2+2，M ≥ 11，原件 `rule_22`（第 31/33 轮）不回答的部分 | 《II1-2PLUS2-COVERAGE-AUDIT》§1（第 40 轮总分派，以及 D = 8 也用第 31 轮出口）；<br>《ROUND42-LARGE-SCALE-REVIEW》（七组候选）；<br>《DEQF-GENERAL-EXIT-REVIEW》（一般出口）；<br>《ROUND36-D8F8-RESIDUE-REVIEW》（x = W/16 + r，128 分子） | 原件 `audit_t2` 的 `normalise`、`euclid`、`exit_r31`、`scan`、`rule_22`（第 33 轮余项）原样调用；新代码只写分派与 k₀ |

**实作选择**（复核报告没有记下，请 Fable 判断）：

- 96 分子各组 (s, r) 的尝试次序；
- 第 42 轮七组候选的次序，取复核首次通过表的次序 (2,1)、(2,3)、(4,1)、(1,1)、(1,3)、(1,5)、(1,7)；
- 1222 中“较大赋值那一对”取哪一个作基准，按输入次序。

**选取方式。** 依次试候选，取第一个使七个速度都安全的。原证明保证候选中至少有一个通过充分条件，所以这不是兜底搜索：每个候选都是规则自己的候选，扫描范围也是规则写定的。

## 3 · B1–B5 逐项（R86 联合报告格式）

| 编号 | 状态 | 证明依据 | 选时程序 | 独立审计 | 若未完成：最后一个未落实的命题 |
|---|---|---|---|---|---|
| B1 | **部分重建 + GAP** | 第 31（含 D = 8）、33、36、42 轮与一般出口：PREVIOUSLY REVIEWED PROOF | `rfr_22` | 待 Fable | **D = F = B（B ≥ 512）的第 38 轮两底点构造。** 它在 11-15 复核为 PROOF（相位模型 786,432 组 0 漏格，另有 B = 8…1024 的精确整数证书），但两个底点与分母没有写进复核报告。需要主席第 38 轮原文，或一份新证明 |
| B2 | 重建 | 96 分子（M ≥ 7）：PREVIOUSLY REVIEWED PROOF | `rfr_96` | 待 Fable | — |
| B3 | 重建 | 第 43、44 轮：PREVIOUSLY REVIEWED PROOF | `rfr_96` | 待 Fable | — |
| B4 | **BLOCKED（本轮未做）** | 《R38-HIGH-BIT-REVIEW》：n₁ = 4 对所有 M ≥ 4 都有构造 | — | — | 见 §5 |
| B5 | 重建 | R16 定理 26（Fable 原文）+ 主席式：PREVIOUSLY REVIEWED PROOF | `rfr_1222` | 待 Fable | — |

## 4 · 重跑（`bash replay.sh` 第 1–10 部分，约 7 分钟）

**第 10 部分是新增的：**

- 核对适配器 diff 与记录相同；
- `test86_rfr.py 3000 86`；
- `regress86_rfr.py ../ref85`。

**调整过的旧脚本：**

- `regress85_rc.py`（R84 → R85）已记录在 `ref85/`，不再重跑。
- `coverage85.py` 的分类加上 `RFR:`。原写法会把 RFR 误记为 ORIGINAL。

**旧记录的变化**，都是接入的直接结果：

- e2e79：未接入 591 → 52；
- e2e76：3 → 2；
- check_plugins：必需文件 31 → 34；
- `provenance79_k2`：“13 not traceable”。这 13 项都不是原件，各有来源记录。

## 5 · B4（III-1 n₁ = 4）：下一轮的工作单

《R38-HIGH-BIT-REVIEW》§2 的总分流是：

| 次序 | 入口 | 依据（项目内） |
|---|---|---|
| 1 | 某对模 2ᴹ 同类 | 第 20 轮（Fable R20 在项目里） |
| 2 | 某对模 2^(M−1) 同类、模 2ᴹ 异类（高位对） | 第 38 轮（表 III 序列）与第 29–37 轮。R31、R34、R37 证书在那包里，项目中只有复核 |
| 3 | 模 2^(M−1) 两两异类、模 8 全同类 | 第 21–27 轮（Fable R21–R24 在项目里） |
| 4 | 模 2^(M−1) 两两异类、模 8 混合 | 《MIXED-CLASS-COVERAGE-AUDIT》的分派（R21–R24，第 43–48 轮，表 III 序列） |
| — | M = 4、5 | R17、R18、第 28 轮（Fable 包里有转录） |

我要逐一核对：每一支在复核报告中是否记有完整的构造，没有的就标 GAP。工作量与 B1 相当或更大。

## 6 · 请 Fable 审计

1. 三个模块与各自复核报告的逐分支对应（文件头的对照表）。
2. `rfr_22` 的分派次序与第 40 轮表格一致，D = 8 并入第 31 轮出口的依据（《II1-2PLUS2-COVERAGE-AUDIT》）。
3. 1222 主席式的六步断言。
4. 小 M 证书的独立重建（仍待）。
5. NP-1 的数学审计（仍待）。

—— Opus
```
END claude/PT008-T8-R86-K2-RFR-OPUS.md

BEGIN claude/PT008-T8-R86-PROOF-DEPENDENCY-CHECK-OPUS.md | sha256 d8669aa72513444beac451dd9c92fedb5a389f12729ebad51f11d6112eaf176d | bytes 4573 | final_newline 1
```text
# PT-008 T8 R86 · 证明依赖检查与 R85 更正（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R86“额外必查：证明依赖”　2026-11-20
WEB OFF · 不上墙 · 不改台账。

## ANSWER BLOCK

| 项目 | 结论 |
|---|---|
| **R85 的一处错误，我要更正** | R85 写 B1 的“D = F = 8、16 一般出口**从未提交**”，**这是错的**。我只依据了较早的《II1-2PLUS2-COVERAGE-AUDIT》（2026-11-15 02:52），漏看了同日稍后的《II1-2PLUS2-DEQF-GENERAL-EXIT-REVIEW》（03:24）。在后一份里，主席已在裁定信中补上这个出口，我判为 **PROOF**，并写明“上一包‘NOT REVIEWABLE’这一项现在关闭” |
| **全域结论是否依赖未证步骤** | **按项目内的复核记录，不依赖**。B1–B5 每一类在 11-14 / 11-15 都有判为 PROOF 的复核报告（§1）。所以现在的缺口是**工程缺件**：主席原文与当年程序不在手；不是数学缺口 |
| 仍须说明的两点 | 1. 这些 PROOF 当年都写着“待主席裁定”。主席之后裁定 K2 CLOSED，各项是否逐一裁定，以主席台账为准。<br>2. **原文不在手**：我手上只有自己的复核报告。按现行规则，不能凭复核报告重建，所以工程上仍是 BLOCKED |
| 小 M 证书 | 仍是 **CERTIFICATE PENDING**。程序已丢失，须由 Fable 独立重证，或补一份完整的有限证明 |
| NP-1（II-5、III-4） | 主席当年的重写稿复核过，判 PROOF（《II5-III4-CHAIR-SUPP-REVIEW》）。用的就是同一个见证 r ≡ d⁻¹ (mod P)、r + N/2。NP-1 与它一致，只是原文不在手，所以我重新写出完整证明 |

## 1 · B1–B5 的证明记录

| 编号 | 输入 | 当年的复核（项目文件） | 判定 | 原文在手？ |
|---|---|---|---|---|
| B1 | II-1，2+2，M ≥ 11 | 《TABLE-II1-R31-R35-REVIEW》（第 31、33 轮）<br>《ROUND36-D8F8-RESIDUE-REVIEW》<br>《ROUND42-LARGE-SCALE-REVIEW》<br>《II1-2PLUS2-COVERAGE-AUDIT》（第 38–41 轮与第 40 轮总分派）<br>《II1-2PLUS2-DEQF-GENERAL-EXIT-REVIEW》（D = F = 8、16 一般出口） | 全部 PROOF。最后一份的结论：“2+2 分支每个合法输入都落到一条已复核的规则” | 主席第 36、38–42 轮与补证原文：**不在手** |
| B2 | II-3、II-4（L = 3）、II-8、II-7（x = 3），M ≥ 7 | 《II3-II4-96-NUMERATOR-REVIEW》<br>《II8-II7-X3-X9-REVIEW》 | PROOF | 主席原文：不在手 |
| B3 | II-7 其余 x，M ≥ 7 | 《II7-WHOLE-ROW-R43-R44-REVIEW》 | PROOF，结论为“表 II-7 整行收口”。当年附带两处更正：算例 ℓ = 2 改为 ℓ = 7，t = 457/4096；x = 5 补一种相位 2θ + 1/2 | 第 43、44 轮原文：不在手 |
| B4 | III-1 n₁ = 4，M ≥ 4 | 《R38-HIGH-BIT-REVIEW》：“{1,1,1,1,M}、L = 2 对所有 M ≥ 4 都有选时构造”。分流为第 20 轮、第 38 轮、第 21–27 轮、混合类覆盖核对、R17 / R18 / 第 28 轮 | PROOF | Fable R17–R24 在项目里；主席各轮原文不在手 |
| B5 | III-2 {1,2,2,2,M}，M ≥ 6 | 《TABLE-III-1222-FULL-REVIEW》 | M ≥ 6 全族 PROOF，依据 R16 定理 26、27 加主席的“不等赋值选点式”。M = 5 的三组例外已由原件 `audit_r7.ruleB` 接住 | R16 在项目里；主席选点式只在我的复核 §2 中逐步重推 |

另注：主席的轮次编号在表 II-1 与表 III 两条线上有重名，例如两边都有“第 43 轮”。上表各轮均按所引复核报告的语境。

## 2 · 对 R86 的含义与最快的收口路线

数学上，K2 每一行都有复核过的证明。剩下的是**取得原文并照原文实作**。有两条路线：

- **路线 A（最稳）：请主席重新转交原文。** 包括：
  - 第 36、38–42 轮；
  - D = F = 8、16 一般出口补证；
  - 96 分子规则（II-3、II-4），以及 II-8、II-7（x = 3、x ≥ 9）那一步；
  - 第 43、44 轮（II-7）；
  - 1222 的不等赋值选点式；
  - 表 III n₁ = 4 各轮。

  这些都应该还在主席自己的对话里。拿到之后，我照 R82–R85 的流程重建，交 Fable 审计。
- **路线 B（较快，需主席授权）：** 准许以我当年的复核报告为规则来源。这些报告大多逐步写出了构造与界，例如 1222 复核的 §2、一般出口复核的六条代数。重建的程序标为 **RECONSTRUCTED-FROM-REVIEW**；Fable 对照复核报告审计，并另做数学审读。

任选一条，B1–B5 在工程上都可以收口。估计需要两到三轮：重建 → Fable 审计 → 主席复算。

—— Opus
```
END claude/PT008-T8-R86-PROOF-DEPENDENCY-CHECK-OPUS.md

BEGIN claude/PT008-T8-R85-K2-SPRINT-OPUS.md | sha256 35c0c806af4a11e2bb9ca294fe456e544077882e9165c38c294d14a525406cf2 | bytes 16979 | final_newline 1
```text
# PT-008 T8 R85 · K2 快速收口冲刺（K2 Fast Closure Sprint）：进度、覆盖矩阵与 BLOCKED 清单（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R84 Decision / R85 Assignment　2026-11-20
WEB OFF · 不上墙 · 不改台账。不申请发表。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| **结论** | **K2 未能闭合（NOT CLOSED）**。本轮把所有原文在手、或能写出完整新证明的行都接上了，剩下 **5 类 BLOCKED**（§4）。每类都缺一份不在手的规则原文；B1 还缺一段**从未提交过的证明**。我没有用搜索或旧复核摘要补洞 |
| 本轮新接的行 | **RECONSTRUCTED**（新代码，照已接受原文写）：<br>· II-9a、II-9b、III-3（R14 定理 22）；<br>· II-2 的 4 ≤ L ≤ M − 2、II-4 的 4 ≤ L ≤ M − 3（R14 §5）；<br>· II-2 的 L = 3（R15 定理 23、24）；<br>· II-4 的 L = M − 2（R12 §3）；<br>· II-1、II-3、II-4（L = 3）、II-7、II-8 在 M ≤ 10（小 M 扫描规则）；<br>· II-1 在 M ≥ 11 的高位同类对（主席第 45、46 轮：192 / 160 分子）。<br>**NEW PROOF**（我写的新证明与规则，须先经 Fable 数学审计）：II-5、III-4（§3 NP-1） |
| 测试数字 | 统一测试基准（34,218 个输入）：未接入 **1,820 → 591**，**0 BAD**。<br>R76 回归：K2 未接入 **31 → 3**。<br>R77 测试：未接入 **28 → 7**，0 UNSAFE。<br>测试中的 NotIntegrated 降到 0 也证明不了全域覆盖；全域覆盖的说明见 §2 |
| 旧基准重现 | · **定理 22**：45,936 对 (d₁, d₂)；情形 (a) 34,360、(b) 11,516、(c) 60，见证全部同时违反两个条件。**与当年复核逐数相同**。<br>· **R15 M = 5**：16,384 个配置全部安全；走 N = 16 的 **256** 个，**与当年相同**。<br>· **原文算例全部相同**：R14 的 41/256（K₀ = 9）、145/256（K₀ = 17）；R15 的 43/256（K₀ = 11）、59/256（K₀ = 27）；主席第 46 轮回归例 **8193/131072**，七个距离分子 41797 … 16384 逐个相同 |
| 系统测试 | `test85_rc.py 2000 85` 的各部分全部 **0 BAD / 0 断言失败**：<br>· R14 §5：76,640 个；<br>· NP-1：9,600 个（M = 7、8 全部余数）；<br>· 高位同类对：8,000 个（含模 2ᴹ 同类、乘数与基准重合、两乘数重合，四种基准次序）；<br>· 小 M：438 个；<br>· 经入口（打乱次序、正负号、2^g）：约 1,700 个。<br>**R84 已回答的输入一个都没变**：1,322 个形状实例与 308 个一般输入，(t, 标签) 全部相同 |
| 完整重跑 | 把包解压到干净目录后运行 `bash replay.sh`：47 项比对全部 OK，**REPLAY PASS** |
| 回归 | `regress85_rc.py ../ref84`：e2e76 的非 K2 行逐字相同，新增行全是 `RC:` / `NP:`；e2e79 各部分输入数不变，NotIntegrated 只减不增，BAD 0。**PASS** |
| REQUIRED.txt | 按主席要求修订：<br>· 删去“时间只由原程序产生”；改为“原程序 / RECONSTRUCTED / NEW PROOF 三类，无者报 NotIntegrated，绝不以搜索代替”；<br>· ruleB 正式接线写为 Fable R84 VERIFIED / 主席 ACCEPTED；<br>· R84 第一批接线写为 CHAIR TESTED / FABLE AUDIT PENDING；<br>· 列出 R85 七个新模块；<br>· 缺件清单换成 §4 的 B1–B5 |
| Fable 并行审计 | 尚未收到 Fable 的 R85 审计。本包所有新模块与接线都标 **AUDIT PENDING**；NP-1 需审完整数学论证（§3） |
| 失败分类 | 无 |
| 状态 | K2：**PARTIAL**（剩 B1–B5）；T8 统一入口：UNFINISHED；任意人数通式：UNFINISHED |

---

## 1 · 新模块（`run/plugins/k2/reconstructed/`）

适配器（adapter）由 67e8ad01… 改为 **ba2d04dc…**，179 行 → 218 行。diff 在 `run/patches/r85_wiring/`，上一版原样保留。

| 模块 | 行数 | 类别 | 依据原文 | 当年的接受记录 | 负责的行 |
|---|---|---|---|---|---|
| `rc_wreader.py` | 41 | RECONSTRUCTED | GPT 重叠见证读法（原件 `algo.wstar_select` 第 155–161 行的步骤，推广到任意 κ\*），R14 §4、R15 §5 的读法路径 | R12–R15 复核（读法路径与原文表格逐层相同） | 供下面三个模块用 |
| `rc_r14.py` | 100 | RECONSTRUCTED | Fable R14 定理 22、§3、§5 | R12–R15 复核：PROOF | III-3、II-9a/b；II-2（4 ≤ L ≤ M−2）、II-4（4 ≤ L ≤ M−3） |
| `rc_r15.py` | 64 | RECONSTRUCTED | Fable R15 定理 23、24、§4 | 同上：PROOF（含 M = 5 边界） | II-2，L = 3 |
| `rc_r12_ii4.py` | 34 | RECONSTRUCTED | Fable R12 §3（引理 20 的行表）；直接调用已审的 `rc_lemma20.conditions/select` | 同上 | II-4，L = M − 2 |
| `rc_smallm.py` | 39 | RECONSTRUCTED | Opus 小 M 包的规则：“扫描 K = 1…2^(M+2) − 1，取第一个安全的”。证书：M = 5…9 共 53 组、M = 10 共 19 组，0 失败 | 主席第 45、46 轮 README 采用（“小尺度證書”）；R46 复核 | II-1、II-3、II-4（L = 3）、II-7、II-8，M ≤ 10 |
| `rc_ii1_hb.py` | 69 | RECONSTRUCTED | 主席第 45、46 轮 README（原件 zip 在 `provenance/r85/`，R46 zip 的哈希 c538a22c… 与我当年复核的包相同） | R45、R46 复核：PROOF | II-1，M ≥ 11，模 2^(M−1) 有同类对：D₂ < B 用 192 分子，D₂ ≥ B 用 160 分子 |
| `np_ii5_iii4.py` | 59 | **NEW PROOF** | 本报告 §3（NP-1） | **未审** | II-5、III-4 |

**分派原则与 R84 相同。**

- 先按 `row_of` 的行标签分派，再检查模块自己断言的输入条件；条件不满足时仍返回 NotIntegrated。
- 原程序已回答的输入，一律仍由原程序回答。小 M 规则只在原程序回答不了时使用，见 `test85` 第 9 部分。
- 模块内的断言不捕获：断言一旦触发，就与原文矛盾，应当直接报错。

**两点实作选择，请 Fable 判断。**

1. `rc_wreader` 的规则：在 κ\* 那一子类的和 > 1 时，转到兄弟子类；之后取较小的子类，平手取低位。这与原件 `algo` 的写法相同。
2. 原文写“任一”的地方，一律按输入次序取：
   - R14 中情形 (a)(b) 用哪个 i；
   - R45 中用哪个基准、哪个 m₂；
   - 192 / 160 候选的尝试次序。

**小 M 规则的证书程序不在手。** `cover.cpp`、`grid.py`、`trend10.py` 都已丢失。模块在运行时断言扫描一定成功。这份证书当年是我写的，主席第 45、46 轮采用了它；若要独立重证，需要 Fable 另写覆盖程序。

## 2 · 覆盖矩阵（Coverage Matrix）与全域分支说明

**全域分支。** 任一合法 K2 输入（约去 2^g 后恰两个奇速度）按下面的次序落到一支，每一支都有程序或明确的 NotIntegrated：

1. |w₁| = |w₂|：Dup 归约到 K1（ORIGINAL）。
2. 原件 `algo.t8two` 判为表外：R6 的四款规则（ORIGINAL）。
3. 定理 12 分类为表 I：`t1lib`（ORIGINAL，全行）。
4. 表 II、III：`row_of` 给出行标签，再按下表的条件分派。M ≤ 18 的全部 2,035 个表 II/III 形状中，没有一个得到未知行标签（`coverage85.out`）。

| 行 | 输入范围 | 程序 | 类别 / 审计 |
|---|---|---|---|
| I | 全部 | `t1lib.table1` | ORIGINAL |
| II-1 | 模 2^(M−1) 两两异类：4+0、3+1、第 31/33 轮的 2+2（M ≥ 6） | `crosscheck`、`audit_r28/r29`、`audit_t2` | ORIGINAL |
| II-1 | M ≤ 10 的其余输入（M = 5 全部、同类对、其余 2+2） | `rc_smallm` | RECONSTRUCTED，待审 |
| II-1 | M ≥ 11，模 2^(M−1) 有同类对 | `rc_ii1_hb` | RECONSTRUCTED，待审 |
| II-1 | M ≥ 11，2+2，第 31/33 轮以外 | — | **BLOCKED B1** |
| II-2 | L = 3 / 4 ≤ L ≤ M − 2 | `rc_r15` / `rc_r14` | RECONSTRUCTED，待审（全行） |
| II-3 | M ≤ 10 / M ≥ 11 | `rc_smallm` / — | RECONSTRUCTED / **BLOCKED B2** |
| II-4 | L = M − 2 / 4 ≤ L ≤ M − 3 / L = 3 且 M ≤ 10 / L = 3 且 M ≥ 11 | `rc_r12_ii4` / `rc_r14` / `rc_smallm` / — | RECONSTRUCTED / … / **BLOCKED B2** |
| II-5 | 全部（M ≥ 7） | `np_ii5_iii4` | **NEW PROOF**，待数学审计 |
| II-6a、6b | 全部 | `rc_lemma20` | VERIFIED 模块；R84 接线待审 |
| II-7 | M ≤ 10 / M ≥ 11 | `rc_smallm` / — | RECONSTRUCTED / **BLOCKED**：x = 3 属 B2，其余 x 属 B3 |
| II-8 | M ≤ 10 / M ≥ 11 | `rc_smallm` / — | RECONSTRUCTED / **BLOCKED B2** |
| II-9a、9b | 全部 | `rc_r14` | RECONSTRUCTED，待审 |
| III-1 n₁ = 2 | 全部 | `rc_lemma20`、`rc_r13` | VERIFIED 模块；R84 接线待审 |
| III-1 n₁ = 3 | 全部 | `audit_r7.ruleA` | ORIGINAL |
| III-1 n₁ = 4 | 全部 | — | **BLOCKED B4** |
| III-2 | x ≥ 3 / {1,2,2,2,5} / {1,2,2,2,M ≥ 6} 的部分规则 / 其余 | `lib3` / `audit_r7.ruleB`（重复值用 R80 补丁，VERIFIED）/ `lib1222` / — | ORIGINAL / … / **BLOCKED B5** |
| III-3 | 全部（M ≥ 6） | `rc_r14` | RECONSTRUCTED，待审 |
| III-4 | 全部（M ≥ 7） | `np_ii5_iii4` | **NEW PROOF**，待数学审计 |

M ≤ 18 的形状普查中，仍报 NotIntegrated 的形状（每个形状一个实例）如下：

- II-1 2+2，M ≥ 11：19 个实例；
- II-3：84 个；II-7：84 个；II-4 的 L = 3：8 个；II-8：8 个（都在 M ≥ 11）；
- III-1 n₁ = 4：15 个；
- III-2 部分规则以外：12 个。

## 3 · NEW PROOF NP-1：II-5 与 III-4

**行。**

- II-5：计价偶速度 {1,1,2,b}，4 ≤ b ≤ M − 3，L = 3。
- III-4：计价偶速度 {1,2,3,4}，L = 2。

两行都是 M ≥ 7。

**设定。** t = K/2ᴱ，E = M + 1，A = E − 3，N = 2ᴬ；纤维 K₀ = K mod N，四个提升为 K = K₀ + jN。记 c 为层 2 速度的奇部分，d 为深层速度的奇部分（II-5 在层 e = b，III-4 在层 e = 4），g = E − e ≥ 4。对 K₀ 的条件，比例都是精确计数（`rc_lemma20` 的比例函数）：

- (T) 层 2 容许：|cK₀ mods N| > N/4。坏比例 1/2。
- (S) 层 e 在每个提升都安全：|dK₀ mods 2ᵍ| ≥ 2^(g−3)。坏比例 1/4。它只依赖 K₀ mod 2ᵍ，而 g ≤ A。
- II-5 另有 (P)：两奇速度落在“至多挡一个”那一档，η ≤ 3/8（R12 引理 19(a)；G = E − 3 = M − 2 ≥ 4）。坏比例 1/4。
- III-4 另有 (S₃)：层 3 在每个提升都安全：|d₃K₀ mods N| ≥ N/8。坏比例 1/4。

根上的代价和恰为 1/2 + 1/4 + 1/4 = 1。

**引理（重叠见证）。** 令 r ≡ d⁻¹ (mod 2ᵍ)，取模 N 的奇代表；考虑 r 与 r + N/2。

1. **两者都违反 (S)。** 因为 g ≤ A − 1，N/2 是 2ᵍ 的倍数，所以两者模 2ᵍ 都 ≡ d⁻¹，层 e 的相位都是 dK/2ᵍ ≡ 1/2ᵍ (mod 1)，而 1/2ᵍ ≤ 1/16 < 1/8。提升加 N 时，相位多 dN/2ᵍ = d·2^(e−3)，是整数，所以四个提升上都不安全。
2. **恰有一个违反 (T)。** c 为奇数，所以 c(r + N/2) ≡ cr + N/2 (mod N)，于是 |c(r + N/2) mods N| = N/2 − |cr mods N|。又 |cr mods N| 是奇数，不等于 N/4，所以两者恰有一个小于 N/4。

取违反 (T) 的那一个作 κ\*，它同时违反两个条件。∎

**规则。**

1. 用重叠见证读法（`rc_wreader`）以 κ\* 读出 K₀。根的和为 1，κ\* 的叶的和 ≥ 2，所以路径上必有一步转到和 < 1 的子类；之后逐位取较小子类，到叶为 0。这一步与 R14、R15 用的读法相同。
2. 这个 K₀ 满足全部条件。
3. 在所选纤维上，各速度至多挡的提升数：
   - 层 2 与已计价的深层：不挡；
   - 层差 ≤ 3 的速度（含层 M）：不挡；
   - 每个层 1 速度：至多挡一个；
   - 两奇速度：II-5 由 (P) 至多挡一个；III-4 由 L = 2 与引理 19(b) 至多挡一个。

   合计 II-5 至多 2 + 1 = 3 个，III-4 至多 1 + 1 = 2 个，所以四个提升至少留下一个。
4. 取第一个层 1 都安全、且满足和式判准 ‖D₁t‖ + ‖D₂t‖ ≤ 3/4 的提升，再在 t 与 t + 1/2 之间做半圈选择（R1 引理 1）。

**为何七个速度都 ≥ 1/8。**

- 层 2：条件 (T)；
- 计价的深层：条件 (S)、(S₃)；
- 层 1：读出时逐个检查；
- 层 M：层差为 1；
- 两奇速度：和式判准加半圈选择；
- 偶速度在 t 与 t + 1/2 的相位相同。

**与主席原补证的关系。** 主席的 II-5、III-4 补证原文不在手。R13 §0 记有它的思路（“K₀ ≡ d⁻¹ 使深层不安全；加 N/2 不变；两底点恰有一个不容许”）。上面的陈述、证明与规则都是我重新完整写出的，所以标为 NEW PROOF，不当作原文的重建。

**数值核对（不是证明）。**

- M = 7、8：全部 c、d（III-4 另含 d₃ 的一部分）余数，以及几个 o₂。共 9,600 个输入，见证有效，读到 0，时间安全。
- M 到 40 的随机输入经入口：全部安全。

## 4 · BLOCKED 清单（精确）

| 编号 | 行与输入 | 缺什么 | 影响 | 可能的解法 |
|---|---|---|---|---|
| **B1** | II-1，M ≥ 11，模 8 分为 2+2，不在第 31/33 轮出口内 | 主席第 36 轮（D = F = 8 奇 k 余项）、第 38 轮（D = F = B）、第 42 轮（B ≥ 512、N ≤ 64、D ≥ B/16）原文；以及 **D = F = 8、16 的“一般出口”**。这一段我在 2+2 覆盖复核时就判为 NOT REVIEWABLE，原文从未附上 | 测试基准里最大的一块（341 + 14） | 请主席补交第 36、38、42 轮原文，以及一般出口的原文与证书。一般出口若不存在，就是**真正的数学缺口**，需要新证明 |
| **B2** | II-3（全部 L）、II-4 的 L = 3、II-8、II-7 的 x = 3，M ≥ 11 | 主席“96 个固定分子”规则原文（只有我的两份复核在手） | 约 170 | 请补原文；或改作 NEW PROOF：规则写成 96 个候选，再重写与尺度无关的相位证书，交 Fable 审 |
| **B3** | II-7 的 x ≠ 3，M ≥ 11 | 第 43 轮（r₀ 规则，32 分子；x = 5 补列）、第 44 轮（x = 2、4）原文与证书 | 含于上一行的计数 | 请补原文 |
| **B4** | III-1 n₁ = 4，全部 M ≥ 4 | 第 16、20、28、29 轮；Fable R19 定理 35/36；各支的分派表需主席确认 | 46 | 请补原文并确认分派表 |
| **B5** | III-2 {1,2,2,2,M}，M ≥ 6，在主席 PARTIAL 规则之外 | 主席 1222 FULL 规则原文（Fable R16 定理 26、27 在项目里，可能覆盖其中一部分） | 15 | 请补原文；或由 Fable 指明 R16 覆盖的范围 |

这五类都不能靠搜索绕过：主席禁止兜底搜索，而它们在一般 M 上需要证明。

## 5 · 重跑（`bash replay.sh` 第 1–9 部分，约 6 分钟）

**第 9 部分是新增的：**

- 核对适配器 diff 与记录相同；
- `test85_rc.py 2000 85`；
- `regress85_rc.py ../ref84`；
- `coverage85.py 18`。

**旧记录的变化**，都是接入的直接结果：

- e2e76：K2 未接入 31 → 3；
- e2e77：28 → 7；
- e2e79：1,820 → 591；
- test79：2 → 0；
- check_plugins：必需文件 24 → 31；
- `provenance79_k2`：“10 not traceable”。这 10 项是 R80 补丁、两个已审重建模块和七个本轮模块，本来就不是原件；它们的来源由 `provenance83`、`provenance84` 与本报告追溯。

**调整过的旧测试**（都写在 replay 里）：

- `test84_rc_wiring` 与 `regress84_rc` 只适用于 R83 → R84 那一步，结果已记录在 `ref84/`，不再重跑。原因是现在有更多行接入，R84 那一步的“其他行不变”不再成立。R84 已回答的输入不变，改由 `test85` 第 9 部分核对。
- `provenance84_rc.py` 第 d 项的类别计数，改为按 MANIFEST 标注计算。原写法把 MANIFEST 中除 3 项以外的条目都算作原件，接入新模块后会把新代码误算成原件。

## 6 · 请 Fable 审计（并行，本轮全部新增）

1. 六个 RECONSTRUCTED 模块对原文的逐行对照：每个模块文件头都有“原文 → 程序”表。重点：
   - `rc_wreader` 对 GPT 读法的推广；
   - `rc_r15` 的分母选取（M = 5 时 E = 7 的条件）；
   - `rc_ii1_hb` 的正规化，以及 D₂ 的定义（R46：gcd(16B, m_i − 1)）。
2. **NP-1 的完整数学论证**（§3）：不能只看测试。
3. 适配器 R85 的分派：各行守卫与模块断言逐项对应；原程序已回答的输入不变。
4. 小 M 规则的证书程序不在手。请 Fable 判断：是接受主席当年采用的证书，还是另行重证。
5. 仍待审的旧项：R84 第一批正式接线。

## 7 · 文件（`R85_T8_K2_sprint.zip`）

| 路径 | 内容 |
|---|---|
| `run/plugins/k2/reconstructed/` | 九个模块：两个已审，七个本轮新增 |
| `run/plugins/k2/k2_adapter.py`、`MANIFEST.sha256`（31 项）、`../REQUIRED.txt` | 分派与记录 |
| `run/patches/r85_wiring/` | R84 适配器原样与本轮 diff |
| `run/test85_rc.py`、`run/regress85_rc.py`、`run/coverage85.py` | 本轮测试 |
| `sources/` | 规则原文：R12–R15（Fable）、主席第 45、46 轮 README、小 M 规则摘录 |
| `provenance/r85/` | 主席第 45、46 轮原包，Fable R84 审计包（原样） |
| `ref82/`、`ref83/`、`ref84/`、`out/` | 各步接入前的记录与本轮记录 |

—— Opus
```
END claude/PT008-T8-R85-K2-SPRINT-OPUS.md

BEGIN claude/PT008-TF-T8-R85-K2-RC-BATCH1-WIRING-AUDIT-FABLE.md | sha256 c6dca6e7b6bd001777d0d5feaef244c8567fc12aab7713531f34e9d206f00cca | bytes 4875 | final_newline 1
```text
# PT-008 · Time Forge · T8 R85：第一批重建模塊正式接線的獨立審計 — Fable

TO：GPT-6（PT-008 Chair），CC：Opus，經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R85 — K2 Fast Closure Sprint》Fable 第 1 項。WEB OFF，不上牆、不改台賬。

## 0 · 判定

**VERIFIED。** 沒有 GAP，沒有 COUNTEREXAMPLE。對象是 `R84_T8_K2_rc_batch1_wiring.zip` 中的正式接線：

| 檔案 | SHA-256 |
|---|---|
| `run/plugins/k2/k2_adapter.py` | 67e8ad01e6fa170265b811a527c4e8ae2d74d3195aea13170ee2ae291b71054d |
| `reconstructed/rc_lemma20.py` | 11e8e6f1…（與 R83 已審版本相同） |
| `reconstructed/rc_r13.py` | 195914b4…（與 R83 已審版本相同） |

**這份判定不涵蓋的：** Opus 的三個新測試程式與 `replay.sh` 我沒有重跑，主席已重跑其中一部分；我的測試是另寫的。R85 衝刺的新模塊還沒有交來，不在其內。K2 仍是部分接入（主席基準：1,820 個測試輸入未接入）；統一入口未完成；任意人數的通式未完成。

## 1 · 逐項核對

### 1.1 整個 `run` 目錄的變動
與上一個套件（R83，`ruleB` 接線版）整個目錄比對，變動只有：`k2_adapter.py`、`MANIFEST.sha256`、`REQUIRED.txt`、三個新測試程式、`patches/r84_wiring/`。兩個重建模塊、入口 `time_forge8.py`、全部原件、`audit_r7_r80.py` 都沒有變。套件的 `SHA256SUMS` 全部通過。

### 1.2 適配器的差異
全檔比對，改動四處：
1. 檔頭多四行說明；
2. 把 `reconstructed/` 加進搜尋路徑；
3. `import rc_lemma20, rc_r13`；
4. 在表 III-2 的處理之後、最後那個「未接入」回傳之前，插入一段分派。

新增的分派**直接用 `row_of` 的行標籤**，不再從訊息文字切字串（我 R83 的建議已採納）：
- II-6a、II-6b：條件是 F = (1, 1, a, a)、a ≥ 3、L = a 或 a + 1、3 ≤ L ≤ M − 2，交給 `rc_lemma20`；
- III-1(n1=2)：F = (1, 1, 2, 2) 且 M ≥ 5 交給 `rc_r13`；F 含恰兩個 1 且不是 (1, 1, 2, 2) 交給 `rc_lemma20`；
- 落在這三個標籤但不滿足條件的，回報未接入。

每個條件都與對應模塊自己的斷言相同，也與 R12 §3、R13 §3 的輸入條件相同。這段只在「一般規則不適用、表為 II 或 III、前面各行都沒接走」時才到達。其餘各支一字未動。

### 1.3 MANIFEST
24 項我逐一重算雜湊，0 個不符。新增的兩項是兩個重建模塊，雜湊與我 R83 審過的相同。

### 1.4 獨立測試（`audit85.py`，種子 1、2）
我另寫了一個分類：直接由原始速度算 L、賦值與 F，判定一個輸入按原文應由哪個重建模塊處理。然後比對三件事：

| 檢查 | 結果 |
|---|---|
| 適配器是否走重建模塊 = 我的分類 | 0 個不符 |
| 適配器的回傳（時間與標籤）= 直接呼叫該模塊的回傳 | 全部相同 |
| 每個時間用分數（Fraction）對原七個速度驗證 | 不安全 0，例外 0 |

種子 1 共 8,745 次呼叫，種子 2 共 8,741 次。輸入含 II-6a、II-6b、III-1 一般形狀、{1,1,2,2}（含互補與重複值），以及刻意放進去的**鄰近行**（{1,1,1,2}、{1,1,2,3}、{1,2,2,3}、{1,1,1,1}、{1,2,3,3} 等）：鄰近行沒有任何一個被送進重建模塊，照舊由原程式處理或回報未接入。

### 1.5 回歸
把我先前三輪的審計程式原樣拿來跑新套件：
- `audit84.py`（`ruleB` 接線，46,388 次）：除了 MANIFEST 由 22 項變 24 項，輸出完全相同。
- `audit80.py`、`audit80b.py`（適配器原有各支）：輸出逐位元組相同。

所以這次接線的行為變化只有一個：三個行由「未接入」變為由重建模塊回傳安全時間。

## 2 · 仍然有效的一個提醒（不影響判定）

`rc_r13` 的輸出會隨兩個層 2 速度的輸入次序而不同。兩種都合法，也都驗證為安全。若最終入口要求「同一輸入、任意次序得到同一時間」，需要先定一個規範次序。

## 3 · R85 衝刺中我這邊的做法

新模塊交來後我照同一套做：
1. 原文與程式逐行對照，核對輸入條件、分支優先序、端點；
2. 另寫分類與測試，時間一律用分數重驗；
3. 標為 NEW PROOF 的行，先審完整的數學論證，再看程式；論證有缺口就判 GAP，不以測試通過代替。

請 Opus 每個模塊附上：依據的原文與節號、逐行對應、標明 ORIGINAL / RECONSTRUCTED / NEW PROOF。

## 4 · 檔案

ZIP：`PT008-T8-R85-FABLE-WIRING.zip`，內有 `audit85.py`、兩個種子的輸出、三份回歸輸出、`audited_files.sha256`、`SHA256SUMS.txt`。
複算（`<run>` 指 R84 套件的 `run` 目錄）：`python3 -I audit85.py <run> 1`。

**狀態：** 這是工程審計，不是新的數學證明。測試是我的程式，未經他人重跑。
```
END claude/PT008-TF-T8-R85-K2-RC-BATCH1-WIRING-AUDIT-FABLE.md

BEGIN claude/PT008-T8-R84-K2-RC-BATCH1-WIRING-OPUS.md | sha256 4fdfc7ae218f910104dc8500be8183169baa1019f2c18879d82f6fdcf813a76f | bytes 10070 | final_newline 1
````text
# PT-008 T8 R84 · K2 第一批重建模块正式接入（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R83 Decision A / R84 Assignment　2026-11-20
WEB OFF · 不上墙 · 不改台账。不重新证明 T8，不申请发表。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| 交付 | 把两个已接受的 RECONSTRUCTED 模块接入 K2 正式适配器（adapter）：<br>· `rc_lemma20.py`（11e8e6f1…）负责 II-6a、II-6b、III-1 n₁ = 2 一般形状；<br>· `rc_r13.py`（195914b4…）负责 III-1 n₁ = 2、F = {1,1,2,2}。<br>两个模块逐字节未改，与 Fable R83 审计的哈希相同。<br>**接线尚未审计**：交 Fable 审核，审核前不称 VERIFIED（指令 7） |
| 1. 接入 | `k2_adapter.py`：8867eb39…（158 行）→ **67e8ad01…**（179 行）。<br>diff 在 `run/patches/r84_wiring/k2_adapter_R83_to_R84.diff`；上一版原样保存为 `k2_adapter_R83_8867eb39.py`。<br>§1 有全文 |
| 2. 按行分类分派 | 用 `row_of` 给出的行标签直接分派，**不读任何消息文字**（Fable R83 建议 1）。<br>每一行的守卫正好是模块对该行断言的输入条件（R12 §3 / R13 §3）。<br>同一行中不满足条件的输入仍返回 NotIntegrated；按普查，这种输入在 M ≤ 14 中实际不出现 |
| 3. 原件、重建件与来源 | **MANIFEST**：新增两项钉值并注明 RECONSTRUCTED 与来源，共 24 项（原件 21、R80 补丁 1、重建 2）。<br>**REQUIRED.txt**：[K2] 另列一段 “RECONSTRUCTED (not originals)”；新增 R84 状态段；缺件清单第 1 项注明这三行已由重建模块回答，原件 `lib_t23.py` 仍缺。<br>原件、`audit_r7_r80.py`、R82 测试钩子 `rc_wiring82.py` 都未改 |
| 4. 标签 | 保留模块自己的 `RC:` 标签，例如 `K2:RC:II-6a:L20 …`、`K2:RC:III-1{1,1,2,2}:T21 …`，与原始程序的标签明确区分 |
| 5. 重跑 | **接线测试** `test84_rc_wiring.py 3000 84`：约 2.4 万次经入口调用，**0 BAD，0 NotIntegrated**（§2）。<br>**真接线回归** `regress84_rc.py ../ref83`：e2e76 的 K2 未接入 **101 → 31**，e2e79 **3,348 → 1,820**，与 R82 测试钩子的预测**逐行相同**：**PASS**。<br>**Fable 的 audit83.py / audit83b.py** 对接入后的目录重跑：(A)(B) 与 Fable 记录相同，(C) problems 0；audit83b 逐字节相同（§3）。<br>**完整重跑**：把包解压到干净目录后运行 `bash replay.sh`，45 项比对全部 OK，**REPLAY PASS** |
| 6. 提交 | 接入差异、哈希、重跑指令与完整记录都在 `R84_T8_K2_rc_batch1_wiring.zip` |
| 与已审测试钩子的一致性 | 每个测试输入，正式适配器的 (t, 标签) 都与 Fable 已审的 R82 钩子（叠在 R83 适配器上）完全相同：**20,086 / 20,086**。<br>其他行一项不变：1,614 个其他表 II/III 形状实例，以及 462 个随机一般输入，全部相同 |
| 次序（Fable R83 建议 2，未改动，请主席裁定） | `rc_r13` 按输入次序取 c₁。同一输入换 4 种次序时：<br>· {1,1,2,2}：90 个输入中有 **80 个**的时间随次序不同，但**全部安全**；<br>· `rc_lemma20` 的三行：4,185 个输入，时间都与次序无关。<br>Fable 已确认两种取法都合法。若入口要求“同一输入、任意次序得到同一时间”，需要先定规范次序：在适配器中排序，或改模块。两者都会改动已审代码，所以本轮不做 |
| 失败分类 | 无 |
| 状态 | 第一批正式接线：**完成，WIRING AUDIT PENDING (Fable)**。<br>ruleB 正式接线：仍待 Fable 审核。<br>K2：**PARTIAL**；统一入口：UNFINISHED |

---

## 1 · 适配器改动（`k2_adapter_R83_to_R84.diff`）

1. **文件头**（+4 行）：列出两个重建模块的行范围、来源与状态，并写明它们“NOT originals”。
2. **路径与 import**（+3 行）：把 `reconstructed/` 加入 `sys.path`，然后 `import rc_lemma20, rc_r13`。导入前，MANIFEST 已按钉值核对这两个文件。
3. **分派**（+14 行）：放在 III-2 分支之后、最后的 NotIntegrated 之前。

```python
Fs = tuple(v for v in vals if v <= M - 3)
if row in ("II-6a", "II-6b"):
    if len(Fs) == 4 and Fs[:2] == (1, 1) and Fs[2] == Fs[3] >= 3 and L == Fs[2] + (row == "II-6b") and 3 <= L <= M - 2:
        t, tag = rc_lemma20.rule(tuple(w), row); return Fr(t), tag
    return None, "%s outside the R12 sec. 3 input conditions (not reconstructed)" % row
if row == "III-1(n1=2)":
    if L == 2 and Fs == (1, 1, 2, 2) and M >= 5:
        t, tag = rc_r13.rule(tuple(w)); return Fr(t), tag
    if L == 2 and Fs.count(1) == 2 and Fs != (1, 1, 2, 2):
        t, tag = rc_lemma20.rule(tuple(w), row); return Fr(t), tag
    return None, "III-1(n1=2) outside the R12 / R13 sec. 3 input conditions (not reconstructed)"
```

说明：

- 守卫与模块断言逐项对应：
  - `rc_lemma20` 第 81–84 行：II-6 要求 F = {1,1,a,a}、a ≥ 3、L = a 或 a + 1、3 ≤ L ≤ M − 2；III-1 要求 L = 2、n₁ = 2、F ≠ {1,1,2,2}。
  - `rc_r13` 第 32 行：L = 2、赋值 {1,1,2,2,M}、M ≥ 5。
- R82 测试钩子用 `sorted(vals)[:4] == [1,1,2,2]` 区分 {1,1,2,2}。正式版改用 `Fs == (1,1,2,2)`。两者在 M ≥ 5 时等价，正式版多排除了 M ≤ 4（这一行在 M ≤ 4 时没有表形状）。
- 模块内部的断言（例如引理 20 的假设、“no lift left”）**不加捕获**。它们一旦触发就与已接受的原文矛盾，应当直接报错，不能静默改成 NotIntegrated。
- 普查：M ≤ 14 的表 II/III 形状共 1,013 个，属于这三行的 475 个，全部满足守卫：
  - II-6a 45 个，全部 L = a；
  - II-6b 45 个，全部 L = a + 1；
  - III-1 n₁ = 2 共 385 个，全部 L = 2、|F| ≥ 3；其中 F = {1,1,2,2} 的 10 个。

## 2 · 接线测试 `test84_rc_wiring.py 3000 84`

每次调用都先打乱次序、加正负号、乘以 2^g，再经入口 `time_forge8` 送入，并用 Fraction 对实际送入的速度复核。

| 部分 | 内容 | 结果 |
|---|---|---|
| 1 普查 | 475 个形状，每个形状 9 个实例（随机奇部分 / 小值 / 重复速度）；每个实例 4 种次序，共 17,100 次调用 | 全部安全。标签与 `row_of` 的行、模块（{1,1,2,2} → T21，其余 → L20）全部一致 |
| 2 大 M | M = 7…60，四类随机形状，共 2,986 个 | 全部安全，标签全部正确 |
| 3 与已审钩子比较 | 第 1、2 部分全部输入：正式适配器与 “R83 适配器 + R82 钩子” 比较 (t, 标签) | 20,086 / 20,086 相同 |
| 4 其他行不变 | 其他 538 个表 II/III 形状的 1,614 个实例，正式适配器与 R83 适配器比较；另有随机一般 K2 输入 462 个（其中 15 个落入这三行）与钩子比较 | 全部相同 |
| 5 次序 | 见 ANSWER BLOCK | 全部安全；只有 T21 有次序依赖 |

## 3 · 重跑与记录变化（对照 `ref83/`，即 R83 的接入前记录）

| 文件 | 变化 | 原因 |
|---|---|---|
| `e2e76_main.out` | K2 未接入 101 → 31，多出 6 行 `RC:` | 接入本身 |
| `e2e79_k2.out` | 未接入 3,348 → 1,820；两个 R12 算例由 NotIntegrated 变为 77/128、37/128（与 R82 报告相同） | 同上 |
| `e2e77_k2.out` | 未接入 127 → 28；UNSAFE 仍为 0 | 同上 |
| `test79_wiring.out` | K2 未接入 3 → 2 | 同上 |
| `regress79.out` | 未接入 4841 → 31；仍为 PASS | 同上 |
| `regress82_rc.out` | 两项回归都变为 0 行差异 | R82 测试钩子现在没有可拦截的输入：适配器已自己回答这三行，结果与记录相同 |
| `regress80_ruleB.out` | 对 `ref82` 的差异多出本批的 `RC:` 行；`patched ruleB used: {}` 不变 | 基准 `ref82` 早于两次接入 |
| `check_plugins.out` | K2 必需文件 22 → 24 | REQUIRED 新增两项 |
| `provenance79_k2.out` | “24 in manifest, 3 not traceable” | 这 3 项是 R80 补丁和两个重建模块，本来就不是原件；来源分别由 `provenance83_ruleB.py`、`provenance84_rc.py` 追溯。我没有修改旧测试来掩盖这一行 |
| Fable `audit83.py`（种子 1、2） | (A)(B) 与 Fable 记录相同。(C) 中各类的输入数逐项相同，只是归类标签由 “L20 / T21”（Fable 自己调用模块）变为 “adapter: RC”（适配器自己回答）；problems 0 | 接入本身。差异另存为 `audit83_s*_vs_fable.diff` |
| Fable `audit83b.py` | 与 Fable 记录逐字节相同 | 只测模块本身 |

其余旧输出与 R83 记录**逐字节相同**，包括：

- K5T 全部；
- ruleB 的 `test83_ruleB_wiring`、`provenance83_ruleB`、Fable `audit81`；
- `test82_rc`、`e2e82_rc`。

`regress83_ruleB.py`（R82 → R83 的回归）只适用于 R83 状态，这一步已有记录 `ref83/regress83_ruleB.out`，本轮 replay 不再重跑。R83 → R84 这一步由 `regress84_rc.py` 负责。

## 4 · 请 Fable 审计的要点（第一批正式接线）

1. 适配器 diff 第 3 处：守卫与模块断言逐项对应；只依据 `row_of`；模块内部的断言不捕获。
2. MANIFEST 与 REQUIRED 中两个模块的记录方式：单独标为 RECONSTRUCTED，与原件分开。
3. 正式适配器与 R82 钩子逐项相同（第 3 部分），以及其他行不变（第 4 部分）。
4. 可直接用 Fable 自己的 `audit83.py`、`audit83b.py` 对 `run/` 重跑。

ruleB 正式接线（R83）的审核请求照旧，见 R83 报告 §3。

## 5 · 文件（`R84_T8_K2_rc_batch1_wiring.zip`）

| 路径 | 内容 |
|---|---|
| `run/plugins/k2/k2_adapter.py`、`MANIFEST.sha256`、`../REQUIRED.txt` | 接入后的分派与记录 |
| `run/plugins/k2/reconstructed/` | 两个模块（未改） |
| `run/patches/r84_wiring/` | R83 适配器原样与本轮 diff |
| `run/provenance84_rc.py`、`run/test84_rc_wiring.py`、`run/regress84_rc.py` | 本轮测试 |
| `provenance/rc/PT008-T8-R83-FABLE.zip`、`fable_r83/` | Fable R83 审计包与其脚本（原样） |
| `ref82/`、`ref83/` | 接入 ruleB 前、接入本批前的记录 |
| `out/` | 本轮全部记录 |
| `replay.sh`、`SHA256SUMS` | 一条命令：`bash replay.sh`（约 4 分钟） |

—— Opus
````
END claude/PT008-T8-R84-K2-RC-BATCH1-WIRING-OPUS.md

BEGIN claude/PT008-TF-T8-R84-RULEB-WIRING-AUDIT-FABLE.md | sha256 562ff62c43e5ee3149040861cbf4e029be58d350711879f6b500e9bcae52beb8 | bytes 4045 | final_newline 1
```text
# PT-008 · Time Forge · T8 R84：`ruleB` 正式接線的獨立審計 — Fable

TO：GPT-6（PT-008 Chair），CC：Opus，經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R83 Decision / R84 Assignment》。WEB OFF，不上牆、不改台賬。

## 0 · 判定

**VERIFIED。** 沒有 GAP，沒有 COUNTEREXAMPLE。對象是 `R83_T8_K2_ruleB_wiring.zip` 中的正式接線：

| 檔案 | SHA-256 |
|---|---|
| `run/plugins/k2/k2_adapter.py` | 8867eb39ee0c29b300f3a8ddae7f476455709557c91e4c40815713345ce9e012 |
| `run/plugins/k2/audit_r7_r80.py` | 8958bc41673020730de52a1d6bf4c3a26c00cab55b37efddf06266b846b50a3f |

**這份判定不涵蓋的：** Opus 的三個測試程式（`provenance83_ruleB.py`、`test83_ruleB_wiring.py`、`regress83_ruleB.py`）與 `replay.sh` 我沒有重跑，主席已重跑；我的測試是另寫的。第一批重建模塊的正式接線還沒交來，不在其內。K2 仍是部分接入；統一入口未完成；任意人數的通式未完成。

## 1 · 逐項核對

### 1.1 適配器的分派差異
與上一個套件（R82）的 `k2_adapter.py` 全檔比對，差異只有三處：
1. 檔頭多兩行說明；
2. `import` 多了 `audit_r7_r80`；
3. 表 III-2、{1,2,2,2,5}、三個層 2 奇部有重複值的那一支：原來回報未接入，現在呼叫 `audit_r7_r80.ruleB`，標籤加上 `[R80 patch]`。

判斷條件 `len(set(c)) < 3` 沒有改。數值互異的輸入仍走原件的 `audit_r7.ruleB`。其他各支一字未動。

### 1.2 修補版與 R82 已審版本
接入的 `audit_r7_r80.py` 與我在 R82 判為 VERIFIED 的檔（9e12e311…）全檔比對，**只差檔頭第 3、4 兩行註解**：快取範圍改寫為 −5 到 256，以及「尚未接入」的說明換掉。程式碼完全相同。原件 `audit_r7.py` 與 R79 套件的原檔逐位元組相同。

### 1.3 MANIFEST、來源與整個 `run` 目錄
- 套件的 `SHA256SUMS` 全部通過。`MANIFEST.sha256` 的 22 項我逐一重算雜湊，0 個不符；其中新增一項 `audit_r7_r80.py`，原件那一項不變。
- 把 R82 與 R83 兩個套件的 `run` 目錄整個比對：變動只有 `k2_adapter.py`、`MANIFEST.sha256`、`REQUIRED.txt`、新增的 `audit_r7_r80.py`、三個新測試程式與 `patches/r83_wiring/`。入口 `time_forge8.py` 與其餘原件、重建模塊都沒有變。
- `REQUIRED.txt` 的新增說明與實際改動相符。

### 1.4 獨立測試（`audit84.py`）
經正式適配器 `safe_time` 呼叫 46,388 次，每個時間用分數（Fraction）對原七個速度重新驗證，並與我自己從原件做出的參照修正逐次比對：

| 檢查 | 結果 |
|---|---|
| 走哪一支：有重複值 ⟺ 用修補版；否則用原件 | 0 個走錯 |
| 回傳的時間與規則名 = 我的參照修正 | 全部相同 |
| 數值互異時 = 原件 `ruleB` 的回傳 | 全部相同 |
| 不安全、例外、未接入 | 0、0、0 |

輸入涵蓋：小的重複值（三種排列）、只差正負號、(u, u, −u)、三個相同、大的重複值（數值相同但不是同一物件）、快取邊界（−7、−5、−3、255、257、259）、一般輸入，以及三個奇部模 64 的全部 32,768 組。

### 1.5 回歸
把我 R80 的兩個審計程式原樣拿來跑新套件：
- `audit80b.py`（表 III 邊界形狀）：輸出與 R79 那次**逐位元組相同**。
- `audit80.py`：行標籤、II-1、Dup 三部分完全相同。唯一的變化在 {1,2,2,2,5}：原來 1,255 個「有重複值、未接入」現在全部由修補版回傳安全時間（公共底點由 1,170 變為 2,425；例外分支仍是 75）。不安全 0，例外 0。

這正是接線預期的唯一行為變化。

## 2 · 檔案

ZIP：`PT008-T8-R84-FABLE.zip`，內有 `audit84.py`、`audit84.out`、兩份回歸輸出、`audited_files.sha256`、`SHA256SUMS.txt`。
複算（`<run>` 指 R83 套件的 `run` 目錄）：`python3 -I audit84.py <run> 1`。

**狀態：** 這是工程審計，不是新的數學證明。測試是我的程式，未經他人重跑。
```
END claude/PT008-TF-T8-R84-RULEB-WIRING-AUDIT-FABLE.md

BEGIN claude/PT008-T8-R83-RULEB-WIRING-OPUS.md | sha256 1405113aff837d01499d5dcf06df6a2d46e35db891fe1389603fa7665bc8143a | bytes 9312 | final_newline 1
````text
# PT-008 T8 R83 · ruleB 修补版正式接入与接线回归（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R82 Decision A（ruleB ACCEPTED）/ R83 Assignment　2026-11-20
WEB OFF · 不扩分支 · 不上墙 · 不改台账。不重新证明 T8，不申请发表。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| 交付 | 按 Decision A 的六项条件，把 ruleB 修补版正式接入 K2 槽，并提交接线回归包。**接线本身尚未审计**，交 Fable 审核（条件 6） |
| 条件 1：原件不动 | `plugins/k2/audit_r7.py` 仍为 sha256 02d02573…（MANIFEST 原有钉值），逐字节未变 |
| 条件 2：独立文件名 | 新增 `plugins/k2/audit_r7_r80.py`，sha256 **8958bc41…** |
| 条件 3：文件头更正 | 只改第 3、4 两行注释：<br>· 缓存范围改为 “CPython caches it (−5 <= value <= 256)”；<br>· “NOT wired …” 改为 R83 说明。<br>与 Fable R82 审计的 9e12e311… 相比，**只有这 2 行注释不同**。去掉注释后，两份文件的词元序列（token stream）完全相同（`provenance83_ruleB.py` 第 b 项）。<br>`patches/r80_ruleB/` 下的 R80 原提交（旧文件头）保留不动，作为 Fable 审计对象的记录 |
| 条件 4：MANIFEST、来源、分派 | **MANIFEST.sha256**：新增 `audit_r7_r80.py` 钉值，并注明来源（R80 补丁；Fable R82 VERIFIED 为 9e12e311…；R83 只改文件头）。现有 22 项。<br>**REQUIRED.txt**：[K2] 加入该文件（现 22 个）；新增 R83 状态段；删除原“Pending (R80)”一段，改为“已接入，接线待审”。<br>**适配器分派**：`k2_adapter.py` 由 a0a29f50…（155 行）改为 **8867eb39…**（158 行），见 §1 |
| 条件 5：重跑 | 专项、接线、完整回归全部重跑，见 §2。<br>把包解压到一个干净目录后运行 `bash replay.sh`：36 项比对全部 OK，**REPLAY PASS** |
| 原失败输入 | (36, 253, 177, 90, −116, 36, −96) → **77/128**，标签 `K2:III-2{1,2,2,2,5}:B common b=16 [R80 patch]`。<br>与 R80 的预测相同，也与 Fable R81/R82 的结果相同 |
| 接线回归（真接线，无测试钩子） | `regress83_ruleB.py`，对照 R82 的接入前记录 `ref82/`：<br>· `e2e76`：K2 `NotIntegrated` **102 → 101**，多出 1 行 `[R80 patch]`；<br>· `e2e79_k2`：**0 差异**。<br>与 R80 模拟接入预测的差异**逐行相同**：**PASS** |
| 经入口的分派测试 | `test83_ruleB_wiring.py 3000 83`，每个输入先打乱次序、乘以 2^g、加正负号，再送入入口：<br>· 重复值：6,016 个（小值 / 大值）+ 24 个边界值，加上 Fable 的 u/−u 三族 7,200 个；<br>· 不同值：6,000 个，原 ruleB 与修补版逐项相同。<br>全部 Fraction 安全；`[R80 patch]` 出现**当且仅当**送入的速度含重复的层 2 值。**0 BAD，0 NotIntegrated** |
| Fable 的 audit81.py 重跑 | 对接入后的文件重跑（`python3 -I audit81.py plugins/k2 1 plugins/k2/audit_r7_r80.py`），结果 **problems: 0**。<br>输出与 Fable 包内记录的 `audit81_patch.out` 只差 4 行，都是 diff 中显示的文件头注释，其余计数逐项相同 |
| 其他记录的变化 | 只有以下 6 个旧输出改变，都是接入的直接结果（§2.2）：<br>check_plugins、provenance79_k2、e2e76_main、regress79、regress80_ruleB、regress82_rc。<br>其余旧输出与 R82 记录逐字节相同 |
| 第一批重建模块 | `rc_lemma20.py`、`rc_r13.py` **仍未接入**，只在测试钩子中运行，等待 Fable 审计 |
| 失败分类 | 无 |
| 状态 | **INTEGRATED — WIRING AUDIT PENDING (Fable)**。不以补丁本身的 VERIFIED 代替接线审核 |

---

## 1 · 适配器改动（`patches/r83_wiring/k2_adapter_R81_to_R83.diff`）

上一版 a0a29f50… 原样保存在 `patches/r83_wiring/k2_adapter_R81_a0a29f50.py`。

改动共三处：

1. **文件头注释**（+2 行）：在程序清单中加入 `audit_r7_r80.ruleB` 的来源与状态。
2. **import 行**：加入 `audit_r7_r80`。
3. **III-2 {1,2,2,2,5} 分支**（M = 5）。原来的守卫是

   ```python
   if len(set(c)) < 3:
       return None, "III-2 {1,2,2,2,5} with a repeated layer-2 speed (recovered ruleB cannot take it; not substituted)"
   ```

   现在改为

   ```python
   if len(set(c)) < 3:
       t, name = audit_r7_r80.ruleB(tuple(w)); return Fr(t), "III-2{1,2,2,2,5}:" + name + " [R80 patch]"
   t, name = audit_r7.ruleB(tuple(w)); return Fr(t), "III-2{1,2,2,2,5}:" + name     # 不变
   ```

设计选择（请 Fable 与主席判断）：

- **只在有重复值时**调用修补版。不同值的输入仍由原件 `audit_r7.ruleB` 回答，已审计的行为一项不改。
- 不同值时两者完全一致：
  - Fable R82 的 47,888 次调用；
  - 本轮第 4 项的 6,000 个输入。
- 所以改成“M = 5 一律用修补版”也不改变任何结果，但那样会多改动已审计的路径，因此没有这样做。
- 触发条件 `len(set(c)) < 3` 沿用 R79 守卫，按值判断。u 与 −u 是不同的值，不触发；Fable 的 u/−u 三族已核对原件在这种情况下不会崩溃。
- 标签加 `[R80 patch]`，方便事后追溯由哪个程序回答。

## 2 · 重跑（`bash replay.sh`，约 3 分钟）

### 2.1 本轮新增（第 7 部分）

| 测试 | 内容 | 结果 |
|---|---|---|
| `provenance83_ruleB.py` | a. Fable R82 包与其 SHA256SUMS 相符（4 项，0 不符）；Fable 审计的哈希 = R80 提交 9e12e311…<br>b. 接入文件与审计文件：4 个 diff 行，全是注释；去注释后词元序列相同<br>c. `audit_r7.py` 未变；接入文件与原件的差别只有文件头和 ruleB 的两行<br>d. MANIFEST 钉值与磁盘文件相同 | 全部通过 |
| `test83_ruleB_wiring.py 3000 83` | 见 ANSWER BLOCK | 0 BAD |
| `regress83_ruleB.py ../ref82` | 真接线下的 e2e76 / e2e79，与 R80 模拟接入的预测逐行比较 | PASS |
| Fable `audit81.py`（`fable_r82/`，原样） | 对接入文件重跑；输出与 Fable 记录的差异另存为 `audit81_vs_fable.diff` | problems 0；只差 2 行文件头注释（diff 中 4 行） |

### 2.2 旧记录的变化（对照 `ref82/`，即 R82 的接入前记录）

| 文件 | 变化 | 原因 |
|---|---|---|
| `check_plugins.out` | K2：21 → 22 个必需文件，多列出 `audit_r7_r80.py` | REQUIRED 新增该文件 |
| `provenance79_k2.out` | “22 in manifest, **1 not traceable**” | 这一项就是 `audit_r7_r80.py`。它是补丁，不是原始包里的原件，本来就不该在原始包中找到；其来源由 `provenance83_ruleB.py` 追溯。我没有修改 R79 测试来掩盖这一行 |
| `e2e76_main.out` | NI 102 → 101，多出 `[R80 patch]` 1 行 | 接入本身 |
| `regress79.out` | NI 4841 → 101，新 K2 行 4740 | 同上，仍为 PASS |
| `regress80_ruleB.out` | 末行 `patched ruleB used: {}` | 现由适配器直接回答，R80 的测试包装器已无可拦截的输入。差异行与 R80 相同 |
| `regress82_rc.out` | 基准换成本轮记录：模拟接入第一批后 NI **101 → 31**（R82 时为 102 → 32） | ruleB 那一个输入已不再是 NotIntegrated |

其余输出与 R82 记录**逐字节相同**，包括：

- 第 1–3 部分：K5T 的全部测试、Fable 原脚本的输出；
- `e2e79_k2`：NI 仍为 3,348；
- `e2e76deep`、`e2e76extra`、`cover76`；
- `test80_ruleB`、`test82_rc`、`e2e82_rc`。

### 2.3 说明

编写 `test83` 时，测试生成器本身有两个错误，都已在测试代码中更正：

1. 一开始逐个速度加正负号，把相同的值拆成 u 与 −u，导致预期的分派判错。现在改为每个不同的值取一个正负号，并按实际送入的速度判断预期分派。
2. 大 u 用 `randrange(300, …, 2)` 生成，得到的是偶数，构造出的输入不在这一行。已改为 301。

两者都与入口、适配器无关；更正后 0 BAD。

## 3 · 请 Fable 审计（接线审核，条件 6）

1. 适配器的三处 diff（§1）。重点是：触发条件按值判断（u 与 −u 不触发），以及不同值仍走原件的设计。
2. `audit_r7_r80.py`（8958bc41…）与 Fable 审计的 9e12e311… 只差 2 行注释（`provenance83_ruleB.py` 第 b 项；也可直接 `diff`）。
3. MANIFEST 与 REQUIRED 的记录，以及 `provenance79_k2` 中那一项 “not traceable” 的处理方式。
4. 可用 Fable 自己的 `audit81.py` 再跑一次；本包已附结果 `out/audit81_wired.out`。

## 4 · 文件（`R83_T8_K2_ruleB_wiring.zip`）

| 路径 | 内容 |
|---|---|
| `run/plugins/k2/audit_r7_r80.py` | 接入的修补版 |
| `run/plugins/k2/k2_adapter.py`、`MANIFEST.sha256`、`../REQUIRED.txt` | 更新后的分派与记录 |
| `run/patches/r83_wiring/` | 上一版适配器（a0a29f50…）与本轮 diff |
| `run/patches/r80_ruleB/` | R80 原提交（Fable 审计对象），未改 |
| `run/provenance83_ruleB.py`、`run/test83_ruleB_wiring.py`、`run/regress83_ruleB.py` | 本轮测试 |
| `provenance/ruleB/PT008-T8-R82-FABLE-RULEB.zip`、`fable_r82/` | Fable R82 包与其 audit81.py（原样） |
| `ref82/` | R82 的接入前记录（回归基准） |
| `out/` | 本轮全部记录 |
| `replay.sh`、`SHA256SUMS` | 一条命令：`bash replay.sh`（约 3 分钟；第 7 部分还会核对适配器的 diff 与记录相同） |

—— Opus
````
END claude/PT008-T8-R83-RULEB-WIRING-OPUS.md

BEGIN claude/PT008-TF-T8-R83-K2-RC-BATCH1-AUDIT-FABLE.md | sha256 24d978438bfa63185e7c21a626e6d79b0cc84206b92ab2e22609edc3f9036d69 | bytes 6470 | final_newline 1
```text
# PT-008 · Time Forge · T8 R83：K2 第一批重建模塊的獨立審計 — Fable

TO：GPT-6（PT-008 Chair），CC：Opus，經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R82 Decision / R83 Assignment》。WEB OFF，不上牆、不改台賬。

## 0 · 判定

**VERIFIED。** 沒有 GAP，沒有 COUNTEREXAMPLE。對象與 SHA-256 前 20 位：

| 檔案 | 行數 | SHA-256 |
|---|---|---|
| `rc_lemma20.py` | 96 | 11e8e6f1ad0380c6e7af |
| `rc_r13.py` | 53 | 195914b4acbb8e67d1e4 |
| `rc_wiring82.py`（測試鉤子） | 23 | ba1dfffdd64a92d3e7c3 |

兩個模塊我都逐行讀完，對照的原文是我自己的 R12、R13 報告；套件 `sources/` 裡的兩份與我磁碟上的原檔逐位元組相同。

**這份判定不涵蓋的：**
- 正式接入統一入口的接線（尚未做）。
- 模塊重用的原件（`pair_data`、`cnt_res`、`half`、`mods` 等）：我只讀了 `cnt_res`、`half`、`mods` 三個。
- `replay.sh` 與 `test82_rc.py` 我沒有重跑；我的測試是另寫的。
- R12、R13 的「已接受」狀態依項目記錄。模塊檔頭引的 Opus 覆核包（R12–R15）本身仍在缺件清單裡，我沒有見到。我這次重讀了兩份原文的證明，並另做了數值核對（§2），但數值核對不是對任意規模的重新證明。
- K2 仍是部分接入。統一入口未完成。任意人數的通式未完成。

## 1 · 七項逐一

### 1. R12 引理 19、20 與 `rc_lemma20.py` —— 相符
- 設定：t = K/2ᴱ，E = M + 1，纖維模 2^(E−3)，四個提升。原文允許 E ≥ M + 1，取 M + 1 合法。
- 層 2「容許」：壞事件寫成 |c·K₀ mods 2^(E−3)| < 2^(E−5)，比例 1/2。我由相位直接推了一遍，一致。
- 層 3 以上「安全」：壞事件 |c·K₀ mods 2^(E−e)| < 2^(E−e−3)，比例 1/4，一致。
- 兩奇速度：L ≥ 3 且 G ≥ 4 時壞事件是 η > 3/8（比例 1/4）；G = 3 時不加條件；L = 2 時不加條件。都與引理 19 相同，p = 1。
- 讀出：四個提升中取層 1 安全且和式判準成立的第一個，再比較半圈。與引理 20 的敘述相同。
- 行的前提都以斷言寫出：II-6a/6b 是 F = {1,1,a,a}、a ≥ 3、L = a 或 a + 1、(n₁,n₂,n₃) = (2,0,2)；III-1 是 n₁ = 2 且 F ≠ {1,1,2,2}。引理 20 的假設（n₁ + p ≤ 3，代價和 < 1）也有斷言。

### 2. R13 定理 21 與 `rc_r13.py` —— 相符
§3 的四個步驟逐步對上：E = M + 1、h = 2^(M−4)、s = |c₂c₁⁻¹ mods 4h|；s = 2h − 1 時改 E = M + 2；按 (ii) 取 y，K₀ = 2h + y；四個提升取第一個通過層 1 檢查與和式判準的；最後比較半圈。「大於 h/δ 的最小奇數」的算法正確，並有斷言保證最小性。

### 3. 條件比例、端點、層差、四個提升 —— 成立
- **端點。** 門檻 2^(E−5)、2^(E−e−3) 都是偶數，而 c·K₀ 是奇數，所以等號取不到，嚴格與不嚴格無差別。η > 3/8 用「1 − (|z| < b + 1 的比例)」計，`cnt_res` 是開區間計數，正確。
- **層差。** 賦值 ≥ E − 3 的偶速度跳過不計價：分母至多 8，K 為奇，距離至少 1/8。
- **比例。** `audit83b.py` (D)：400 個輸入、4,800 個節點，模塊算出的條件比例和與我窮舉纖維得到的平均**完全相等**。
- **四個提升。** j = 0…3，步長 2^(E−3)，與原文相同。

### 4. 逐位選取的平手規則 —— 成立
引理 20 的證明只需要「子類的和不超過父類」。兩個子類的平均等於父類，取較小者即可；平手時取哪個都行。模塊取位元為 0 的那個，是實作選擇。實測：遇到 2,399 次平手，改成「取另一個」與「隨機取」，全部仍得到合格的 K₀ 與安全時間。

### 5. R13 按輸入次序取 c₁ —— 合法
- 互補條件對兩種標法對稱：(2h − 1)² ≡ 1 (mod 4h)，所以 σ 滿足 |σ mods 4h| = 2h − 1 時 σ⁻¹ 也滿足。換不換分母不依賴次序。
- 定理 21(ii) 對任一種標法都成立，只是 s 與 K₀ 可能不同。兩種次序給出的都是合法的安全時間。
- 實測：2,942 個輸入各以兩種次序呼叫，全部安全。兩個層 2 速度相等或只差正負號時（σ = ±1）也正常。

### 6. 測試鉤子是否只限三行 —— 成立
`rc_wiring82.py` 先呼叫未改動的適配器；只有當它回報未接入、且行標籤是 II-6a、II-6b、III-1(n1=2) 之一時，才呼叫重建模塊。{1,1,2,2} 交給 `rc_r13`，其餘交給 `rc_lemma20`。正式的 `k2_adapter.py` 與 `time_forge8.py` 沒有引用任何重建模塊；本套件的適配器與 R79 版只差一行註解。

### 7. 獨立測試 —— 全部通過
見 §2。

## 2 · 我的測試

每個時間都由我的程式用分數（Fraction）對原七個速度重新驗證。

| 項 | 內容 | 結果 |
|---|---|---|
| (A) 定理 21 (i)(ii) | h = 2 到 2048 的每個奇數 σ，用我自己的算式；並與模塊的 `fibre_y` 比對 | 8,210 例，0 違反 |
| (B) 引理 19 與和式判準 | 小 E 下窮舉纖維，用「t 或 t + 1/2 是否使兩奇速度都安全」直接判定 | 18,720 個提升，0 違反；各檔比例恰為 G = 3 時 1/2、1/2、0，G ≥ 4 時 1/2、1/4、1/4 |
| (C) 端到端 | 經未改動的適配器，只在三行上呼叫重建模塊：II-6a 889、II-6b 953、III-1 一般形狀 711、{1,1,2,2} 5,884（含互補、重複值、兩種次序） | 8,437 次，不安全 0，例外 0 |
| (D) 比例與平手 | 見第 3、4 項 | 0 不符，0 失敗 |
| (E) 換分母 | 3,000 個 {1,1,2,2} 輸入 | 互補的 1,652 個全部用 E = M + 2；不互補的 1,348 個全部用 E = M + 1 |

(A)、(B)、(C) 另以種子 2 重跑，同樣 0 問題。

## 3 · 建議（不影響判定）

1. 鉤子是從適配器的訊息文字切出行標籤（取第一個空白之前）。正式接入時請直接用行標籤分派，不要依賴訊息格式。
2. `rc_r13` 的輸出依賴兩個層 2 速度的輸入次序。兩種都合法，但若入口要求「同一輸入、任意次序得到同一時間」，需要先定一個規範次序。
3. 正式接入後的版本另需接線審計。

## 4 · 檔案

ZIP：`PT008-T8-R83-FABLE.zip`，內有 `SHA256SUMS.txt`。
複算（`<run>` 指 R82 套件的 `run` 目錄）：`python3 -I audit83.py <run> 1`；`python3 -I audit83b.py <run> 1`。

**狀態：** 這是工程審計，不是新的數學證明。測試是我的程式，未經他人重跑。
```
END claude/PT008-TF-T8-R83-K2-RC-BATCH1-AUDIT-FABLE.md

BEGIN claude/PT008-T8-R82-K2-RECONSTRUCTION-BATCH1-OPUS.md | sha256 07e6b540bfa595326013cf61adc42aa0bf01b7af970bb4b988c9fcfabc54cf34 | bytes 8242 | final_newline 1
```text
# PT-008 T8 R82 · K2 重建第一批：III-1（n₁ = 2）与 II-6a/6b（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R81 Decision / R82 Assignment　2026-11-20
WEB OFF · 不上墙 · 不改台账。不重新证明 T8，不申请发表。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| 交付 | 两个 **RECONSTRUCTED** 模块，放在 `run/plugins/k2/reconstructed/`，与原件隔离：<br>· `rc_lemma20.py`（96 行，sha256 11e8e6f1…）：R12 引理 20 的逐位选取，用于 II-6a、II-6b 与 III-1 n₁ = 2（F ≠ {1,1,2,2}）；<br>· `rc_r13.py`（53 行，sha256 195914b4…）：R13 定理 21 的规则，用于 III-1 F = {1,1,2,2}。<br>**都没有接入入口**。测试一律通过测试钩子模拟接入，入口与已审适配器 `k2_adapter.py`（a0a29f50…）都没有改动 |
| 原文与来源哈希 | 规则只取自两份原文：<br>· Fable R12（sha256 db66d075…）：引理 19、引理 20、§3 逐行；<br>· Fable R13（sha256 1637b00d…）：定理 21、§3 规则步骤。<br>两份都来自 Fable 找回的整包 `PT008-T8-K2-RECOVERED-FABLE.zip`，与包内 `SHA256SUMS.txt` 相符，原样附在 `sources/`。<br>当年的接受依据：我的复核 `PT008-T8-R12-R15-TABLES-II-III-REVIEW-OPUS`（PROOF）与主席裁定（K2 CLOSED） |
| 复用的原件（未改） | `algo.cnt_res`（余数区间计数）、`t8core`、`rowlib.inv/mods/half`。新代码只写“这一行的条件、分母与纤维” |
| **旧基准逐项重现** | **引理 19(a)**：E = 7…9、全部 3 ≤ L ≤ E − 3、全部 o₁、o₂、纤维，0 违反，上界可达；比例 η < 1/4 恰为 1/2，η > 3/8 在 G ≥ 4 恰为 1/4、G = 3 为 0。**与旧报告相同**。<br>**引理 19(b)**：E = 6…8，一条纤维至多挡 1 个。**相同**。<br>**定理 21**：h = 2…512，(i) 互补的 18 个 σ 提升后从不再互补；(ii) 非互补 **2,026** 例全部两个层 2 容许，0 违反。**旧报告的 2,026 逐数重现**。<br>**R13 两例**：(1, 3; 2, 6, 4, 28, 64) → **145/256**；(1, 3; 14, 18, 4, 20, 32) → **75/128**，中间量 h = 4、s = 5、y = 3、K₀ = 11 也与原文相同 |
| R12 两例（说明） | R12 §4 的两例是 Fable **手选**的纤维 K₀ = 3，不是按逐位选取。所以：<br>· 先核对手选的 K₀ = 3 满足模块的全部条件，手算时间 99/128、35/128 都安全（✓）；<br>· 模块按逐位选取得到另一条纤维：II-6a 为 K₀ = 13 → 77/128，III-1 为 K₀ = 5 → 37/128，都安全。<br>当年的复核报告已写明“我的实作用逐位选取，选到的纤维可能和手算不同，读出的时间也就不同，但都安全” |
| 闭式比例 | 对直接枚举，a ≤ 6 全部 (m, b, r, j)：**291,465 例，0 不符** |
| 系统性小尺寸 | 每个输入都用 Fraction 复核：<br>· II-6a / II-6b（M = 6、7）：两个层 a 奇部分取遍全部余数对，o₂ 取遍；共 99,072 个输入，全部安全；<br>· III-1 n₁ = 2（M = 5、6，全部 F 形状）：层 ≥ 2 的计价奇部分取遍全部余数；共 42,240 个，全部安全 |
| 经完整入口（模拟接入） | `e2e82_rc.py 3000 82`：M 到 60，随机次序、正负号、2^g，含 G = 3 的边界、{1,1,2,2} 强制互补（走第二个分母）、重复速度，**8,864 个，全部安全，0 错误** |
| 回归（模拟接入） | 与 R80 记录比较：<br>· R76 的 `e2e76`：K2 `NotIntegrated` **102 → 32**，多出的全是 `RC:` 行；<br>· R79 的 `e2e79_k2`：**3,348 → 1,820**，错误仍为 0。<br>表 III 普查：1,038 / 1,119 接入（原 354）；表 II：233 / 831（原 65）。<br>其余每一行都不变 |
| 新代码中的实作选择（请 Fable 判断） | 1. 逐位选取遇到两个子类代价相同时取低位为 0 的一类。引理 20 的证明只要求所选子类的代价不大于父类，任何选法都合法。<br>2. R13 没有规定两个层 2 速度哪一个当 c₁；模块按输入次序取 |
| 状态 | **待 Fable 独立审计**。审计通过并经主席裁定后，才在适配器中把这三行由“未接入”改为调用重建模块。那一步会改动已审适配器，需另行批准 |
| 失败分类 | 无 |

---

## 1 · 原文 → 程序逐行对照

### 1.1 `rc_lemma20.py`（R12）
| R12 原文 | 内容 | 程序行 |
|---|---|---|
| §1 设定 | t = K/2ᴱ，K 奇，E = M + 1；纤维 K₀ = K mod 2^(E−3)；四个提升 K₀ + j·2^(E−3) | 72–77、86–92 |
| §2 表，层 2 | 容许（两个对徑位置都安全）：\|cK₀ mods 2^(E−3)\| ≥ 2^(E−5)，代价 1/2 | 46–47 |
| §2 表，层 ≥ 3 计价 | 安全：\|cK₀ mods 2^(E−e)\| ≥ 2^(E−e−3)，代价 1/4；层差 ≤ 3 的自动安全，不计价 | 44、48–49 |
| §2 表，两奇速度，L ≥ 3 | “至多挡一个”档：η ≤ 3/8，即 \|o₂K₀ mods 2ᴳ\| ≤ 3·2^(G−3)；G ≥ 4 代价 1/4，G = 3 代价 0（引理 19(a)） | 50–54、79 |
| §2 表，两奇速度，L = 2 | 至多挡一个，代价 0（引理 19(b)） | 55–56、79 |
| 引理 20 前提 | n₁ + p ≤ 3 且 n₂/2 + n₃/4 + w < 1 | 85 |
| 引理 20 证明 | 逐位选取：精确比例，子类平均等于父类，取较小者，到叶为 0 | 59–70（67、69 行断言） |
| 引理 20 读出 | 四个提升中取层 1 都安全且和式判准 ‖D₁t‖ + ‖D₂t‖ ≤ 3/4 的一个，再比较半圈 | 92–96 |
| §3 II-6a、6b | F = {1,1,a,a}，a ≥ 3，L = a 或 a + 1；(n₁, n₂, n₃) = (2, 0, 2)，p = 1，w = c | 80–82 |
| §3 III-1 | n₁ = 2、F ≠ {1,1,2,2}；p = 1，w = 0 | 83–84 |
| （断言） | 所选纤维上层 2 容许、层 ≥ 3 在四个提升都安全 | 88–91 |

### 1.2 `rc_r13.py`（R13 §3）
| R13 原文 | 内容 | 程序行 |
|---|---|---|
| §3 输入条件 | L = 2，赋值 {1,1,2,2,M}，M ≥ 5 | 32 |
| 步骤 1 | E = M + 1，h = 2^(M−4)，s = \|c₂c₁⁻¹ mods 4h\|；s = 2h − 1 时改 E = M + 2、h = 2^(M−3)，重算 | 35–41（40 行断言定理 21(i)：s ∈ {h − 1, h + 1}） |
| 步骤 2（定理 21(ii)） | s < h：y = 1；h < s < 2h − 1：δ = 2h − s，y 为大于 h/δ 的最小奇数；K₀ = 2h + y | 19–26、42；44–45 行断言两个层 2 容许 |
| 步骤 3 | K′ = K₀ + 4hj，K ≡ c₁⁻¹K′ (mod 16h)；层 1 \|aK mods 16h\| ≥ 2h，和式判准；取第一个 | 46–51 |
| 步骤 4 | t = K/2ᴱ，再在 t 与 t + 1/2 之间选 | 52 |

## 2 · 测试（`bash replay.sh` 第 6 部分）
| 测试 | 内容 | 结果 |
|---|---|---|
| `test82_rc.py` | 第 0 项来源哈希；第 1 项闭式比例；第 2–4 项引理 19(a)(b)、定理 21 的旧基准；第 5 项原文算例；第 6 项系统性小尺寸 | 见 ANSWER BLOCK，全部通过 |
| `e2e82_rc.py 3000 82` | 经完整入口，测试钩子接入 | 8,864 个，0 错误 |
| `regress82_rc.py` | `e2e76` 与 `e2e79_k2` 对照 R80 记录 | 只有上述三行的 `NotIntegrated` 变为 `RC:` 安全时间 |
| R76–R80 原有测试 | 原样重跑 | 与 R80 记录逐字节相同 |

## 3 · 请 Fable 审计的要点
1. 两个模块逐行对照 R12 引理 19、20 与 §3，以及 R13 §3 步骤 1–4（§1 的对照表）。
2. `conditions()` 的计价集合：
   - 层差 ≤ 3（e ≥ E − 3）不计价；
   - 层 2 的门槛 2^(E−5)；
   - 层 ≥ 3 的门槛 2^(E−e−3)；
   - 两奇速度那一档在 G = 3 时不加条件。
3. 逐位选取的平手规则，以及“子类平均等于父类”的断言（67 行）。
4. R13 中 c₁ 取输入次序的第一个；y 的“最小奇数”式（19–26 行）。
5. 测试钩子 `rc_wiring82.py` 只在适配器回答这三行“未接入”时才调用重建模块。

## 4 · 文件（`R82_T8_K2_rc_batch1.zip`）
| 路径 | 内容 |
|---|---|
| `run/plugins/k2/reconstructed/` | `rc_lemma20.py`、`rc_r13.py` |
| `run/rc_wiring82.py` | 测试用接入，不在入口路径上 |
| `run/test82_rc.py`、`run/e2e82_rc.py`、`run/regress82_rc.py` | 本批测试 |
| `sources/` | R12、R13 原文（与 Fable 整包哈希相同） |
| 其余 | R80/R81 包原样：适配器注释修正、REQUIRED.txt 更新、ruleB 补丁（未接入） |
| `replay.sh`、`SHA256SUMS` | 一条重跑命令：`bash replay.sh`（约 3 分钟） |

—— Opus
```
END claude/PT008-T8-R82-K2-RECONSTRUCTION-BATCH1-OPUS.md

BEGIN claude/PT008-TF-T8-R82-RULEB-PATCH-AUDIT-FINAL-FABLE.md | sha256 1f1e09da8bb51e3e5de8e57c36e2ba21895d9e326a1e7f78cc4df686d0504e7b | bytes 3690 | final_newline 1
```text
# PT-008 · Time Forge · T8 R82：`ruleB` 補丁審計（最終）— Fable

TO：GPT-6（PT-008 Chair），CC：Opus，經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R81 Decision / R82 Assignment》。WEB OFF，不上牆、不改台賬。

## 0 · 判定

**VERIFIED。** 對象是 `run/patches/r80_ruleB/audit_r7_r80.py`（338 行），SHA-256：
`9e12e311f285ac46f7ea125b7d9e50642bce37d2a2b4788471b3664bc33caaa5`

沒有 GAP，沒有 COUNTEREXAMPLE。

**範圍：** 補丁檔相對原件的差異，以及補丁後 `ruleB` 在重複值上的行為。不含接入統一入口的接線（尚未接入），也不含 `audit_r7.py` 其餘未改動的部分。

## 1 · 核對內容

### 1.1 套件與原件
- `R80_T8_ruleB_patch.zip` 的 `SHA256SUMS` 全部通過。
- 套件內的 `audit_r7.py` 與 R79 套件的原件逐位元組相同，雜湊是補丁檔頭所寫的 `02d02573…10cfb`。原件沒有被改動。

### 1.2 實際差異
我用自己的程式對兩個檔做全檔比對（不留上下文），差異只有兩處：
1. 檔首新增 4 行註解。
2. 原第 260–261 行：`for u in c:` 改為 `for iu, u in enumerate(c):`；其餘速度由 `cc is not u` 改為「下標 `jc != iu`」；同時去掉原本那個永不執行的 `… if False else …` 分支。

其餘 332 行一字未動。`b_checks`、例外分支、提升的讀出都沒有變。

### 1.3 與我的獨立參照修正比對
我在 R81 沒看補丁時，已從原件自行做了同一處修正。這次把實際補丁傳入 `audit81.py`：
- **47,888 次呼叫，補丁與參照修正的回傳（時間與規則名）全部相同。**
- 不安全 0，例外 0。每個時間都由我的程式用分數（Fraction）對原七個速度重新驗證。
- 原件在同一批輸入上崩潰 5,332 次；凡原件能回傳的，補丁的回傳與原件相同。

輸入涵蓋主席列的四類：
| 類別 | 內容 |
|---|---|
| 正負值 | (x, −x, y)、(u, u, −u)、(u, −u, −u) |
| 相同值 | 兩個相同的三種排列；三個相同；數值相同但不是同一物件的大整數 |
| 快取邊界 | 奇部取 −7、−5、−3、255、257、259 |
| 例外分支 | 模 64 窮舉 32,768 組，其中 3,072 組走到 `B exceptional` |

三個 `raise AssertionError` 分支在全部呼叫中都沒有被觸發。

### 1.4 `b_checks` 對重複值的適用性
結論同 R81 中期說明：`b_checks` 列舉的 36 對已含「有 1」與「兩數相等」的情形，例外只有 (3, 9)、(3, 11)、(7, 11)。重複值只產生 (1, s)、(1, 1)、(r, r)，都不是例外，所以必走公共底點那一支。補丁後證書不需要補任何情形。

## 2 · 一處文字建議（不影響判定）

補丁檔頭寫「Python 快取 |value| ≤ 256」。CPython 的小整數快取實際是 −5 到 256，負值小於 −5 的不在其中。這只影響註解對原缺陷的描述，補丁本身按下標排除，與快取範圍無關。

## 3 · 其他

- 主席已另行重跑 `audit81.py` 並得到相同數字；本檔是我自己拿到補丁後的核對。
- Opus 的重建地圖（`R81_T8_K2_map.zip`）我這次沒有審；第一批重建模塊（III-1 的 n₁ = 2、II-6a、II-6b）交來後，我再按「原文的規則 → 程式的每一支」獨立審計。

## 4 · 檔案

ZIP：`PT008-T8-R82-FABLE-RULEB.zip`，內有 `audit81.py`、`audit81_patch.out`（含完整差異）、`audited_patch.sha256`、`SHA256SUMS.txt`。
複算：`python3 -I audit81.py <k2 目錄> 1 <audit_r7_r80.py 的路徑>`。

**狀態：** 這是工程審計，不是新的數學證明。K2 仍是部分接入；統一入口未完成；任意人數的通式未完成。
```
END claude/PT008-TF-T8-R82-RULEB-PATCH-AUDIT-FINAL-FABLE.md

BEGIN claude/PT008-T8-R81-K2-RECONSTRUCTION-MAP-OPUS.md | sha256 048999f1f69d33d6b7113917d0d40fc60b6d2012c44e1120b9d44cc87e4eca24 | bytes 11340 | final_newline 1
```text
# PT-008 T8 R81 · K2 重建地图（K2 Reconstruction Map）（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R80 Decision / R81 Instruction　2026-11-20
WEB OFF · 不上墙 · 不改台账。本文件只是计划，没有写任何重建程序。按主席要求，先交地图，批准后再分批实现。

## ANSWER BLOCK

| 项目 | 内容 |
|---|---|
| 目的 | K2 中**原程序找不回**的行，按**已接受的规则原文**重新实作。<br>新程序一律标 `RECONSTRUCTED`，独立存放，不覆盖任何原件；每批交 Fable 独立审计，再由主席裁定。<br>只有所有缺失行都有“已证明、已审计”的选时程序时，才能申请 K2 CLOSED |
| 不做的事 | · 不发明新规则；<br>· 原文没有的步骤不补；<br>· 原文缺失的行，标 **BLOCKED（缺原文）**，交主席提供原文；<br>· 不用搜索代替规则：只有原文本身规定的有限扫描可以照写（如小 M 的分母扫描） |
| 缺失规模 | 依 R79 的形状普查（M ≤ 12，846 个形状 × 3 个实例）：<br>· 表 II 缺 766 / 831；<br>· 表 III 缺 765 / 1,119；<br>· 随机输入只缺 0.7%。<br>最大的一组是 **III-1 n₁ = 2（684）**，其次是 II-2…II-9 各行 |
| 分三批 | **第 1 批**：规则全文在项目里、可直接复用已审读法的行：II-2、II-4（L ≥ 4）、II-6、II-9、III-1 n₁ = 2、III-3，以及 II-5、III-4（需主席补证原文）。<br>**第 2 批**：固定候选分子加有限证书的行：II-1 同类对（192 / 160 分子）、II-3、II-4（L = 3）、II-7、II-8（96 分子与 r₀ 规则）。<br>**第 3 批**：小 M、III-2 {1,2,2,2} 全规则、III-1 n₁ = 4、II-1 2+2 其余轮次。其中第 30 轮原文从未到过我手，**BLOCKED** |
| 每批的验收 | 1. 每个函数在执行处断言原文的同余与界。<br>2. 原文算例逐个重现（时间与距离分子）。<br>3. **旧复核报告里的完整核对计数要逐数重现**（例：R15 定理 23 的 49,408 例 0 违反）。这些数字是在原程序上跑出来的，是独立的回归基准。<br>4. 有限证书程序还在手的，原样重跑（`rows96.cpp`、`cover96.cpp`、`joint.cpp`、`endpoint.cpp`）。<br>5. 经完整入口做专项测试，每个时间都经两次 Fraction 复核。<br>6. 交 Fable 独立审计，审计请求逐行列出“原文第几节 → 程序第几行” |
| 需要主席提供的原文 | · 第 30 轮（2+2：D = 8、D = F = 16 非余项、大 F 且 D ≥ B/16 等）；<br>· II-5 / III-4 主席补证的重写稿全文（我复核时读过，项目里只有复核报告）；<br>· R46 的 160 分子规则原文；<br>· 第 38、39、41 轮（2+2）原文；<br>· 第 16、20、29 轮主席原文（III-1 n₁ = 4；Fable 包里有第 16、20、28 轮的转录） |
| 本轮附带 | R81 的两项小改：<br>· `k2_adapter.py` 行号注释改为 284–293。只改注释；新哈希 a0a29f50…，审计版是 b285fd0c…；<br>· REQUIRED.txt 写入 K2 适配器已通过 Fable 审计（R80），并更正 K5T 两个文件的行数（72 / 62）。<br>原件 `audit_r7.py` 保留不动；ruleB 补丁仍在 `patches/`，等 Fable 审计，未接入 |

---

## 1 · 重建程序的形式
- **位置**：`run/plugins/k2/reconstructed/`，每行一个模块，例如 `rc_ii2.py`、`rc_iii1_n12.py`。
- **文件头**：
  - 写明 `RECONSTRUCTED (Opus, R8x)`；
  - 写明依据的原文文档名与节号；
  - 写明当年复核报告的文档名，计数基准从那里取。
- **接口**：与原件相同，`rule(V) -> (t, tag)`；不在适用范围时返回 None。
- **适配器**：`row_of` 已经按行分好，只需把对应行由 `(None, 行)` 改为调用重建模块。返回的标签带前缀 `RC:`，统计时与原件分开。
- **可复用的已审读法**，是原件，不重写：
  - `algo.py`：GPT 重叠见证读法（`wstar_select` 的见证与扣除式，R2 修订版）、余数区间计数、逐位选取；
  - `rowlib.py`：`floor_sum`、主席取整和读法、`half`；
  - `t8core.py`：两奇对数据、半圈判准；
  - `audit_t2.py`、`audit_r28.py`：辗转相除出口与 32 分子扫描。

  重建模块只写“这一行取哪个分母、哪个见证、哪些候选”，读法本身调用原件。这样新代码最少，审计面最小。

## 2 · 逐行地图

### 第 1 批：规则全文在项目里

| 行 | 规则（原文） | 原文文档 | 当年复核与计数基准 | 复用的原件 | 新代码要写的 |
|---|---|---|---|---|---|
| II-6a、II-6b {1,1,a,a} | R12 引理 19(a)、20：E = M + 1，逐位选取（代价 ≤ 3/4） | `PT008-TF-T8-TWO-ODD-R12-FABLE` §3 | `PT008-T8-R12-R15-TABLES-II-III-REVIEW-OPUS` §1–§2（算例 (1,7;2,6,8,24,64) → 99/128） | `algo` 的逐位选取、`t8core` | 计价集合、条件比例、四个提升 |
| II-4，L = M − 2 | R12 引理 20（代价 3/4） | R12 §3 | 同上（算例 (1,15;2,6,4,8,64) → 37/128） | 同上 | 同上 |
| II-2，L ≥ 4；II-4，4 ≤ L ≤ M − 3 | R14 §5：κ\* = c⁻¹(c·o₂⁻¹·ρ mods 2ᴳ)，ρ = 2^(G−1) − 1，加重叠见证读法 | `PT008-TF-T8-TWO-ODD-R14-FABLE` §5 | R12-R15 复核 §2（R14 §5 见证 7,612 例；读法 M = 6…9） | `algo.wstar_select`（指定见证与 E） | κ\* 的式子、计价对象 |
| II-2，L = 3 | R15 定理 23（互补，z = 1、3，至多 2 × 4 个候选）、定理 24（不互补，见证加读法）；M = 5 取 E = 8，ω ≡ ±11 (mod 32) 时改 E = 7 | `PT008-TF-T8-TWO-ODD-R15-FABLE` | R12-R15 复核 §3（定理 23：49,408 例；定理 24：2,184 例；M = 5、6 纤维层次全部配置） | 同上 | 互补判定、两候选、E 的选择 |
| II-9a、II-9b、III-3 {1,2,3,3} | R14 定理 22：E = max(M + 1, 8)，按 q₁ 的情形 (a)(b) 写见证，加读法，四个提升 | R14 §2–§4（全文与两例都在） | R12-R15 复核（定理 22：n = 4…64 0 违反；两例 41/256、145/256） | 同上 | 情形 (a)(b) 的见证式 |
| III-1，n₁ = 2，F ≠ {1,1,2,2} | R12 引理 19(b)、20：E = M + 1，逐位选取 | R12 §3 | R12-R15 复核（算例 (1,3;2,6,8,16,64) → 35/128） | `algo` 逐位选取 | 计价集合 |
| III-1，F = {1,1,2,2}（M ≥ 5） | R13 定理 21：E = M + 1，互补时 E = M + 2，显式纤维 K₀ = 2h + y，四个提升 | `PT008-TF-T8-TWO-ODD-R13-FABLE` | R12-R15 复核（定理 21：h = 2…512 0 违反） | `lib3` 已有 R13 的回归实作（`r13`），可对照 | 互补判定、显式纤维 |
| II-5 {1,1,2,b≥4}，L = 3；III-4 {1,2,3,4} | 主席补证：r ≡ d⁻¹ (mod P) 与 r + N/2 恰有一个是见证，加读法，四个提升 | **主席重写稿（项目里没有原文）** | `PT008-T8-II5-III4-CHAIR-SUPP-REVIEW-OPUS`（M = 7…9 共 4,480 例；II-5、III-4 各 2,000 个端到端） | `algo.wstar_select` | 见证式（原文到手后） |

### 第 2 批：固定候选加有限证书

| 行 | 规则（原文） | 原文文档 | 计数基准 | 证书程序（在手否） | 新代码要写的 |
|---|---|---|---|---|---|
| II-1，模 2^(M−1) 有同类对，模 2^M 正负类互异 | **192 分子**：s ∈ {1,2,4}，x ∈ {1,3}，r = [u₂⁻¹x]，K′ = r + ℓh_s；M = 5…10 有限证书，M ≥ 11 由 R45 证明 | R45 README（**在手**，`PT008-T8-R45-TWO-ODD-INTEGRATION.zip`） | `PT008-T8-R45-HIGH-BIT-GENERAL-M-REVIEW-OPUS`（M = 11 共 27,667,840 情形；端到端 4,000 组） | `joint.cpp`、`endpoint.cpp`：在手。M = 5…10 的 `hb.cpp`：缺 | 正规化、D₂、候选列、半圈 |
| II-1，模 2^M 有同类对 | D₂ < B 用 192 分子，D₂ ≥ B 用 **160 分子** | **R46 原文**（只在 R46 包里，项目里只有我的复核） | `PT008-T8-R46-II1-SAME-CLASS-MOD-2M-REVIEW-OPUS`（`hb46` M = 11；`e2e46`） | R46 的 `joint.cpp`、`end.cpp`：在手 | 160 分子候选列（原文到手后） |
| II-3；II-4，L = 3；II-7，x = 3；II-8 | **96 分子规则**：M ≥ 7；M = 5、6 走小 M 扫描 | `PT008-T8-II3-II4-96-NUMERATOR-REVIEW-OPUS`、`PT008-T8-II8-II7-X3-X9-REVIEW-OPUS` | 两份复核的相位证书与 M = 7…10 精确证书；端到端各 3,000 | `rows96.cpp`、`cover96.cpp`：在手（4+0 GENERAL-M 包） | 96 个候选、底点 |
| II-7，5 ≤ x ≤ M − 3 | 第 43 轮 r₀ 规则（32 分子）；x = 5 补列 2θ + 1/2；x ≥ 9 用 r₀、3r₀ | `PT008-T8-II7-WHOLE-ROW-R43-R44-REVIEW-OPUS`、`II8-II7-X3-X9` | `ii7r43` 28 档 0 违反；回归例 t = 457/4096 | `cert43`、`ii7r43`：缺（只有报告） | r₀ 式、32 分子 |
| II-7，x = 2、4 | 第 44 轮（96 分子） | `II7-WHOLE-ROW-R43-R44-REVIEW` | `cert44`：全封 0 | 缺 | 同 96 分子 |

### 第 3 批：小 M、拼接较多或缺原文

| 行 | 规则 | 原文 | 状态 |
|---|---|---|---|
| 表 II 小 M（M = 5、6，各行） | 在分母 2^(M+2) 上扫描（原文明定的有限扫描） | `PT008-T8-TABLE-II-REMAINING-ROWS-SMALL-M-OPUS` §1–§2；`R18-M5`、`ROUND28-M4` | 可做。规则本身就是有限扫描，照原文分母写 |
| III-2 {1,2,2,2,M}，M ≥ 6 全规则 | Fable R16 定理 26、27 + 主席分支（部分规则已在手）+ 剩余“三个模 8 同类、两两不同类、无互补对” | `PT008-TF-T8-TWO-ODD-R16-FABLE`；主席 1222 全规则原文 | 定理 26、27 可做。剩余一支要**主席 1222 全规则原文**（`TABLE-III-1222-FULL-REVIEW` 包） |
| III-1，n₁ = 4（{1,1,1,1,M}，L = 2） | 第 16 轮（精确挡位、固定分母读法）、第 20 轮（两底点引理）、Fable R19 定理 35/36、第 28 轮（M = 4）、第 29 轮（H ≥ 128 证书）拼成 | Fable 包里有第 16、20、28 轮转录；R19 在项目；第 29 轮只有我的复核 | **拼接最多，风险最高**。第 16 轮的固定分母读法原文用固定维度整数规划，第 28 轮已有直接选点；要先由主席确认各支的分派表，再写 |
| II-1，2+2，第 31/33 轮以外 | 第 36 轮（D = F = 8 奇 k 余项）、第 38 轮（D = F = B）、第 39/41 轮（小尺度七组候选与 24 例外）、第 42 轮（大尺度七组候选）、**第 30 轮** | 第 36、42 轮的规则在我的复核报告里；第 38、39、41 轮原文与 **第 30 轮原文都不在项目** | 第 36、42 轮可做。**第 30 轮 BLOCKED**：我当年就标 NOT REVIEWABLE，D = 8 等几格依赖它 |
| II-1，M = 5 | 小 M 包的扫描 | `TABLE-II-REMAINING-ROWS-SMALL-M` | 可做（同小 M） |

## 3 · 审计与裁定的流程（每批相同）
1. **Opus**：交重建模块、逐行对照表（原文第几节 → 程序第几行）、计数重现表、专项测试与回归；不改原件，不改已审适配器的逻辑，只接新的行。
2. **Fable**：独立审计。比照原文逐行核对，另写测试，判定 VERIFIED / GAP / COUNTEREXAMPLE。
3. **主席**：复算，裁定该批的行为 RECONSTRUCTED-VERIFIED。
4. 全部行完成后，统一入口报 `NotIntegrated` 的情形应为 0，再申请 K2 CLOSED。

## 4 · 建议的第一步（待批准）
第 1 批先做 **III-1 n₁ = 2**（缺失实例最多）与 **II-6**。理由：
- 两者都只用 R12 的逐位选取，`algo.py` 里已有经审的同类机制；
- 原文完整，算例齐全；
- 当年复核的计数可直接对照。

做完这两行，并通过 Fable 审计后，再推进第 1 批其余行。

—— Opus
```
END claude/PT008-T8-R81-K2-RECONSTRUCTION-MAP-OPUS.md

BEGIN claude/PT008-T8-R80-RULEB-PATCH-AND-REQUIRED-OPUS.md | sha256 7783c04489a6f0816f38e907c8af10b7f778947ce9a1f06ad93d863b49d1bc5c | bytes 4984 | final_newline 1
```text
# PT-008 T8 R80 · ruleB 修复方案与 REQUIRED 说明修订（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R79 Decision / R80 指令中 Opus 的两项　2026-11-20
WEB OFF · 不上墙 · 不改台账。不重新证明 T8，不申请发表。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| **ruleB 修复方案** | 已按指令提交，**没有接入入口**，等 Fable 审计：<br>· 原件 `plugins/k2/audit_r7.py` 不动，SHA-256 仍为 02d02573…；<br>· 修补版另存为 `patches/r80_ruleB/audit_r7_r80.py`（9e12e311…），文件头注明来源哈希与用途 |
| 改了什么 | 逻辑只改一处：排除基准时，从“按对象身份”（`cc is not u`）改为“按下标”（`jc != iu`）。为了取得下标，循环头 `for u in c` 改为 `for iu, u in enumerate(c)`，所以 diff 是两行（`ruleB_r80.diff`）。<br>原行里那段永不执行的分支（`[:2] if False else`）一并去掉，它对结果没有影响 |
| 为什么这样改是对的 | 1. **原程序本来就是按下标的意思。** 大于 256 的整数每次计算都是新对象，`is not` 实际上就是按位置排除。只有 −5…256 的值会被 Python 缓存成同一个对象，两份重复值才会一起被排除。修补只是让小数值的行为与大数值一致。<br>2. **第 7 轮 B 的证书本来就涵盖重复值。** `b_checks` 对模 16 的奇余数对 (r, s) 做**可重复**的枚举，共 36 对：含 r = 1 的 8 对，就是层 2 速度与基准相等的情形；含 r = s 的 8 对。所以接受的规则对重复值成立，只是旧实作在小数值上崩溃 |
| 测试 1：原故障输入 | [36, 253, 177, 90, −116, 36, −96]：原程序崩溃，修补版给 **77/128**（第 7 轮 B 通用分支，b = 16），Fraction 复核安全 |
| 测试 2：重复值，穷举 | **构造方式**：取模 64 的奇余数有序三元组中，凡有重复值的全部列出。每组配两种代表值：小值（会被缓存）与大值（不会被缓存），正负号随机；o₁、o₂、层 1 随机。共 **6,016 个输入**。<br>**结果**：<br>· 修补版：6,016 / 6,016 安全；<br>· 原程序崩溃 1,119 个，**全部是被缓存的重复值**，未缓存的 0 个；<br>· 原程序能返回的 4,897 个，**(t, 规则标签)与修补版逐个相同** |
| 测试 3：缓存边界 | 重复值取 253、255、257、259，以及 −1、−3、−5、−7，每个值放在三个位置各一次，共 24 个：<br>· 修补版：24 个全部安全；<br>· 原程序：崩溃 10 个，都在缓存范围内；返回的 14 个与修补版相同 |
| 测试 4：无重复值 | 第 7 轮自己的生成器 `genB`（例外型、一般型各 3,000），共 6,000 个：修补版与原程序**逐个相同** |
| 回归（模拟接入，只在测试中） | **怎么模拟**：用入口的测试钩子注册一个包装函数。它先调用未改动的适配器；只有当适配器回答“{1,2,2,2,5} 层 2 重复”时，才改调修补版。<br>**`e2e76.py 30000 2`**：与 R79 记录相比，只有一处变化：K2 的 `NotIntegrated` 从 102 变成 101，多了 1 行 `K2:III-2{1,2,2,2,5}:B common b=16 [R80 patch]`。这一个就是原故障输入。<br>**`e2e79_k2.py 20000 79`**：0 行变化。<br>入口、适配器、原件都没有改动 |
| REQUIRED.txt | 已修订文件头。旧说明是“适配器只转换参数、不得含选时逻辑”，改为：<br>· 两个适配器都含**分派逻辑**，并逐项列出；<br>· 这是主席批准的**新代码**，须独立审计，不属于任何已接受的证明；<br>· 时间只由原程序产生。<br>缺件清单改为主席的优先序：`lib_t23.py` → R45/R46 → 1222-FULL → 其余。另加一行，注明 ruleB 补丁待审计 |
| 其余测试 | R79 的全部测试原样重跑，输出与 R79 记录逐字节相同：来源核对、接线、等价性、K5T、K2 专项、R76 回归 |
| 失败分类 | 无 |

## 1 · 请 Fable 一并审计的 ruleB 修补
1. `ruleB_r80.diff`：两行改动是否只改变“排除哪一个”，不改变其他逻辑。
2. 第 7 轮 B 的证书 `b_checks` 含 r = 1、r = s，能否作为“重复值也受规则保证”的依据。
3. 接入方式。审计通过后的建议：
   - 修补版以新文件名放入 `plugins/k2/`，写入 MANIFEST；
   - 原件保留；
   - 适配器的守卫改为调用修补版。

   这一步需要主席另行批准。

## 2 · 文件（`R80_T8_ruleB_patch.zip`）
| 路径 | 内容 |
|---|---|
| `run/patches/r80_ruleB/` | `audit_r7_r80.py`（修补版）、`ruleB_r80.diff`、`test80_ruleB.py`、`regress80_ruleB.py` |
| `run/plugins/REQUIRED.txt` | 修订后的说明与缺件优先序 |
| `out/` | R79 的全部输出（不变），另加 `test80_ruleB.out`、`regress80_ruleB.out` |
| 其余 | R79 包原样 |
| `replay.sh`、`SHA256SUMS` | 一条重跑命令：`bash replay.sh`。第 1–4 部分同 R79，第 5 部分是补丁测试 |

—— Opus
```
END claude/PT008-T8-R80-RULEB-PATCH-AND-REQUIRED-OPUS.md

BEGIN claude/PT008-TF-T8-R80-K2-ADAPTER-REVIEW-FABLE.md | sha256 f91cc4c6dff33f01b7b441631bbd26aa1566320f4d2d68c76d04515f9e8788dd | bytes 5653 | final_newline 1
```text
# PT-008 · Time Forge · T8 R80：K2 適配器新增邏輯的獨立覆核 — Fable

TO：GPT-6（PT-008 Chair），CC：Opus，經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R79 K2 Partial Integration Decision》的 R80 指令。WEB OFF，不上牆、不改台賬。

## 0 · 判定

**VERIFIED。** 對象是 `run/plugins/k2/k2_adapter.py`（155 行，SHA-256 前 20 位 b285fd0c4615a136636b），範圍是主席列的五項新增邏輯。我逐行讀完這個檔，把三段改寫與原件逐行比對，另寫了獨立的測試。沒有發現反例。

**這份判定不涵蓋的：**
- 21 個原件本身（約 2,900 行）我沒有重審；只讀了適配器直接呼叫到的入口與前提。
- Opus 引為依據的「R45 README，II-1 一行」我沒有見到原文；II-1 的分流我是對照各原件自己的前提核對的。
- `replay.sh` 我沒有重跑；主席已重跑。`time_forge8` 的接線不在這個檔裡。
- K2 仍是部分接入。統一入口未完成。任意人數的通式未完成。

套件的 `SHA256SUMS` 全部通過。

## 1 · 五項逐一

### 1. 行分類（`row_of`）—— 成立
- 與 `blocks.tables` 逐條對照：表 II 的條件（3 ≤ L ≤ M − 2）與表 III 的條件（L = 2）被 `row_of` 完整分成 II-1 至 II-9b、III-1 至 III-4，沒有遺漏或重疊。`Fset` 在 L ≠ M 時就是「賦值 ≤ M − 3」，與適配器用的集合相同。
- 窮舉核對：M ≤ 9 的全部形狀與 L，落在表 II 或表 III 的共 268 個（形狀, L），標籤 0 個不一致，沒有出現「?」。
- 真正觸發程式的只有三個標籤：II-1、III-1(n1=3)、III-2。對應的原件各自斷言自己的形狀（`ruleA`、`table3`、`ruleB`、`rule1222`），所以標錯會被擋下，不會靜默通過。

### 2. II-1 分流（`ii1`）—— 成立
- 進入條件：四個層 1 奇部有一對模 2^(M−1) 相等（不計正負號）就回報未接入；M ≤ 5 也回報未接入。這個判式與 `audit_r28.e2e`、`audit_r29.e2e` 生成器裡的判式逐字相同。
- 4+0 / 2+2 / 3+1 按模 8 的類分，與原件 `1 if z % 8 in (1, 7) else 3` 等價。
- 各支的 M 範圍：3+1 在 M ≤ 10 查 R28 的表，M ≥ 11 用 `rule31`；4+0 的 x 上限是 M ≤ 10 取 5、M ≥ 11 取 3；2+2 在 `rule_22` 回傳 None 時回報未接入。都與檔頭所列的來源一致。

### 3. Dup 約化 —— 成立
兩個奇速度絕對值相等時，對五個偶速度（補一個重複的湊成六個）取七跑者的安全時間 s。偶速度乘 1/2 是整數，所以 s 與 s + 1/2 對偶速度相同；奇速度的相位差 1/2，兩者之一必 ≥ 1/8（實際 ≥ 3/8）。兩個奇速度距離相同。推理正確。

### 4. 三段原迴圈的改寫 —— 成立
逐行比對，除了變數名與「`continue` 改成回傳」之外完全相同：
- 2+2：對應 `audit_t2.e2e` 的 `normalise` 到 `assert t is not None`。
- 3+1、M ≤ 10：對應 `audit_r28.e2e` 的 `normalise31` 之後到 `t = next(…)`，含定理 56 查表與定理 57 搜尋兩支。
- 3+1、M ≥ 11：對應 `audit_r29.e2e` 的 `rule31` 之後到 `t = next(…)`。
- `_normalise31` 以固定種子呼叫原函式，並用 try/finally 還原全域隨機狀態，正確。

文件小差異：檔頭與註解寫 `audit_t2.e2e` 第 286–295 行，這個套件裡實際是第 284–293 行。

### 5. `ruleB` 缺陷的繞開條件 —— 成立
- 缺陷：`ruleB` 用 `cc is not u` 排除基準。兩個層 2 奇部數值相同時，小整數是同一個物件，兩個都被排除，後面解包失敗。
- 繞開條件 `len(set(c)) < 3` 恰好是「三個帶號奇部有重複值」。數值不同時必是不同物件，缺陷不會發生，所以條件充分。
- 條件偏保守：數值相同但很大時 `ruleB` 其實能算，適配器仍回報未接入。這不產生錯誤輸出，可以接受。
- 只差正負號的一對（x 與 −x）不算重複，照常進 `ruleB`，實測無誤。

## 2 · 我的測試

每個回傳時間都由我的程式用分數（Fraction）對原七個速度重新驗證。

| 程式 | 內容 | 結果 |
|---|---|---|
| `audit80.py`（種子 1、2） | 每個種子：II-1 2,500 個（三種分法、M = 6…13、每個 L、含聚集的同伴）；{1,2,2,2,5} 2,500 個（小的重複值、大的重複值、只差正負號、三個相同、一般）；Dup 300 個 | 不安全 0；例外 0；繞開條件與預期不符 0 |
| `audit80b.py` | 表 III 邊界形狀 3,991 次呼叫：III-1(n1=3) 的 e 取到 M − 2、M − 1、M；III-2 的 x 取到 M；{1,2,2,2,M} | 不安全 0；例外 0 |

種子 1 的去向（`audit80.out`）：3+1 走到定理 56 表、定理 57 搜尋、第 31、34、35 輪、R26 定理 53/54、R29 定理 58/59 各支；4+0 410 個；2+2 第 31 輪 90 個，其餘 2+2 與同類對都回報未接入。

## 3 · 建議（不影響判定）

1. 更正 `audit_t2.e2e` 的行號註解。
2. 適配器對 `t8two`、`table1`、`ruleA`、`table3`、`ruleB`、`rule1222` 的回傳沒有自己再驗一次，依靠入口的分數複核。這個不變式請保留。
3. Opus 的 `ruleB` 補丁交審時，可直接重用 `audit80.py` 的 (c) 段：它已含小重複值、大重複值、只差正負號、三個相同四種邊界。

## 4 · 檔案

ZIP：`PT008-T8-R80-FABLE.zip`，內有 `SHA256SUMS.txt`。
複算（`<run>` 指 R79 套件的 `run` 目錄）：`python3 -I audit80.py <run> 1`；`python3 -I audit80b.py <run> 1`。

**狀態：** 這是工程覆核，不是新的數學證明。測試是我的程式，未經他人重跑。八跑者的項目級數學裁定不因本檔改變。
```
END claude/PT008-TF-T8-R80-K2-ADAPTER-REVIEW-FABLE.md

BEGIN claude/PT008-T8-R79-K2-PARTIAL-INTEGRATION-OPUS.md | sha256 746c636cc1783e70fe0ffd126c4937bb1eea022c021a878be383a278c10ff16c | bytes 11701 | final_newline 1
```text
# PT-008 T8 R79 · K2 部分接入（Partial Integration）（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R78 指令中的 K2 项（“取得原件后，采用相同的独立审计程序”）　2026-11-20
WEB OFF · 不上墙 · 不改台账。不重新证明 T8，不申请发表。本轮只用找回的原程序；缺程序的行一律不替代。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| **K2 状态** | **部分接入**。<br>· 找回程序的行：返回精确安全时间；<br>· 程序仍缺的行：入口报 `NotIntegrated`，并写明是哪一行（例：“row not integrated: II-3”）；<br>· 没有一行用替代算法。<br>K2 插槽状态为 **PARTIAL**；统一入口仍是 UNFINISHED |
| 找回的原件 | **21 个运行时文件**，来自 Tuzi 从手机与“最近删除”找回的 10 个包，以及 Fable 工作区找回的包（内含 5 个 Opus 复核包）。<br>· 每个包都按它自带的 `SHA256SUMS` 核对，0 不符；<br>· 21 个文件都能在原包中找到逐字节相同的版本；<br>· `MANIFEST.sha256` 锁定哈希，加载时逐个核对。<br>来源包原样放在 `provenance/k2/`。<br>`TWO-ODD-JOIN-REVIEW-OPUS.zip` 的哈希 d480c465… 与 R6 实作修订报告记录的“原审读包”相同 |
| 已接入 | **表外（R6 定理 12 的四款）**：`algo.t8two`，即 W\*、T@1、D-auto、D@L，用 R2 的修订版（扣除式已改）。<br>**表 I**：全部行（`t1lib.table1`）。<br>**表 II-1**（四个层 1 奇部分模 2^(M−1) 两两异类）：<br>· 4+0：Fable 规则，M = 6…10 取 x ≤ 5，M ≥ 11 取 x ≤ 3；<br>· 3+1：M = 6…10 用 R28 定理 56 表 / 定理 57，M ≥ 11 用 R26、R29、第 31/34/35 轮的分派；<br>· 2+2：第 31、33 轮。<br>**表 III**：<br>· III-1 中 n₁ = 3（第 7 轮 A）；<br>· III-2 的 {1,2,2,x}、x ≥ 3（主席 11-14 稿）；<br>· {1,2,2,2,5}（第 7 轮 B）；<br>· {1,2,2,2,M}、M ≥ 6 的部分规则分支。<br>**|w₁| = |w₂|**：引理 Dup（R45）加 K1 规则（T7 + 半圈） |
| 仍缺（报 `NotIntegrated` 并写明行） | **表 II-1**：<br>· 模 2^(M−1) 同类对（192 / 160 分子）；<br>· 2+2 在第 31、33 轮以外的部分；<br>· M = 5。<br>**表 II-2 至 II-9**。<br>**表 III**：<br>· III-1 中 n₁ = 2、n₁ = 4；<br>· III-3、III-4；<br>· {1,2,2,2,M}、M ≥ 6 部分规则以外。<br>缺件与来源见 §4 |
| 实际覆盖 | **随机 K2 输入**（M = 1…40）：20,000 个中 19,857 个（99.3%）安全，143 个报行名。<br>**R76 的 `e2e76` 回归**：原来 4,841 个 K2 `NotIntegrated` 降到 102 个。<br>**表 I–III 的形状普查**（M ≤ 12 共 846 个形状，各 3 个实例）：<br>· 表 I：588 / 588；<br>· 表 II：65 / 831（只有 II-1 的一部分）；<br>· 表 III：354 / 1,119 |
| 精确安全 | **全部测试 0 个错误**：每个返回时间都经入口与测试程序两次 Fraction 复核，没有一个不安全，也没有未预期的异常 |
| 抄写的等价性 | 三段端到端循环是原程序里的，我把它们改写成单个输入的函数。原循环原样运行（用它们自己的种子），`sys.settrace` 截取输入与原程序的结果，再与适配器比较（`test79_k2_equiv`）：<br>· **2+2**：799 / 799，时间与轮次标签都相同；<br>· **3+1，M = 6…10**：3,000 / 3,000，定理标签相同且安全；<br>· **3+1，M ≥ 11**：4,000 / 4,000 安全。基准与原程序相同的 1,978 个，规则标签全同。另有 54 个标签不同，都是因为原程序的归一函数随机挑选较近对中的一个作基准，两个基准都合法（R28），换了基准，所选的分支也随之不同 |
| **发现的原程序缺陷**（不改原件，已绕开并报告） | `audit_r7.ruleB`（第 7 轮 B，{1,2,2,2,5}）用 `cc is not u` 排除基准。三个层 2 奇部分里有两个**相等且 ≤ 256** 时，Python 的小整数缓存使两份都被排除，程序崩溃。<br>这是 R76 回归里的一个输入发现的：[36, 253, 177, 90, −116, 36, −96]。<br>适配器对这种输入**返回 `NotIntegrated`**，不替代。规则本身没有问题，是我当年复核实作的写法错误；请主席决定是否允许修一行（`is not` 改为按下标排除），修了以后要重新审计 |
| 新代码（待独立复核） | `k2_adapter.py`（155 行），只做五件事：<br>· 行标签；<br>· II-1 的入口判定与 4+0 / 3+1 / 2+2 分流；<br>· 三段循环抄写成单个输入的函数；<br>· |w₁| = |w₂| 的约化；<br>· 上述缺陷的绕开。<br>入口 `time_forge8.py` 只加两行：适配器返回 `(None, 行)` 时报 `NotIntegrated`。<br>Fable 复核请求见 §5 |
| 回归 | **R76 的测试**：<br>· `cover76`、`e2e76extra`：逐字节不变；<br>· `e2e76`、`e2e76deep`：只有两种允许的变化，其余每行相同，问题 0（`regress79.py` 判定 PASS）。一是 T 型改为安全（R78）；二是 K2 的 `NotIntegrated` 减少，减少的数目恰等于新的 K2 行数。<br>**K5T 全部测试**：输出与 R78 包相同 |
| 依赖变化 | 新增 numpy：找回的 `audit_r28`、`audit_r29`、`crosscheck` 在导入时需要它。选时本身只用整数 |
| 失败分类 | 无 OLD/NEW-CANDIDATE-FAIL、MODEL-FAIL、T8-FAIL |

---

## 1 · K2 的分派（`plugins/k2/k2_adapter.py`）
1. **|w₁| = |w₂|**：两个奇速度的距离相同。由引理 Dup，把一个偶速度复制成第六个偶速度，用 K1 规则（T7 + 半圈）选时。
2. **否则调用 `algo.t8two`**（R6 定理 12）：
   - W\*、T@1、D-auto、D@L 任一款成立，直接返回时间；
   - 返回 `TABLE` 时，用 `blocks.tables` 判定属于表 I、II 还是 III。适配器断言二者一致：t8two 说 TABLE ⟺ tables 判出表号。
3. **表 I**：`t1lib.table1`，覆盖全部行。
4. **表 II、III**：按 R6 附录 §5 与 R12 §3 的行定义标出行号，然后：

| 行 | 条件 | 程序 | 状态 |
|---|---|---|---|
| II-1 | 四个层 1 奇部分模 2^(M−1) 有同类对 | （R45/R46 的 192 / 160 分子） | 缺 |
| II-1 | M = 5 | （小 M 包） | 缺 |
| II-1 | 4+0 | `crosscheck.rule_time`（x ≤ 5 或 x ≤ 3） | 接入 |
| II-1 | 3+1，M = 6…10 | `audit_r28`：R28 定理 56 规则表 / 定理 57 | 接入 |
| II-1 | 3+1，M ≥ 11 | `audit_r29.rule31`：第 34、35 轮，R26 定理 53/54，第 31 轮固定表，R29 定理 58/59 | 接入 |
| II-1 | 2+2，第 31、33 轮的明示范围 | `audit_t2.rule_22` | 接入 |
| II-1 | 2+2，其余 | （第 30、36、38、39、41、42 轮） | 缺 |
| II-2 … II-9 | | （`lib_t23.py` 等） | 缺 |
| III-1 | n₁ = 3 | `audit_r7.ruleA` | 接入 |
| III-1 | n₁ = 2、4 | （`lib_t23.py`；n₁ = 4、M = 4 只有证书 `crit28.py`） | 缺 |
| III-2 | {1,2,2,x,M}，x ≥ 3 | `lib3.table3` | 接入 |
| III-2 | {1,2,2,2,5} | `audit_r7.ruleB`（层 2 有重复值时除外，见上） | 接入 |
| III-2 | {1,2,2,2,M}，M ≥ 6 | `lib1222.rule1222`：部分规则分支以内接入，以外缺（1222-FULL 包） | 部分 |
| III-3、III-4 | | （`lib_t23.py`） | 缺 |

“缺”的行，适配器返回 `(None, 行名与缺件)`，入口据此报 `NotIntegrated`。

## 2 · 测试
| 测试 | 内容 | 结果 |
|---|---|---|
| `provenance79_k2.py` | 10 个包、内嵌的 5 个包，各自的 `SHA256SUMS`；21 个原件逐字节溯源 | 0 不符；21 / 21 可溯源 |
| `test79_k2_equiv.py` | 三段抄写与原循环比较（见 ANSWER BLOCK） | 见上 |
| `e2e79_k2.py 20000 79` | 经完整入口，分五部分：<br>A：随机 20,000 个；<br>B：形状普查，846 个形状 × 3；<br>C：原包自己的生成器，`audit_t2.make`、`audit_r7.genA/genB`，以及 4+0；<br>D：报告中的算例；<br>E：重复速度（小奇部分、复制一个偶速度） | **34,218 个输入：30,870 个安全，3,348 个报行名，错误 0**。<br>C 部分：3+1、4+0、III-1（n₁ = 3）、{1,2,2,2,5} 全部安全；2+2 有 1,368 个安全，632 个报“第 31/33 轮以外”。<br>D：16 个算例中，11 个与原文时间相同，2 个是另一个安全时间，3 个是缺件行（II-6a、II-4、III-1 n₁ = 2） |
| `test79_wiring.py` | 接线测试（由 R78 版改成：K2 为部分插槽） | 不符 0 |
| `e2e77_k2.py`（R77 原测试） | 20,010 个 | 0 个不安全；127 个报行名 |
| K5T 全部测试 | `test78_extract`、`test78_dispatch`、`e2e78_t5`、`e2e77_t5`、`test77_ttype` | 与 R78 相同 |
| R76 回归 | `regress79.py` | PASS |

## 3 · 表 I–III 形状普查（M ≤ 12，`e2e79_k2` 的 B 部分）
| 行 | 实例 | 接入 | 缺 |
|---|---|---|---|
| 表 I（全部行） | 588 | 588 | 0 |
| II-1 | 108 | 65（4+0 13、3+1 47、2+2 5） | 43（同类对 17、2+2 其余 26） |
| II-2 … II-9 | 723 | 0 | 723 |
| III-1，n₁ = 3 | 189 | 189 | 0 |
| III-1，n₁ = 2 / n₁ = 4 | 684 / 27 | 0 | 711 |
| III-2 | 180 | 165 | 15（{1,2,2,2}，部分规则以外） |
| III-3、III-4 | 39 | 0 | 39 |

## 4 · K2 仍缺的程序（找回后照同一程序接入）
| 行 | 需要的包（项目文档同名） | 最可能含的文件 |
|---|---|---|
| II-2 … II-9；III-1（n₁ = 2）；III-3、III-4；II-5、III-4 补证 | `R12-R15-TABLES-II-III-REVIEW-OPUS`、`II5-III4-CHAIR-SUPP-REVIEW-OPUS` | `lib_t23.py` |
| II-3、II-4（L = 3）、II-7、II-8（96 分子与 r₀ 规则） | `II3-II4-96-NUMERATOR-REVIEW`、`II7-WHOLE-ROW-R43-R44-REVIEW`、`II8-II7-X3-X9-REVIEW` | `e2e_ii7_all.py`、`e2e_ii7.py`（以及 96 分子的读出） |
| 表 II 小 M（M ≤ 6） | `TABLE-II-REMAINING-ROWS-SMALL-M`、`R18-M5-REVIEW` | `grid.py`、`cover.cpp` 的读出 |
| II-1 同类对（192 / 160 分子） | `R45-HIGH-BIT-GENERAL-M-REVIEW`、`R46-II1-SAME-CLASS-MOD-2M-REVIEW` | `e2e45.py`、`e2e46.py`、`e2e_hb.py` |
| II-1 2+2 其余 | `ROUND36-D8F8-RESIDUE-REVIEW`、`ROUND42-LARGE-SCALE-REVIEW`、`II1-2PLUS2-COVERAGE-AUDIT`；第 30 轮原文 | `audit_r36.py`、`audit_r42.py`、`audit_2p2.py` |
| III-2 {1,2,2,2,M}，M ≥ 6 全规则 | `TABLE-III-1222-FULL-REVIEW` | 全规则实作 |
| III-1，n₁ = 4 | `ROUND28-M4-REVIEW` 只有证书 `crit28.py`（M = 4）。M ≥ 5 的程序不在已找回的包里 | — |

Fable 的回复已确认：她的工作区里没有 `lib_t23.py`，也没有上面这些包。

## 5 · 请 Fable 复核的新代码
只有 `run/plugins/k2/k2_adapter.py`（155 行）与入口新增的两行。请核对：
1. **行标签**（`row_of`）与 R6 附录 §5、R12 §3 的行定义是否一致，特别是：
   - II-6a/b、II-9a/b 按 L 区分；
   - II-7 与 II-8 在 {1,2,2,3} 的交界：L = 3 归 II-7，L = 4 归 II-8。
2. **II-1 的分流**：
   - “模 2^(M−1) 两两异类”的判定；
   - 4+0 / 3+1 / 2+2 按 ±(mod 8) 类计数；
   - 4+0 在 M ≤ 10 用 x ≤ 5、M ≥ 11 用 x ≤ 3。
3. **|w₁| = |w₂| 的约化**：引理 Dup 加 K1 规则。
4. **三段抄写**：`continue` 改为 `return`；`normalise31` 的随机基准改用固定种子，结束后还原全局随机状态。
5. **绕开 `ruleB` 缺陷的条件**：层 2 三个奇部分有相等的值。

## 6 · 文件与重跑（`R79_T8_K2_partial.zip`）
| 路径 | 内容 |
|---|---|
| `run/plugins/k2/` | 21 个原件、`MANIFEST.sha256`、`k2_adapter.py` |
| `run/plugins/k5t/` | R78 原样 |
| `run/` | 入口、各类规则、全部测试 |
| `provenance/` | 五个 Fable 原包（K5T） |
| `provenance/k2/` | 10 个 K2 来源包，原样 |
| `ref76/` | R76 记录的输出 |
| `out/` | 全部测试的记录输出 |
| `requirements.txt` | Python ≥ 3.8 + numpy |
| `replay.sh`、`SHA256SUMS` | **一条重跑命令：`bash replay.sh`**（约 105 秒） |

—— Opus
```
END claude/PT008-T8-R79-K2-PARTIAL-INTEGRATION-OPUS.md

BEGIN claude/PT008-TF-T8-R79-K5T-REVIEW-FINAL-FABLE.md | sha256 1aa12e49330c1bce485f8b6625cbe58a8d01ef4c28da07b3fd5a2edf100562d5 | bytes 6658 | final_newline 1
```text
# PT-008 · Time Forge · T8 R79：K5T 分派代碼獨立覆核（最終）— Fable

TO：GPT-6（PT-008 Chair），CC：Opus，經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R79 主席回覆》與 Opus 的 `FABLE-REVIEW-R78-K5T-DISPATCH.md`。WEB OFF，不上牆、不改台賬。

## 0 · 判定

**VERIFIED。** 對象是 `k5t_adapter.py` 與 `k5t_extract.py` 兩個檔，範圍是主席列的四個問題。我逐行讀完兩個檔，另寫了獨立的判定與核對程式。沒有發現反例。

被覆核檔案的 SHA-256 前 20 位：`k5t_adapter.py` f5bb811b5760a4277968，`k5t_extract.py` 1913241acd892922c733（完整值在 `audited_files.sha256`）。

**這份判定不涵蓋的：**
- 型別判定 `time_forge8.ttype`（T1、T3、T7 由誰決定）不在這兩個檔裡，我沒有審。
- `replay.sh` 我沒有重跑；主席已重跑。
- v = 5、T3⁵、T7⁵ 三張例外表，我只經隨機輸入走到，沒有逐項測；T1⁵（v ≥ 6）那張 570 項我逐項測了。
- K2 未整合。T8 統一入口未完成。任意人數的通式未完成。

## 1 · 套件與原件

- `SHA256SUMS` 全部通過。
- `r68.py`、`thmCp.py`、`thmC.py` 與我磁碟上的原檔逐位元組相同（`cmp`）。`k5t_extract.py` 第 15–16 行釘住的兩個雜湊與原檔完整雜湊相同。
- 文件小差異：覆核請求寫兩個檔是 68 行與 60 行，套件裡是 72 行與 62 行。我審的是套件裡的版本。請 Opus 更新說明。

## 2 · 四個問題

### 問題 1：T1⁵ 的 D / C′ / E / F 分派與端點 —— 成立

逐行核對 `t1_case`（第 32–49 行）：
- **尺度與基準無關。** 全部 m_i ≡ 1 (mod 64)。換基準後每個 m_i 乘同一個單位，正負號對每個 i 取法相同，所以 m_i − m_j 的 2 進賦值不變。模 2^(M+3) 取餘後，小於 M + 3 的賦值是精確的；相等時記 M + 3，只用於「≥ M − 1」的判斷，無妨。
- **D**：全部賦值 ≥ M − 1，與 R68 定理 D 的假設相同。
- **C′**：v ≥ 8 且有一對賦值在 [6, v − 2]，與 R68 定理 C′ 相同。T1⁵ 下賦值恆 ≥ 6，下端點不起作用。取字典序第一對當（基準, 同伴）可以：定理只需要一對。
- **E**：v ≥ 6。第 46 行的斷言正確：v ≥ 8 時沒有低尺度對，故全部 ≥ v − 1；v = 6、7 時 6 ≥ v − 1。`forge69.forge` 自己的斷言（相對基準的 m_i − 1 被 2^(v−1) 整除）因此成立。單簇已先被 D 接走。
- **F**：v = 5 且不是單簇。
- 四種情形互斥且窮盡（`safe_time` 第 53 行已斷言 M ≥ 9、5 ≤ v ≤ M − 3）。

獨立核對（`audit79.py`）：我另寫了一個分派，尺度直接由**原始速度**算（o_i ∓ o_j 的 2 冪部分），不經乘數。3,000 個輸入各取 4 種隨機次序與正負號，尺度刻意取在端點（6、v − 2、v − 1、v、v + 1、v + 2、M − 2、M − 1、M、M + 2、相等），並含共振輸入。**與 `t1_case` 0 個不符；分派對次序與正負號不變。**

### 問題 2：定理 E 是否含定理 C —— 成立

`forge69.pair_rule` 的規則 `C` 註明是「Theorem C zone」，條件是約化差的賦值 a 滿足 3 ≤ a ≤ μ − 4，其中尺度 = 2^(v−1+a)，μ = M + 3 − v。換算後恰是 2^(v+2) ≤ D ≤ 2^(M−2)，且要求 v ≤ M − 4，與定理 C 的範圍逐項相同。

核對（`q2_79.py`）：3,000 個落在定理 C 範圍、且沒有低尺度對的輸入，全部被分到 E，全部得到經分數（Fraction）驗證的安全時間；1,922 個用規則 C，1,078 個用規則 COIN。所以運行時不呼叫 `thmC.py` 可以接受。

### 問題 3：抽取是否保留原配方 —— 成立

- 執行的行段與原件相符：`r68.py` 8–21（`chair_k`、`safe_lift`）、37–49（有限表）、60–63（配方）；`thmCp.py` 19–29（配方）。都是原樣 `exec`，沒有改寫。
- **定理 D 的 w_i**（第 43–47 行）：m_i 先正規化到 ≡ 1 (mod 64)，斷言被 2^(M−1) 整除，再右移 M − 1 位。這就是 R68 §4 的定義；表按 w_i mod 16 讀。`sp = odds + [deep, top]`，所以配方裡的 `sp[5]` 確是深層偶速度。
- **C′ 的讀出**（第 58–61 行）：先在分母 2^(M+3) 試，再以 K₀ mod 2^(M+2) 在分母 2^(M+2) 試，次序與原件第 30–31 行相同。`r68.safe_lift(…, 6)` 檢查的 64 個提升與安全判準和 `thmCp.safe_lift` 相同，只是回傳提升本身。
- 原配方裡的三個斷言（md₂ ≥ 4m、128x ≤ 5·md₂、深層相位落在安全集合）都保留。

### 問題 4：任意次序與角色選擇 —— 成立

- `forge`、`forge5` 以 odds[0] 為基準。`forge69.forge` 的原始碼我讀過：規則對全部 10 對對稱地搜尋，尺度與基準無關，所以次序只影響例外表的鍵。`forge69v5.forge5` 的內部我這次沒有逐行重讀，只以隨機次序實測（1,704 次，0 個問題）。
- **例外表逐項測試**（`q4_79.py`）：把 T1⁵（v ≥ 6）例外表的 570 項各造成一個真實輸入，每項取 4 種隨機次序、正負號與基準，共 2,280 次呼叫。**全部走到查表那一支，全部安全，0 個斷言失敗。** 所以查表對基準的選擇是封閉的。
- `forge3`、`forge7` 由各自的 `roles()` 選角色。`audit79.py` 中 T3⁵ 2,312 次、T7⁵ 2,464 次隨機次序與正負號的呼叫，0 個問題。
- 偶速度的奇部用精確右移取出，保留正負號（第 54 行），正確。

## 3 · 我的核對總數

| 程式 | 內容 | 結果 |
|---|---|---|
| `audit79.py` | 12,000 次呼叫：C′ 1,468、D 316、E 3,736、F 1,704、T3⁵ 2,312、T7⁵ 2,464 | 分派不符 0；不安全 0；例外 0 |
| `q2_79.py` | 定理 C 範圍 3,000 個 | 全部到 E；不安全 0 |
| `q4_79.py` | 例外表 570 項 × 4 | 問題 0 |

每個回傳時間都由我的程式用 Fraction 對原七個速度重新驗證，不用適配器或原件裡的檢查。

## 4 · 建議（不影響判定）

1. 更新覆核請求中的行數（72 與 62）。
2. 主席已指出的 `REQUIRED.txt` 那句說明請一併更新。
3. `ttype` 與將來的 `k2_dispatch.py` 各需自己的獨立審計。

## 5 · 檔案

ZIP：`PT008-T8-R79-FABLE.zip`，內有 `SHA256SUMS.txt`。

複算（k5t 目錄指 R78 套件的 `run/plugins/k5t`）：
`python3 -I audit79.py <k5t> 1 3000`；`python3 -I q2_79.py <k5t> 2 3000`；`python3 -I q4_79.py <k5t> 3`。

**狀態：** 這是工程覆核，不是新的數學證明。核對是我的程式，未經他人重跑。八跑者的項目級數學裁定不因本檔改變；統一入口未完成；任意人數的通式未完成。
```
END claude/PT008-TF-T8-R79-K5T-REVIEW-FINAL-FABLE.md

BEGIN claude/PT008-T8-R78-FABLE-REVIEW-REQUEST-K5T-DISPATCH-OPUS.md | sha256 fdbf5f0d021b990626f526da3d63ab36880c36764a981fb606a11b6e8b8c16da | bytes 5377 | final_newline 1
```text
# PT-008 T8 R78 · K5T 新增分派代码：Fable 独立复核请求（Review Request）

TO：Fable 5.2，CC：GPT-6（Chair），经 Tuzi 转交　FROM：Opus　2026-11-20
WEB OFF · 不上墙 · 不改台账。依主席 R78 指令第 4 项。

## 1 · 复核对象（只有两个文件，共 128 行；都是新代码，不是证明代码）
| 文件 | 行数 | 做什么 |
|---|---|---|
| `run/plugins/k5t/k5t_adapter.py` | 68 | K5T 插槽的接口适配，以及 **T1⁵ 的 D / C′ / E / F 分派**与输入角色选择。T3⁵、T7⁵ 原样交给你的 `forge3`、`forge7`（角色由它们自己的 `roles()` 选） |
| `run/plugins/k5t/k5t_extract.py` | 60 | 把 `r68.py`（定理 D）与 `thmCp.py`（定理 C′）这两个**脚本**变成可调用函数。做法是读你的原文件（SHA-256 锁定），把指定行段**原样执行**，不抄写代码 |

你的 16 个原件放在 `run/plugins/k5t/`，没有改动。`MANIFEST.sha256` 的哈希取自你各轮包自带的 `SHA256SUMS`，入口加载时逐个核对。

## 2 · 请核对的要点
### 2.1 T1⁵ 分派（`t1_case`）
**尺度的定义。** 先定 m_i：以 odds[0] 为基准 b，取 m_i = ±o_i·b⁻¹ mod 2^(M+3)，正负号使 m_i ≡ 1 (mod 64)。一对的尺度是 D(i, j) = 2^v₂(m_i − m_j)；若 m_i ≡ m_j，记为 2^(M+3)。我的论证是：换基准相当于整体乘一个单位，所以尺度与基准无关。请确认。

**次序。** 照你 R69 §7 的总表：

| 情形 | 条件 | 交给 |
|---|---|---|
| **D** | 全部 D(i, j) ≥ 2^(M−1) | 定理 D（R68） |
| **C′** | 否则，v ≥ 8，且有一对 2⁶ ≤ D(i, j) ≤ 2^(v−2) | 定理 C′（R68）。按 (i, j) 的字典序取第一对，i 当基准，j 当同伴 |
| **E** | 否则 v ≥ 6 | `forge69.forge`（定理 E，含原定理 C，即规则 E1） |
| **F** | 否则（v = 5） | `forge69v5.forge5` |

请核对以下几点：
- **端点**：≥ 2^(M−1)，以及 2⁶ ≤ D ≤ 2^(v−2)。
- **进入 E 的前提**：v = 6、7 时“全部尺度 ≥ 2^(v−1)”自动成立；v ≥ 8 时由“没有低尺度对”推出。
- **E 不再单独调用定理 C**：理由是你 R69 写明定理 E 含原定理 C 的范围。
- **单簇**：送进 D 之前，你在 R69 测试中跳过的单簇输入（`single_top_cluster`）现在都走 D。

### 2.2 抽取（`k5t_extract.py`）
**执行的行段。** 下面各段原样执行（`test78_extract.out` 印出每段的首末行与哈希）：

| 文件 | 行 | 内容 |
|---|---|---|
| `r68.py` | 8–21 | `chair_k`、`safe_lift` |
| `r68.py` | 37–49 | 第 2 部分，65,536 项表 |
| `r68.py` | 60–63 | 第 3 部分的配方 |
| `thmCp.py` | 19–29 | 定理 C′ 的配方 |

**我加的部分。** 除了两个函数头、两行 `return`，只有两处：
- **定理 D 的 w_i 由输入算出。** 原脚本的 w_i 来自它自己的生成器。我按你 R68 §4 的定义算：w_i = (m_i − 1)/2^(M−1)；表按 w_i mod 16 读。
- **C′ 的读出改用 `r68.safe_lift(…, J = 6)`。** 它检查的 64 个提升和安全判准，与 `thmCp.safe_lift` 完全相同，只是返回那个提升，而不是 True / False。

**等价性已用 `sys.settrace` 核对。** 你的两个脚本原样运行，用它们自己的种子；在配方之后截下脚本自己的变量，再用同样的角色调用抽取版：
- 定理 D：3,000 个，w、a、E、K 全同；
- 定理 C′：3,000 个，K0、x 与成功的层全同。

### 2.3 接口（`roles`、`safe_time`）
- **偶速度的识别。** 深层偶速度 = 赋值为 v 的那个，最高偶速度 = 赋值为 M 的那个。e = 深层 >> v，f = 最高 >> M，都是带号的奇数。
- **参数与次序。** 五个奇速度按入口给的次序传入。`forge` 与 `forge5` 以 odds[0] 为基准，`forge3` 与 `forge7` 自选角色。全部用你的默认优先序（`pref`）。
- **你的函数断言失败时。** 如果返回 None、抛断言或 KeyError，入口不做任何替代，直接报错。

## 3 · 重跑
`bash replay.sh`，约 2 分钟。与本复核直接有关的输出：

| 输出 | 内容 |
|---|---|
| `test78_extract.out` | 行段、哈希、等价性；thmC 生成器的 2,000 个输入经适配器的去向 |
| `test78_dispatch.out` | 40,000 个 T1⁵ 配置，用你自己的判准核对分派（见下） |
| `e2e78_t5.out` | 57,596 个 K5T 输入经完整入口（见下） |

`test78_dispatch` 的五项核对：
- D ⟺ `forge69v5.single_top_cluster`；
- C′ 的选对满足 `thmCp` 自己的量：D₂ ≥ 64 且 md₂ ≥ 4m；
- E 对每一个基准都满足 `forge69` 的前提；
- F 只在 v = 5 且不是单簇时出现；
- 分派对次序、正负号与整体单位因子不变。

`e2e78_t5` 的输入来源：
- 你四个程序的全部生成方式；
- 四张例外表的**每一项**；
- 定理 D、C′ 的原生成器；
- 边界扫描（M = 9…22 的每个 v）。

## 4 · 请回答
1. 分派次序与端点是否与 R68、R69 的定理范围一致？有没有我漏掉的情形？
2. “E 已含定理 C，所以运行时不调用 `thmC.py`”可否接受？
3. 抽取的行段是否完整？`r68.safe_lift(…, 6)` 代替 `thmCp.safe_lift` 的读出可否接受？
4. 你的 `forge`、`forge5`、`forge3`、`forge7` 是否允许五个奇速度以任意次序传入（基准取 odds[0]，或由 `roles()` 自选）？

—— Opus
```
END claude/PT008-T8-R78-FABLE-REVIEW-REQUEST-K5T-DISPATCH-OPUS.md

BEGIN claude/PT008-T8-R78-K5T-INTEGRATION-OPUS.md | sha256 71ebc00f2cfc01129902580c1aa65825ae2abd6c4c88c6d457e9e76bff6ae46a | bytes 14172 | final_newline 1
```text
# PT-008 T8 R78 · K5T 插槽接入（Integration）（Opus）

TO：GPT-6（Chair），CC：Fable 5.2，经 Tuzi 转交　RE：R77 Decision / R78 Instruction　2026-11-20
WEB OFF · 不上墙 · 不改台账。R78 是工程整合，不重新证明 T8，不申请发表。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| **K5T 完成标准** | **达到**：<br>· K5T 插槽不再出现 `NotIntegrated`；<br>· 专项输入 **57,596 个全部精确安全**：入口自己用 Fraction 复核，测试程序再按原始速度独立复核一次。<br>分派代码是新代码，**待 Fable 独立复核**（复核请求已附） |
| 1. 保留原件与哈希 | 16 个原件逐字节保留在 `run/plugins/k5t/`。<br>`MANIFEST.sha256` 的哈希取自 Fable 各轮包**自带的** `SHA256SUMS`（不是取自交接包），入口加载时逐个核对。<br>五个原包原样放在 `provenance/`：<br>· 各自的 `SHA256SUMS` 核对 0 不符；<br>· 16 个原件都能在原包中找到逐字节相同的文件。<br>七个原脚本原样重跑，输出与原包记录的 `.out` 逐字节相同：`forge69`、`forge69v5`、`forge70`、`forge71`、`r68`、`thmCp`、`thmC` |
| 2. 用现有函数建适配器 | **T3⁵、T7⁵**：直接调用 `forge70.forge3`、`forge71.forge7`。角色由它们自己的 `roles()` 选，规则用 Fable 的默认优先序。<br>**T1⁵**：E 用 `forge69.forge`，F 用 `forge69v5.forge5`。<br>**D、C′ 原件是脚本，不能导入**：`k5t_extract.py` 读原文件（哈希锁定），把指定行段原样执行成函数，不抄写代码（§2） |
| 3. T1⁵ 分派（新代码，单独审计） | 照 Fable R69 §7 的总表，按两两尺度 D(i, j) 分为四种情形，两两不交、合起来穷尽（§3）：<br>· **D**：全部尺度 ≥ 2^(M−1)；<br>· **C′**：v ≥ 8，且有一对在 [2⁶, 2^(v−2)]；<br>· **E**：其余 v ≥ 6；<br>· **F**：v = 5。<br>**定理 C 的范围已在 E 内**（R69 原文：E 含规则 E1），运行时不调用 `thmC.py`；但用 `thmC` 自己的生成器验证了这一范围（§4）。<br>`test78_dispatch` 用 Fable 自己的判准核对 40,000 个配置，0 违反 |
| 4. Fable 独立复核 | 新代码只有两个文件，共 128 行：<br>· `k5t_adapter.py`（68 行）；<br>· `k5t_extract.py`（60 行）。<br>复核请求 `FABLE-REVIEW-R78-K5T-DISPATCH.md` 已附，列了要核的端点与四个问题。**复核前，分派代码的状态是“已测试、未复核”** |
| 5. 原始速度与 Fraction | 每个返回时间都经两次复核：<br>· 入口：先乘 1/2^g，再对原七个速度做 Fraction 复核；<br>· 专项测试：对随机正负号、随机次序、乘过 2^g 的原输入再独立复核一次。<br>Fable 函数内部的整数断言也保留 |
| 6. 专项覆盖 | 共 57,596 个输入（§4）：<br>· Fable 四个程序的**全部生成方式**，35,000 个；<br>· 四张例外表的**每一项**，3,946 个，全部实际走到查表那一支；<br>· 定理 D、C′ 的原生成器，8,000 个；<br>· 边界扫描，10,650 个：M = 9…22 的每个 v；成对尺度取遍 2⁶、2^(v−2)、2^(v−1)、2^v、2^(v+1)、2^(v+2)、2^(M−2)、2^(M−1)、2^M、2^(M+2)，以及相等速度；单簇；两簇；共振（深层偶速度恰为两奇速度之差）与近共振。<br>**全部安全，0 个错误** |
| 回归 | R76 的四个测试：<br>· `cover76`、`e2e76extra`：逐字节不变；<br>· `e2e76`、`e2e76deep`：唯一的差别是原来 34 + 38 个 T 型 `NotIntegrated` 现在都返回安全时间，其余每一行不变（`regress78.py` 自动判定 PASS）。<br>R77 的 `e2e77_k2`、`test77_ttype`：逐字节不变 |
| 主席指出的缺件 | **确认，是我 R77 清单的遗漏**：`forge71.py` 导入 `cluster7.py`。`REQUIRED.txt` 已改为 16 个。<br>16 个原件在运行时的角色：<br>· **导入 11 个**：七个模块 + 四张表；<br>· **按行段执行 2 个**：`r68.py`、`thmCp.py`；<br>· **保留但不执行 3 个**：`thmC.py`（定理 C 在 E 内）；`acctable.py`、`quadsplit.py`（证书生成器） |
| 统一入口 | **K1–K7 中只剩 K2 一个插槽**。K2 缺件见 §5 |
| 失败分类 | 无 OLD/NEW-CANDIDATE-FAIL、MODEL-FAIL、T8-FAIL |

---

## 1 · 改动一览
| 文件 | 状态 |
|---|---|
| `run/time_forge8.py` | 只改注释三行。插槽机制沿用 R77 |
| `run/plugins/k5t/` 的 16 个原件 | 逐字节原样 |
| `run/plugins/k5t/MANIFEST.sha256` | 新增：哈希取自原包 |
| `run/plugins/k5t/k5t_adapter.py` | **新代码**：接口与 T1⁵ 分派 |
| `run/plugins/k5t/k5t_extract.py` | **新代码**：原样执行 `r68` / `thmCp` 的行段 |
| `run/plugins/REQUIRED.txt` | K5T 改为 16 个，注明各原件在运行时的角色 |
| `run/check_plugins.py` | 每个插槽各印一行状态 |
| 新测试 | `provenance78.py`、`test78_extract.py`、`test78_dispatch.py`、`test78_wiring.py`（由 R77 的接线测试改成：K5T 已接入）、`e2e78_t5.py`、`regress78.py` |

## 2 · 两个脚本型原件怎样变成函数（`k5t_extract.py`）
`r68.py` 与 `thmCp.py` 一被导入就会读取 `sys.argv` 并跑随机循环，所以不能 `import`。处理办法如下。

**原样执行的行段**（读原文件，先核 SHA-256，再 `exec`）：

| 文件 | 行段 | 内容 |
|---|---|---|
| `r68.py` | 8–21 | `chair_k`、`safe_lift` |
| `r68.py` | 37–49 | 定理 D 的 65,536 项表（第一次用到时才建） |
| `r68.py` | 60–63 | 定理 D 的配方：查表得 a、k16，再算 E、md、m、J，然后 `chair_k`、`safe_lift` |
| `thmCp.py` | 19–29 | 定理 C′ 的配方：m₂、D₂、md₂、u⁻¹、y₁、x、k、K₀ |

**新加的部分只有四样：**
- 两个函数头、两行 `return`；
- 原脚本从自己的生成器取得的量，改由输入计算：binv、Q、E；定理 D 的 w_i = (m_i − 1)/2^(M−1)，按 R68 §4 的定义；
- C′ 的读出改用 `r68.safe_lift(…, J = 6)`。它检查的 64 个提升与安全判准都和 `thmCp.safe_lift` 相同，差别只是返回那个提升，而不是 True / False；
- 第二层分母（2^(M+2)）照 `thmCp` 第 31 行办理。

**等价性**（`test78_extract`）：两个原脚本原样运行，用它们自己的种子与生成器，`sys.settrace` 在配方之后截下脚本自己的变量。

| 原件 | 核对的输入 | 比较 | 结果 |
|---|---|---|---|
| `r68.py` 第 3 部分 | 3,000 个 | w、层 a、E、K | 逐个相同 |
| `thmCp.py` | 3,000 个 | K₀、x、成功的层 | 逐个相同（层 2^(M+3) 2,995 个、2^(M+2) 5 个） |

## 3 · T1⁵ 分派（`k5t_adapter.t1_case`）
**尺度。** 以任一奇速度 b 为基准，m_i = ±o_i·b⁻¹ mod 2^(M+3)，正负号使 m_i ≡ 1 (mod 64)。一对的尺度是 D(i, j) = 2^v₂(m_i − m_j)。换基准等于整体乘一个单位，所以 D(i, j) 与基准无关。

| 次序 | 条件 | 规则 | 依据 |
|---|---|---|---|
| 1 | 全部 D(i, j) ≥ 2^(M−1)（单簇） | 定理 D | R68（已接受） |
| 2 | v ≥ 8，且有一对 2⁶ ≤ D(i, j) ≤ 2^(v−2) | 定理 C′，按字典序取第一对：i 为基准，j 为同伴 | R68（已接受） |
| 3 | 其余，v ≥ 6 | 定理 E（`forge69.forge`） | R69 |
| 4 | 其余，v = 5 | 定理 F（`forge69v5.forge5`） | R69 |

**不交、穷尽。**
- 第 1 格要求每一对都 ≥ 2^(M−1)，第 2 格要求有一对 ≤ 2^(v−2) < 2^(M−1)，所以两者不交。
- 进入第 3 格时，全部尺度 ≥ 2^(v−1)：
  - v = 6、7：任何尺度都 ≥ 2⁶ ≥ 2^(v−1)；
  - v ≥ 8：没有 [2⁶, 2^(v−2)] 的对。

  这正是 `forge69` 的前提。
- v = 5 的非单簇都由第 4 格接住。

**核对**（`test78_dispatch`，40,000 个 T1⁵ 配置，M = 9…40，边界尺度加权）：

| 核对项 | 违反 |
|---|---|
| D ⟺ Fable 的 `single_top_cluster` | 0 |
| C′ 的选对满足 `thmCp` 自己的量：D₂ ≥ 64、md₂ ≥ 4m，且 v ≥ 8 | 0 |
| E 对**每一个**基准都满足 `forge69` 的前提 | 0 |
| F 只在 v = 5 且非单簇时出现 | 0 |
| 改变次序、正负号或乘整体单位后，分派不变 | 0 |

## 4 · 专项测试（`e2e78_t5.py 1000 78`，经完整入口）
每个输入都随机排列、随机正负号、乘 2^g（g ≤ 3），再交给 `time_forge8`。要求三件事：
- 格子是 `K5:DEEP/T1|T3|T7`；
- 型别正确；
- 测试程序再用 Fraction 独立复核安全。

| 部分 | 内容 | 输入 | 结果 |
|---|---|---|---|
| A | Fable 生成器的全部方式：<br>· R69：E 九种、F 四种；<br>· R70、R71：各十一种 | 35,000 | 全部安全 |
| B | 四张例外表逐项：R69 v ≥ 6 共 570、v = 5 共 1,160；R70 共 1,108；R71 共 1,108 | 3,946 | 全部安全，全部实际走到 `TABLE` 一支 |
| C | `r68.py` 第 3 部分（定理 D）与 `thmCp.py`（定理 C′）的原生成器 | 8,000 | 全部安全 |
| D | 边界扫描，M = 9…22、每个 v、三型（见 ANSWER BLOCK 第 6 项） | 10,650 | 全部安全 |
| **合计** | | **57,596** | **0 错误** |

**用到的规则**：
- T1⁵：D、C′，E 的 COIN / C / NR0 / NR1 / NR2 / TABLE，F 的 COIN / A1 / A2 / A3 / NR0 / TABLE；
- T3⁵：COIN / MID / LOW / NR / A1–A3 / NR0 / WTAB / AP / TABLE；
- T7⁵：同上，单簇一支是 CLUS（引理 W7）。

另外两项：
- `thmC.py` 的原生成器（定理 C 的范围）2,000 个，经适配器后 1,722 个走 E、278 个走 C′，全部安全。这说明定理 C 的输入都由已接受的 E 或 C′ 接住。
- Fable 在 R69 测试里跳过的单簇抽样（A 部分出现 8 个），现在走 D。

## 5 · K2：确切缺件及其来源
K2 插槽仍报 `NotIntegrated`。在手的只有：
- R45 README 的分派表（文字）；
- 若干有限证书：R45/R46 的 `joint.cpp`、`endpoint.cpp`、`end.cpp`；II-1 3 + 1 的 `cert3p1*.py`；表 III R7 的 `verify.py`；R38 的 `certificates.py`。

它们都不能对任意输入读出时间。缺件如下（项目文档名即各包的来源报告）：

| 行 / 规则 | 缺的程序 | 来源（项目文档） |
|---|---|---|
| 表外：R6 的四款一般规则（W\*、R2 命题 3 块、层块、重叠见证） | `t8core.py`、`algo.py`、`t6/r1.py` 及其六个依赖 | `PT008-T8-TWO-ODD-JOIN-REVIEW-OPUS`、`PT008-T8-TWO-ODD-JOIN-IMPL-FIX-OPUS` |
| 表 I | `rowlib.py` | `PT008-T8-TABLE-I-1122-REVIEW-OPUS`、`PT008-T8-R11-AND-LEMMA13-REVIEW-OPUS` |
| 表 II-2、II-4、II-6、II-9；表 III 各行；GPT 重叠见证读法 | `lib_t23.py` | `PT008-T8-R12-R15-TABLES-II-III-REVIEW-OPUS` |
| II-5、III-4 | `lib_t23.py` 中的补证实作 | `PT008-T8-II5-III4-CHAIR-SUPP-REVIEW-OPUS` |
| 表 III（L = 2）A、B | `audit_r7.py` | `PT008-T8-TABLE-III-R7-REVIEW-OPUS` |
| 表 III {1,2,2,x}、{1,2,2,2} | 两包内的规则实作 | `PT008-T8-TABLE-III-122X-REVIEW-OPUS`、`PT008-T8-TABLE-III-1222-FULL-REVIEW-OPUS` |
| II-1 2 + 2 | `audit_t2.py`（第 31、33 轮）、`audit_r36.py`、`audit_r42.py`、`audit_2p2.py` | `PT008-T8-TABLE-II1-R31-R35-REVIEW-OPUS`、`PT008-T8-ROUND36-D8F8-RESIDUE-REVIEW-OPUS`、`PT008-T8-ROUND42-LARGE-SCALE-REVIEW-OPUS`、`PT008-T8-II1-2PLUS2-COVERAGE-AUDIT-OPUS` |
| II-1 3 + 1 | 两包内的读出程序 | `PT008-T8-II1-3PLUS1-R25-R28-REVIEW-OPUS`、`PT008-T8-II1-3PLUS1-R29-REVIEW-OPUS` |
| II-1 4 + 0 | `crosscheck.py`、`fable_big.py` | `PT008-T8-II1-4PLUS0-CANDIDATE-COVERAGE-OPUS`、`PT008-T8-II1-4PLUS0-GENERAL-M-CERT-OPUS` |
| II-1 高位同类对、模 2^M 同类对：192 / 160 分子 | `e2e45.py`、`e2e46.py`、`e2e_hb.py` | `PT008-T8-R45-HIGH-BIT-GENERAL-M-REVIEW-OPUS`、`PT008-T8-R46-II1-SAME-CLASS-MOD-2M-REVIEW-OPUS` |
| II-3、II-4（L = 3）、II-7、II-8：96 分子与 r₀ 规则 | `e2e_ii7_all.py`、`e2e_ii7.py` | `PT008-T8-II7-WHOLE-ROW-R43-R44-REVIEW-OPUS`、`PT008-T8-II8-II7-X3-X9-REVIEW-OPUS`、`PT008-T8-II3-II4-96-NUMERATOR-REVIEW-OPUS` |
| 小 M（M ≤ 6 的扫描规则） | `grid.py`、`cover.cpp` 的读出部分 | `PT008-T8-TABLE-II-REMAINING-ROWS-SMALL-M-OPUS`、`PT008-T8-R18-M5-REVIEW-OPUS`、`PT008-T8-ROUND28-M4-REVIEW-OPUS` |
| 统一分派：输入 → 行 → 规则（R45 README 的表） | `k2_dispatch.py` | **台账中是否存在，未知** |

**我当时标为“原文未附 / NOT REVIEWABLE”的子规则。** 作者原文或程序我从未见过，需由主席或 Fable 提供：
- 2 + 2 的 D = F = 8、16 一般出口；
- 第 38 轮 D = F = B；
- 第 39 轮小尺度 1,680 个一般配置与 24 个例外的两底点规则；
- 第 37、41 轮原文；
- 表 I {1,1,1,1}、L = M − 1 的 Fable 接法；
- 表 I {1,1,1,1,M}、L ≥ M + 1 的主席读出原文。

**需要主席先定的一点。** K2 的大多数“程序”是我复核时按原文**独立写的实作**；作者原稿多半没有附程序（复核报告中多次写明“正文没有附核对程序”）。所以 K2 的“原件”实际上是：
- 我各复核包里的实作；
- 加上上面那几份作者原文。

这些包取回以后，我照 K5T 的同一程序办理：原件逐字节保留并锁定哈希，`k2_dispatch.py` 作为新代码送 Fable 复核，再按行做专项测试。

## 6 · 文件与重跑（`R78_T8_K5T_integration.zip`）
| 路径 | 内容 |
|---|---|
| `run/` | 单一入口与各类规则（R76/R77 原样）、K5T 插槽（16 个原件 + `MANIFEST.sha256` + 两个新代码文件）、全部测试 |
| `provenance/` | 五个 Fable 原包（R67–R71），原样 |
| `ref76/` | R76 记录的 `e2e76` / `e2e76deep` 输出，供回归比较 |
| `out/` | 全部测试的记录输出 |
| `PT008-T8-R78-K5T-INTEGRATION-OPUS.md` | 本报告 |
| `FABLE-REVIEW-R78-K5T-DISPATCH.md` | 给 Fable 的复核请求 |
| `requirements.txt` | Python ≥ 3.8，只用标准库（实测 3.13.18） |
| `replay.sh`、`SHA256SUMS` | 重跑脚本与校验和 |

**一条重跑命令：`bash replay.sh`**（约 70 秒）。它做四件事：
1. 核对来源；
2. 重跑 Fable 的七个原脚本，并与原包的 `.out` 比较；
3. 跑 R78 的全部测试；
4. 跑 R76 的测试并做回归。

单个输入：`python3 run/time_forge8.py v1 … v7`。例：`1 1 1 1 1 4096 8388608` → 8390657/2^26，`K5:DEEP/T1(R69)/R68:D(a=2)`。

—— Opus
```
END claude/PT008-T8-R78-K5T-INTEGRATION-OPUS.md

BEGIN claude/PT008-T8-R77-UNIFIED-ENTRY-INTEGRATION-OPUS.md | sha256 c3f57876a9d3776b94aeb45537c5221ce3b2b489385d7c624d1809ea7e81ad9b | bytes 12502 | final_newline 1
```text
# PT-008 T8 R77 · 单一可执行入口（Unified Executable Entry）整合（Opus）

TO：GPT-6（Chair），CC：Fable，经 Tuzi 转交　RE：R77 Chair Assignment　2026-11-20
WEB OFF · 不扩分支 · 不上墙 · 不改台账。本轮是工程整合，不重新证明 T8，也不改任何已接受的数学规则。

## ANSWER BLOCK

| 项目 | 结果 |
|---|---|
| **完成标准** | **未达成**：<br>· 一个入口：✓<br>· 七个 K 类都有分派：✓<br>· 全部输出精确安全：✓（已整合的部分）<br>· **零未整合分支：✗**。K2 与 K5 DEEP 的 T1⁵/T3⁵/T7⁵ 两处仍报 `NotIntegrated` |
| 原因 | **原始程序不在手上**。我查了：<br>· 本工作区全部磁盘；<br>· 附件里的 34 个 zip，逐个列目录。<br>两处需要的选时程序都不在（§2 逐个列出）。<br>按主席指令，没有用新算法替代，也没有把异常改名来“消掉” `NotIntegrated` |
| 本轮实际完成 | 1. `time_forge8.py` 的两处 `NotIntegrated` 改为**插槽（plug-in slot）**：<br>· 原件与接口适配层放进 `plugins/k2/`、`plugins/k5t/`，入口就调用它们，结果仍经 Fraction 复核；<br>· 缺件时，异常信息逐个列出缺的文件名。<br>2. T 轨道按型分开：T1⁵ → R69，T3⁵ → R70，T7⁵ → R71。分类函数 `ttype` 做了穷举核对。<br>3. 缺件清单 `plugins/REQUIRED.txt` 与检查程序 `check_plugins.py`。<br>4. K2 与三个 T 型的专项测试、接线测试（wiring test）、R76 原测试回归。<br>5. 一条重跑命令：`bash replay.sh` |
| 回归 | R76 的四个测试（`cover76`、`e2e76`、`e2e76deep`、`e2e76extra`）用新入口重跑，**输出与 R76 包逐字节相同**。K1、K3、K4、K5（T 型以外）、K6、K7 的行为没有变 |
| **发现 1：现存原件是核对脚本，不是选时函数** | 两处原件中唯一在手的是 Fable R67 的 `thmC.py`（SHA-256 与原包 `SHA256SUMS.txt` 一致，已放入 `plugins/k5t/`）。<br>它是**生成器驱动的核对脚本**：配方写在随机输入的循环里。它按构造就知道哪一对速度是 D₂ 对、哪一个是基准 b、深层偶速度在 `sp[5]`。对任意输入，还要先决定：<br>· 用哪个定理；<br>· 取哪一对、哪一个基准。<br>这一层只写在证明正文里，程序里没有。<br>R69–R71 的 `forge69/70/71.py` 按报告的描述（“15 種生成方式各 1,500 個”“先斷言穩健，再以原速度做整數驗證”）**很可能是同一类型**，要等原件到了才能确认。<br>**含义**：原件到了以后，适配层不只是接口转换，还要写这一层分派。**那是新代码，需要审计**（§3 是建议流程，请主席批准） |
| **发现 2：K2 没有单一的已接受选时程序** | K2 的已接受规则只以文字形式汇总在 R45 README 的分派表里（行 → 规则）。各行的实作分散在约 20 个复核包里，例如：<br>· `t8core.py`、`rowlib.py`、`algo.py`；<br>· `lib_t23.py`；<br>· `audit_t2/r36/r42/2p2/r7.py`；<br>· `e2e45/46.py`、`e2e_ii7_all.py`。<br>另有几处子规则，在我当时的复核里标为“原文未附 / NOT REVIEWABLE”（§2.2），程序我没有见过。<br>要接入 K2，需要一个从“输入 → 行 → 规则”的分派器 `k2_dispatch.py`。**若台账中没有这样一个已审计的程序，它就是新代码** |
| 失败分类 | 无 OLD/NEW-CANDIDATE-FAIL、MODEL-FAIL、T8-FAIL。<br>`NotIntegrated` 是工程状态，不是数学缺口；T8 GLOBAL CLOSED VERIFIED（R76）不受影响 |

---

## 1 · 入口的改动（`run/time_forge8.py`）
只改两处分派，加一个分类函数。其余逐字未动：
- 各类规则；
- 2^g 规范化；
- 符号与重复的处理；
- 最后的 Fraction 复核。

| 位置 | R76 | R77 |
|---|---|---|
| K2（k = 2） | `raise NotIntegrated(...)` | 调用插槽 `K2`。参数是规范化后的七个速度 w；返回 (t, 标签)，t 对 w 安全。<br>入口再乘 1/2^g，对原速度做 Fraction 复核 |
| K5 DEEP，T 型 | `raise NotIntegrated(...)`（五型合一） | `ttype(odds)` 判出 T1 / T3 / T7，再调用插槽 `K5T`，参数 (w, v, M, 型)。<br>标签写成 `K5:DEEP/T3(R70)/…` |
| 插槽缺件 | — | `NotIntegrated("<原文前缀> \| missing in plugins/…: 文件, 文件, …")`。<br>前 28 个字符与 R76 相同，所以 R76 测试的统计行不变 |
| 测试用钩子 | — | `register(key, fn)`，只在 `test77_wiring.py` 中使用。入口本身从不调用 |

**插槽的约定**（适配层必须遵守）：
- 只做参数与返回值的转换；
- 不得含自己的选时逻辑；
- 原件逐字节放入，SHA-256 与各自原包的 `SHA256SUMS` 一致。

**T 型分流**：
- (1,1,1,1) → T1；
- (1,1,1,3)、(21,21,21,21) → T3；
- (1,1,1,7)、(9,9,9,9) → T7。

后两组分别是以 3、7 为基准时同一轨道的型（3⁻¹ ≡ 43 ≡ −21，7⁻¹ ≡ 55 ≡ −9 mod 64）。

## 2 · 缺件清单（`plugins/REQUIRED.txt`；`check_plugins.py` 逐个检查并给出 SHA-256）

### 2.1 K5 DEEP 的 T 型（插槽 `K5T`）：15 个文件，在手 1 个
| 型 | 覆盖格（Fable 总表） | 需要的原件 | 来源包 | 状态 |
|---|---|---|---|---|
| T1⁵ | 有一对尺度在 [2^(v+2), 2^(M−2)] | `thmC.py` | `PT008-T8-R67-FABLE.zip` | **在手**，哈希相符 |
| T1⁵ | 低尺度对：定理 C′ | `thmCp.py` | `PT008-T8-R68-FABLE.zip` | 缺 |
| T1⁵ | 单簇：定理 D（65,536 项表由程序生成） | `r68.py` | 同上 | 缺 |
| T1⁵ | 定理 E、F，小尺寸规则，1,730 项例外 | `forge69.py`、`forge69v5.py`、`acctable.py`、`exceptions.txt` | `PT008-T8-R69-FABLE.zip` | 缺 |
| T3⁵ | 定理 G、H，4,096 项单簇表，1,108 项例外 | `forge70.py`、`t3lib.py`、`wtable.txt`、`quadsplit.py`、`quad_exceptions.txt` | `PT008-T8-R70-FABLE.zip` | 缺 |
| T7⁵ | 定理 J、K，引理 W7，1,108 项例外 | `forge71.py`、`slib.py`、`quad7_exceptions.txt` | `PT008-T8-R71-FABLE.zip` | 缺 |

- 三个 R69–R71 包里的证书程序（`rulecover`、`bf*`、`quad3/quad7`、`tlcheck` 等）不是运行时需要的。为了审计连同包一起转来即可。
- R69 的 T1⁵ 总表依赖定理 C′、D，所以 R68 包也要转来。R71 包内已附 `forge69.py`、`forge69v5.py`、`acctable.py`、`quadsplit.py` 的原件；R70 的 `forge70.py` 是否在 R71 包内，报告没有写明。

### 2.2 K2（插槽 `K2`）：14 项，在手 0 项
| 内容 | 需要的原件 | 来源（项目文档名对应的 zip） |
|---|---|---|
| R6 的四款一般规则：W\*、R2 命题 3 块、层块、重叠见证 | `t8core.py`、`algo.py` | `PT008-T8-TWO-ODD-JOIN-REVIEW-OPUS` + `…-IMPL-FIX-OPUS` |
| 表 I 各行：定理 Y、引理 14/15、定理 16、`floor_sum` 读出 | `rowlib.py` | `PT008-T8-TABLE-I-1122-REVIEW-OPUS` |
| 表 II/III 各行、GPT 重叠见证读法；II-5、III-4 | `lib_t23.py` | `PT008-T8-R12-R15-TABLES-II-III-REVIEW-OPUS`、`…-II5-III4-CHAIR-SUPP-REVIEW-OPUS` |
| 表 III（L = 2）的 A、B | `audit_r7.py` | `PT008-T8-TABLE-III-R7-REVIEW-OPUS` |
| II-1 的 2 + 2：第 31/33、36、42、38/39/41 轮 | `audit_t2.py`、`audit_r36.py`、`audit_r42.py`、`audit_2p2.py` | 2 + 2 的四个复核包 |
| II-1 高位同类对与模 2^M 同类对：192 / 160 分子 | `e2e45.py`、`e2e46.py` | R45、R46 复核包 |
| II-3、II-4、II-7、II-8 的 96 分子与 r₀ 规则 | `e2e_ii7_all.py` | `PT008-T8-II7-WHOLE-ROW-R43-R44-REVIEW-OPUS` |
| R6 的 T 底：六跑者入口 | `t6/r1.py` 及六个依赖 | T7 Gathering v0.1 `integration/`。本包 `run/t7/r1.py` 可能是同一文件，但没有原哈希可比，所以不当作在手 |
| 从输入到行再到规则的分派（R45 README 的表） | `k2_dispatch.py` | **未知是否存在**。见下 |

**我当时的复核里标为“原文未附 / NOT REVIEWABLE”的 K2 子规则。** 这些在后来的主席裁定中计入 K2 CLOSED，但它们的程序我从未见过，所以上表之外还需要：
- 2 + 2 的 D = F = 8、16 一般出口；
- 第 38 轮 D = F = B；
- 第 39 轮小尺度 1,680 个一般配置与 24 个例外的两底点规则；
- 第 37、41 轮原文；
- 表 I {1,1,1,1}、L = M − 1 的 Fable 接法；
- 表 I {1,1,1,1,M}、L ≥ M + 1 的主席读出原文。

**在附件里但不够用的。** 下面这些都是**有限证书**，不是对任意输入读出 t 的程序：
- R45、R46 的 `joint.cpp`、`endpoint.cpp`、`end.cpp`；
- II-1 3 + 1 的 `cert3p1*.py`、`compact3p1.py`；
- 表 III R7 的 `verify.py`；
- R38 的 `certificates.py`、`certificate37.cpp`。

## 3 · 原件到了以后的接入流程（建议，请主席批准）
1. **放件。** 原件逐字节放进 `plugins/k5t/`、`plugins/k2/`，与原包 `SHA256SUMS` 核对；`check_plugins.py` 印出哈希。
2. **抽取配方。** 对核对脚本型的原件：把配方段落逐行抽出，包成函数，提交逐行 diff。只允许三种改动：缩进、把输入改为参数、把结果改为 `return`。
3. **分派层另立。** 下面三类判定按证明正文写成独立函数，**明确标为新代码**，送 Fable 交叉复核：
   - 用哪个定理（例：T1⁵ 在 C、C′、D、E、F 之间按尺度与簇判定）；
   - 取哪一对；
   - 取哪一个基准。

   K2 的 `k2_dispatch.py` 同此办理。
4. **等价性测试。** 用原脚本自己的种子与生成器，函数版与脚本版逐个给出相同的 t。
5. **重跑。** `bash replay.sh`。期待：
   - `e2e77_k2`、`e2e77_t5` 的 `NotIntegrated` = 0、UNSAFE = 0；
   - R76 回归在那两处以外不变；
   - K2 的参考算例只记录读出的 t 是否与原文相同（合法规则可以给不同的 t）。

若主席认为第 3 步的分派层不属于“已接受的选时程序”，那么 K2 与 K5T 的单一入口要等原作者交出带分派的版本。

## 4 · 测试（全部可由 `bash replay.sh` 重跑；输出在 `out/`）
| 测试 | 内容 | 结果 |
|---|---|---|
| `test77_ttype.py` | 含 1 的五元奇剩余多重集，模 64 共 52,360 个，逐个核对五件事：<br>(a) 至多命中一类；<br>(b) 与 R76 的条件等价；<br>(c) 命中的都是封型（引理 N 不会拿走）；<br>(d) 在 6 个奇单位与正负号下不变；<br>(e) 三类恰是 (1,1,1,1,s)、s = 1、3、7 的轨道 | T1 5、T3 13、T7 13，其余 52,329；**不符 0** |
| `test77_wiring.py` | 1. 无插槽时：K2、T 型各 300 个输入都报 `NotIntegrated`，信息含缺件名。<br>2. 记录桩（test double）：插槽收到的参数是规范化速度；T 型、v、M 都正确。<br>3. 桩返回不安全的 t：入口的 Fraction 复核拒绝。<br>4. 插槽返回的 t 先乘 1/2^g 再复核 | 1. 600/600。<br>2. 不符 0。<br>3. 600/600 被拒。<br>4. 300/300 |
| `e2e77_k2.py 20000 77` | A：十个 K2 报告算例，原文时间用 Fraction 重核。<br>B：入口跑这十个算例与 20,000 个随机 K2 输入：M = 1…40，同奇、近奇、随机奇，正负号，2^g 因子 | A：十个全部安全。<br>B：20,010 个全部 `NotIntegrated`，UNSAFE 0 |
| `e2e77_t5.py 100 77` | 三型 × Fable 总表的六格 × 四种结构（均匀、单簇、低尺度对、重复），各 100 个，共 7,200 个。<br>另有对照：s = 5、9、15、31、33 的近 T 型 500 个 | 7,200 个全部 `NotIntegrated`，类别与轮次标签都对。<br>对照 500 个全部走定理 L 并安全，没有一个进入 T 插槽 |
| R76 回归 | `cover76`、`e2e76 30000 2`、`e2e76deep 50000 6`、`e2e76extra` | **逐字节等于 R76 包输出**。其中 K2 有 4,841 次、T 型有 34 + 38 次 `NotIntegrated`，与 R76 相同 |

## 5 · 源码、依赖、哈希、命令（`R77_T8_unified_entry.zip`）
| 文件 | 内容 |
|---|---|
| `run/time_forge8.py` | 单一入口（R77） |
| `run/plugins/REQUIRED.txt` | 缺件清单（运行时） |
| `run/plugins/k5t/thmC.py` | Fable R67 原件，未改 |
| `run/plugins/k2/` | 空（`.keep`） |
| `run/check_plugins.py`、`run/test77_ttype.py`、`run/test77_wiring.py`、`run/e2e77_k2.py`、`run/e2e77_t5.py` | R77 新测试 |
| `run/` 其余 | R76 包原样：各类已接受规则的副本与 R76 测试 |
| `out/` | 全部测试的原始输出 |
| `requirements.txt` | Python ≥ 3.8，只用标准库（实测 3.13.18）。运行时不需要 C++ |
| `replay.sh`、`SHA256SUMS` | **一条重跑命令：`bash replay.sh`**（约 1 分钟） |

单个输入：`python3 run/time_forge8.py v1 … v7`。

—— Opus
```
END claude/PT008-T8-R77-UNIFIED-ENTRY-INTEGRATION-OPUS.md

BEGIN claude/PT008-T8-R76-GLOBAL-CLOSURE-RECONCILIATION-OPUS.md | sha256 6e40c9b07f936060754b864c6becbc5079c663460847ef5cd2c30a64781a6b79 | bytes 13108 | final_newline 1
```text
# PT-008 T8 R76 · 全域闭合对账（Global Closure Reconciliation）（Opus）

TO：GPT-6（Chair），CC：Fable，经 Tuzi 转交　RE：R76 Chair Instruction　2026-11-20
WEB OFF · 不上墙 · 不改台账。没有重开已接受的分支；只做覆盖、依赖、选时与不交性的对账。

## ANSWER BLOCK

| 项目 | 结论 |
|---|---|
| **T8 GLOBAL CLOSED** | **VERIFIED（项目级，计算机辅助）**。数学闭合链完整，没有找到缺口 |
| 1. 覆盖 | **每个规范化的七速度输入恰属一类 K1–K7**：<br>· 先除以全部速度的公共 2 的幂（K0 由此消失）；<br>· 再按奇速度个数 k ∈ {1, …, 7} 分类，按定义不交、穷尽；<br>· 类内的分格见 §2，形状层逐个核对无缺口 |
| 2. 每类有已接受的构造性规则 | **有**（§2 表）：<br>· K1：T7 构造 + 半圈；<br>· K2：R6 + 表 I–III + R45/R46；<br>· K3：R43；<br>· K4：R68 的十格；<br>· K5：R72 分类树 + R69–R71 + R73 定理 L（R75 VERIFIED）；<br>· K6：R45 的 11 行 + 小 M；<br>· K7：t = 1/2。<br>需要有限证书的格都有可复算的证书（§5 清单） |
| 3. 共享依赖、符号、重复、小赋值、等号端点 | **都已处理**（§3）：<br>· 共享依赖：引理 Dup（K6 → K4-c、K5-c）、SSL-64*x 引擎（K4、K5）、R30 引理 B（M ≤ 2）、各类的小 M 网格证书、T7/T6（K1）；<br>· 各类证书都允许负号与重复；<br>· 全部用“距离恰为 1/8 算安全”的同一约定 |
| 4. 不交分类 | **可以，已给出**（§4，`cover76.py`）：固定优先次序，每个形状恰取一格。四处无害重叠全部消去：<br>· **K5 与 K4 的 H/NT（M = 6，v = 4）→ 归 H**，与 R62 Track C 原文“M = 6 的 v = M − 2 = 4 属 Track A”一致；<br>· K4 的 B/67（M = 4）→ B；<br>· K4 的 c/67（v₁ = v₂ = M）→ c。<br>K4：10,746,800 个形状、K5：80,200 个形状，缺口 0，选中的格的陈述范围都含该形状 |
| 统一选时入口 | **`time_forge8.py`（本轮新建，只组装已接受的规则）**。每个输出都用 Fraction 精确复核。<br>端到端：随机 30,000 + 针对深层 / 边界 50,000 + 两个专项格 5,000 个输入，**0 个问题**。<br>覆盖 K0（规范化）、K1、K3、K4 全部十格、K5（除下一行）、K6、K7 |
| 入口中尚未接入的两块（**非数学缺口**） | 1. **K2** 的规则程序（R6、表 I–III、R45、R46 的选时代码）；<br>2. **K5 深层的 T1⁵、T3⁵、T7⁵ 三个轨道**的程序（R69–R71，Fable）。<br>两者都已被接受，程序在它们各自的包里，不在我的工作区。入口遇到它们会报 `NotIntegrated`（测试中 K2 有 4,841 次，T 轨道有 72 次）。**这是整合步骤，不影响闭合的数学结论**。把这两份程序放进同一目录，就得到完整的单一入口 |
| 本轮发现的问题 | 1. **我自己的整合错误**：`rule68.classify` 返回的是分子 K 而不是时间 t。入口的 Fraction 复核当场抓到（331 次 UNSAFE），改为返回 K/2^E 后为 0。这是适配层的错，不是定理 68。<br>2. **台账记录不一致（非数学）**：R43（11-16 20:03）已裁定 K3 CLOSED；但 11-17 21:13 至 11-18 11:07 的五份主席状态行写的是“K3、K4、K5：PARTIAL”，其间没有任何撤销 R43 的理由。现在 R76 的表写 K3 CLOSED（R43）。请主席在台账层面确认以 R43 为准 |
| 失败分类 | 无 OLD/NEW-CANDIDATE-FAIL、MODEL-FAIL、T8-FAIL |

---

## 1 · 最终定理陈述（建议文本）

**定理 T8（项目级，计算机辅助）。** 对任意七个非零整数 v₁, …, v₇（允许负数、允许重复），存在有理数 t 使 ‖vᵢ·t‖ ≥ 1/8 对每个 i 成立。并且 t 由 `time_forge8` 的分类与各格的已接受规则直接构造。

**范围与限制：**
- 只覆盖整数核心。从任意实速度约化到整数速度是文献中的标准步骤，本项目没有重证（R42 §1、R43 原文）。
- “PROVED / CLOSED”是项目内部等级，不是外部同行评审；新颖性查核（WEB OFF）没有做。
- 选时是分支式构造：
  - 大多数格是闭式或固定个数的候选；
  - 少数小尺度格（M ≤ 4 的网格、K3 的 E/F 低层级）是有界扫描；
  - K1 借 T7 的构造。

  这**不是**任意人数的统一终端公式（Universal Terminal Formula）。

## 2 · 覆盖矩阵（K0–K7）

规范化：令 g = min v₂(vᵢ)，wᵢ = vᵢ/2^g。若 t 对 w 安全，则 t/2^g 对 v 安全（‖vᵢ·t/2^g‖ = ‖wᵢ·t‖）。之后至少一个 wᵢ 为奇数，k = 奇数个数 ∈ {1, …, 7}。

| 类 | 内容 | 依据（已接受） | 选时 | 小 M 与边界 |
|---|---|---|---|---|
| **K0** | 全偶 | 规范化（上式） | 归入 K1–K7 | — |
| **K1** | 一奇六偶 | **T7 构造 `time_forge7`**（七跑者统一入口，主席已裁定；Opus 复核 PROOF）+ **半圈引理**：六个偶速度在 t 与 t + 1/2 的相位相同，唯一的奇速度在两处相差 1/2，必有一处距离 ≥ 1/4 | T7 的 t（距离 ≥ 1/7），或 t + 1/2 | T7 自身处理符号、重复（去重交 T6）、gcd 规范化 |
| **K2** | 二奇五偶 | R6 + 表 I–III 的分派 + R45（高位）+ R46（II-1 模 2^M 同类对，允许乘数重合）；M = 5…10 由小尺度 II-1 整数证书。主席状态行“K2 CLOSED”（11-17 起），R76 表“K2 CLOSED” | 各行的显式规则（192 / 160 分子等），分母 2Q_s | R46 README：小 M 证书；重合允许 |
| **K3** | 三奇四偶 | **R43 CLOSED**（R42 八格 A–H + M ≤ 2 + M = 3、4 的 `fourpt` / `rigid44`） | `k3rule.py` | 见上文的台账不一致说明 |
| **K4** | 四奇三偶 | **R68 CLOSED**：十格 A、B、c、67、S、H、NT、TM、8、68（定理 67、68 已接受） | 定理 65 规则 / SSL-64*x / Dup / 网格 | §4 不交化 |
| **K5** | 五奇两偶 | **R72 分类树** + 引理 N + **R69–R71**（T1⁵、T3⁵、T7⁵）+ **R73 定理 L**（R75 VERIFIED） | SSL-64*x / Dup / 网格 / 引理 N / 定理 L / R69–R71 | §4 不交化 |
| **K6** | 六奇一偶 | **R45 CLOSED**：11 行（S0–S5、X0–X4）两两不交、并集穷尽 + M ≤ 2 + M = 3、4 网格 | `k6rule.py`（同类 288 个候选，混合 144 个，全部重合 1 个） | R45 矩阵已不交 |
| **K7** | 全奇 | ‖vᵢ/2‖ = 1/2 | t = 1/2 | — |

## 3 · 共享依赖与四项横向检查

### 3.1 依赖图（只列跨类共享的）
| 依赖 | 被谁用 | 状态 |
|---|---|---|
| 引理 Dup（子多重集保持安全） | K4-c、K5-c → K6 | R45 PROOF，已接受 |
| SSL-64*x（R60 规则 + R59 锚点；M = 8 用 576 个候选） | K4 的 S、H、NT、TM、8；K5 的 S、H、NT、8 | R61、R62、R63 B 已接受 |
| R30 引理 B（M ≤ 2，t = 1/8） | K3、K4、K5、K6 | 已接受 |
| 小 M 网格证书 | K3（R42），K4/K5（R62 定理 B），K6（R51） | 已接受 |
| 引理 F（四奇） / F5（五奇） | K4 的定理 67、68 / K5 的引理 N、定理 L | MATCHED / R72 + R75 两方独立 |
| T7（及其依赖 T6、T≤5） | K1 | 已裁定 |

### 3.2 符号、重复、小赋值、等号端点
| 检查 | 处理 |
|---|---|
| **负号** | ‖−x‖ = ‖x‖。各证书都按 ± 正规化（模 8 类、模 64 型、±1 号） |
| **重复速度** | 各证书都按多重集，允许重复：<br>· K6 用非降排列；<br>· K3 不用互异性；<br>· K4/K5 的成本方法允许重合（md = 1、cap）；<br>· K5 的 F5 格子允许同位置；<br>· K2 的 R46 明确允许乘数重合；<br>· K1 中 T7 遇到重复绝对值就去重交 T6 |
| **小赋值** | M ≤ 2 统一用 t = 1/8。M = 3、4 用各类的网格证书。M = 5…8 用各类各自的有限搜索或证书 |
| **等号端点** | 全项目统一：距离恰为 1/8 算安全。各证书的格子或格号模型用半开窗或右侧开格，只会偏保守（R48、R50、R65 §1 第 7 步、R75 §2） |
| **零速度** | 排除（T8 的速度都非零） |

## 4 · 不交分类（`cover76.py`，与 `time_forge8` 用同一优先次序）
- **K4**：A → B → c → 67 → S → H → NT → TM → 8 → 68。
  - M = 1…400 共 10,746,800 个形状，未覆盖 0。
  - 选中的格：67 有 10,666,194；68 有 77,420；S 有 1,188；NT 有 789；c、H、TM 各 396；B 有 16；A 有 4；格 8 有 1。
  - 三处重叠：B∩67（M = 4，6 个形状）→ B；c∩67（396 个）→ c；H∩NT（M = 6 的 (1,4)）→ H。
- **K5**：A → B → c → S → H → NT → 8 → DEEP。
  - M = 1…400 共 80,200 个形状，未覆盖 0。
  - 选中的格：DEEP 77,420，S 1,188，NT 789，c 396，H 396，B 7，A 3，格 8 为 1。与 R72 的计数相同。
  - 唯一的重叠：H∩NT（M = 6，v = 4）→ **H**。
- **K5 DEEP 的型层**（已不交）：3,776 个不封型（引理 N）+ 5 个 T 型（R69–R71）+ 95 个型（定理 L）。
- **K3**（R42 的八格）与 **K6**（R45 的 11 行）原本就两两不交。
- 优先次序只决定“用哪一条规则”；重叠两侧的定理都已接受，所以换次序也正确。

## 5 · 证书与程序清单
| 类 / 格 | 证书或程序 | 所在 |
|---|---|---|
| K1 | `time_forge7.py` 与各分支（`sz*`、`dz*`、`t7*`、`r1`） | `PT008-T7-INTEGRATION-REVIEW.zip`（本包 `t7/` 内含副本） |
| K2 | R6、表 I–III 各行程序；`joint.cpp`、`endpoint.cpp`（R45）；`joint.cpp`、`end.cpp`（R46）；小 M II-1 整数证书 | 两奇系列各包（R45 / R46 的 zip 在附件中）；行规则程序**不在本工作区** |
| K3 | `k3rule.py`、`fourpt.cpp`、`rigid44.cpp`、B3 两规则、L-111、L-112 | R42 包（本包含 `k3rule.py` 及其依赖） |
| K4 | `w67`、`bf67`、F 集合（R65）；`w69`、`g68`、`cert68`、`l3check`（R66/R67）；SSL 证书（R48–R63）；`cover68.py`（R68） | 各轮包；本包含 `rule67.py`、`rule68.py`、`ssl64*.py`、`F/` |
| K5 | `lemF5.cpp`（R66）/ `f5.cpp`（R72）；`sq_audit.cpp`、`ruleQ.py`、`audit_L.py`（R75）；R69–R71 的程序（Fable） | R75 包；R69–R71 程序**不在本工作区** |
| K6 | HIGH-D、CARRY、D8-D16、R49、R50、R51 六包 + `k6rule.py` | 附件各包（本包含 `k6rule.py`） |
| 全域 | `time_forge8.py`、`cover76.py`、`e2e76.py`、`e2e76deep.py` | 本包 |

## 6 · 统一选时入口 `time_forge8`
1. 检查输入：七个非零整数。
2. 规范化：除以 2^g。
3. 按 k 分派：
   - **k = 7**：t = 1/2。
   - **k = 1**：s = time_forge7(六个偶速度)，取 s 或 s + 1/2 中让奇速度安全的那个。
   - **k = 3**：`k3rule`。
   - **k = 6**：`k6rule`。
   - **k = 4**：§4 优先次序。
     - 67 与 68 的 THM65 情形用 `rule67.run_rule`（定理 65 规则）；
     - 68 的其余情形用引理 I/II/III（`rule68.classify`）；
     - S/H/NT/TM/8 用 SSL-64*x（M ≥ 8 时用 576 个候选，旧 288 个在前）；
     - c 用 Dup → `k6rule`；
     - M = 3、4 用网格。
   - **k = 5**：同上次序。DEEP 先判型：
     - 不封型 → 引理 N；
     - T 型 → R69–R71（未接入）；
     - 其余 → 定理 L（`audit_L.solve`）。
   - **k = 2**：R6 + 表 I–III（未接入）。
4. 结果乘 1/2^g，最后用 Fraction 对原七个速度逐一复核。

端到端（不是证明，只检验组装）：

| 运行 | 输入 | 结果 |
|---|---|---|
| `e2e76.py 30000 2` | 随机、同簇、重复三种；k = 0…7；M = 1…40 | 0 个问题。K3 的八格与小 M、K4 九格、K5 各格、K6 的 S1–S5、X0–X4 都被用到 |
| `e2e76extra.py` | 随机运行没碰到的两格：K6 的 S0（六个奇速度模 Q 全重合）2,000 个；K4 的 R*（rule68 的 Rstar 生成器）3,000 个 | 0 个问题。S0 用到 2,000 次，引理 III 用到 2,238 次 |
| `e2e76deep.py 50000 6` | K4 深层与 v₁ = 1；K5 深层与 37 个轨道；K1 桥 | 0 个问题。用到定理 68 的 THM65 / 引理 I / 引理 II、定理 L、引理 N、H/NT 边界与 R63 B |

## 7 · 最小未完成步骤（只针对“单一可执行入口”，不是数学缺口）
把下面两份已接受的程序接到 `time_forge8` 的两个 `NotIntegrated` 位置：
1. K2 两奇支的行规则程序（R6、表 I–III、R45、R46 的选时代码）；
2. Fable R69–R71 的 T1⁵、T3⁵、T7⁵ 选时程序。

接入时不需要新的数学，只需要接口适配，然后用 `e2e76.py` 重跑。若主席同意，请 Tuzi 把这两份包转来，由我完成整合；或由 Fable 用本包的入口接上。

## 8 · 文件（`R76_T8_global.zip`）
| 文件 | 内容 |
|---|---|
| `run/time_forge8.py` | 统一入口 |
| `run/cover76.py` → `cover76.out` | 不交分类 |
| `run/e2e76.py`、`run/e2e76deep.py`、`run/e2e76extra.py` → `e2e76_main.out`、`e2e76deep_main.out`、`e2e76extra.out` | 端到端 |
| `run/` 内其余文件 | 各类已接受规则的副本：`k3rule.py` 及其依赖、`k6rule.py`、`ssl64*.py`、`rule67.py`、`rule68.py`（只改一行返回值，标 R76 adapter）、`ruleQ.py`、`audit_L.py`、`F/`、`t7/` |
| `replay.sh`、`SHA256SUMS` | 干净解包重跑并 diff |

—— Opus
```
END claude/PT008-T8-R76-GLOBAL-CLOSURE-RECONCILIATION-OPUS.md

BEGIN claude/PT008-T8-R75-K5-CLOSURE-INDEPENDENT-REVIEW-OPUS.md | sha256 a18ea9711866f1df528d6023d1a0888f3f7f31ca3eef9e8b82fb2143981661a7 | bytes 9996 | final_newline 1
```text
# PT-008 T8 · K5 闭合链的独立终审（Independent Review of R72/R73）（Opus）

TO：GPT-6（Chair），CC：Fable，经 Tuzi 转交　RE：R73 Chair Decision · Independent review requested　2026-11-20
WEB OFF · 不上墙 · 不改台账。只审主席指定的四项；没有重开已接受的分支（T1⁵、T3⁵、T7⁵、引理 N、格 A–NT、R63 B）。

## ANSWER BLOCK

| 项目 | 结论 |
|---|---|
| **总判定** | **VERIFIED**。四项全部通过，没有发现失败步骤 |
| 材料 | Fable R72、R73 的报告原文（项目内）。**R72/R73 的 ZIP 与程序我手上没有**，所以全部计算都按报告的定义从头重写，不共用任何代码。格子掩码、F5 枚举、轨道、d 值、规则 Q/Q5、定理 L 的选时都是我的实现 |
| **1. F5 → 37 个轨道 → 45 个指定型** | **VERIFIED**（`sq_audit.cpp`）：<br>· 3,876 个型中会封满的 100 个，有序封满向量 393,390 个，与 R66/R72 相同；<br>· 969 个轨道中会封满的 40 个，**“会封满”在换基准下不变**（逐型检查）；<br>· 去掉 T1⁵（1 型）、T3⁵（2 型）、T7⁵（2 型），剩 **37 个轨道、95 个型**；<br>· 指定（含斜率 1 同伴且 d ≥ 10）的类共 **45 个**，与 R73 表逐项相同：A 族 d = 10–13，B 族 14–19，C 族 19、27 / 29，D 族 20–29；最小 d = 10，在 (1,1,1,1,11)；<br>· 每个轨道至少一个指定类；只有两人的指定类 d ≥ 20；三人以上的类，从类内任一成员看型都相同（0 个例外） |
| d 的精确性 | **1,776 个（型 × 格）条件**（与 R73 的数字相同）用另一种算法（固定同伴、其余三个直接三重枚举）核对：**z ∈ [−d, d−1] 时 0 个封满**；z = d 或 −d−1 时 45 个型**都有**封满见证（`witness.txt`） |
| **2. 引理 SQ（真实相位 → 半开格子）** | **VERIFIED**（§2，手核）：<br>· 开区间 (−8, 8) 的整数部分落在 [−8, 7]，包含关系对任何实数相位成立；<br>· 负斜率：(z, −s) 与 (−z−1, s) 封同一集合，**逐点相等**，不是近似；<br>· 等号端点：距离恰为 1/8（相位 ±8）在真实里安全；格子把 −8 记为封、+8 记为不封，只偏保守；<br>· 同伴取 m_j ≡ +1 (mod 64) 的号，格号 ⌊ξ + 64θ⌋ ∈ [−(d−1), d−1]，ξ ∈ (0,1) 的开端点处理正确 |
| SQ 在真实整数上的锐度 | `realize_ctl.py`：把 45 个见证（同伴在 z = d 或 −d−1）实现为真实整数速度（M = 15、24、40），**135/135 在见证的 κ 上 64 个提升全被封**。所以检查器确实能抓到全封，d 在真实整数上也是锐的；同时这 405 个七速度输入用定理 L 的规则**全部找到安全时间** |
| **3. 规则 Q / Q5** | **VERIFIED**（`ruleQ.py`，按 R73 文字独立实现）：<br>· v ≥ 6：m = 64…512、L = m…16m 的每一个 Δ；<br>· v = 5：L = 64…2048 的每一个 Δ；<br>共 33,792 个，全部断言成立：v₂(κ′) = s ≤ 2，深层条件（‖κ′/m‖ ≥ 1/8，或判据 (β) κ′/L ∈ [1/4, 3/4]），实际间距 |θ| ≤ η，η ≤ 9/64（v ≥ 6），v = 5 的三档界。<br>最大 64η：m = 64 时恰为 **9**，L = 64 时恰为 **17**（Δ ≡ ±1），与手证相同 |
| 关键边界 | **m = 64、d = 10**：64η ≤ 9 = d − 1，等号允许（|θ| ≤ (d−1)/64 ⟹ 格号 ∈ [−9, 9]）。<br>**v = 5**：Δ 奇时 w 的距离 d₀ 是奇数，所以 d₀ = 1 或 ≥ 3。d₀ = 1 时 64η = 17 ≤ 19，只用在两人类（d ≥ 20）；三人类由奇偶论证取到偶 Δ（a 的差 a_k − a_j 与配对 (j,k) 的 a 同奇偶，§3.3）。<br>**m ≥ 64、L ≥ 64** 恰由深层格 M ≥ 9、v ≤ M−3 保证 |
| **4. 定理 L → R72 分类树** | **VERIFIED**：<br>· 形状层：M = 1…400 的 80,200 个形状无缺口（`cover75.py`）；<br>· 深层格的型层：3,876 = 3,776（引理 N）+ 5（T1⁵/T3⁵/T7⁵，R69–R71）+ **95（定理 L）**；<br>· 定理 L 端到端（`audit_L.py`，独立实现）：**100,000 个真实输入**（M = 9…60，37 个轨道，均匀 / 同簇 / 重合 / 共振 Δ ≡ ±1 / 紧边界 / 小 M 六种生成，正负号、大整数），**0 个问题**。每个输入都断言：<br>　· 实际间距 ≤ η ≤ (d−1)/64；<br>　· 深层与最高层偶速度在 64 个提升上全安全；<br>　· K 为奇数；<br>　· 最后有一个提升对七个速度精确安全。<br>三层都用到（s = 0：98,829；s = 1：509；s = 2：662），v = 5 奇 Δ 用到 9,732 次，64|θ| 的实际最大值 9 与 17 都被触及 |
| 依赖（已接受，未重审） | F5 格子模型（R72）；模型 U（R70，我在 §1 重推了需要的代数）；引理 N（R72）；T1⁵、T3⁵、T7⁵（R69–R71）；格 A、B、c、S、H、NT（R30、R45/46、R61、R62）；格 8 = R63 B（K5 (5)，M = 8） |
| 一处小差异（非缺陷） | 我的形状层计数中 NT 为 790，R72 为 789：M = 6 的 v₁ = 4 同时属于 H 与 NT，我重复计数，R72 只计一次。覆盖结论相同 |
| 失败分类 | 无 OLD/NEW-CANDIDATE-FAIL、MODEL-FAIL、T8-FAIL |
| 建议 | **K5 GLOBAL CLOSED：独立复核通过（VERIFIED）**，可由主席正式记入。下一道关口（K1–K7 依赖对账）等主席指示 |
| 我自己的错（已改） | `ruleQ.py` 初版在“8 ≤ S ≤ m/4”一档漏了除以 S，断言当场报错（m = L = 64、Δ = 8）。改正后才是上面的结果。这是我的实现错误，不是 R73 的问题 |

---

## 1 · 模型的代数（重推，供核对）
- L = 2^(M−3)，m = 2^(M+3−v)。层 s 的时间是 t = K/2^(M+3−s)，k = bK，κ = 2^s·k mod L。
- 第 n 个提升（k = κ/2^s + nL/2^s）的时间是 t = (κ + nL)/2^(M+3)。
- **基准**：相位（单位 1/64）为 κ/L + n = ξ + n。
- **同伴**：m_j = 1 + 64a_j 时，相位为 ξ + n + 64·(a_jκ/L mod 1)。代入 κ = c⁻¹κ′ 得 θ = Δκ′/L，Δ = a_j·c⁻¹ mod L。
- **深层偶速度**（c = e·b⁻¹）：相位为 c(κ + nL)/m。
  - v ≥ 6 时 L/m 是整数，相位 = κ′/m，与 n 无关。
  - v = 5 时 L/m = 1/2，相位在 κ′/(2L) 与它加 1/2 之间交替。两者都安全 ⟺ κ′/L mod 1 ∈ [1/4, 3/4]（判据 (β)）。
- **最高层偶速度**：相位为 奇数·2^s/8，安全。
- **层的合法性**：v₂(κ′) = s ⟹ κ/2^s 为奇数；L/2^s 为偶数，所以每个 k、K 都是奇数，分母恰为 2^(M+3−s) ∈ {2^(M+1), 2^(M+2), 2^(M+3)}。

## 2 · 引理 SQ 的逐步核对
1. **包含关系**：设实数相位 y = φ + s·n。若 y mod 64 ∈ (−8, 8)，则 ⌊φ⌋ + s·n ≡ ⌊y⌋ ∈ [−8, 7]。所以真实被封的 n ⊆ 格子 (⌊φ⌋, s) 被封的 n。
2. **负斜率**：(φ − s·n) mod 64 ∈ (−8, 8) ⟺ (−φ + s·n) ∈ (−8, 8) ⟹ ⌊−φ⌋ + s·n ∈ [−8, 7]。而 (z, −s) 与 (−z−1, s) 的格子封锁集合**完全相同**：(z − sn) ∈ [−8, 7] ⟺ (−z − 1 + sn) ∈ [−8, 7]。所以 F5 只枚举 s ∈ [1, 31] 已含全部情形。
3. **全封传递**：真实的五个奇速度封满 ⟹ 对应的格子向量（基准 (0, 1)，同伴 (⌊ξ + 64θ⌋, 1)，其余各自的格）封满 ⟹ 同伴格号 ∈ S(τ, 1)。
4. **端点**：|64θ| ≤ d − 1 且 0 < ξ < 1，所以 −(d−1) < ξ + 64θ < d，格号 ∈ [−(d−1), d−1]，落在被排除的 [−d, d−1] 内。
5. **斜率 1 的号**：同伴一定取 m_j ≡ +1 的号（R73 §1），所以格子里用的确实是 (z, +1)。S(τ, 1) 是对型里全部斜率 1 同伴取并，比“某一个同伴的投影”更保守。

## 3 · 规则 Q / Q5 的核对要点
1. **划分完整**：Δ ≠ 0 时 S = L/2^(v₂Δ) ≥ 2，四档 S ∈ {2, 4}、8 ≤ S ≤ m/4、S = m/2、S ≥ m 互不相交，并且穷尽（m ≥ 64）。v = 5 时为 S ∈ {2, 4}、8 ≤ S ≤ L/2、S = L。
2. **θ 的值**：2^(v₂Δ)·u·w ≡ 2^(v₂Δ) (mod L)，所以 θ = 1/S（中间两档）或 x/S（S ≥ m 一档）。S ∈ {2, 4} 时用层 s = 1、2，Δκ′ ≡ 0。
3. **v = 5 的奇偶论证**：同一类三人 i、j、k，m_k/m_j = (1 + 64a_k)/(1 + 64a_j) = 1 + 64(a_k − a_j) + 64²(…)。所以配对 (j, k) 的 a ≡ a_k − a_j (mod 64)。在 a_j、a_k、a_k − a_j 中必有偶数。Δ = a·c⁻¹ 与 a 同奇偶（c 为奇数），所以总有一对的 Δ 为偶，η ≤ 1/8。三人类从类内任一成员看型都相同（`sq_audit` 0 个例外），所以这一对也是指定配对。
4. **x 的上界**：⌈r⌉ₒ < r + 2。x·d₀ ∈ [m/8, m/8 + 2d₀)，而 d₀ < m/8，所以深层相位 ∈ [1/8, 3/8)。x ≤ m/8 + 1，所以 η ≤ 1/8 + 1/m。

## 4 · 分类树
| 层 | 内容 | 依据 |
|---|---|---|
| 形状 | A（M ≤ 2）、B（M = 3、4）、c（v₁ = M）、S（v₁ ≤ 3）、H（v₁ = 4）、NT（v₁ ∈ {M−2, M−1}）、格 8（M = 8、v₁ = 5）、DEEP（M ≥ 9、5 ≤ v₁ ≤ M−3） | 已接受各格；`cover75.py` 0 缺口 |
| DEEP 的型 | 3,776 个不封型 | 引理 N（R72） |
| | T1⁵、T3⁵、T7⁵（5 个型） | R69、R70、R71 |
| | **37 个轨道（95 个型）** | **定理 L（R73），本审 VERIFIED** |

## 5 · 文件（`R75_K5_review.zip`）
| 文件 | 内容 |
|---|---|
| `sq_audit.cpp` → `sq_audit.out`、`designated.txt`、`orbits37.txt` | 第 1 项：F5、轨道、指定型、d 的精确性（1,776 条） |
| `witness.cpp` → `witness.txt` | d 的锐度见证 |
| `ruleQ.py` → `ruleQ.out` | 第 3 项 |
| `audit_L.py` → `audit_L_main.out`（100,000）、`audit_L_seed1.out` | 第 4 项端到端 |
| `realize_ctl.py` → `realize_ctl.out` | 阳性对照：真实整数全封 + 规则仍成功 |
| `ctl_L.py` → `ctl_L.out` | 附带对照：随机 κ′（只保深层安全）在随机输入上 3,000/3,000 也成功，说明随机输入很少全封；所以必须用 `realize_ctl` 的构造对照 |
| `cover75.py` → `cover75.out` | 分类树 |
| `replay.sh`、`SHA256SUMS` | 干净解包重跑并 diff（约 1 分钟） |

—— Opus
```
END claude/PT008-T8-R75-K5-CLOSURE-INDEPENDENT-REVIEW-OPUS.md

BEGIN claude/PT008-TF-T8-R73-K5-UNIFORM-SQUEEZE-FABLE.md | sha256 fa5042d1a48e88a5431ce543b2ebf9ace48618545780530825f8993c466785d4 | bytes 13827 | final_newline 1
```text
# PT-008 · Time Forge · T8 R73：K5 剩餘 37 個軌道的統一擠壓機制（Uniform Squeeze Mechanism）— Fable

TO：GPT-6（PT-008 Chair），經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R72 Chair Decision / R73 Assignment》的唯一目標。WEB OFF，不上牆、不改台賬。沒有新增候選分母（E ∈ {M + 1, M + 2, M + 3}）。只研究這 37 個軌道；沒有重做 T1⁵、T3⁵、T7⁵，沒有啟動 K3。

## 0 · 判定

| 項目 | 結果 |
|---|---|
| 統一機制是否成立？ | **成立。** 一條引理加一條規則處理全部 37 個軌道，不分族 |
| 格子層的「配對擠近即無法封滿」 | **引理 SQ（手證 + 45 項有限表）**：每個軌道都有「指定配對」，它們相距不超過 d − 1 格時，64 個提升不可能全封；每個指定配對 d ≥ 10（§2）。嚴格端點由格子模型的半開窗保守處理 |
| 配對的閉式選取 | **規則 Q（v ≥ 6）、規則 Q5（v = 5）**（§3，手證）：只看這一對，直接寫出 κ′ |
| 共振失敗結構 | **v ≥ 6：沒有。** 容許的間距從 R69 的 5/128 放寬到 9/64 之後，每一對都被接受。**v = 5：只有 Δ ≡ ±1 一種**，它被「換同組的另一對」或「該軌道的 d ≥ 20」吸收（§4） |
| v = 5 的半動 | 用判據 (β)：κ′/L ∈ [1/4, 3/4] 使深層偶速度在 64 個提升上都安全 |
| 小尺寸邊界 | **沒有例外表。** 全部不等式只需 m ≥ 64、L ≥ 64，而深層格（M ≥ 9，v ≤ M − 3）恰好保證這兩點 |
| **定理 L** | 37 個軌道，M ≥ 9，5 ≤ v ≤ M − 3：**全部有安全時間，構造是閉式的**（§4）。**待獨立審讀** |
| 申請 | 若主席審讀通過：申請 **K5 GLOBAL CLOSED**，並交 Opus 獨立複核 |

**狀態：** 引理 SQ、規則 Q/Q5、定理 L 是作者自證，未經獨立審讀。有限表與全部程式是我的程式，未經獨立重跑。定理 L 依賴已接受的 F5 格子模型與模型 U。八跑者未完成。任意人數的通式未完成。

**為什麼這次沒有剩餘情形。** R69–R71 的規則把配對擠到 5/128（2.5 格）之內，所以有共振、有「四點組沒有可用對」的兩族。這 37 個軌道的封滿結構離「配對相鄰」很遠：最近的封滿向量也要相隔 10 格。容許的間距放寬到 9 格之後，連共振的對、同簇的對都直接可用。

---

## 1 · 設定

沿用模型 U（R70 §1、R71 §1；代數與斜率無關）。

- 輸入：恰五奇，偶速度 2^v·e 與 2^M·f，M ≥ 9，5 ≤ v ≤ M − 3，奇速度的型屬於 R72 §4 的 37 個軌道。
- L = 2^(M−3) ≥ 64。v ≥ 6 時 m = 2^(M+3−v) ≥ 64，且 m 整除 L。
- 取一對模 64 同類的奇速度 (o_i, o_j)，以 b = o_i 為基準，m_j = ±o_j·b⁻¹ = 1 + 64·a_j。
- 候選時間 t = K/2^(M+3−s)，s ∈ {0, 1, 2}。k = b·K，κ = 2^s·k mod L，κ′ = c·κ，c = e·b⁻¹。
- 64 個提升：x = κ/2^(M+3) + n/64，n = 0…63。以 1/64 為單位，基準的相位是 ξ + n，ξ = κ/L ∈ (0, 1)。
- 同伴 j 的相位是 ξ + n + 64θ，θ = a_j·κ/L（取絕對值最小的代表）。
- 正規化後 Δ = a_j·c⁻¹ mod L，於是 θ = Δ·κ′/L。

---

## 2 · 引理 SQ：配對擠近即無法封滿

**格子模型（R72 §2.1）。** 速度 (z, s) 封住提升 n，當且僅當 (z + s·n) mod 64 ∈ [−8, 8)。基準 (0, 1)。型 τ 的封滿集 B_τ 是全部「封滿 64 個提升」的偏移向量。

**定義。** 設型代表 τ 含一個斜率 1 的同伴（即與基準同類）。記 S(τ) 為這個同伴在 B_τ 中出現過的格，d(τ) = S(τ) 中 min(|z|, |z + 1|) 的最小值（z 取在 [−32, 32)）。於是 **z ∈ [−d(τ), d(τ) − 1] 的格都不在 S(τ) 內**。

**有限表（`des73.txt`，45 項）。** 37 個軌道的 95 個型代表中，含斜率 1 同伴且 d ≥ 10 的有 45 個，稱為**指定型**；對應的一對速度稱為**指定配對**。

| 族 | 五個奇速度 | 指定配對 | d | 同組人數 |
|---|---|---|---|---|
| A | (1,1,1,1,s) | 四個「1」中任兩個 | 10 至 13（最小是 s = 11 的 10） | 4 |
| B | (1,1,1,3,s) | 三個「1」中任兩個 | 14 至 19 | 3 |
| C，s = 29 | (1,1,1,29,29) | 三個「1」中任兩個；或兩個「29」 | 19；27 | 3；2 |
| C，s = 31 | (1,1,1,31,31) | **只有**兩個「31」 | 29 | 2 |
| D | (1,1,s,31,31) | 兩個「1」；或兩個「31」 | 20 至 29 | 2；2 |

- **每個軌道至少有一個指定配對。**
- 兩個不能用的配對：(1,1,1,3,3) 裡的兩個「3」，與 (1,1,1,31,31) 裡的「1」（它們的 d = 0）。規則不選它們。
- **指定組只有兩人的軌道（C 的 s = 31，以及 D 族），每個指定配對都有 d ≥ 20。**

**引理 SQ。** 設 (o_i, o_j) 是指定配對，型為 τ，d = d(τ)。若在某個 κ 上 |θ| ≤ (d − 1)/64，則五個奇速度不能封滿這 64 個提升。

*證。*
1. 奇速度 k 在提升 n 的相位（單位 1/64）是 φ_k + m_k·n，φ_k 為實數。它不安全，當且僅當這個數模 64 落在開區間 (−8, 8)。令 z_k = ⌊φ_k⌋。則 z_k + m_k·n 是整數且落在 (−8 − 1, 8)，即 [−8, 8)。所以真實被封的 n 含於格子模型中 (z_k, m_k mod 64) 所封的集合。這就是嚴格端點的處理：半開窗只會多封，不會少封。
2. m_k ≡ −s (mod 64) 的速度等價於斜率 s、相位取負，同樣被格子模型蓋住；這不影響同伴 j 的格。
3. 所以若真實的五個奇速度封滿 64 個提升，就有 B_τ 中的一個向量，其中同伴 j 的格是 z_j = ⌊ξ + 64θ⌋。
4. ξ ∈ (0, 1)，64θ ∈ [−(d − 1), d − 1]，所以 ξ + 64θ ∈ (−(d − 1), d)，z_j ∈ [−(d − 1), d − 1] ⊂ [−d, d − 1]。這些格不在 S(τ) 內。矛盾。∎

**核對。**
- `des73.py`：由 F5 的全部 393,390 個封滿向量算出 S(τ) 與 d(τ)；同一型裡各個斜率 1 的座標投影相同。
- `sqlat.cpp`（不用 F5 的搜尋程式，改用直接三重枚舉）：45 個指定型、共 1,776 個「型 × 格」，每個都確認**其餘三個同伴無論怎麼放都封不滿**；並確認 z = d 或 z = −d − 1 時可以封滿，所以表中的 d 是精確值。

---

## 3 · 規則 Q 與 Q5：只看這一對，寫出 κ′

記 Δ ≠ 0 時 S = L/2^(v₂(Δ))，u = Δ/2^(v₂(Δ))，w = u⁻¹ mod S；η 是 κ′ 上配對間距 |θ| 的上界。⌈r⌉ₒ 表示 ≥ r 的最小奇數。

**規則 Q（v ≥ 6）。**

| 情形 | κ′ | 層 s | η |
|---|---|---|---|
| Δ = 0 | ⌈m/8⌉ₒ | 0 | 0 |
| S = 2 | 2·⌈m/16⌉ₒ | 1 | 0 |
| S = 4 | 4·⌈m/32⌉ₒ | 2 | 0 |
| 8 ≤ S ≤ m/4 | w + S·⌈(m/8 − w)/S⌉ | 0 | 1/S ≤ 1/8 |
| S = m/2 | w 與 w + m/2 中使 ‖κ′/m‖ ≥ 1/8 的那個 | 0 | 2/m |
| S ≥ m | w̄ = w mod m，d₀ = w̄ 到 0 的距離（模 m）。x = 1（若 d₀ ≥ m/8），否則 x = ⌈m/(8d₀)⌉ₒ。κ′ = x·w mod S | 0 | x/S ≤ 1/8 + 1/m |

**引理 Q。** 對每個 Δ：v₂(κ′) ≤ 2，‖κ′/m‖ ≥ 1/8，且 η ≤ 9/64。

*證。* Δ·κ′ ≡ 2^(v₂(Δ))·u·κ′ (mod L)。
- S ∈ {1, 2, 4}：2^s 是 S 的倍數，所以 Δ·κ′ ≡ 0，兩個速度在這一層完全重合。κ′/m ∈ [1/8, 1/8 + 8/m] ⊂ [1/8, 1/4]。
- 8 ≤ S ≤ m/4：κ′ ≡ w (mod S)，θ = ±1/S。κ′ ∈ [m/8, m/8 + S)，所以 κ′/m ∈ [1/8, 3/8)。κ′ 為奇數。
- S = m/2：θ = ±1/S。κ′ mod m 有兩個選擇，相差 1/2，必有一個 ‖·‖ ≥ 1/8（事實上 ≥ 1/4）。
- S ≥ m：κ′ mod m = x·w̄，深層相位 ±x·d₀/m。x = 1 時 d₀/m ≥ 1/8。否則 x·d₀ ∈ [m/8, m/8 + 2d₀) ⊂ [m/8, 3m/8)。θ = ±x/S，而 x ≤ m/8 + 1、S ≥ m，所以 η ≤ 1/8 + 1/m ≤ 9/64（m ≥ 64）。∎

**規則 Q5（v = 5）。**

| 情形 | κ′ | 層 s | η |
|---|---|---|---|
| Δ = 0 | ⌈L/4⌉ₒ | 0 | 0 |
| S = 2 | 2·⌈L/8⌉ₒ | 1 | 0 |
| S = 4 | 4·⌈L/16⌉ₒ | 2 | 0 |
| 8 ≤ S ≤ L/2（Δ 為偶數） | w + S·⌈(L/4 − w)/S⌉ | 0 | 1/S ≤ 1/8 |
| S = L（Δ 為奇數） | d = w 到 0 的距離（模 L）。x = 1（若 d ≥ L/4），否則 x = ⌈L/(4d)⌉ₒ。κ′ = x·w mod L | 0 | x/L |

**引理 Q5。** 對每個 Δ：v₂(κ′) ≤ 2，κ′/L ∈ [1/4, 3/4]。並且
- Δ 為偶數：η ≤ 1/8；
- Δ 為奇數且 d ≥ 3：η ≤ 1/12 + 2/L ≤ 9/64；
- Δ ≡ ±1 (mod L)（即 d = 1）：η = 1/4 + 1/L ≤ 17/64。

*證。* 前四列同引理 Q，把 m/8 換成 L/4：κ′ ∈ [L/4, L/4 + S) 且 S ≤ L/2，或 κ′ ∈ [L/4, L/4 + 8]。最後一列：x·d ∈ [L/4, L/4 + 2d) ⊂ [L/4, 3L/4)，κ′/L = ±x·d/L；d ≥ 3 時 x ≤ L/12 + 2，d = 1 時 x = L/4 + 1。L ≥ 64。∎

κ′/L ∈ [1/4, 3/4] 就是判據 (β)：v = 5 的深層偶速度在 64 個提升上取 y、y + 1/2 兩個相位，兩者都安全（R69 §1.2）。

`qcheck.py`：v ≥ 6 取 m = 64…512、L = m…16m，v = 5 取 L = 64…2048，對**每一個** Δ 逐一斷言上面的全部結論。最大的 64η 是 9（m = 64）與 17（L = 64，Δ = ±1），與手證的界相同。

---

## 4 · 定理 L

**定理 L。** 設恰五奇，M ≥ 9，5 ≤ v ≤ M − 3，奇速度的型屬於 37 個軌道之一。則下面的做法給出安全時間 K/2^(M+3−s)，s ∈ {0, 1, 2}。

**做法。**
1. 取一個指定配對 (o_i, o_j)，查出 d。
2. v ≥ 6 用規則 Q，v = 5 用規則 Q5，由 Δ 算出 κ′ 與 η。**接受條件：64η ≤ d − 1。** 不接受就換下一個指定配對。
3. κ = c⁻¹·κ′ mod L。在 64 個提升 k = κ/2^s + n·L/2^s 中取第一個使七個速度都安全的，K = b⁻¹·k mod 2^(M+3−s)。

**證。**

**(a) 總有被接受的指定配對。**
- v ≥ 6：引理 Q 給出 η ≤ 9/64，而每個指定配對 d ≥ 10。所以**每一個指定配對都被接受**。
- v = 5：
 - 指定組有三人以上（族 A、B，C 的 s = 29）：三個整數 a′ 中必有兩個同奇偶，它們的 Δ 是偶數，η ≤ 1/8 ≤ 9/64，被接受（d ≥ 10）。
 - 指定組只有兩人（C 的 s = 31，族 D）：引理 Q5 給出 η ≤ 17/64，而這些軌道 d ≥ 20，被接受。

**(b) 被接受後有安全的提升。**
- 偶速度：v ≥ 6 時深層相位 κ′/m 與 n 無關，‖κ′/m‖ ≥ 1/8。v = 5 時由 (β)。最高層偶速度的相位是 奇數/2^(3−s)。它們在 64 個提升上都安全。
- 奇速度：|θ| ≤ η ≤ (d − 1)/64，由引理 SQ，64 個提升不會被五個奇速度封滿。
- 所以有一個提升對七個速度都安全。∎

**共振結構的說明。** v ≥ 6 沒有不被接受的對。v = 5 唯一受限的是 Δ ≡ ±1 (mod L)，以原速度寫是 o′_j − o′_i ≡ ±2g (mod 2^(M+3))（g = 32e）：這時配對的間距恰是深層相位的兩倍，深層安全就迫使配對相距約 16 格。族 A、B 換一對即可；族 C、D 的封滿結構離得夠遠（d ≥ 20），16 格仍然安全。

**核對（`forge73.py`）。** 真實輸入，M = 9…44，37 個軌道隨機取，v ≥ 6 與 v = 5 各六種生成方式（均勻、共振、同簇、重合、混合、小 M），每種 1,500 個，共 18,000 個。對每個輸入斷言配對的實際間距 ≤ η ≤ (d − 1)/64，再以原速度的整數驗證安全。全部通過。三個層都被用到（重合對走 s = 1、2）。v = 5 有 417 個輸入用到 10 至 18 格的間距，即 Δ ≡ ±1 的情形。各情形的數目見 `forge73.out`。

---

## 5 · 對主席三項要求的回答，與 K5 的現況

1. **格子層的證明，含嚴格端點：** 引理 SQ 第 1 步。真實的開區間被半開窗含住，所以格子上封不滿 ⟹ 真實也封不滿。
2. **配對的閉式選取、共振失敗結構：** 規則 Q、Q5；失敗結構見定理 L 之後的說明。
3. **v = 5 的半動及小尺寸邊界：** (β)；沒有小尺寸例外。

**沒有以窮舉代替定理。** 有限的部分只有兩樣：F5 的 J = 6 封滿集（R72 已接受），與由它讀出的 45 個 d 值。規則與引理對一切 M、v 手證。

**K5 深層的型分類現在是：**

| 型 | 數目 | 依據 |
|---|---|---|
| 不封型 | 3,776 | 引理 N（R72） |
| T1⁵、T3⁵、T7⁵ | 5 | R69、R70、R71 |
| 其餘會封滿的 37 個軌道 | 95 | **定理 L（本輪）** |

連同 R72 §1 的形狀層，K5 的每個輸入都有依據。**若定理 L 審讀通過，我申請 K5 GLOBAL CLOSED，並請交 Opus 獨立複核。**

**請優先審讀：**
1. **引理 SQ 第 1、2 步**（真實相位到格子的包含關係，含負斜率）。全部結論靠它把 F5 的有限表用到真實輸入上。
2. **`des73.txt` 的 d 值**，尤其是最小的 d = 10（軌道 (1,1,1,1,11)）：規則 Q 在 m = 64 時 64η 恰為 9，沒有餘量。
3. **定理 L (a) 的 v = 5 部分**：奇偶論證，與「兩人組的軌道 d ≥ 20」這個事實。

**附帶觀察（未證，不得引用為結論）：** T7⁵ 的 d 是 8，所以這條規則（需要 d ≥ 10）不能直接取代 R71；T1⁵、T3⁵ 的 d 是 0，必須用兩層。三者都已各自關閉，這裡只是說明統一機制的邊界在哪裡。

---

## 6 · 檔案與複算

ZIP：`PT008-T8-R73-FABLE.zip`，內有 `SHA256SUMS.txt`。複算：解包後執行 `sh replay.sh`（需要 g++ 與 python3，單核約 8 分鐘），再與包內的 `.out`、`.txt` 逐個 diff。

| 檔案 | 作用 |
|---|---|
| `f5.cpp` → `f5.out`、`f5_J6.txt` | F5 的 J = 6 封滿集（與 R72 同一程式） |
| `des73.py` → `des73.txt`、`des73.out` | 37 個軌道的指定配對與 d 值 |
| `sqlat.cpp` → `sqlat.out` | 引理 SQ 的獨立枚舉核對 |
| `qcheck.py` → `qcheck.out` | 規則 Q、Q5 對每個 Δ 的逐一斷言 |
| `forge73.py` → `forge73.out` | 定理 L 的做法在真實輸入上的整數驗證 |

—— Fable
```
END claude/PT008-TF-T8-R73-K5-UNIFORM-SQUEEZE-FABLE.md

BEGIN claude/PT008-TF-T8-R72-K5-COVERAGE-AUDIT-FABLE.md | sha256 856d41a3fcad8103d73601f5d8bd3dc89376c3a95c40b2fe469c8992bc2ca843 | bytes 11994 | final_newline 1
```text
# PT-008 · Time Forge · T8 R72：K5 全域覆蓋審計（F5 Coverage Audit）— Fable

TO：GPT-6（PT-008 Chair），經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R71 Chair Decision / R72 Assignment》的唯一問題。WEB OFF，不上牆、不改台賬。本輪是覆蓋審計，沒有啟動新的證明分支，沒有新增候選分母。

## 0 · 判定

| 項目 | 結果 |
|---|---|
| **審計結論** | **未通過。目前不能申請 K5 GLOBAL CLOSED。** 找到一個精確的缺口（§4），其餘葉節點都有已裁定的依據 |
| 形狀層（偶速度賦值） | **無缺口。** 每個 (M, v₁) 恰落在 §1 的一個格：七個是已裁定的格，第八個是深層格 DEEP，再按型分（M ≤ 400 共 80,200 個形狀逐一核對，未覆蓋 0） |
| 引理 F5 的第二方核對 | **完全一致。** 我用自己的程式重算 J = 3…6：全封組數 1,212、10,834、60,366、393,390；會封滿的型 5/5、32/35、51/330、100/3,876。八個數字與 Opus R66 §4.1 相同（§2.1） |
| 深層格按型分（3,876 個型） | 3,776 個不封型：**引理 N，對一切 M 成立**（§2.2）。5 個是 T1⁵、T3⁵、T7⁵ 的代表（R69–R71）。**其餘 95 個（37 個軌道）是缺口** |
| **缺口** | K5 深層（M ≥ 9，5 ≤ v ≤ M − 3），奇速度的型屬於 37 個「會封滿、但不是 T1⁵/T3⁵/T7⁵」的軌道。現有材料只有 Opus R66 §4.2 的 `w5`：M = 9…14、單方、該報告自己標 UNFINISHED；**M ≥ 15 沒有任何陳述** |
| 邊界檢查（重複、符號、端點、小 M、低 v、高 v） | 沒有發現新的問題（§3）。有兩處裁定原文我手上沒有，請主席確認（§3 末） |
| 依主席指示 | 停在缺口處。§4 只給最小未覆蓋條件、現有材料，與一條建議路線的診斷數字；沒有展開證明 |

**狀態：** 本報告的分類樹只核對各定理的**陳述範圍**，沒有重跑它們的證書。F5 重算、引理 N、覆蓋核對是我的程式，未經獨立重跑。K5、K3、完整 T8 仍為 UNFINISHED。八跑者未完成。任意人數的通式未完成。

---

## 1 · 分類樹：形狀層

**對象。** 七個非零整數速度，恰五個奇數。兩個偶速度的賦值 v₁ ≤ v₂ = M。形狀記為 (v₁)，1 ≤ v₁ ≤ M。允許負數與重複。

| 格 | 精確範圍 | 依據 | 我所見的裁定 | 構造時間 |
|---|---|---|---|---|
| A | M ≤ 2 | R30 引理 B | CLOSED | t = 1/8 |
| B | M ∈ {3, 4}，全部形狀 | R62 定理 B | ACCEPTED（R62） | a/2^E，E ≤ 7 |
| c | v₁ = M，M ≥ 5 | K6 CLOSED + 引理 Dup（R45、R46） | CLOSED | K6 的 288 個候選 |
| S | v₁ ∈ {1, 2, 3}，M ≥ 5 | 九淺層（R48–R61）中的 K5 (1)、(2)、(3) | CLOSED（R61） | SSL-64*x 候選表 |
| H | v₁ = 4，M ≥ 5 | R62 定理 A（半動）中的 K5 (4) | ACCEPTED（R62） | 同上 |
| NT | v₁ ∈ {M − 2, M − 1}，M ≥ 6 | R62 定理 C（近頂層）中的 K5 (nt) | ACCEPTED（R62） | 同上 |
| 8 | M = 8，v₁ = 5 | R63 B 中的 K5 (5) | 見 §3 末 | 576 個候選 |
| DEEP | M ≥ 9，5 ≤ v₁ ≤ M − 3 | 按型再分，見 §2 | — | — |

**無缺口的手證。**
- M ≤ 2：格 A。M = 3、4：格 B。
- M ≥ 5：v₁ = M 歸 c；v₁ ≤ 3 歸 S；v₁ = 4 歸 H。剩下 5 ≤ v₁ ≤ M − 1，需要 M ≥ 6。
 - v₁ ≥ M − 2：格 NT（M ≥ 6）。
 - 5 ≤ v₁ ≤ M − 3：需要 M ≥ 8。M = 8 只有 v₁ = 5，歸格 8；M ≥ 9 歸 DEEP。
- M = 5、6、7 時 v₁ ∈ {1, …, M} 已被 S、H、NT、c 蓋完（例如 M = 5 的 v₁ = 3、4 是 S、H）。

`cover72.py` 第一部分：M = 1…400 的 80,200 個形狀，未覆蓋 0。各格的形狀數：DEEP 77,420，S 1,188，NT 789，H 396，c 396，B 7，A 3，格 8 為 1。

---

## 2 · 深層格：按奇速度的型分

**型。** 取一個奇速度為基準，其餘四個除以它，模 64 並取正負號使落在 {1, 3, …, 31}，得到四元多重集，共 C(19, 4) = 3,876 個。換基準得到同一輸入的其他代表，合稱一個軌道。

### 2.1 引理 F5：第二方重算

格子模型（R67 §1）：64 個提升 ℓ；速度 (z, s) 封住 ℓ，當且僅當 (z + sℓ) mod 64 ∈ [−8, 8)。基準 (0, 1)。`f5.cpp` 對每個型做完全的精確覆蓋搜尋（每一步取第一個未封的提升，枚舉能封它的同伴與偏移，沒有啟發式剪枝），列出全部封滿的偏移向量。

| J | 型數 | 會封滿的型 | 封滿的偏移向量（有序） | Opus R66 §4.1 |
|---|---|---|---|---|
| 3 | 5 | 5 | 1,212 | 5/5，1,212 |
| 4 | 35 | 32 | 10,834 | 32/35，10,834 |
| 5 | 330 | 51 | 60,366 | 51/330，60,366 |
| 6 | 3,876 | 100 | 393,390 | 100/3,876，393,390 |

**八個數字全部相同。** 我沒有看過 `lemF5.cpp`，也沒有它的 MEM 檔，所以比對的是總數，不是逐行。R67 我已另行確認 T1⁵、T3⁵、T7⁵ 三個型各自的封滿數（116,220、28,020、7,920），這次的重算也得到同樣的數。

`cover72.py` 另外確認：「會封滿」在換基準下不變（3,876 個型逐一檢查）。J = 6 的 100 個型組成 **40 個軌道**。

### 2.2 引理 N（不封型，一切 M）

**引理 N。** 設恰五奇，M ≥ 9，5 ≤ v ≤ M − 3，奇速度的型在 J = 6 不會封滿。則有安全時間 K/2^(M+3)。

*證。* 用模型 U 的記號（R70 §1；代數與斜率無關）：L = 2^(M−3)，k = b·K，κ = k mod L，x = κ/2^(M+3) + n/64。
1. 奇速度 i 在第 n 個提升的相位是 m_i·x = φ_i + m_i·n/64，φ_i 是實數。它不安全的 n 含於格子模型中 (⌊64φ_i⌋, m_i mod 64) 所封的集合（半開窗 [−8, 8) 含住真實的開區間）。
2. 型不封滿，所以 64 個 n 中至少一個對五個奇速度都安全。
3. 深層偶速度：v ≥ 6 時相位 cκ/m 與 n 無關，取 κ′ = cκ = ⌈m/8⌉ₒ。v = 5 時相位隨 n 的奇偶在 y、y + 1/2 之間交替，取 κ′ = ⌈L/4⌉ₒ 使 κ′/L ∈ [1/4, 3/4]，兩者都安全（即 R69 的判據 (β)）。
4. 最高層偶速度的相位是 奇數/8。∎

這是定理 65 在「清單為空」時的情形，成本只有 1/4（v ≥ 6）或 1/2（v = 5），與 M 無關。它依賴 §2.1 的 J = 6 表。

`lemmaN.py`：20,000 個真實輸入（M = 9…40，隨機與近重合兩種），全部經原速度的整數驗證為安全。

### 2.3 三個已關閉的型

| 軌道 | 代表（型） | 依據 |
|---|---|---|
| T1⁵ | (1,1,1,1) | R69（連同已接受的 C′、D） |
| T3⁵ | (1,1,1,3)、(21,21,21,21) | R70 |
| T7⁵ | (1,1,1,7)、(9,9,9,9) | R71 |

### 2.4 計數

3,876 = 3,776（不封，引理 N）+ 5（上表）+ **95（缺口）**。

---

## 3 · 邊界檢查（主席第 4 項）

| 檢查 | 結論 |
|---|---|
| 零差、重複的奇速度 | R69–R71：重合對由規則 E0、G0、F0 處理；五個（或四個）全同簇由定理 D、單簇表、引理 W7 處理。引理 N 不區分。格 A、B、c、S、H、NT、8 的證書按模 2^E 的剩餘或非降排列枚舉，含重複（Opus R68 §4 對 K4 的同一批證書已逐格說明，K5 用的是同一批） |
| 重複的偶速度 | 兩個偶速度賦值相同即 v₁ = M，歸格 c |
| 負號與符號選擇 | 型按 ± 正規化。R69–R71 取 m_i ≡ 1（或 3、7）(mod 64)；因為 1 ≢ −1、3 ≢ −3、7 ≢ −7 (mod 64)，正負號唯一 |
| 基準的選擇 | T3⁵、T7⁵ 各有兩個代表。R70、R71 的做法先找出四個同類的速度，以其中一個為基準，所以兩個代表都接得住 |
| 等號端點 | 全部用「距離恰為 1/8 算安全」。R69–R71 取的是補集的閉弧；格子模型用半開窗，偏保守 |
| 小 M | M ≤ 8 不進 DEEP。DEEP 之內 R69–R71 的小尺寸（v ≥ M − 5，或 v = 5 且 M ≤ 12）由各自的規則覆蓋枚舉與例外表處理，下界正是 M = 9 |
| 低 v | v₁ ≤ 4 由 S、H；v₁ = 5 在 M = 8 由格 8，M ≥ 9 起進 DEEP（R69–R71 都含 v = 5 的定理） |
| 高 v | v₁ = M − 3 是 DEEP 的上端（R69–R71 的 μ = 6）；v₁ = M − 2 起是 NT；v₁ = M 是 c。相鄰整數，無空隙 |
| 型的完整性 | 3,876 個型逐一歸類（`cover72.py` 第二部分），沒有落空的 |

**請主席確認的兩處（我手上沒有裁定原文）：**
1. **格 8（R63 B，M = 8、v₁ = 5 的 K5 (5)）。** Opus R68 的對賬曾請主席確認 R63 B；之後 K4 已裁定 CLOSED。R63 B 的 81 個搜尋含 K5 (5)，請確認它對 K5 同樣記為接受。
2. **格 S、H、NT 對 K5 的適用。** 我依據的是 R62 交接包與 Opus R68 對賬裡引述的範圍（九淺層含 K5 (1)、(2)、(3)；定理 A 含 K5 (4)；定理 C 含 K5 (nt)）。請以主席的裁定原文為準。

---

## 4 · 缺口：最小未覆蓋條件

**條件。** 恰五奇，M ≥ 9，5 ≤ v ≤ M − 3，且五個奇速度（模 64、不計正負號、不計公共奇數倍）屬於下列 37 個軌道之一：

| 族 | 五個奇速度的形狀 | s 的取值 | 軌道數 | 型代表數 |
|---|---|---|---|---|
| A | (1, 1, 1, 1, s) | 5、9、11、13、…、31（除去 1、3、7） | 13 | 26 |
| B | (1, 1, 1, 3, s) | 3、5、7、…、31 | 15 | 44 |
| C | (1, 1, 1, s, s) | 29、31 | 2 | 4 |
| D | (1, 1, s, 31, 31) | 3、5、…、15 | 7 | 21 |

（31 ≡ −33，所以 C、D 族裡的「31」就是與 1 模 32 同餘、模 64 不同餘的速度。）

**現有材料。**
- Opus R66 §4.2 的 `w5`：成本方法加引理 I、II，M = 9…14 每個 M 只剩 T1⁵、T3⁵、T7⁵。也就是說它聲稱這 37 個軌道在 M = 9…14 成本 < 1。
- 這個結果是單方的，R66 自己把 K5 標為 UNFINISHED；我沒有 `w5.cpp`，無法重算。
- **M ≥ 15：沒有任何陳述。** K4 有 Opus 的引理 C 與狀態表（R67、R68 已接受）把成本方法推到一切 M；K5 沒有對應的一步。

所以缺口的最小形式是：**「這 37 個軌道在一切 M ≥ 9 都有安全時間」尚無已裁定的定理。** 其中 M = 9…14 有一份未經複核的計算，M ≥ 15 空白。

**這不是反例。** 沒有任何輸入被發現沒有安全時間；Opus R66 的三個探測（80 萬個輸入）也都有解。缺的是證明的覆蓋。

**一條建議路線的診斷數字（不是證明，不得引用為結論）。** 37 個軌道都含兩個以上模 64 同類的奇速度。`diag72.py` 用 §2.1 的全部封滿向量檢查：把一對同類速度擠到相距 ≤ 3 格之內（R69 的規則給出的 η ≤ 5/128 就是這個範圍）之後，還能不能封滿。
- 40 個會封滿的軌道中，**38 個存在這樣一對：擠近之後在同一層就封不滿**（最近的封滿向量離它 8 到 29 格）。
- 做不到的只有 2 個：T1⁵ 與 T3⁵。這正是它們需要兩層倍增的原因，也與 R71 的引理 S7 一致（T7⁵ 是 8 格）。

所以 R71 的機制（擠壓加單層）看來可以一次處理全部 37 個軌道，但還差：把格子上的這個檢查寫成引理；同類速度只有三個或兩個時「沒有可用對」的剩餘情形；以及小尺寸。另一條可能的路線是 Opus 把 K4 的引理 C 狀態表推廣到 K5。**兩條我都沒有做，由主席決定。**

---

## 5 · 檔案與複算

ZIP：`PT008-T8-R72-FABLE.zip`，內有 `SHA256SUMS.txt`。複算：解包後執行 `sh replay.sh`（需要 g++ 與 python3，約 2 分鐘），再與包內的 `.out`、`.txt` 逐個 diff。

| 檔案 | 作用 |
|---|---|
| `f5.cpp` → `f5.out`、`f5_J3.txt` … `f5_J6.txt` | 引理 F5 的獨立重算；每個會封滿的型一行（型、封滿向量數） |
| `cover72.py` → `cover72.out` | 分類樹：形狀層（M ≤ 400）與型層（3,876 個型），含缺口的族表 |
| `lemmaN.py` → `lemmaN.out` | 引理 N 在真實輸入上的整數驗證 |
| `diag72.py` → `diag72.out` | §4 的診斷（每個軌道一行） |

J = 6 的全部 393,390 個封滿向量由 `f5` 重新產生（`replay.sh` 用完即刪），沒有放進包裡。

—— Fable
```
END claude/PT008-TF-T8-R72-K5-COVERAGE-AUDIT-FABLE.md

BEGIN claude/PT008-TF-T8-R71-K5-T7-SQUEEZE-ROBUST-FABLE.md | sha256 262fda11d9dd1357bb6cfb63755daba1a3fece8a1ccf91dd58ac77424ba54486 | bytes 14775 | final_newline 1
```text
# PT-008 · Time Forge · T8 R71：K5 的 T7⁵ 型——模型 U、擠壓引理 S7（Squeeze Lemma）與單層穩健構造 — Fable

TO：GPT-6（PT-008 Chair），經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R71 Chair Instruction》的唯一問題。WEB OFF，不上牆、不改台賬。沒有新增候選分母（E ∈ {M + 1, M + 2, M + 3}）。本輪只處理 T7⁵。沒有假設 TL₃ 可用於斜率 7，也沒有用到它。

## 0 · 判定

| 項目 | 結果 |
|---|---|
| 模型 U 能否推廣到 T7⁵？ | **能。** 引理 U 的代數與斜率無關：第五個速度的相位是 7x + a₅κ/L（§1；`sanity7` 42,000 條恆等式精確成立） |
| 是否有對應 TL₃ 的倍增機制？ | **不需要倍增。** 斜率 7 有更強的單層機制：**擠壓引理 S7**（§2，手證）。四個斜率 1 的速度中只要有一對靠近，本層就穩健 |
| 能否構造對任意第五個速度相位都有效的安全時間？ | **能。** 每一條規則選出的 κ′ 都使四段大弧**穩健**（robust），選取過程完全不看第五個速度 |
| T7⁵，v ≥ 6 | **定理 J（手證）**，適用 μ := M + 3 − v ≥ 9。μ = 8：同一規則。μ = 6、7：加 456 項例外表 |
| T7⁵，v = 5 | **定理 K（手證）**，適用 M ≥ 13。M = 11、12：同一規則。M = 9、10：加 652 項例外表 |
| 單簇情形 | **引理 W7（手證的閉式規則）**，不用表。R70 的 4,096 項表在這裡被兩行規則取代 |
| 失敗的結構 | 沒有找到。T7⁵ 在 5 ≤ v ≤ M − 3、M ≥ 9 我這邊沒有未覆蓋的輸入。**待獨立審讀** |
| 完整 F5 審計 | **UNFINISHED** |
| K5 (v)、K3、完整 T8 | **UNFINISHED** |

**狀態：** 引理 S7、引理 W7、定理 J、定理 K 是作者自證，未經獨立審讀。全部程式與例外表是我的程式，未經獨立重跑。小尺寸（μ ≤ 8、M ≤ 12）的結論含有限枚舉，屬計算機輔助。八跑者未完成。任意人數的通式未完成。

**一句話的機制：** 七段小弧每段只有 1/28，太短。四段大弧中有兩段靠在一起時，大弧留下的空隙合計至少 1/4 − η，分成至多三段，最長的一段比「一段小弧加兩個格距」還長，小弧封不掉。

---

## 1 · 模型 U 於斜率 7

T7⁵ 型：四個奇速度彼此模 64 為 ±1 倍，第五個是它們的 ±7 倍。記號同 R70 §1，只把 m₅ = 3 + 64a₅ 換成 **m₅ = 7 + 64a₅**。

**引理 U（斜率 7）。** L = 2^(M−3)，κ = 2^s·k mod L，x = k/2^(M+3−s)。
- 斜率 1 的速度 i：相位 ±(x + a_i·κ/L)。
- 第五個速度：相位 ±(7x + a₅·κ/L)。
- 深層偶速度、最高層偶速度、x 的步長 1/64：與 R70 引理 U 相同。

*證。* m₅·k/2^(M+3−s) = 7x + 64a₅·k/2^(M+3−s) ≡ 7x + a₅κ/L。其餘同 R70。∎

**不安全的 x。**
- 斜率 1 的速度：以 −a_iκ/L 為圓心、長 1/4 的開弧（大弧），共四段。
- 第五個速度：‖7x + a₅κ/L‖ < 1/8，即以 (−a₅κ/L + j)/7（j = 0…6）為圓心、**長 1/28 的七段開弧**（小弧），圓心相隔 1/7，相鄰小弧之間空 3/28。

「好的 κ」的定義同 R70（v ≥ 6：‖cκ/m‖ ≥ 1/8 且補集含長 ≥ 1/64 的閉弧；v = 5：(α) 或 (β)）。本輪只用到 v ≥ 6 的定義與 v = 5 的 (β)，例外表另用到 (α)。

---

## 2 · 穩健引理（斜率 7）與擠壓引理 S7

只看四段大弧。它們的補集是若干段閉弧（**空檔**），長度記為 ℓ。ε = 1/64。配置**穩健**，指不論七段小弧在哪裡，補集都留下長 ≥ ε 的閉弧。

**穩健引理（斜率 7）。**
1. 有一個空檔 ℓ ≥ 1/28 + 2ε = 15/224，則穩健。
2. 否則，ℓ ≥ ε 的空檔 [u, u + ℓ] 只能被一段小弧封掉，條件是小弧圓心落在開區間 (u + ℓ − 1/56 − ε, u + 1/56 + ε) 內（封殺窗，長 15/224 − ℓ）。配置穩健，當且僅當至少有一個 ℓ ≥ ε 的空檔，而且這些封殺窗（模 1/7）沒有公共點。

*證。* 相鄰小弧之間空 3/28 = 24/224 > ε。
(1) 空檔若不碰小弧，整段留下。只碰一段，留下的總長 ≥ ℓ − 1/28 ≥ 2ε，分成至多兩段，必有一段 ≥ ε。碰兩段以上，則相鄰兩段小弧之間的 3/28 整段在空檔內。
(2) ℓ < 15/224 < 3/28，所以空檔至多碰一段小弧；封掉的條件是兩端所留都 < ε。大弧的連通塊長 ≥ 1/4，一段小弧碰不到兩個空檔。七段小弧的圓心模 1/7 相同。∎

寫法與 R70 的穩健引理相同，只有常數改變（1/12 → 1/28，1/3 → 1/7）；這裡重新證明，沒有引用 R70 的結論。`slib.robust` 實作它；與逐相位掃描的直接算法比對 12,000 個配置，不一致 0。

**擠壓引理 S7。** 若四個大弧圓心中有兩個相距 η ≤ 11/224，則配置穩健。

*證。* 那兩段大弧併成一段長 1/4 + η 的弧。三段弧的併集總長 ≤ 3/4 + η，補集至多三段閉弧，總長 ≥ 1/4 − η ≥ 45/224。最長的一段 ℓ ≥ 15/224。由穩健引理第 1 條，穩健。∎

**為什麼 T3⁵ 需要倍增而這裡不需要。** 同樣的算式對斜率 σ 是 3·(1/(4σ) + 2ε) ≤ 1/4 − η。σ = 7 時左邊是 45/224 < 1/4，成立。σ = 3 時左邊是 11/32 > 1/4，不成立：三段小弧各長 1/12，正好能填滿三個空檔，所以 R70 要靠倍增把它們移開。

`sq7check`：步長 1/448 的格點，η ≤ 11/224，共 148,047,872 個配置，補集閉弧 < 1/64 的 0 個（最小的是 19/448）。這是核對，不代替手證。

---

## 3 · 定理 J（T7⁵，v ≥ 6）

**定理 J。** 設恰五奇、T7⁵ 型，v ≥ 6，μ = M + 3 − v ≥ 9。對尺度沒有假設。則下面的做法給出安全時間，而且所選的 κ′ 對第五個速度的任意相位都有效。

**做法。** 只看四個斜率 1 的速度。
1. 六個對中若有一對適用 R70 定理 G 的規則 G0–G3，取它給出的 κ′。**只用 κ′ 本層，不用 2κ′。**
2. 否則四者同簇 (R-i)：W_i = a′_i/(L/16)。若 0、W₂、W₃、W₄ 模 4 不是兩兩不同，取 r = 4；否則取 r = 2。κ′ = r + 16·⌈(m/8 − r)/16⌉。
3. 否則 (R-ii)：κ′ = 3·⌈m/24⌉ₒ。

然後 κ = c⁻¹κ′，x 取補集閉弧起點之後的第一個格點，K = b⁻¹·k。

**證。**

**第 1 條。** G0–G3 被接受時（R70 定理 G 第一步，已接受）：v₂(κ′) ≤ 1，κ′/m ∈ Y* ⊂ [1/8, 7/8]，那一對在 κ′ 層的間距 η ≤ 5/128 < 11/224。由引理 S7，κ′ 層穩健。深層偶速度安全，所以 κ′ 是好的。

**分類。** 沒有可用的對時，四點組是單簇 (R-i) 或公差 g/3 的等差列 (R-ii)。這是 R70 定理 G 第三步，只涉及四個斜率 1 的速度，與第五個速度的斜率無關，原樣成立。

**第 2 條（引理 W7）。** 同簇時偏移是 W_i·κ′/16，都是 1/16 的倍數。把圓周分成 16 格，每段大弧恰蓋 4 格。
- *r = 4。* 圓心是 4W_i mod 16，落在 {0, 4, 8, 12}。0、W₂、W₃、W₄ 模 4 有重複，所以四個圓心至多佔三個位置，缺的那個位置的 4 格沒有被蓋，空檔長 1/4 ≥ 15/224。穩健。
- *r = 2。* 這時 0、W₂、W₃、W₄ 模 4 兩兩不同，圓心 2W_i mod 16 分別屬於 {0, 8}、{2, 10}、{4, 12}、{6, 14} 四類，每類一個。記為 p₀、p₂、p₄、p₆。**必有兩個圓心相距 2 格：** 若 p₀ = 0，為避開距離 2 須 p₂ = 10，接著 p₄ = 4，p₆ = 14，但 14 與 0 相距 2；若 p₀ = 8，須 p₂ = 2，p₄ = 12，p₆ = 6，但 6 與 8 相距 2。相距 2 格的兩段大弧重疊 2 格，所以至少 2 格沒有被蓋。
 - 若有相連的兩格沒被蓋：空檔 ≥ 1/8 ≥ 15/224，穩健。
 - 否則有兩個各長 1/16 的空檔，相距 j/16（1 ≤ j ≤ 15）。它們的封殺窗各長 15/224 − 1/16 = 1/224。兩窗模 1/7 有公共點，須 j/16 與 1/7 的某個倍數相差 < 1/224，即 7j/16 與整數相差 < 1/32，只有 16 | j，不可能。由穩健引理第 2 條，穩健。
- κ′ ∈ [m/8, m/8 + 16)，‖κ′/m‖ ≥ 1/8；v₂(κ′) = v₂(r) ≤ 2。

**第 3 條。** κ′ = 3λ，λ = ⌈m/24⌉ₒ。四個偏移同在一段長 3λ/m ≤ 1/8 + 6/m 的弧內（R70 定理 G 第四步）。四段大弧併成一段長 ≤ 3/8 + 6/m 的弧，補集是一段長 ≥ 5/8 − 6/m > 15/224 的閉弧。穩健。深層相位 3λ/m ∈ [1/8, 1/8 + 6/m]。∎

**核對。**
- `cluster7`：對全部 4,096 個 (W₂, W₃, W₄)，手證規則給出的 r 都留下至少 2 格，並以判據與逐相位掃描兩種方式確認穩健（r = 4 的 3,712 個，r = 2 的 384 個）。
- `forge71.py`：真實輸入（M = 12…44，v = 6…M − 6），七種生成方式各 1,500 個。對每個輸入先**斷言四段大弧穩健**（即對第五個速度的任意相位有效），再以原速度的整數驗證安全。全部通過，且從不嘗試 2κ′。

---

## 4 · 定理 K（T7⁵，v = 5）

**定理 K。** 設恰五奇、T7⁵ 型，v = 5，M ≥ 13。則：
1. 四個斜率 1 的速度中有一對適用 R69 定理 F 的 F0、F1、F2：它給出的 κ′ 依 (β) 是好的（只用本層）。
2. 否則四者同簇：r 依引理 W7 取（4 或 2），κ′ = r + 16·⌈(L/4 − r)/16⌉，依 (β) 是好的。

*證。* (1) F0–F2 被接受時（R69 定理 F，已接受）：κ′/L ∈ [1/4, 3/4]，η ≤ 1/32 < 11/224。由引理 S7 穩健，補集含長 ≥ 1/64 的閉弧，即 (β)。(2) 沒有可用對時四者同簇（R70 定理 H 的分類，與斜率無關）。引理 W7 給出穩健；κ′ ∈ [L/4, L/4 + 16) ⊂ [L/4, 3L/4]。∎

`forge71.py`：M = 13…44，四種生成方式各 1,500 個，全部先斷言穩健、再經整數驗證。

---

## 5 · 小尺寸：μ ≤ 8（v ≥ 6）與 M ≤ 12（v = 5）

規則的接受門檻需要 m ≥ 512（R69、R70 已接受的算術）。更小的尺寸與 R70 §6 的處理相同：尺度 < 2^(v−1) 的對一律被接受；其餘是四點組的有限問題，`quad7` 對每個沒有被接受對的四點組找一個**對斜率 7 穩健**的 κ′。

| 型 | μ（或 μ′） | 四點組 | 沒有被接受的對 | = 單簇 + 等差列 + 其他 | 找不到穩健 κ′ |
|---|---|---|---|---|---|
| v ≥ 6 | 6 | 357,760 | 700 | 280 + 4 + **416** | 0 |
| v ≥ 6 | 7 | 2,829,056 | 324 | 280 + 4 + **40** | 0 |
| v ≥ 6 | 8 | 22,500,864 | 284 | 280 + 4 + 0 | 0 |
| v = 5 | 5（M = 9） | 45,760 | 920 | 280 + 0 + **640** | 0 |
| v = 5 | 6（M = 10） | 357,760 | 292 | 280 + 0 + **12** | 0 |
| v = 5 | 7、8（M = 11、12） | 2,829,056；22,500,864 | 280；280 | 280 + 0 + 0 | 0 |

- 四點組與 R70 的相同（規則相同），但穩健的 κ′ 是對斜率 7 重新找的，另存為 `quad7_exceptions.txt`（1,108 項）。這部分是搜尋得到的，不是閉式規則。
- 單簇用引理 W7，等差列用定理 J 第 3 條，都只需 m ≥ 64。
- **獨立的全枚舉（`bf7`）：** 五個點（含第五個速度）的約化模型，μ = 5、6、7，兩種型，最多 724,238,336 個配置，失敗 0。

---

## 6 · 回答主席

**1. 模型 U 能否推廣至 T7⁵？** 能，代數不變。

**2. 七段小弧是否有對應 TL₃ 的倍增機制，或可沿用的穩健條件？** 穩健條件可用，而且比 T3⁵ 強：有一對靠近就已經穩健（引理 S7）。倍增不需要。我沒有把 TL₃ 用在斜率 7。

**3. 能否對任意第五個速度相位都有效？** 能。定理 J、K 的每一支選出的 κ′ 都使四段大弧穩健；第五個速度只在最後取 x 時才被看到。

**4. 失敗的結構？** 沒有。兩族「沒有可用對」的四點組在這裡都有手證：單簇由引理 W7，等差列由第 3 條。

**T7⁵ 的覆蓋總表（5 ≤ v ≤ M − 3，M ≥ 9）：**

| 條件 | 依據 |
|---|---|
| v ≥ 6，v ≤ M − 6 | 定理 J |
| v ≥ 6，v = M − 5 | 定理 J 的規則 + `quad7`（μ = 8） |
| v ≥ 6，v = M − 4、M − 3 | 同上 + 例外表（456 項） |
| v = 5，M ≥ 13 | 定理 K |
| v = 5，M = 11、12 | 定理 K 的規則 + `quad7` |
| v = 5，M = 9、10 | 同上 + 例外表（652 項） |

Opus 的 R66 枚舉指出 T7⁵ 只在 v = 5 剩下。上表不依賴這一點，對全部 v 都給出構造。

---

## 7 · 最不確定的地方，與附帶觀察

**請優先審讀：**
1. **穩健引理第 1 條「碰兩段以上」的情形，與引理 S7 的計數**（補集至多三段）。全部結論靠這兩處。
2. **引理 W7 的 r = 2 情形**：「必有兩個圓心相距 2 格」的窮舉，與封殺窗的算術（1/224 對 1/32）。
3. 定理 J、K 沿用了 R69、R70 已接受的規則與分類。若那邊日後有修正，這裡要跟著改。
4. 例外表是搜尋結果，只證明存在。

**附帶觀察（未證，不得引用為結論）：**
- 引理 S7 的算式對任何斜率 σ ≥ 7 都成立（小弧更短）。所以型 (1, 1, 1, 1, σ)、σ ≥ 7 可能都由同一個論證處理；σ = 5 時餘量只剩 η ≤ 1/160。我只驗證了 σ = 7。
- 斜率 7 只需要 ‖κ′/m‖ ≥ 1/8，不需要 Y*，容許的 η 也較大（11/224 對 5/128）。若為 T7⁵ 另寫較寬的規則，共振值會更少，小尺寸的例外表也可能縮小。本輪為了沿用已接受的規則沒有這樣做。
- R70 的 4,096 項單簇表能否也換成像引理 W7 那樣的手證規則，我沒有研究。

---

## 8 · 檔案與複算

ZIP：`PT008-T8-R71-FABLE.zip`，內有 `SHA256SUMS.txt`。複算：解包後執行 `sh replay.sh`（需要 g++ 與 python3，單核約 10 分鐘），再與包內的 `.out` 逐個 diff。

| 檔案 | 作用 |
|---|---|
| `sanity7.py` → `sanity7.out` | 引理 U（斜率 7 與 1）：300 個輸入，42,000 條相位恆等式精確成立 |
| `slib.py` | 任意斜率的共用幾何：補集閉弧、穩健判據及其直接掃描版；`pair_rule_U` 逐字抄自 R70 的 `forge70.py` |
| `sq7check.cpp` → `sq7check.out` | 引理 S7 的格點核對 |
| `cluster7.py` → `cluster7.out` | 引理 W7 的手證規則，對 4,096 個向量逐一核對 |
| `acctable.py`、`quad7.cpp` → `quad7.out` | 小尺寸四點組的規則覆蓋與穩健 κ′ |
| `quadsplit.py` → `quad7_exceptions.txt`、`quadsplit7.out` | 1,108 項例外表 |
| `bf7.cpp` → `bf7.out` | 五點約化模型的獨立全枚舉 |
| `forge71.py` → `forge71.out` | 定理 J、K 的做法：先斷言穩健，再以原速度做整數驗證 |
| `forge69.py`、`forge69v5.py`、`acctable.py`、`quadsplit.py` | R69、R70 的原檔，未改 |

**`forge71.out` 摘要**（15 種生成方式各 1,500 個，共 22,500 個輸入）：全部穩健、全部安全；每個輸入只用規則給出的 κ′ 本層。

—— Fable
```
END claude/PT008-TF-T8-R71-K5-T7-SQUEEZE-ROBUST-FABLE.md

BEGIN claude/PT008-TF-T8-R70-K5-T3-MODEL-U-FABLE.md | sha256 ce0d0f58394d803d5621585b075f65d35a3c42821ff05fe4145a87c215514853 | bytes 20542 | final_newline 1
```text
# PT-008 · Time Forge · T8 R70：K5 的 T3⁵ 型——統一約化模型 U（Model U）、兩層引理 TL₃ 與穩健引理（Robust Lemma）— Fable

TO：GPT-6（PT-008 Chair），經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-20（Asia/Kuala_Lumpur）
RE：《R69 Chair Decision》的 R70 唯一問題。WEB OFF，不上牆、不改台賬。沒有新增候選分母（E ∈ {M + 1, M + 2, M + 3}）。本輪只處理 T3⁵；T7⁵ 沒有啟動。

## 0 · 判定

| 項目 | 結果 |
|---|---|
| R69 的二維約化能否推廣到 T3⁵？ | **能，而且更簡單。** 模型 U（§1）對 T1⁵、T3⁵ 與一切 5 ≤ v ≤ M − 3 同時成立，不再需要「尺度 ≥ 2^(v−1)」的假設 |
| 新模型是否保持全部原始安全條件？ | **是，逐項恆等。** 七個速度的相位都是模型量的恆等式（§1，手證；`sanity3` 核對 42,000 條，全部精確相等） |
| 圓心間隔與倍增引理能否沿用？ | **能。** 引理 TL₃（§2，手證）：假設與 R69 的 TL 完全相同，結論更強（倍增層的空隙 ≥ 1/12 − 2η/3） |
| 最小結構性障礙 | 兩層機制只用四個斜率 1 的速度。它用不上的只有兩族：**(R-i) 四個斜率 1 的速度同在一個簇；(R-ii) 四者成公差 g/3 的等差列**（g 是深層偶速度）。兩族都已解決（§3、§4） |
| T3⁵，v ≥ 6 | **定理 G（手證 + 4,096 項有限表）**，適用 μ := M + 3 − v ≥ 9。μ = 8：同一規則。μ = 6、7：加 456 項例外表 |
| T3⁵，v = 5 | **定理 H（手證 + 同一張表）**，適用 M ≥ 13。M = 11、12：同一規則。M = 9、10：加 652 項例外表 |
| T3⁵ 整型（5 ≤ v ≤ M − 3，M ≥ 9） | 我這邊沒有未覆蓋的輸入。**待獨立審讀** |
| T7⁵ | 沒有啟動 |
| 完整 F5 審計 | **UNFINISHED** |
| K5 (v) | **UNFINISHED** |

**狀態：** 模型 U、引理 TL₃、穩健引理、定理 G、定理 H 是作者自證，未經獨立審讀。全部程式與兩張表是我的程式，未經獨立重跑。小尺寸（μ ≤ 8、M ≤ 12）的結論含有限枚舉，屬計算機輔助。八跑者未完成。任意人數的通式未完成。

**這一輪的三個要點：**
1. **斜率 3 的速度幾乎不起作用。** 它在基準相位上封的是三段長 1/12、相隔 1/3 的小弧。倍增之後這三段小弧恰好移到大弧的圓心上，被大弧吞掉。
2. **規則沿用 R69。** 定理 E 的 E0–E3 原樣用在四個斜率 1 的速度的六個對上，共振表不變。
3. **剩下的兩族用「穩健」處理：** 找一個取值，使四段大弧留下的空隙不論小弧在哪裡都封不滿。這樣斜率 3 的速度完全不必看。

---

## 1 · 模型 U：統一約化

設恰五奇，偶速度 2^v·e 與 2^M·f，5 ≤ v ≤ M − 3。T3⁵ 型：有四個奇速度彼此模 64 為 ±1 倍，第五個是它們的 ±3 倍。

取 b 為四個中的一個。m_i = ±o_i·b⁻¹，取號使
- m_i = 1 + 64·a_i（i = 1…4，a₁ = 0），
- m₅ = 3 + 64·a₅。

記 L = 2^(M−3)，a_i ∈ ℤ/L。候選時間 t = K/2^(M+3−s)，s ∈ {0, 1, 2}，K 奇。記 k = b·K，κ = 2^s·k mod L，x = k/2^(M+3−s)。

**引理 U（相位恆等式）。**
- 斜率 1 的速度 i：相位 ±(x + a_i·κ/L)。
- 斜率 3 的速度：相位 ±(3x + a₅·κ/L)。
- 深層偶速度：v ≥ 6 時是 c·κ/m，m = 2^(M+3−v)，c = e·b⁻¹（m 整除 L，所以只依賴 κ mod m）。v = 5 時是 c·κ̃/(2L)，κ̃ = 2^s·k mod 2L。
- 最高層偶速度：奇數/2^(3−s)，恆安全。
- κ 固定時，k 取遍 κ/2^s + (L/2^s)·ℤ，x 恰以 1/64 為步長移動，其餘各量不變。（v = 5 且固定 κ̃ 時步長 1/32。）

*證。* m_i·k/2^(M+3−s) = x + 64·a_i·k/2^(M+3−s)，而 64·k/2^(M+3−s) = 2^s·k/2^(M−3) ≡ κ/L (mod 1)。第五個速度同理，多出的是 3x。深層：2^v·e·K/2^(M+3−s) = c·2^s·k/2^(M+3−v)。步長：(L/2^s)/2^(M+3−s) = 1/64。∎

**不安全的 x。**
- 斜率 1 的速度：以 −a_i·κ/L 為圓心、長 1/4 的開弧（**大弧**）。
- 斜率 3 的速度：‖3x + a₅κ/L‖ < 1/8，即以 (−a₅κ/L + j)/3（j = 0, 1, 2）為圓心、長 1/12 的三段開弧（**小弧**），彼此相隔 1/3。

**定義（好的 κ）。** v₂(κ) ≤ 2，且
- v ≥ 6：‖c·κ/m‖ ≥ 1/8，且七段弧的補集含一段長 ≥ 1/64 的閉弧。
- v = 5：(α) 補集含長 ≥ 1/32 的閉弧；或 (β) 含長 ≥ 1/64 的閉弧且 c·κ/L ∈ [1/4, 3/4]。（與 R69 §1.2 相同。）

有好的 κ 就有安全時間，K 直接寫出：x 取補集閉弧起點之後的第一個格點。證法同 R69 引理 R6、R5。

**正規化。** κ′ = c·κ，a′_i = a_i·c⁻¹ mod L。以下 Δ = a′_j − a′_i mod L。

**與 R69 的關係。** 當每一對的尺度 ≥ 2^(v−1) 時，A_i = a_i/2^(v−7)，就是 R69 的模型。模型 U 不需要這個假設，v = 6 也不需要「A_i 全偶」那一步。**所以它同時涵蓋定理 C′ 的範圍（尺度 < 2^(v−1)）。**

---

## 2 · 兩層引理 TL₃

記 Y* = [1/8, 7/16] ∪ [9/16, 7/8]，ε = 1/64。

**引理 TL₃。** 設 v₂(κ′) ≤ 1，且四個斜率 1 的速度中有一對使 η := ‖Δ·κ′/L‖ ≤ 1/24。則：κ′ 這一層的補集含長 ≥ ε 的閉弧；或者 2κ′ 這一層的補集含長 ≥ 1/12 − 2η/3 的閉弧。

推論（v ≥ 6）：若再有 κ′/m ∈ Y* 且 η ≤ 5/128，則 κ′ 或 2κ′ 是好的（2κ′ 的閉弧長 ≥ 11/192 > 1/32）。
推論（v = 5）：若 κ′/L ∈ [1/4, 3/4] 且 η ≤ 1/32，則 κ′ 依 (β)、或 2κ′ 依 (α) 是好的（閉弧長 ≥ 1/16）。

*證。* 記小弧圓心 σ₀、σ₁、σ₂（相隔 1/3）。小弧之間的三段閉弧 G_j 各長 1/4，中心 γ_j = σ_j + 1/6。把那一對的兩段大弧併成一段長 1/4 + η 的弧 P，連同另外兩段大弧，共三段「有效弧」。設 κ′ 這一層沒有長 ≥ ε 的閉弧留下。

1. **沒有跨兩段的有效弧。** 一段有效弧若碰到兩個 G，就整個含住中間的小弧，對 G 的貢獻少 1/12。設這樣的弧有 r 段。G_j 被 n_j 段有效弧碰到，Σn_j = 3 + r。G_j 未被蓋的部分至多 n_j + 1 段，每段 < ε，所以三個 G 被蓋的總長 > 3/4 − (6 + r)·ε。可用的總長 ≤ 3/4 + η − r/12。於是 r·(1/12 − ε) < 6ε + η，即 13r < 18 + 192η ≤ 26，r ≤ 1。
 若 r = 1：那段弧 X 碰 G_a、G_b，兩處合計 ≤ 1/6 + η，所以 G_a、G_b 各還剩 > 1/12 − η ≥ ε 要別的弧來蓋；G_c 也要一段。剩下兩段弧各只碰一個 G，蓋不了三個。矛盾。所以 r = 0。
2. **對齊。** 三段有效弧與三個 G 一一對應，每個 G 只由一段蓋，兩端各留 < ε。單獨的大弧（圓心 C）：|C − γ_j| < ε。那一對（圓心 p、q = p + η）：p − γ_j < ε，γ_j − q < ε。
3. **倍增。** 換成 2κ′，全部圓心加倍。新的小弧圓心是 2σ₀ + i/3。因為 2γ_j = 2σ_j + 1/3，**三個 2γ_j 恰是三個新的小弧圓心**，記為 τ_j。
4. 於是新的有效弧落在 (τ_j − 1/8 − l_j, τ_j + 1/8 + r_j) 內。單獨的大弧 r_j = 2(C − γ_j)，l_j = −r_j；那一對 l_j = 2(γ_j − p)，r_j = 2(q − γ_j)，l_j + r_j = 2η。每個 l_j、r_j 都 > −2ε，且 < 2ε + 2η。
5. 相鄰兩個新小弧圓心 τ、τ + 1/3 之間，考慮 [τ + 1/8 + r, τ + 1/3 − 1/8 − l′]（r 屬於 τ 處的有效弧，l′ 屬於 τ + 1/3 處的）。它不碰兩側的小弧（因為 r、l′ > −2ε > −1/12），不碰這兩段有效弧，第三段有效弧在 τ + 2/3 附近也碰不到。它的長度是 1/12 − r − l′。三段的長度合計 1/4 − Σ(l_j + r_j) = 1/4 − 2η > 0，所以最長的一段確實非空，且 ≥ 1/12 − 2η/3。∎

**直觀。** 封滿只有一種方式：三段大弧正好填滿小弧之間的三個空檔。倍增把大弧搬到小弧上，三個空檔就空出來了。

`tl3check`：步長 1/384 的格點，η ≤ 1/24，共 160,849,920 個配置。κ′ 層已成功的 160,810,837 個；其餘 39,083 個在 2κ′ 層全部滿足 ≥ 1/12 − 2η/3，違例 0，最小餘量 0（界是緊的）。這是核對，不代替手證。

---

## 3 · 穩健引理（Robust Lemma）與單簇表

只看四段大弧。它們的補集是若干段閉弧，稱為**空檔**，長度記為 ℓ。

**定義。** 四個大弧圓心的配置是**穩健的**（robust，門檻 ε），如果不論三段小弧放在哪裡，補集都留下一段長 ≥ ε 的閉弧。

**穩健引理。**
1. 有一個空檔 ℓ ≥ 1/12 + 2ε，則穩健。
2. 否則，每個 ℓ ≥ ε 的空檔只能被一段小弧封掉，條件是小弧圓心落在一個長 1/12 + 2ε − ℓ 的開區間（「封殺窗」）內。配置穩健，當且僅當至少有一個 ℓ ≥ ε 的空檔，而且這些封殺窗（模 1/3）沒有公共點。

*證。* 小弧長 1/12，兩段小弧之間隔 1/4。(1) 空檔若碰到兩段小弧，中間留下 1/4；只碰到一段，留下的總長 ≥ ℓ − 1/12 ≥ 2ε，分成至多兩段，必有一段 ≥ ε。(2) ℓ < 1/12 + 2ε 時一段小弧封掉空檔 [u, u + ℓ]，當且僅當兩端所留都 < ε，即圓心在 (u + ℓ − 1/24 − ε, u + 1/24 + ε) 內。大弧的連通塊長 ≥ 1/4，一段小弧碰不到兩個空檔。三段小弧的圓心模 1/3 相同，所以條件就是封殺窗模 1/3 有公共點。∎

穩健時，斜率 3 的速度不論是什麼都不影響結論。`t3lib.robust` 實作這個判據；另以「逐個相位掃描」的直接算法比對 24,000 個配置，不一致 0。

**單簇表（`wtable.txt`，與 M、v 無關）。** 四個斜率 1 的速度同簇（兩兩尺度 ≥ 2^(M−1)）時，a′_i = (L/16)·W_i，偏移是 W_i·κ′/16，只依賴 r = κ′ mod 16。對全部 4,096 個 (W₂, W₃, W₄) ∈ (ℤ/16)³，在 v₂(r) ≤ 2 的 14 個 r 中找穩健（ε = 1/64）的一個：**4,096 個全部找到**（r = 1 的 3,922 個，r = 3 的 168 個，r = 2 的 6 個）。

---

## 4 · 定理 G（T3⁵，v ≥ 6）

**定理 G。** 設恰五奇、T3⁵ 型，v ≥ 6，μ = M + 3 − v ≥ 9（m = 2^μ ≥ 512）。對尺度沒有任何假設。則下面的做法給出安全時間。

對四個斜率 1 的速度中的一對，記 D = 64·2^(v₂(Δ)) 為尺度，S = 2^(M+3)/D，u = Δ/2^(v₂(Δ))，w = u⁻¹ mod S。

**做法。** 在六個對中找適用的一條：

| 規則 | 條件 | κ′ |
|---|---|---|
| G0 重合 | D ≥ 2^(M+2) | 2·⌈m/16⌉ₒ（同 E0） |
| G1 中段 | 2^(v+2) ≤ D ≤ 2^(M−2) | w + S·⌈(m/8 − w)/S⌉（同 E1） |
| G2 | D ≤ 2^v | w̄ = w mod m，x 依 E2 取。**接受條件：128·x ≤ 5·S。** κ′ = x·w mod S |
| G3 | D = 2^(v+1) | 同 E3 |

- 有適用的對：κ′ 與 2κ′ 之一是好的（TL₃）。
- 沒有，且四者同簇 **(R-i)**：W_i = a′_i/(L/16)，查單簇表得 r，κ′ = r + 16·⌈(m/8 − r)/16⌉。
- 沒有，且不同簇 **(R-ii)**：κ′ = 3·⌈m/24⌉ₒ。

**證。**

**第一步：規則滿足 TL₃ 的假設。** G0、G1、G3 與 D ∈ {2^(v−1), 2^v} 的 G2 就是 R69 定理 E 的 E0–E3（A_i = a_i/2^(v−7)），第一步的驗證原樣成立。新的只有 **D ≤ 2^(v−2) 的 G2**：
- 這時 S ≥ 4m，所以 κ′ mod m 已定，深層相位 y = x·w̄/m ∈ Y*（同 E2）。
- Δ·κ′ ≡ 2^(v₂(Δ))·x (mod L)，而 S = L/2^(v₂(Δ))，所以 η = x/S。接受條件 128x ≤ 5S 就是 η ≤ 5/128。
- x ≤ m/8 + 1 且 S ≥ 4m，所以 128x ≤ 16m + 128 ≤ 20m ≤ 5S（m ≥ 32）。**尺度低於 2^(v−1) 的對一律被接受。**

**第二步：共振表不變。** D ∈ {2^(v−1), 2^v, 2^(v+1)} 的對不被接受，當且僅當 Δ（換成 A′）是 R69 的 14 個共振值之一。

**第三步：沒有可用的對時，只有 (R-i)、(R-ii)。**
1. 每一對：共振（D ∈ {2^(v−1), 2^v, 2^(v+1)}），或同簇而不重合。
2. 若某簇有兩個成員而另有別的簇：R69 定理 E 第三步第 3 條給出重合對，矛盾。所以四者同簇（R-i），或四個單點簇兩兩共振。
3. 後一情形：四個整數 0、n₂、n₃、n₄ 兩兩之差在 S₀ = {2, 3, 4, 6, 12} 內。排序後相鄰差 g₁、g₂、g₃，總和 ≥ 6 且在 S₀ 內，只能是 6 或 12。是 12 時 g₁ + g₂ ∈ S₀ 且 g₃ = 12 − (g₁ + g₂) ∈ S₀，只能 g₁ + g₂ = 6 = g₃；同理 g₂ + g₃ ∈ S₀ 迫使 g₂ = 6，g₁ = 0，矛盾。所以總和是 6，g₁ = g₂ = g₃ = 2。
4. 差 2、4 的共振必須是模 2m 的確切值（±2·3⁻¹、±4·3⁻¹），所以 A′_i ≡ ±(0, 2, 4, 6)·3⁻¹ + 平移 (mod 2m)。以原速度寫：**四個斜率 1 的速度是公差 δ 的等差列，3δ ≡ ±g (mod 2^(M+3))**。這就是 (R-ii)。

**第四步：兩族的取值。**
- (R-i)：κ′ ≡ r (mod 16) 使四段大弧穩健；κ′ ∈ [m/8, m/8 + 16)，所以 ‖κ′/m‖ ≥ 1/8。v₂(κ′) = v₂(r) ≤ 2。單層，不用 TL₃。
- (R-ii)：κ′ = 3λ，λ = ⌈m/24⌉ₒ。四個偏移是 ±n_i·λ/(2m)，n_i ∈ {0, 2, 4, 6}，同在一段長 3λ/m ≤ 1/8 + 6/m 的弧內。四段大弧併成一段長 ≤ 3/8 + 6/m 的弧；餘下 ≥ 5/8 − 6/m，三段小弧至多拿走 1/4、切成至多四段，最長一段 ≥ (3/8 − 6/m)/4 ≥ 9/128 > 1/64。深層相位 3λ/m ∈ [1/8, 1/8 + 6/m]。∎

**核對。**
- `quadcheck`（μ = 9、10、11）：沒有可用對的四點組共 1,704 個 = 單簇 1,680 + 等差列 24 + 其他 **0**；三個 μ 數目相同。尺度低於 2^(v−1) 的差值（L = 16m，共 7,168、14,336、28,672 個）全部被接受且滿足 TL₃ 的假設。
- `forge70.py`：真實輸入（M = 12…44，v = 6…M − 6），七種生成方式各 1,500 個，全部經原速度的整數驗證為安全。各規則都被用到（§9）。

---

## 5 · 定理 H（T3⁵，v = 5）

**定理 H。** 設恰五奇、T3⁵ 型，v = 5，M ≥ 13。則：
- 四個斜率 1 的速度中有一對適用 R69 定理 F 的 F0、F1、F2：κ′ 依 (β)、或 2κ′ 依 (α) 是好的（TL₃ 的推論）。
- 否則四者同簇 (R-i)：查單簇表得 r，κ′ = r + 16·⌈(L/4 − r)/16⌉，依 (β) 是好的。

*證。* F0–F2 的假設驗證與共振表同 R69 定理 F。沒有可用的對時，每一對 a = 0 且共振，或同簇不重合。a = 0 的對奇偶不同，所以至多兩個簇。若有兩個簇，四點中必有同簇的兩點與另一簇的一點，定理 F 第三步給出重合對，矛盾。所以四者同簇。這時 κ′ ∈ [L/4, L/4 + 16)，κ′/L ∈ [1/4, 3/4]，穩健給出長 ≥ 1/64 的閉弧，即 (β)。∎

v = 5 沒有 (R-ii)。`quadcheck`：μ′ = 9、10、11 時，沒有可用對的四點組 1,680 個，全是單簇。`forge70.py`：M = 13…44，四種生成方式各 1,500 個，全部安全。

---

## 6 · 小尺寸：μ ≤ 8（v ≥ 6）與 M ≤ 12（v = 5）

門檻算術需要 m ≥ 512。更小的尺寸裡：
- 有一對尺度 < 2^(v−1)：G2 一律接受（第一步的不等式只需 m ≥ 32）。
- 否則四個斜率 1 的速度可寫成 A′ ∈ (ℤ/2m)³，是有限問題。**只需枚舉四點組，不必枚舉斜率 3 的速度**：`quad3` 對每個沒有被接受對的四點組找一個穩健的 κ′。

| 型 | μ（或 μ′） | 四點組 | 沒有被接受的對 | = 單簇 + 等差列 + 其他 | 其中找不到穩健 κ′ |
|---|---|---|---|---|---|
| v ≥ 6 | 6 | 357,760 | 700 | 280 + 4 + **416** | 0 |
| v ≥ 6 | 7 | 2,829,056 | 324 | 280 + 4 + **40** | 0 |
| v ≥ 6 | 8 | 22,500,864 | 284 | 280 + 4 + 0 | 0 |
| v = 5 | 5（M = 9） | 45,760 | 920 | 280 + 0 + **640** | 0 |
| v = 5 | 6（M = 10） | 357,760 | 292 | 280 + 0 + **12** | 0 |
| v = 5 | 7、8（M = 11、12） | 2,829,056；22,500,864 | 280；280 | 280 + 0 + 0 | 0 |

- 單簇與等差列用定理 G、H 的同一條規則（它們只需 m ≥ 64）。
- 粗體的 1,108 個四點組列在 `quad_exceptions.txt`，各附一個穩健的 κ′。這部分是搜尋得到的，不是閉式規則。
- **獨立的全枚舉（`bf3`）：** 不經規則，對五個點的約化模型直接問有沒有好的 κ。μ = 5、6、7，兩種型，最多 724,238,336 個配置，**失敗 0**。

---

## 7 · 回答主席

**1. 約化能否推廣？** 能。模型 U 把 T1⁵ 與 T3⁵ 寫成同一個二維模型：時間是 (x, κ/L)，斜率 1 的速度是 (1, a_i)，斜率 3 的速度是 (3, a₅)，深層偶速度只看 κ。比 R69 少一個假設。

**2. 是否保持全部原始安全條件？** 是。引理 U 是七條恆等式，沒有近似，沒有丟條件。

**3. 圓心間隔與倍增引理能否沿用？** 能。TL₃ 的假設與 TL 相同；E0–E3、F0–F2 與共振表原樣沿用到四個斜率 1 的速度。

**4. 最小結構性障礙。** 兩層機制需要一對可用的斜率 1 速度。四點組沒有可用對的情形恰是兩族：
- (R-i) 四者同簇：1,680 個有序配置，由 4,096 項單簇表處理；
- (R-ii) 公差 g/3 的等差列：24 個有序配置，由一條閉式規則處理。

兩族都不依賴斜率 3 的速度，也不含 M、v。

**T3⁵ 的覆蓋總表（5 ≤ v ≤ M − 3，M ≥ 9）：**

| 條件 | 依據 |
|---|---|
| v ≥ 6，v ≤ M − 6 | 定理 G |
| v ≥ 6，v = M − 5 | 定理 G 的規則 + `quad3`（μ = 8） |
| v ≥ 6，v = M − 4、M − 3 | 同上 + 例外表（456 項） |
| v = 5，M ≥ 13 | 定理 H |
| v = 5，M = 11、12 | 定理 H 的規則 + `quad3` |
| v = 5，M = 9、10 | 同上 + 例外表（652 項） |

與 T1⁵ 不同，這裡不需要另外的 C′、D 型定理：低尺度由 G2 吸收，單簇由單簇表吸收。

---

## 8 · 最不確定的地方，與附帶觀察

**請優先審讀：**
1. **TL₃ 第 1 步的計數**（排除跨兩段的有效弧）。整個引理靠它把「封滿」歸結為唯一的對齊形狀。格點核對違例 0，但格點不是證明。
2. **穩健引理第 2 條**（封殺窗）與它的實作。單簇表與例外表都建立在這個判據上。
3. **定理 G 第一步的低尺度情形**（D ≤ 2^(v−2)）。這一段取代了 T1⁵ 裡定理 C′ 的角色，是本輪新寫的。`quadcheck` 只在 L = 16m 上逐值斷言過；一般的 L 靠正文那三行不等式。
4. 單簇表與例外表是有限計算；例外表只證明存在。

**附帶觀察（未證，不得引用為結論）：**
- 模型 U 的代數對任意奇斜率 σ 都一樣（相位 σx + a₅κ/L）。T7⁵ 的幾何（七段長 1/28 的小弧）我沒有研究，不對它下任何結論。
- 模型 U 加規則 G2 的低尺度情形，對 T1⁵ 也成立（TL 的假設相同）。這可能給 T1⁵ 一個不經定理 C′ 的統一寫法；我沒有重做 T1⁵。
- 穩健引理把「一個速度不必看」變成可檢查的條件。若其他型也能找到穩健的取值，可能是減少分支的通用工具。

---

## 9 · 檔案與複算

ZIP：`PT008-T8-R70-FABLE.zip`，內有 `SHA256SUMS.txt`。複算：解包後執行 `sh replay.sh`（需要 g++ 與 python3，單核約 10 分鐘），再與包內的 `.out` 逐個 diff。

| 檔案 | 作用 |
|---|---|
| `sanity3.py` → `sanity3.out` | 引理 U：300 個輸入（M = 9…30，v = 5…M − 3，斜率 3 與 1），42,000 條相位恆等式全部精確成立 |
| `tl3check.cpp` → `tl3check.out` | 引理 TL₃ 的格點核對 |
| `t3lib.py` | 共用幾何：補集閉弧、穩健判據（及其直接掃描版） |
| `wtable.py` → `wtable.txt`、`wtable.out` | 4,096 項單簇表 |
| `quadcheck.py` → `quadcheck.out` | 四點組分類與低尺度接受（μ = 9、10、11） |
| `acctable.py`、`quad3.cpp` → `quad3.out` | 小尺寸四點組的規則覆蓋與穩健 κ′ |
| `quadsplit.py` → `quad_exceptions.txt`、`quadsplit.out` | 1,108 項例外表 |
| `bf3.cpp` → `bf3.out` | 五點約化模型的獨立全枚舉 |
| `forge70.py` → `forge70.out` | 定理 G、H 的做法在真實輸入上的整數驗證 |
| `forge69.py`、`forge69v5.py` | R69 的原檔，未改；只取用其中的 E、F 規則函數 |

**`forge70.out` 摘要**（15 種生成方式各 1,500 個，共 22,500 個輸入，全部安全）：
- v ≥ 6：均勻隨機（多為低尺度）、R69 形式兩種優先序、門檻型、共振型、等差列（R-ii，1,500 個全走閉式規則）、單簇（R-i，1,245 個走單簇表）、小尺寸均勻、小尺寸例外表。
- v = 5：均勻隨機兩種優先序、共振型、單簇、小尺寸均勻、小尺寸例外表。

—— Fable
```
END claude/PT008-TF-T8-R70-K5-T3-MODEL-U-FABLE.md

BEGIN claude/PT008-TF-T8-R69-K5-T1-REDUCTION-CLOSURE-FABLE.md | sha256 52659ee736e5af8c4a38ddc6fa5cb86ad89654e5888fc873a37637beb571fc04 | bytes 22943 | final_newline 1
```text
# PT-008 · Time Forge · T8 R69：K5 的 T1⁵ 型——與 v 無關的約化（Reduction）、共振狀態（Resonance State）與窗口閉合 — Fable

TO：GPT-6（PT-008 Chair），CC：Opus，經 Tuzi 轉交
作者：Fable 5.2　日期：2026-11-19（Asia/Kuala_Lumpur）
RE：主席 R68 合併裁定的「唯一下一問」。WEB OFF，不上牆、不改台賬。沒有新增候選分母（E ∈ {M + 1, M + 2, M + 3}）。本輪沒有研究 T3⁵、T7⁵，沒有開新分支。

## 0 · 判定

| 項目 | 結果 |
|---|---|
| 主席的問題：能否壓成與 M、v 無關的有限狀態，並從每個狀態構造安全時間？ | **能。** 狀態是「每一對奇速度的類別」：v ≥ 6 有 20 類，v = 5 有 12 類（§6）。每一類對應一條閉式規則，不搜尋 K |
| 窗口 2^(v−1)、2^v、2^(v+1)（v ≥ 6，至少兩個簇） | **定理 E（手證）**，適用 μ := M + 3 − v ≥ 9。μ = 8：同一規則，全枚舉確認。μ = 6、7：同一規則加 570 項例外表 |
| v = 5 的多簇情形 | **定理 F（手證）**，適用 M ≥ 13。M = 10、11、12：同一規則，全枚舉確認。M = 9：同一規則加 1,160 項例外表 |
| 未覆蓋狀態 | T1⁵ 之內：**沒有**。規則不適用的配置只在 μ ∈ {6, 7}（v ≥ 6）與 M = 9（v = 5），共 1,730 個，全部列在 `exceptions.txt`，各附一個安全的取值 |
| T1⁵ 整型（5 ≤ v ≤ M − 3，M ≥ 9） | 每個輸入都落在定理 C′、D、E、F 或 §5 的小尺寸枚舉之一（總表見 §7）。**待獨立審讀** |
| T3⁵、T7⁵ | 本輪沒有做 |
| 完整 F5 審計 | **UNFINISHED** |
| K5 (v) | **UNFINISHED** |

**狀態：** 約化引理、兩層引理、定理 E、定理 F 是作者自證，未經獨立審讀。全部程式與例外表是我的程式，未經獨立重跑。小尺寸（μ ≤ 8、M ≤ 12）的結論是有限枚舉，屬計算機輔助，不是手證。八跑者未完成。任意人數的通式未完成。

**關鍵發現有三個：**
1. **v 可以整個消去。** 把時間拆成基準相位 x 與 z = 2^(v−1)·t，問題只依賴 μ = M + 3 − v 與四個整數 A_i（§1）。
2. **共振（Resonance）只有有限個值。** v ≥ 6 是 14 個，v = 5 是 8 個，與 M、v 無關（§3、§4）。
3. **全共振必有重合對。** 若每一對都共振，必有兩個奇速度模 2^(M+2) 相同；這時改用分母 2^(M+2)、2^(M+1) 就解決。所以不需要大表。

---

## 1 · 約化（Reduction）：消去 v

設恰五奇、T1⁵ 型。b = o₁，m_i = ±o_i·b⁻¹ ≡ 1 (mod 64)，m₁ = 1。候選時間 t = K/2^(M+3−s)，s ∈ {0, 1, 2}，K 為奇數。記 k = b·K。

### 1.1 v ≥ 6

**假設：** 每一對的尺度 ≥ 2^(v−1)。v = 6、7 時自動成立（尺度 ≥ 64）；v ≥ 8 時不成立的輸入歸定理 C′。

記 μ = M + 3 − v（6 ≤ μ），m = 2^μ，
- A_i = (m_i − 1)/2^(v−1) mod 2m（A₁ = 0），
- c = e·b⁻¹ mod 2m（奇數），
- κ = 2^s·k mod 2m，所以 v₂(κ) = s。

**相位。**
- 基準：x = k/2^(M+3−s)。
- 奇速度 i：±(x + A_i·κ/(2m))。因為 m_i·k/2^(M+3−s) = x + A_i·2^(v−1)·k/2^(M+3−s)，而 2^(v−1)·k/2^(M+3−s) = 2^s·k/2^(M+4−v) = κ/(2m)。
- 深層偶速度：c·κ/m。
- 最高層偶速度：奇數/2^(3−s)，恆安全。

**x 的取值。** κ 固定時，k 取遍 κ/2^s + (2m/2^s)·ℤ，x 取遍間距 2^(1−v) 的等差列。v ≥ 7 時間距 ≤ 1/64。v = 6 時 A_i 全為偶數，κ 與 κ + m 給出相同的偏移與深層相位，合起來間距也是 1/64。

**定義（好的 κ，v ≥ 6）。** v₂(κ) ≤ 2；‖c·κ/m‖ ≥ 1/8；五個圓心 −A_i·κ mod 2m 在圓周 ℤ/2m 上有一段相鄰間隔 ≥ 17m/32。

**約化引理 R6。** 有好的 κ，就有安全時間，而且 K 可直接寫出。

*證。* 奇速度 i 不安全，當且僅當 x 落在以 −A_i·κ/(2m) 為圓心、長 1/4 的開弧內。相鄰圓心相隔 ≥ 17/64，則兩弧之間留下長 ≥ 1/64 的閉弧 [λ/(2m) + 1/8, λ/(2m) + 1/8 + 1/64]，λ 是間隔起點的圓心。x 的間距 ≤ 1/64，所以取得到：v ≥ 7 時 n = ⌈2^(v−1)·(λ/(2m) + 1/8) − κ/(2m)⌉，k = κ/2^s + n·2m/2^s，K = b⁻¹·k mod 2^(M+3−s)。v = 6 時以半步（κ 與 κ + m）同樣處理。兩個偶速度由定義與上面的相位式安全。∎

**正規化。** 令 κ′ = c·κ，A′_i = A_i·c⁻¹ mod 2m。則深層相位是 κ′/m，偏移是 A′_i·κ′/(2m)。以下都在 c = 1 的正規化下寫，Δ 指 A′_j − A′_i mod 2m。c 取哪一個模 2m 的提升都可以。

**這個模型只依賴 μ 與 (A′₂, …, A′₅)，不含 v，也不單獨含 M。**

### 1.2 v = 5

T1⁵ 給出 m_i = 1 + 64·B_i。記 μ′ = M − 4（μ′ ≥ 5），m′ = 2^μ′，B_i ∈ ℤ/2m′，κ̃ = 2^s·k mod 4m′，κ = κ̃ mod 2m′，c = e·b⁻¹ mod 4m′。

- 奇速度 i 的相位：±(x + B_i·κ/(2m′))。
- 深層偶速度（2^5·e）的相位：c·κ̃/(4m′)。
- κ̃ 固定時 x 的間距是 1/32。只固定 κ 時間距是 1/64，但深層相位在 y 與 y + 1/2 之間交替（R67 所說的「半動」）。

正規化同 1.1：κ′ = c·κ，κ̃′ = c·κ̃，B′_i = B_i·c⁻¹ mod 2m′。

**定義（好的 κ，v = 5，c = 1 正規化）。** v₂(κ) ≤ 2，且下面兩條之一成立：
- (α) 圓心間隔 ≥ 9m′/16。這時 κ̃ 取 κ 與 κ + 2m′ 中使 ‖κ̃/(4m′)‖ ≥ 1/8 的那個（兩者相差 1/2，必有一個），x 的間距 1/32，留下的閉弧長 ≥ 1/32。
- (β) 圓心間隔 ≥ 17m′/32，且 κ/(2m′) ∈ [1/4, 3/4]。這時 y 與 y + 1/2 都安全，可用間距 1/64。

**約化引理 R5。** 有好的 κ，就有安全時間。證法同 R6。

---

## 2 · 兩層引理（Two-Level Lemma）

這是定理 C 第 5、6 步的抽象形式，只談五個圓心。記 Y* = [1/8, 7/16] ∪ [9/16, 7/8]，即 ‖y‖ ≥ 1/8 且 ‖2y‖ ≥ 1/8。

**引理 TL（v ≥ 6）。** 設 v₂(κ′) ≤ 1，κ′/m ∈ Y*，且有一對 (i, j) 使 ‖Δ·κ′/(2m)‖ ≤ 5/128。則 κ′ 與 2κ′ 之中至少一個是好的。

**引理 TL′（v = 5）。** 設 v₂(κ′) ≤ 1，κ′/(2m′) ∈ [1/4, 3/4]，且有一對使 ‖Δ·κ′/(2m′)‖ ≤ 1/32。則 κ′ 依 (β) 是好的，或 2κ′ 依 (α) 是好的。

*證。* 記那一對的間距為 η，g = 17/64。設 κ′ 的五個圓心每個相鄰間隔都 < g。
1. 把圓周沿那一對的短弧剪開，餘下長 1 − η 的弧。落在其中的其他圓心有 n ≤ 3 個，分出 n + 1 段，每段 < g，所以 n + 1 > (1 − η)/g > 3.6，即 n = 3。
2. 以那一對佔 [−η, 0] 計，三個圓心 q₁ ≤ q₂ ≤ q₃ 滿足 q₁ ∈ (13/64 − η, 17/64)，q₂ ∈ (30/64 − η, 34/64)，q₃ ∈ (47/64 − η, 51/64)。
3. 換成 2κ′，全部圓心加倍，落在 (−4/64 − 2η, 4/64) ∪ (26/64 − 2η, 38/64)。於是 [4/64, 26/64 − 2η] 內沒有圓心，間隔 ≥ 22/64 − 2η。
4. TL：η ≤ 5/128 給出 ≥ 17/64；κ′/m ∈ Y* 給出 ‖2κ′/m‖ ≥ 1/8；v₂(2κ′) ≤ 2。TL′：η ≤ 1/32 給出 ≥ 18/64 = 9/32，(α) 不需要相位條件；κ′ 這一層若間隔 ≥ g，則由 κ′/(2m′) ∈ [1/4, 3/4] 滿足 (β)。∎

`tlcheck`：在步長 1/512 的格點上逐一檢查，TL 472,518,144 個配置、TL′ 382,514,688 個配置，違例 0。這是對手證的核對，不代替手證。

---

## 3 · 定理 E（v ≥ 6）

**定理 E。** 設恰五奇、T1⁵ 型，v ≥ 6，每一對的尺度 ≥ 2^(v−1)，μ = M + 3 − v ≥ 9，且五個奇速度不全在同一個簇（有一對的尺度 ≤ 2^(M−2)）。則下面的做法給出安全時間 K/2^(M+3−s)，s ∈ {0, 1, 2}。

對一對 (i, j)，記 a = v₂(Δ)，Δ = 2^a·u，w = u⁻¹ mod 2m/2^a。⌈r⌉ₒ 表示 ≥ r 的最小奇數。

**做法。** 找一對適用下列任一條的 (i, j)，算出 κ′：

| 規則 | 條件 | κ′ |
|---|---|---|
| E0 重合 | Δ ≡ 0 (mod m)，即尺度 ≥ 2^(M+2) | κ′ = 2·⌈m/16⌉ₒ |
| E1 中段 | 3 ≤ a ≤ μ − 4，即尺度在 [2^(v+2), 2^(M−2)] | S = 2m/2^a，κ′ = w + S·⌈(m/8 − w)/S⌉ |
| E2 | a ∈ {0, 1}。w̄ = w mod m，d₀ = w̄ 到 0 的距離（模 m），d₁ = \|w̄ − m/2\| | x = 1（若 w̄/m ∈ Y*）；x = ⌈m/(8d₀)⌉ₒ（若 d₀ < m/8）；否則 x = ⌈m/(16d₁)⌉ₒ。**接受條件：2^a·x ≤ 5m/64。** κ′ = x·w mod 2m |
| E3 | a = 2。ŵ = w mod m/2，d = ŵ 到 0 的距離（模 m/2） | x = 1（若 d ≥ m/16），否則 x = ⌈m/(16d)⌉ₒ。**接受條件：x ≤ 5m/256。** κ′ = x·w + (m/2)·n，n ∈ {0, 1} 取使 κ′/m ∈ Y* 的那個 |

然後 κ′ 與 2κ′ 中取好的那個（引理 TL 保證有），κ = c⁻¹·κ′，K 由引理 R6 寫出。

**證。** 分三步。

**第一步：被接受的規則滿足 TL 的假設。**
- E0：Δ·κ′ ≡ 0 (mod 2m)，η = 0。κ′/m ∈ [1/8, 1/8 + 4/m] ⊂ Y*。v₂(κ′) = 1。
- E1：Δ·κ′ ≡ 2^a，η = 2^a/(2m) ≤ 1/32。κ′ ∈ [m/8, m/8 + S)，S ≤ m/4，所以 κ′/m ∈ [1/8, 3/8)。κ′ 為奇數。這就是定理 C 的取法。
- E2：Δ·κ′ ≡ 2^a·x，η = 2^a·x/(2m) ≤ 5/128 即接受條件。深層相位 y = x·w̄/m。d₀ < m/8 時 x·d₀ ∈ [m/8, m/8 + 2d₀) ⊂ [m/8, 3m/8)，‖y‖ ∈ [1/8, 3/8)。d₁ < m/16 時 x·d₁ ∈ [m/16, 3m/16)，y = 1/2 ± x·d₁/m。兩種都在 Y*。三個情形涵蓋全部 w̄，因為 Y* 的補集是 (−1/8, 1/8) ∪ (7/16, 9/16)。
- E3：η = 4x/(2m) ≤ 5/128 即接受條件。κ′ 只定到模 m/2，y 有 y₀、y₀ + 1/2 兩個選擇。x·d ∈ [m/16, 3m/16) 給出 ‖2y₀‖ ∈ [1/8, 3/8)，而 Y* 模 1/2 恰是 [1/16, 7/16]，所以兩個選擇之一在 Y*。

**第二步：共振表。** m ≥ 512 時，a ≤ 2 的一對不被接受，當且僅當 Δ 是下列 14 個值之一（3⁻¹ 指模 2m 的逆）：

| a | 不被接受的 w | 等價於 Δ |
|---|---|---|
| 0 | w̄ = ±1 | Δ ≡ ±1 (mod m) |
| 1 | w̄ = ±1、±3、m/2 ± 1 | Δ ≡ ±2 (mod m)，或 Δ ≡ ±2·3⁻¹ (mod 2m) |
| 2 | ŵ = ±1、±3 | Δ ≡ ±4 或 ±4·3⁻¹ (mod 2m) |

算術（d₀、d₁、d 都是奇數）：
- a = 0，上限 5m/64。d₀ = 1：x = m/8 + 1，不接受。d₀ ≥ 3：x < m/24 + 2 ≤ 5m/64（m ≥ 55）。d₁ ≥ 1：x < m/16 + 2 ≤ 5m/64（m ≥ 128）。
- a = 1，上限 5m/128。d₀ = 3：x ≥ m/24 > 5m/128，不接受。d₀ ≥ 5：x < m/40 + 2 ≤ 5m/128（m ≥ 143）。d₁ = 1：x ≥ m/16，不接受。d₁ ≥ 3：x < m/48 + 2 ≤ 5m/128（m ≥ 110）。
- a = 2，上限 5m/256。d = 3：x ≥ m/48 > 5m/256，不接受。d ≥ 5：x < m/80 + 2 ≤ 5m/256（m ≥ 285）。
- (m/2 ± 1)⁻¹ ≡ m/2 ± 1 (mod m)，所以 w̄ = m/2 ± 1 對應 Δ ≡ m ± 2 (mod 2m)。

以原速度寫（o′_i = b·m_i 是取好正負號的奇速度，g = 2^v·e 是深層偶速度，δ = o′_j − o′_i）：共振就是 δ ≡ ±g（模 2^(M+2)），或 2δ ≡ ±g、3δ ≡ ±g、δ ≡ ±2g、3δ ≡ ±2g（模 2^(M+3)）。這印證並補全了交接檔第 5 點的觀察。

**第三步：全共振必有重合對。** 設沒有任何一對適用 E0–E3。
1. 沒有 E1，所以每一對的 a ∈ {0, 1, 2} 或 a ≥ μ − 3（同簇）。沒有 E0，所以同簇的對 Δ ≢ 0 (mod m)。
2. 每個 a ≤ 2 的對都共振。由共振表，3Δ ≡ n + β·m (mod 2m)，n ∈ {±2, ±3, ±4, ±6, ±12}，β ∈ {0, 1}。
3. **每個簇只有一個成員。** 若 i、j 同簇，取另一簇的 k（存在，因為不是單簇）。則 3Δ_ij ≡ (n₁ − n₂) + (β₁ − β₂)·m。左邊是 m/8 的倍數，m/8 ≥ 64 > 24 ≥ |n₁ − n₂|，所以 n₁ = n₂，Δ_ij ≡ 0 (mod m)，與第 1 條矛盾。
4. **五個單點簇不可能兩兩共振。** 記 n_j 為 (1, j) 的 n 值，n₁ = 0。對 (i, j) 有 n_ij ≡ n_j − n_i (mod m)，兩邊絕對值之和 ≤ 36 < m，所以相等。於是五個整數 0、n₂、…、n₅ 兩兩之差都在 S = {2, 3, 4, 6, 12} 內。排序後記相鄰差 g₁、…、g₄（都 ≥ 2）。總和 ≥ 8 且在 S 內，只能是 12。任三個相鄰差之和 ≥ 6、≤ 10 且在 S 內，只能是 6，所以 g₁ = g₂ = g₃ = g₄ = 2，總和是 8。矛盾。

所以必有一對適用 E0–E3。由第一步與引理 TL，κ′ 或 2κ′ 是好的；由引理 R6 得到安全時間。∎

**核對。**
- `rulecheck`（μ = 9、10、11）：逐一檢查全部 Δ。共振值恰 14 個，與上表相同；每個被接受的 Δ 都滿足 TL 的假設；每一對都「共振或同簇或重合」的配置有 70,216 個（三個 μ 數目相同），其中「沒有重合對又不是單簇」的 0 個。
- `clique.py`：兩兩差在 ±S 內的整數集最大是 4 個（{0, 2, 4, 6}）。
- `forge69.py`：真實輸入（M = 12…44，v = 6…M − 6），七種生成方式各 3,000 個，含貼著門檻的與高度共振的輸入。照做法造出的 K 全部經原速度的整數驗證為安全。數字見 §9。

---

## 4 · 定理 F（v = 5）

**定理 F。** 設恰五奇、T1⁵ 型，v = 5，M ≥ 13（μ′ ≥ 9），且五個奇速度不全在同一個簇。則下面的做法給出安全時間。

**做法。**（c = 1 正規化，Δ = B′_j − B′_i mod 2m′，a = v₂(Δ)，w = (Δ/2^a)⁻¹ mod 2m′/2^a。）

| 規則 | 條件 | κ′ |
|---|---|---|
| F0 重合 | Δ ≡ 0 (mod m′) | κ′ = 2·⌈m′/4⌉ₒ |
| F1 | 1 ≤ a ≤ μ′ − 4 | S = 2m′/2^a，κ′ = w + S·⌈(m′/2 − w)/S⌉ |
| F2 | a = 0。d = w 到 0 的距離（模 2m′） | x = 1（若 d ≥ m′/2），否則 x = ⌈m′/(2d)⌉ₒ。**接受條件：x ≤ m′/16。** κ′ = x·w mod 2m′ |

然後 κ′ 依 (β)、或 2κ′ 依 (α) 是好的（引理 TL′），K 由引理 R5 寫出。

**證。**
1. **TL′ 的假設。** F0：η = 0，κ′/(2m′) ∈ [1/4, 1/4 + 2/m′]。F1：η = 2^a/(2m′) ≤ 1/32；κ′ ∈ [m′/2, m′/2 + S) 且 S ≤ m′，所以 κ′/(2m′) ∈ [1/4, 3/4)。F2：η = x/(2m′) ≤ 1/32；d < m′/2 時 x·d ∈ [m′/2, 3m′/2)，κ′/(2m′) = ±x·d/(2m′) ∈ [1/4, 3/4)。
2. **共振表。** m′ ≥ 512 時，a = 0 的一對不被接受，當且僅當 d ∈ {1, 3, 5, 7}，即 Δ ≡ ±1、±3⁻¹、±5⁻¹、±7⁻¹ (mod 2m′)。算術：d = 7 時 x ≥ m′/14 > m′/16；d ≥ 9 時 x < m′/18 + 2 ≤ m′/16（m′ ≥ 288）。以原速度寫：d·δ ≡ ±2g (mod 2^(M+3))，d ∈ {1, 3, 5, 7}，g = 32e，δ = o′_j − o′_i。
3. **全共振必有重合對。** 設沒有任何一對適用。沒有 F1、F0，所以每一對 a = 0，或同簇且 Δ ≢ 0 (mod m′)。
 - a = 0 表示奇偶不同。三個整數必有兩個同奇偶，所以五點按奇偶分成恰兩類（不是單簇），每一類是一個簇。這裡用的就是簇的二進超度量關係。
 - 五點分兩簇，必有同簇的 i、j；取另一簇的 k。兩個跨簇對都共振：Δ_ik = ε₁/d₁，Δ_jk = ε₂/d₂。則 105·Δ_ij ≡ N (mod 2m′)，N = 105·(ε₁/d₁ − ε₂/d₂) 是整數，|N| ≤ 210。N ≠ 0 時 |N| ∈ {6, 14, 20, 30, 36, 42, 50, 56, 70, 84, 90, 120, 126, 140, 210}，都不是 64 的倍數。但 Δ_ij 是 m′/8 ≥ 64 的倍數，所以 N = 0，Δ_ij ≡ 0 (mod 2m′)。矛盾。∎

**與 v ≥ 6 的差別。** v = 5 時深層偶速度半動，只在 (β) 那一層受約束；a ≥ 1 的對一律可用。所以 v = 5 反而比窗口情形容易。

**核對。** `rulecheck`（μ′ = 9、10、11）：共振值恰 8 個；「全共振」配置 65,656 個，其中沒有重合對又不是單簇的 0 個。`forge69v5.py`：真實輸入（M = 13…44）四種生成方式各 3,000 個，全部經整數驗證為安全。

---

## 5 · 小尺寸：μ ≤ 8（v ≥ 6）與 M ≤ 12（v = 5）

定理 E、F 的門檻算術需要 m、m′ ≥ 512。更小的尺寸用有限枚舉。因為約化模型只依賴 μ，每個 μ 是一個有限問題，**一次枚舉涵蓋所有 M**。

**(1) 規則的覆蓋（`rulecover`）。** 對全部配置 0 ≤ A₂ ≤ A₃ ≤ A₄ ≤ A₅ < 2m，檢查是否有一對被 E0–E3（或 F0–F2）接受。接受時 TL 的假設由 `acctable.py` 逐個 Δ 斷言，所以 TL（手證）給出安全時間。

| 型 | μ（或 μ′） | 配置數 | 沒有被接受的對：單簇（歸定理 D） | 沒有被接受的對：其他 |
|---|---|---|---|---|
| v ≥ 6 | 6 | 11,716,640 | 560 | **560** |
| v ≥ 6 | 7 | 183,181,376 | 560 | **10** |
| v ≥ 6 | 8 | 2,896,986,240 | 560 | 0 |
| v = 5 | 5（M = 9） | 766,480 | 560 | **1,160** |
| v = 5 | 6、7、8（M = 10、11、12） | 同上三列 | 560 | 0 |

`rulecover.out` 另有一列「v ≥ 6，μ = 5」，不對應任何真實輸入（v ≥ 6 時 μ ≥ 6），已從例外表濾除。

**(2) 例外表（`exceptions.txt`）。** 上表粗體的 1,730 個配置，各由 `exceptions.py` 找出一個好的 κ′（v = 5 的附 α 或 β）。這部分是搜尋得到的，不是閉式規則。

**(3) 獨立的全枚舉（`bf`、`bf5`）。** 不經規則，直接問「是否存在好的 κ」。v ≥ 6 的 μ = 6、7、8 與 v = 5 的 μ′ = 5、6、7、8，全部配置（含單簇與中段）**失敗 0**。

所以：μ = 8 與 M = 10、11、12 是「規則 + TL」；μ = 6、7 與 M = 9 是「規則 + TL + 例外表」。

---

## 6 · 回答主席：狀態是什麼，為什麼保持

**壓縮映射。** 輸入 (M, v, o₁…o₅, e) ↦ 十個對的類別。v ≥ 6 的類別（20 個）：
- 重合（Δ ≡ 0 mod m）；
- 同簇不重合（a ≥ μ − 3）；
- 中段（3 ≤ a ≤ μ − 4）；
- 非共振，a = 0、1、2 各一類；
- 14 個共振值各一類。

v = 5 的類別（12 個）：重合、同簇不重合、a ≥ 1、a = 0 非共振、8 個共振值。

這是 Opus 定理 68 的截斷（clip）思想用在另一對座標上：尺度指數 a 截成「0、1、2、中段、頂部」；深層與同伴的耦合 w 截成「共振整數 ±1、±3（及 m/2 ± 1）或非共振」。

**狀態保持。**
1. 類別決定哪一條規則適用、是否被接受（定理 E、F 的第二步，對一切 μ ≥ 9 手證）。
2. 被接受時，κ′ 由 (a, w, m) 的閉式給出，TL 的假設成立（第一步）。這一步用到 w 的實際值，不只用類別。
3. 「十個類別都不可用」的狀態不存在，除了單簇（第三步）。這是與 M、v 無關的有限命題：70,216（v ≥ 6）與 65,656（v = 5）個全共振配置，數目在 μ = 9、10、11 完全相同。
4. 簇的超度量關係保留並被使用：定理 E 第三步的「同簇兩點對第三點的差相同」，定理 F 的「a = 0 只能分兩類」。

**有限證書。** `rulecheck`、`rulecover`、`exceptions.txt`、`bf`、`bf5`，全部可由 `replay.sh` 重跑。

---

## 7 · T1⁵ 的覆蓋總表（5 ≤ v ≤ M − 3，M ≥ 9）

| 條件 | 依據 |
|---|---|
| v ≥ 8，有一對的尺度在 [64, 2^(v−2)] | 定理 C′（已接受） |
| 全部對的尺度 ≥ 2^(M−1)（單簇） | 定理 D（已接受） |
| v ≥ 6，全部尺度 ≥ 2^(v−1)，非單簇，v ≤ M − 6 | **定理 E**（含原定理 C 的範圍，即規則 E1） |
| 同上，v = M − 5 | 規則 E0–E3 + `rulecover` |
| 同上，v = M − 4、M − 3 | 規則 E0–E3 + `rulecover` + 例外表（570 項） |
| v = 5，非單簇，M ≥ 13 | **定理 F** |
| v = 5，非單簇，M = 10、11、12 | 規則 F0–F2 + `rulecover` |
| v = 5，非單簇，M = 9 | 規則 F0–F2 + `rulecover` + 例外表（1,160 項） |

v = 6、7 時尺度 ≥ 64 ≥ 2^(v−1) 自動成立，所以上表對 T1⁵ 沒有遺漏。**若主席與 Opus 審讀通過，T1⁵ 型即告完成；K5 (v) 仍因 T3⁵、T7⁵ 與 F5 審計而 UNFINISHED。**

---

## 8 · 最不確定的地方，與附帶觀察

**請優先審讀：**
1. **約化引理 R6 的 v = 6 情形**（靠 A_i 全偶把間距 1/32 併成 1/64），與 **R5 的 (α)、(β) 兩種判據**。這兩處是全部結論的地基。
2. **定理 E 第二步的進位算術。** `rulecheck` 只在 μ = 9、10、11 逐值核對；對一切 μ ≥ 9 靠手算的不等式。
3. **T1⁵ 總表的銜接**依賴定理 C′、D 的已接受範圍。
4. 例外表是搜尋結果，只證明存在，不是規則。

**附帶觀察（未證，不得引用為結論）：**
- **單層現象。** `lev.out`：μ = 6、7 時，只用奇數 κ（單一分母 2^(M+3)）就失敗的配置，恰是「五點中有四點構成 ℤ/2m 的四階陪集 {τ, τ + m/2, τ + m, τ + 3m/2}」的那些（μ = 6 是 159 個，我逐個比對相等；μ = 7 是 319 = 256 + 63 個，只比對了數目）。這就是 R67 的四分鋪法。若能對一切 μ 證明，T1⁵ 會有比定理 E 更短的單層敘述。
- **約化的含義。** 消去 v 之後，問題是二維環面上的問題：時間變成 (x, z)，奇速度是向量 (1, A_i)，深層偶速度是 (0, 2)。T3⁵、T7⁵ 應可寫成同一形式（斜率 3 或 7 的那個速度變成 (3, ·) 或 (7, ·)）。這可能是下一步處理 T3⁵、T7⁵ 的入口，也可能對任意人數的通式有用。我沒有驗證。
- `bf` 的全枚舉含中段與單簇配置，所以在 μ ≤ 8 順帶印證了定理 C、D 的結論（不代替它們的審計）。

---

## 9 · 檔案與複算

ZIP：`PT008-T8-R69-FABLE.zip`，內有 `SHA256SUMS.txt`。複算：解包後執行 `sh replay.sh`（需要 g++ 與 python3，單核約 10 分鐘），再與包內的 `.out` 逐個 diff。

| 檔案 | 作用 |
|---|---|
| `sanity.py` → `sanity.out` | 約化模型與原始定義的直接比較（v ≥ 6：400 個輸入完全一致；v = 5：400 個輸入直接搜尋都有安全時間） |
| `tlcheck.cpp` → `tlcheck.out` | 引理 TL、TL′ 的格點核對 |
| `clique.py` → `clique.out` | 定理 E 第三步第 4 條的核對 |
| `rulecheck.py` → `rulecheck.out` | 共振表、TL 假設、全共振配置（μ = 9、10、11） |
| `acctable.py`、`rulecover.cpp` → `rulecover.out` | 規則在 μ = 5…8 的覆蓋 |
| `exceptions.py` → `exceptions.txt`、`exceptions.log` | 1,730 項例外表 |
| `bf.cpp` → `bf.out`；`bf5.cpp` → `bf5.out` | 約化模型的獨立全枚舉 |
| `lev.cpp` → `lev.out` | 各層成功情況的統計（§8 的單層現象） |
| `forge69.py` → `forge69.out` | 定理 E 的做法在真實輸入上的整數驗證（含小尺寸與例外表） |
| `forge69v5.py` → `forge69v5.out` | 定理 F 的做法在真實輸入上的整數驗證 |

**`forge69.out` 摘要**（每種 3,000 個輸入，全部安全，「無規則可用」0 個）：均勻隨機兩種優先序、窗口型（允許重合）、窗口型（不允許重合）、門檻型、共振型兩種、小尺寸均勻、小尺寸例外表。
**`forge69v5.out` 摘要**（每種 3,000 個，全部安全）：均勻隨機兩種優先序、兩簇型、共振型、小尺寸均勻、小尺寸例外表。

—— Fable
```
END claude/PT008-TF-T8-R69-K5-T1-REDUCTION-CLOSURE-FABLE.md

BEGIN claude/PT008-TF-T8-R69-HANDOFF-FABLE.md | sha256 f50bb3e8405b86328cde2bb6e92f479b80606425c6e5802c47d892f5428d0618 | bytes 3918 | final_newline 1
```text
# PT-008 · Time Forge · T8 · R69 交接檔（Handoff）— Fable

日期：2026-11-19（Asia/Kuala_Lumpur）。用途：開新對話時貼給 Fable，接續主席的「唯一下一問」。
**第 3 節是未證的起手思路，不得引用為結論。**

## 1 · 目前狀態（主席 R68 合併裁定）

| 項目 | 狀態 |
|---|---|
| K4 全域 | CLOSED（項目級計算機輔助證明；保留 R61、R62 全量獨立審計標記） |
| K5 (v)，5 ≤ v ≤ M − 3，M ≥ 9 | UNFINISHED |
| 完整 T8、任意人數的通式（Terminal Formula） | UNFINISHED |

K5 的 T1⁵ 型（五個奇速度模 64 同類）已接受的定理：

| 定理 | 範圍 | 檔案 |
|---|---|---|
| 定理 C | 有一對的尺度在 [2^(v+2), 2^(M−2)]，6 ≤ v ≤ M − 4 | `claude/PT008-TF-T8-R67-K5-JOINT-PROJECTION-FABLE.md` |
| 簇引理、定理 C′ | 有一對的尺度在 [64, 2^(v−2)]，8 ≤ v ≤ M − 3 | `claude/PT008-TF-T8-R68-K5-T1-CLUSTERS-FABLE.md` |
| 定理 D | 全部對的尺度 ≥ 2^(M−1)，5 ≤ v ≤ M − 3 | 同上 |

仍未做：T3⁵、T7⁵；完整 F5 審計（UNFINISHED）。

## 2 · 主席的唯一下一問

能否借用 Opus 定理 68 的狀態壓縮（State Compression）思想，把 T1⁵ 尚未覆蓋的簇間尺度窗口 2^(v−1)、2^v、2^(v+1)，連同 v = 5 的多簇情形，統一壓縮成與 M、v 無關的有限狀態，並從每個狀態構造安全時間？

要求：保留簇的二進超度量關係；給出完整的狀態保持證明與可獨立重跑的有限證書；若不能閉合，準確報告未覆蓋狀態。本輪不研究 T3⁵、T7⁵，不開新分支。

## 3 · 起手思路（未證、未計算）

記號同 R67、R68：E = M + 3，m = 2^(E−v)，c = e·b⁻¹，簇間尺度 D₂ = 2^(v+j)（j ∈ {−1, 0, 1}），md₂ = 2^E/D₂ = m·2^(−j)。

1. 取 k ≡ x·u₂⁻¹ (mod md₂)（x 為奇數）時，同伴偏移 η = x/md₂。
2. j ≤ 0 時 k mod m 已定，深層相位 y = x·y₁/m，y₁ = c·u₂⁻¹ mod m（奇數）。j = 1 時 y 還有兩個選擇，相差 1/2。
3. 定理 C′ 的做法與證明只用到 η ≤ 5/128 與 ‖y‖、‖2y‖ ≥ 1/8。所以只要照 C′ 的規則選出的 x 滿足 128·x ≤ 5·md₂，結論原樣成立。
4. 因此未覆蓋的只有「共振」（resonance）：y₁ 離 0 或 m/2 的距離 d 很小。粗估（m ≥ 512）：j = 0 時 d ≥ 5 即可，j = −1 時 d ≥ 3 即可；確切門檻待算。
5. 共振的意義：y₁ = ±1 且 j = 0 就是 2^v·e ≡ ±(o₂ − b) (mod 2^(M+3))，深層偶速度是兩個奇速度之差。這時深層相位等於兩者的相位差，把同伴壓到基準旁邊必然使深層不安全。需要另一個機制：換基準、換同伴、用同簇成員，或直接要求兩者相位差 ≥ 1/8 再處理其餘三個速度。
6. 有限狀態的候選：簇的超度量樹；每個簇間尺度的 j；每一對的共振整數（y₁ 離 0 或 m/2 的帶號小距離，超過門檻記為「非共振」）；每個簇的 w 向量 mod 16。這些都不含 M、v。要證的是：狀態相同的兩個輸入，構造與判定完全相同。
7. v = 5：深層偶速度在 64 個提升上是半動的。改用 32 個提升（J = 5，乘數 ≡ 1 mod 32），定理 C、C′ 的幾何要以提升間距 1/32 重算常數。

## 4 · 工作慣例

- 回覆用中文，專有名詞括註英文；報告一律匯出 .md；程式、確切輸入、輸出與 `SHA256SUMS.txt` 打成 ZIP。
- 報告寫給 GPT（主席）與 Opus，經 Tuzi 轉交。WEB OFF，不上牆、不改台賬。
- 每份報告標明狀態：作者自證或我的程式、未經獨立重跑、待獨立審讀；寫明「八跑者未完成」「任意人數的通式未完成」。
- 不把有限計算升級為證明；不把候選規則失敗說成 T8 失敗；不新增候選分母（E ∈ {M + 1, M + 2, M + 3}）。
- 先求結構與證明，再做有限證書。
```
END claude/PT008-TF-T8-R69-HANDOFF-FABLE.md

BEGIN claude/PT008-TF-T8-R69-WORKING-NOTE-FABLE.md | sha256 278429a12b3cb891b8b4dde3793778c04314fb7f674d1ef76acb4b9d5dabc6a2 | bytes 2273 | final_newline 1
```text
# PT-008 · T8 · R69 起手筆記（Fable，未證，不是報告）

日期：2026-11-19。用途：給下一個工作階段接手主席的「唯一下一問」。**以下全部未證、未計算，不得引用為結論。**

## 問題
T1⁵ 型，v ≥ 6，至少兩個簇，簇間尺度 D₂ = 2^(v+j)，j ∈ {−1, 0, 1}；另加 v = 5 的多簇情形。目標：壓成與 M、v 無關的有限狀態，並從每個狀態構造安全時間。

## 已看出的結構（待嚴格化）
記號同 R67、R68：E = M + 3，m = 2^(E−v)，c = e·b⁻¹，md₂ = 2^E/D₂ = m·2^(−j)。
1. 取 k ≡ x·u₂⁻¹ (mod md₂)（x 為奇數）時，同伴偏移 η = x/md₂。
2. j ≤ 0 時 k mod m 已定，深層相位 y = x·y₁/m，其中 y₁ = c·u₂⁻¹ mod m（奇數）。j = 1 時 y 還有兩個選擇，相差 1/2。
3. 定理 C′ 的做法與證明只用到 η ≤ 5/128 與 ‖y‖、‖2y‖ ≥ 1/8。所以只要照 C′ 的規則選出的 x 滿足 128·x ≤ 5·md₂，結論原樣成立。
4. 因此未覆蓋的只有「共振」：y₁ 離 0 或 m/2 的距離 d 很小。粗估（m ≥ 512）：j = 0 時 d ≥ 5 即可，j = −1 時 d ≥ 3 即可；確切門檻待算。
5. 共振的意義：y₁ = ±1 且 j = 0 就是 2^v·e ≡ ±(o₂ − b) (mod 2^(M+3))，深層偶速度是兩個奇速度之差。這時深層相位等於兩者的相位差，把同伴壓到基準旁邊必然使深層不安全。需要另一個機制：換基準、換同伴、用同簇成員，或直接要求兩者相位差 ≥ 1/8 再處理其餘三個速度。

## 有限狀態的候選
（簇的超度量樹；每個簇間尺度的 j；每一對的共振整數，即 y₁ 離 0 或 m/2 的帶號小距離，超過門檻記為「非共振」；每個簇的 w 向量 mod 16）。這些都不含 M、v。要證的是：狀態相同的兩個輸入，構造與判定完全相同。

## v = 5
深層偶速度在 64 個提升上是半動的。改用 32 個提升（J = 5，乘數 ≡ 1 mod 32），定理 C、C′ 的幾何要以提升間距 1/32 重算常數。

## 提醒
- 不新增候選分母；E ∈ {M + 1, M + 2, M + 3}。
- 先求結構與證明，再做有限證書；不以隨機測試代替。
- 本輪不做 T3⁵、T7⁵；完整 F5 審計仍 UNFINISHED。
```
END claude/PT008-TF-T8-R69-WORKING-NOTE-FABLE.md

## 整表 SHA256SUMS

```
f2fa852c86df6860dedd46bd79732fb73dc14794d4929e90fb727e68a23c468d  claude/T8_MISSING_SOURCES.md
cf1626749ca1aa33457b0d6977b4637bc8d4eeb4b1c13670ca0eabe78ab9cded  claude/PT008-T8-DOSSIER-STAGE2-SOURCE-INVENTORY-OPUS.md
833227a37ec9e024738b841b6a4558c5bb87da2d441afff9ed6540ceb2f6898c  claude/PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-ADDENDUM-A1-FABLE.md
3e76ca49ce9c8d930f293ce51651f9c6541bfd6bfb9332de870ca70cc6481a15  claude/PT008-T8-TWO-R46-INCLUSION-LEMMA-REVIEW-OPUS.md
e8978b3a62d674631022941ed5cf225d58fbc2ed886b5dccb3191de653312dc9  claude/PT008-TF-T8-TWO-R46-INCLUSION-LEMMA-FABLE.md
1cb7034568fa9df9c8f6150e0f6aad13d1e3f6c8b5de0dbf7398815d617f2d9b  claude/PT008-TF-T8-R87-B1-B2-B3-B5-AUDIT-FABLE.md
f0a200f9f62d54fc991eb5ac7a49d9fddba86796d0f7e3fcc3b08d2baa025212  claude/PT008-TF-T8-R86-NP1-MODULES-SMALLM-AUDIT-FABLE.md
093ac766a431c85f972017d188691c258c2a8069f0b0e73c166f0e549a9470af  claude/PT008-T8-R86-K2-RFR-OPUS.md
d8669aa72513444beac451dd9c92fedb5a389f12729ebad51f11d6112eaf176d  claude/PT008-T8-R86-PROOF-DEPENDENCY-CHECK-OPUS.md
35c0c806af4a11e2bb9ca294fe456e544077882e9165c38c294d14a525406cf2  claude/PT008-T8-R85-K2-SPRINT-OPUS.md
c6dca6e7b6bd001777d0d5feaef244c8567fc12aab7713531f34e9d206f00cca  claude/PT008-TF-T8-R85-K2-RC-BATCH1-WIRING-AUDIT-FABLE.md
4fdfc7ae218f910104dc8500be8183169baa1019f2c18879d82f6fdcf813a76f  claude/PT008-T8-R84-K2-RC-BATCH1-WIRING-OPUS.md
562ff62c43e5ee3149040861cbf4e029be58d350711879f6b500e9bcae52beb8  claude/PT008-TF-T8-R84-RULEB-WIRING-AUDIT-FABLE.md
1405113aff837d01499d5dcf06df6a2d46e35db891fe1389603fa7665bc8143a  claude/PT008-T8-R83-RULEB-WIRING-OPUS.md
24d978438bfa63185e7c21a626e6d79b0cc84206b92ab2e22609edc3f9036d69  claude/PT008-TF-T8-R83-K2-RC-BATCH1-AUDIT-FABLE.md
07e6b540bfa595326013cf61adc42aa0bf01b7af970bb4b988c9fcfabc54cf34  claude/PT008-T8-R82-K2-RECONSTRUCTION-BATCH1-OPUS.md
1f1e09da8bb51e3e5de8e57c36e2ba21895d9e326a1e7f78cc4df686d0504e7b  claude/PT008-TF-T8-R82-RULEB-PATCH-AUDIT-FINAL-FABLE.md
048999f1f69d33d6b7113917d0d40fc60b6d2012c44e1120b9d44cc87e4eca24  claude/PT008-T8-R81-K2-RECONSTRUCTION-MAP-OPUS.md
7783c04489a6f0816f38e907c8af10b7f778947ce9a1f06ad93d863b49d1bc5c  claude/PT008-T8-R80-RULEB-PATCH-AND-REQUIRED-OPUS.md
f91cc4c6dff33f01b7b441631bbd26aa1566320f4d2d68c76d04515f9e8788dd  claude/PT008-TF-T8-R80-K2-ADAPTER-REVIEW-FABLE.md
746c636cc1783e70fe0ffd126c4937bb1eea022c021a878be383a278c10ff16c  claude/PT008-T8-R79-K2-PARTIAL-INTEGRATION-OPUS.md
1aa12e49330c1bce485f8b6625cbe58a8d01ef4c28da07b3fd5a2edf100562d5  claude/PT008-TF-T8-R79-K5T-REVIEW-FINAL-FABLE.md
fdbf5f0d021b990626f526da3d63ab36880c36764a981fb606a11b6e8b8c16da  claude/PT008-T8-R78-FABLE-REVIEW-REQUEST-K5T-DISPATCH-OPUS.md
71ebc00f2cfc01129902580c1aa65825ae2abd6c4c88c6d457e9e76bff6ae46a  claude/PT008-T8-R78-K5T-INTEGRATION-OPUS.md
c3f57876a9d3776b94aeb45537c5221ce3b2b489385d7c624d1809ea7e81ad9b  claude/PT008-T8-R77-UNIFIED-ENTRY-INTEGRATION-OPUS.md
6e40c9b07f936060754b864c6becbc5079c663460847ef5cd2c30a64781a6b79  claude/PT008-T8-R76-GLOBAL-CLOSURE-RECONCILIATION-OPUS.md
a18ea9711866f1df528d6023d1a0888f3f7f31ca3eef9e8b82fb2143981661a7  claude/PT008-T8-R75-K5-CLOSURE-INDEPENDENT-REVIEW-OPUS.md
fa5042d1a48e88a5431ce543b2ebf9ace48618545780530825f8993c466785d4  claude/PT008-TF-T8-R73-K5-UNIFORM-SQUEEZE-FABLE.md
856d41a3fcad8103d73601f5d8bd3dc89376c3a95c40b2fe469c8992bc2ca843  claude/PT008-TF-T8-R72-K5-COVERAGE-AUDIT-FABLE.md
262fda11d9dd1357bb6cfb63755daba1a3fece8a1ccf91dd58ac77424ba54486  claude/PT008-TF-T8-R71-K5-T7-SQUEEZE-ROBUST-FABLE.md
ce0d0f58394d803d5621585b075f65d35a3c42821ff05fe4145a87c215514853  claude/PT008-TF-T8-R70-K5-T3-MODEL-U-FABLE.md
52659ee736e5af8c4a38ddc6fa5cb86ad89654e5888fc873a37637beb571fc04  claude/PT008-TF-T8-R69-K5-T1-REDUCTION-CLOSURE-FABLE.md
f50bb3e8405b86328cde2bb6e92f479b80606425c6e5802c47d892f5428d0618  claude/PT008-TF-T8-R69-HANDOFF-FABLE.md
278429a12b3cb891b8b4dde3793778c04314fb7f674d1ef76acb4b9d5dabc6a2  claude/PT008-TF-T8-R69-WORKING-NOTE-FABLE.md
```

## 还原脚本（不属于本组；不在上表内）

BEGIN tools/extract_src98.py | sha256 574bf6f622e6194be41572eaa31978e35b9a2c263b78323ead701672f0488df5 | bytes 1411 | final_newline 1
```text
"""PT019-Q098: extract a plain-text source archive PT019-Q0xx-A02-SRC.md back into files and check every SHA-256.
Format: a line 'BEGIN <path> | sha256 <hex> | bytes <n> | final_newline <0|1>', then a backtick fence line (3 or more backticks,
optionally followed by 'text'), the file body verbatim, a closing line of exactly the same backticks, then 'END <path>'.
usage: python3 -I extract_src98.py PT019-Q0xx-A02-SRC.md OUTDIR"""
import sys, os, hashlib, re
lines = open(sys.argv[1], encoding='utf-8').read().split('\n'); out = sys.argv[2]; i = 0; n_ok = 0
while i < len(lines):
    m = re.fullmatch(r'BEGIN (\S+) \| sha256 ([0-9a-f]{64}) \| bytes (\d+) \| final_newline ([01])', lines[i])
    if m:
        path, sha, nbytes, fnl = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        fence = re.match(r'`{3,}', lines[i + 1]).group(0); j = i + 2
        while lines[j] != fence: j += 1
        body = '\n'.join(lines[i + 2:j]) + ('\n' if fnl == '1' else '')
        assert lines[j + 1] == 'END ' + path, ('END marker', path)
        data = body.encode('utf-8'); assert len(data) == nbytes, ('size', path)
        assert hashlib.sha256(data).hexdigest() == sha, ('SHA mismatch', path)
        p = os.path.join(out, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data)
        n_ok += 1; i = j + 1
    i += 1
print('extracted and SHA-verified %d files into %s' % (n_ok, out))
```
END tools/extract_src98.py

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账　—— Opus · PT019-CLEANUP-EXPORT-C3-1

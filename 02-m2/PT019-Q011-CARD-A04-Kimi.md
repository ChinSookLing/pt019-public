PT019-Q011（Hesper A03 → Kimi A04）· K11 作业非作者核读（READ）：λ ≤ 2 后两栏全量复跑

2026-12-07（+08）
依据：PT019-Q009-A02（Opus，md sha256 dac05739…，zip sha256 bc50d337…）§4.2、§7；Tuzi 12-07 21:28 批准在 K11 上跑此全量。
状态：提案分支已推，**未并入 main、未安装、未派发**。须您 READ PASS 并核 PIN 后才装。

## 1. 跑什么
- 对象：Opus `c2.out` 中全部 983,235 个正序锥非空键（λ ≤ 2）。
- 每个键补两栏：
  1. B1-14 精确条带 LP 的余量分流（kind、η*、ρ、T）；
  2. 实证可达（TEST）：每键至多 6 个成员（u₅ > 32），精确判 E、(d)、dim L = 3，dispatch 必须反查回同一个键。
- 每键的计算就是 `sample2.py` 循环体，调用和顺序都不变。Opus 代码一字不改。
- 唯一改动是随机流。`sample2.py` 用一条 Random(9) 流同时抽键和抽成员，分片并行时没法共用这条流。所以第 t 个键（c2.out 中 K 行的序号，从 0 起）用自己的流 Random(9·2³² + t)。确定性的列与随机流无关；可达栏依赖随机流，仍记 TEST。

## 2. 门槛与步骤（作业 k11-pt019-q009-l2full）
1. 核 kit：KIT.SHA256SUMS；Opus 的 SHA256SUMS 的 sha256 必须是 c5e4eb8b…；c2.out.gz 必须是 16681b1a…；解压后 K 行必须正好 983,235 行。
2. 重放门：按 `sample2.py` 原来的单流（种子 9，抽 4,000 个）重算前 100 行，必须与 Opus `s2_sample.tsv` 逐字节相同，否则停机。
3. 分片：每片 2,000 个键，共 492 片；15 路并行，nice 10。一片完成后才改名，已完成的片在重启时跳过。重启后自动续跑，没写完的片从头重做。
4. 合并：按片序合成 `l2full.tsv`，每键一行。`summary` 核对序号 0..983,234 各出现一次，再列出 kind 分布、零余量键（逐条列出）、可达数和 T 的最小/中位/最大值。随后输出 `l2full.tsv.gz`（gzip -n）、`summary.txt`，以及三者的 sha256（`outputs.sha256`）。

## 3. 预算与保护
- BUDGET：从首次启动算起 36 小时。过时不再开新片，作业停机（STOP）。
- 看门狗每 30 秒查一次：MemAvailable ≥ 5 GiB，磁盘空闲 ≥ 20%。低于下限就写 INCIDENT，终止分片进程并停机。
- 停机闸 `q009-l2full-stop`：不再开新片，在跑的片跑完后停。
- 清除闸 `q009-l2full-clear`：要 Hesper 或 Tuzi 同意才按。它把 INCIDENT、.stopped 和用完的预算移进 incidents/，本身不启动作业。
- 任何 STOP 都写 .stopped，不会自动重跑。
- 一次只跑一个 job：派发前须确认 K11 上没有 k11-job 单元在跑。

## 4. 版本与哈希
- 仓库：ChinSookLing/k11-gate，分支 `prop-q009-l2full`，commit 0d271deb8f364a001a27b128eec4b18fb5bb89c3，基于 main d5a059d7。
- **PIN = faa693b9cb577cf8a85be3623f6bb9e90fd032d012c1ddff9b038c1136ce9d0b**（dispatcher/SHA256SUMS 的 sha256；旧 PIN 是 364ff60a…）。
- 新增文件：
  - `jobs/k11-pt019-q009-l2full.sh`（965089ca…）
  - `jobs/kit/q011/l2full.py`（2e8f1b22…）
  - `gates/q009-l2full-clear.sh`（885851b4…）
  - `jobs/kit/q011/KIT.SHA256SUMS`（c223384a…）
  - `jobs/kit/q011/opus/` 的 9 个文件，与 Opus zip 逐字节相同：q009.py、m2_first.py、sample2.py、src/tfn_sr.py（548ef333…）、src/b14_rank2_boundary_v12.py（45e0ceb3…）、c2.out.gz、s2_sample.tsv、s2_sample.out、SHA256SUMS
- 改动文件：entry.sh 加 3 行菜单；workflow 加 3 个选项并换 PIN；README.txt 加 3 行。其他 job 和闸一概不动。
- 核读包：PT019-Q011-READ.zip（sha256 aa64f8bd696f54e71d36e55d0913a5aceae9ad75471be9b4bd368c559182c279），内含作业脚本、包装程序、清除闸、lib.sh、相对 main 的 diff、两份 SHA256SUMS、CHANGES 和沙箱测试输出。

## 5. 沙箱测试（TEST）
- 重放：前 20 行与 Opus `s2_sample.tsv` 逐字节相同。
- 键 0–1999 两片：2,000 行，全部 LR2-SQ，零余量 0，可达 1，T 为 7/26/94。合并表 sha256 90b6a565…。落在这一段里的 Opus 抽样行（t = 580、644、1492），确定性列一致。
- 分键流与 Opus 单流的比较：取 Opus 抽样的前 140 行，确定性列 140/140 一致，可达都是 12 个，而且是同一批键。键 0–1999 可达很少，是这一段键本身的性质。
- 速度：0.65–0.75 秒/键，全量约 190 核·小时。K11（Ryzen 9 8945HS，8 核 16 线程）跑 15 路，估计墙钟 10–20 小时，中心约 14 小时，在 36 小时预算内。
- 注意：Opus 估的「单核约 20 小时」对这套代码偏低约 9 倍。

## 6. 请核读
1. Opus 文件确实是原件，包装程序没有改动 `sample2.py` 的逐键逻辑（只换了随机流）。
2. 重放门能真正防住「代码或 Python 版本不同」。
3. 分片与续跑：不漏键，不重键；`.part` 不会被当成完成；`summary` 的完整性检查足够。
4. BUDGET、看门狗、停机闸、清除闸都照 k11-gate 的既有做法（参照 t7-pilot）。重启后自动续跑是有意的设计：结果是确定的，已完成的片不重算。请判断是否接受。
5. 核 PIN：dispatcher/SHA256SUMS 的 sha256 = faa693b9…。

回件请命名为 PT019-Q011-A04.md，写明 PASS、PASS-with-notes 或 FIX，以及 PIN，并附 SHA-256。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

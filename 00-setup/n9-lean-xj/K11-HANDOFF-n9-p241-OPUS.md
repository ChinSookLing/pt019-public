# PT-019 → PT-005 Opus｜K11 交接卡｜k11-pt019-n9-p241｜2026-12-23（UTC+8）
A03 Hesper 起草；Puck 领取转交 PT-005 Opus；小吉只转交。结果一律 TEST。

## 批准范围
Tuzi 2026-12-23 09:51 +08：K11 只跑 p=241、K=1、单模组 C241_0 pilot。不跑其他素数、不跑 P241 汇总、不开全量。

## 领取
- 私库：github.com/ChinSookLing/k11-gate，分支 prop-n9-p241，commit 71b4f4e
- 提议 PIN（dispatcher/SHA256SUMS 的 sha256）：3976f977f17e15c7bce53b4f513a03ebbe39a85050a818436f6deadab7ff4e13
- 作业脚本 jobs/k11-pt019-n9-p241.sh 8967f1f4…；kit/n9p241/KIT.SHA256SUMS 8ca2ef66…
- 说明：CHANGES-n9-p241.md（同分支）

## 内容与工具链
- TF8G 五个 .lean + lakefile.toml + lean-toolchain 与小吉 pilot 包 7a6139ee（pt019-archive 19985f3）逐字节相同；C241_0.lean 照 gen.sh 1 241 生成（afad75e1…）。
- Lean 4.16.0 官方 x86_64 发布件，首次从 github.com/leanprover/lean4/releases/download/v4.16.0/lean-4.16.0-linux.tar.zst 下载，sha256 须等于 cdd31f1064783fff163be53e285722102f16767e65e6fb7f7cb1c232514e0c3a，否则 STOP。无 zstd 时用 python3 compression.zstd 解包。

## 精确命令（作业内）
1. 工具链（log、rc、墙钟、峰值 RSS → step1-toolchain.json/log）
2. lake build TF8G.Grid:dynlib TF8G.GridN:dynlib TF8G.Grid9:dynlib TF8G.Grid9S:dynlib TF8G.Grid9A:dynlib（step2）
3. nice -n 10，单核：lake env lean --load-dynlib=（五个 .so）-o C241_0.olean -i C241_0.ilean TF8G/N9/C241_0.lean（step3，timeout 12 h）
4. summary.txt + outputs.sha256；C241_0.olean/.ilean 存 ckpt

## 资源与时限
单核；MemAvailable ≥ 5 GiB、磁盘 ≥ 20%（30 秒看门狗，越线写 INCIDENT 并停）；2026-12-27 00:00 +08 后不启动；编译上限 12 h；2026-12-28 00:00 +08 绝对停止。一次性（.done 后拒跑）；任何 STOP 写 .stopped，不自动重跑。独立工作目录 ~/k11/work/k11-pt019-n9-p241，不碰其他作业、kit、checkpoint、state。

## 与现有任务的冲突（须先决定）
K11 2026-12-23 08:00 status：PT-005 k11-p577a 自 2026-12-22 20:41 运行中。start_job 一次只容一个作业，n9-p241 在 p577a 运行时会被拒。
由 PT-005 Opus／Puck 与 Tuzi 决定：等 p577a DONE，或 pause-active（p577a 保留 checkpoint，kcascade 续跑会跳过已完成项）。Hesper 不代决。

## 顺序
1. Opus 非作者 READ：核分支 71b4f4e、PIN、kit 与 XJ 包逐字节、脚本只动自身目录；回 READ PASS/FAIL（附 PIN）。
2. READ PASS 后：Hesper 合入 main，workflow 加两项菜单（k11-pt019-n9-p241、n9-p241-stop）并改 PIN；Puck 按 install。
3. status → 决定等或 pause-active → checkpoint → k11-pt019-n9-p241 → 期间可 checkpoint 查 latest.json。
4. DONE 或 STOP 后 checkpoint，回传 summary.txt、step*.json、outputs.sha256、C241_0.olean（sha256）。
5. 若曾暂停，用 k11-p577a 菜单项恢复。

## 已做验证（Hesper 沙盒，aarch64，TEST）
假 HOME 端到端：步骤 1 工具链 sha 检查 OK；步骤 2 五个 dynlib 9.8 s、峰值 RSS 287 MB；步骤 3 以 40 秒上限走超时路径，rc=124 与墙钟、RSS 均落盘，STOP 与 summary 正常。成功路径（rc=0 出 olean）未在沙盒跑完。

## 给 Opus 的一句话
请对 k11-gate 分支 prop-n9-p241（commit 71b4f4e、PIN 3976f977…）做非作者 READ；PASS 后由 Tuzi／Puck 决定 p577a 等完或暂停，再只启动 k11-pt019-n9-p241（p=241、K=1、单模组），回传 summary、各步 json 与 olean SHA。

TF9 Lean OPEN · WEB OFF · 不开全量 · 不上墙、不改台账

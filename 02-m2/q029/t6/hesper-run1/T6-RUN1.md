# PT019-T6 · Hesper run1：chain6_v10 + umn_v2 实载回归（对照 v9）＋ 秩二近平行定向测试

2026-12-11（+08）｜A03 Hesper｜等级：**TEST**（不是 PROOF；PROOF 只由 A00 宣布）｜关网（WEB OFF），未装包，Python 3.12.16

## 1 · 输入与装载
- chain6_v10.py `33ab17e7…7f60`（q184/pack = q178，未改）；chain6_v9.py `38cfa06a…8a18`（q184/pack = q170，未改）。
- umn_v2.py `60cd0040…7824`（q172/a02，未改）；冻结 umn.py `e1e0daeb…`、frozen/q052、cl7load v3.1 `7272416b…` 取自 q101 PKG，三个 zip（a67b381d…/39e22f4e…/66e2cfc7…）取自 q109/q101，ext/ 由 zip 解出。所有冻结件只复制到 /tmp/t6，未编辑。
- 装载方式 = q172/hesper-swap 同法：swap_v2.py 先 import 冻结 umn 模块对象，把 `umn.construct` 在内存中换成 umn_v2.construct，再 runpy 运行未改的 chain6_v10.py；**真实 cl7load**（CL7(with_f5=True)，全 SHA + zip 成员 + AST 闸），不是 stub。
- 实载证据：swap 包一层计数器，退出时写 stderr「T6 UMN_V2 BIND 60cd0040… calls=N」。各命令调用次数：chain6 35、chain6b 33、chain6s 48、edge 313、e0 0、zr7 720、zr8 5005（见 sets/v10u_1/err/）。

## 2 · 七条命令（RUN161.sh 同 argv/env：Q089/Q092/Q095/Q101/Q137 TSV 变量，timeout 2400，python3 -I）
无需减量（每套 ≤ 4 分钟）。v10u = v10 + umn_v2；v9 = 纯 v9（冻结 umn）对照。

| 命令 | v10u rc / wall（run1, run2） | v10u .out SHA | v9 rc / wall（run1, run2） | v9 .out SHA |
|---|---|---|---|---|
| chain6 sample 49 12 | 0 / 137s, 136s | ebcc8b62… | 0 / 130s, 194s | 0646d885… |
| chain6b sample 50 12 | 0 / 159s, 158s | 5c9958ba… | 0 / 152s, 217s | 7750c326… |
| chain6s sample-signed 49 12 | 0 / 136s, 136s | 7a2ea7a1… | 0 / 129s, 194s | 94e2dfd1… |
| edge edge 2 20 | 0 / 8s, 8s | d9dd2280… | 0 / 8s, 16s | d9dd2280… |
| e0 e0 1 300 | 0 / 23s, 21s | 22dced57… | 0 / 21s, 30s | 22dced57… |
| zr7 zr 7 400 | 0 / 17s, 14s | 4ccc72cd… | 0 / 15s, 24s | 0e1ce29c… |
| zr8 zr 8 3000 | 0 / 80s, 78s | 5582912c… | 0 / 73s, 103s | 9227260e… |

（v9 run2 的墙钟偏长是机器负载，与结果无关。）

## 3 · 字节一致性
- v10u run1 = run2：OUT.sha256（30 个文件）逐字节相同。v9 run1 = run2：同。
- v10u = Q178 v10 基线（q184/pack/OUT.sha256）逐字节相同 → 在这七条命令上，换入 umn_v2 不改变 v10 任何输出。
- v9 = Q170 v9 基线（q170/hesper-rerun/OUT.sha256 = q172/hesper-swap/OUT.sha256）逐字节相同。

## 4 · v10u 对 v9 的差异
- 所有 TSV（a49/f5/fchk/chain/r12）及 edge.out、e0.out：相同。
- 仅 chain6/chain6b/chain6s/zr7/zr8 五个 .out 各差一行：诊断计数「same b1 / same basis」由非零变 0（PT019_DIAG_PW 默认关）。OUT-DIFF-v9-v10u.txt 与 q184/pack/OUT-DIFF-v9-v10.txt 逐字节相同。
- 结论：差异全部属预期（Q178 D1），**无意外差异**。

## 5 · 定向测试（秩二近平行，g2cl7 umn_r7 高秩反例的类比）
directed/dirtest_t6.py：8 族 × Q ∈ {2^30, 2^52, 2^53, 2^55, 2^60, 2^100, 2^1100} = 56 例，每例再做 40 次（行置换 + 整行变号 + 随机 list 行）= 2,240 例。独立 oracle 只用半平面规范形 + 叉积比较（无 Fraction 键、无浮点），核：w 与 oracle 相同、w 本原、v 全非零、|v_a|=|v_b|、m 不平行任一行、所选两线之间严格无行。
- 族含：F1 (1,0),(0,1),(Q,1),(Q+1,1),(1,1)（g2cl7 例的平面类比）；F2 无 x 轴行；F3 (Q,Q+1),(Q+1,Q+2) 近 45°；F4 (1,Q),(1,Q+1) 近竖直；F5 负号镜像；F6 Q172 的 S 族；F7 同线多倍数行；F8 四条近平行。
- 结果：umn_v2 **56/56 PASS，2,240/2,240 置换不变（同 w），失败 0**；两次运行 stdout SHA 相同（5da322b5…）。
- 对照冻结 umn.py：F1、F7 自 Q=2^53 起、F6 自 2^52 起、F8 自 2^55 起 L23 AssertionError；2^1100 全族 OverflowError；F2–F5 在 ≤2^100 未触发（选中的两线恰好不受并列影响）。与 Q171/Q172 登记的 FP-ORDER 局部 TEST 一致。
- 高秩附测 directed/hirank_t6.py：经真实 cl7load 载入 chain6_v10 为模块，umn_r（V1 精确键）跑 A=[[1,0,0],[0,1,0],[Q,1,0],[Q+1,1,0],[0,0,1]]，Q=2^30/2^55/2^60/2^100：4/4 PASS（含 F5 中心与 rho 断言），两次输出 SHA 相同（c8cf013c…）。注意：这是 chain6_v10.umn_r，不是 g2cl7.umn_r7；g2cl7 本身未改，FP-ORDER-R7 仍 OPEN。

## 6 · 状态
- v10 + umn_v2 实载七命令回归：TEST（全 rc=0，两次逐字节相同，等于 v10 基线）。
- umn_v2 秩二精确角序（近平行定向）：TEST，0 失败。
- umn_v2 全域论证：仍为 Q172-A02 的「送审」，本轮不改其等级；S 族可达性 OPEN；CL7（g2cl7 umn_r7）未覆盖，OPEN。
- 无循环、无失败、无减量。

## 7 · 文件
swap_v2.py、RUNT6.sh、all.sh、sets.txt、OUT-DIFF-v9-v10u.txt；sets/{v10u_1,v10u_2,v9_1,v9_2}/（OUT.sha256、rc.txt、python.txt、err/）；v10u_run1_out/（v10u run1 全部 .out/.tsv）；directed/（两个脚本 + 各两次输出）。SHA256SUMS 覆盖全部。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

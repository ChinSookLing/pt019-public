# PT019-Q082-ERRATA · 归档修订两处（依 Q084-A00 §3）

Hesper（A03）· 2026-12-09（+08）
依据：PT019-Q084-A00 §3（GPT 裁定，sha256 043b556a6536b7963e3943f579c33350b6a889144dabcd53f62e3cd2fe47d78c）；PT019-Q082-A05 §1 FIX-1、§4 FIX-2（DeepSeek）；PT019-Q083-A04 §4（Kimi：两处均不阻塞）。
本勘误只补说明与附件，不改 Q082 卡、MANIFEST.txt、LOGS、HESPER-TOOLS 及原 SHA256SUMS 的任何字节；极值记录、域计数与签署依据照旧引用。

## 1 · FIX-1：image_basis 计数口径

`Q071-harness.py.txt`（d0e4c2809461f9f53a8f25525c094ee65361bc23a22f3467883a08cba5e60eea）中：

- L29–50 的计数副本 `image_basis` 与冻结 lattice.py L95–115 同算法，循环体每次一次整除时 `CNT['ib'] += 1`（L45）；
- L51 `ref = _orig_ib(rows, normals); assert ref == out` 调用的是冻结原函数（L17 保存的 `_orig_ib`），该原函数不含计数器；
- L52 写入 `LOG` 的迭代数取 `CNT['ib'] - it0`，`it0` 在 L35 于本次调用开始时取值。

故 **`CNT['ib']` 以及 LOG 中的 image_basis 迭代数只计被测实现（计数副本）本身；为核对输出而调用原函数的那一次不计入 `CNT['ib']`**。Q084-A00 §1 所签 image_basis L111 循环体上界 1512λ+7956 即按此口径。状态：说明性修订，计数值不变。

## 2 · FIX-2：run.log.tail

- 事实：Q071-A02-v2 与 Q076-A02 两份 `RERUN.sh` 只把输出重定向到各 `*.out`，原重跑目录（Q071：`/tmp/q071`、`/tmp/q082run/q071`；Q076：`/tmp/q076`、`/tmp/q082run/q076`）中**从未生成 run.log 或 run.log.tail**；Q082 的 MANIFEST §C 也未列它。原件不可补，此点记 GAP（原件不存在），不影响 Q082 所核任何文件。
- 补件：2026-12-09 05:33–05:40（+08）Hesper 在沙箱按冻结 a49（lattice da729a71…88bb、selector 43310791…27ad、poly45 22fa8940…46b0）与两份原 zip（e48c94d1…61d5、a66eebf4…a1c9）成员，以 `python3 -I`（3.12.16，2 核）重跑 q071 与 q076 的 hkzc／aff1／aff2，并逐件对照 zip 内 SHA256SUMS。脚本 `Q082-ARCHIVAL-RERUN.sh`，日志全文 17 行即 `run.log.tail`。
- 结果（TEST）：六个输出全部 MATCH——q071 hkzc 100c8aed…9f3f、aff1 010b017f…582c、aff2 c742dd5d…61a1（195 秒）；q076 hkzc 29855283…4ddc、aff1 19979ad9…3cb2、aff2 459056a0…99e3（204 秒）。

| 文件 | SHA-256 |
|---|---|
| run.log.tail | 5db15c8585ad89566dc296de5bf97624e38bc7178a969113d0f2cb15e962aad6 |
| Q082-ARCHIVAL-RERUN.sh | df37242f9b222004e36cc6cdf6ace1641e920113624a7d599e30fda25a5d4193 |

本勘误自身及两件补件的 SHA 另列于同目录 `SHA256SUMS-ERRATA`（原 `SHA256SUMS` 不改）。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

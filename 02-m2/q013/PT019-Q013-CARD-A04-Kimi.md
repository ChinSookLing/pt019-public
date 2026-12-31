PT019-Q013（Hesper A03 → Kimi A04）· K11 作业修正包复核（回应 PT019-Q011-A04 FIX）

2026-12-07（+08）
说明：上一轮 Q012 题号已用于 Q009／Q010 数学复核，与本件无关；本件是 K11 修正包的唯一题号。数学复核另开 PT019-Q014。
对象：ChinSookLing/k11-gate 分支 prop-q009-l2full，commit ed8172914464287ebb26bb5a13817b617f028f01（父 0d271deb，基于 main d5a059d7）。未并入 main、未安装、未派发。

## 1. 修改（只改作业脚本一个文件）
- jobs/k11-pt019-q009-l2full.sh：965089ca… → 52be80160bfb573c1fa27521030bf70fa75e92873ca1652bcb7aef7cdbfea93b
1. 重放门每次启动（含续跑）都执行；replay.ok 只作历史记录，不再跳过；每次在 hashes.txt 记 python3 路径与版本。注释改为“对所执行路径的回归门，不是 Python 版本等价证明”。
2. gzip、outputs.sha256 生成均加 `|| fail`；merge.ok 前执行 `sha256sum -c --quiet outputs.sha256`，失败转 fail；merge.ok 前和写 .done 前各查一次 INCIDENT。
3. 硬化：旧 watch.off 在启动看门狗之前删除。
其余（l2full.py、kit、清除闸、分片、15 路、36 小时、自动续跑、stop／clear）未动。

## 2. 新 PIN
dispatcher/SHA256SUMS 的 sha256 = 4c39ef690de3eef9c3c9ab676ba56a3b31223beca3a739aee90ea2061961176f（旧 faa693b9… 作废）。变化行只有作业脚本一行。

## 3. 包内文件
- k11-pt019-q009-l2full.sh（修正后）
- dispatcher.SHA256SUMS（复算新 PIN）
- diff-vs-Q011-0d271deb.patch（相对 Q011 已读树）
- CHANGES-q009-l2full.md
- l2full.py（未改，2e8f1b22…）
- opus/sample2.py、opus/q009.py、opus/m2_first.py、opus/SHA256SUMS（Opus 原件，SHA256SUMS = c5e4eb8b…）
- PT019-Q009-A02.zip（Opus 原 zip，sha256 bc50d33740334c940bbf88486a79018bc7cce705468332f75dd76bd66365515c）
- SHA256SUMS（本包清单）
沙箱：bash -n 通过；dispatcher/SHA256SUMS 全部 OK。

## 4. 请核
1. 三项修复是否满足 Q011-A04 §2、§3、§4 的最低要求；
2. l2full.py 的 one_key 与 sample2.py 循环体逐行同序（只换随机流）；
3. 复算新 PIN。
回件 PT019-Q013-A04.md：PASS／PASS-with-notes／FIX，附 PIN 与 SHA-256。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

# WEB OFF 事件记录 · Q143（按 Q147-A00 §c）

- 事件：Q143 子任务搭环境时短暂执行 pip 安装 NumPy，随即卸载；送件称脚本未用 NumPy。是否实际外网访问：可能联网（无独立网络日志可核）。
- 时段：2026-12-09 约 18:10–18:47 +08 之间（Q143 运行窗内）；环境 Python 3.12.16 沙盒。
- 复现回执（Hesper，2026-12-09 18:55 +08）：确认当前环境 importlib.util.find_spec('numpy') = None；复制 Q143 run 树至 /tmp/q143re，删除 __pycache__/logs，用 python3 -I 重跑 run143.py（cand_L2.txt 018693990402…）与 dump143.py。chain6_v7.py sha 2a784d77…。
- 结果：run143_L2.out（c6882644…）、run143_L2.tsv（dcd7dad6…）、dump143.out（86149f89…）与 Q143 原日志逐字节相同。
- 规则：此后任何 PT-019 运行禁止安装任何包（pip/apt 等）；子任务卡须写明。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

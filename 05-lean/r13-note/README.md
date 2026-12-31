# PT-019 · R13 补记 · Lean 4 形式化（Hesper A03）
来源：Astra R13 补记 (SHA 8872338f) §2 情形二 / §3；Sol (GPT-C) 拆分 L1–L6。
环境：Lean 4.16.0，Mathlib rev a6276f4c6097675b1cf5ebd49b1146b735f38c02（lake-manifest.json）。编译：lake env lean L1.lean，rc=0。

| 模块 | 内容 | 状态 |
|---|---|---|
| L1 | 互质余数选择：5≤h, h≠6 时 rsel 与 h 互质（L1_coprime），r·c mod h 避开 ±1（L1_avoid） | Lean 编译通过，无 sorry；公理仅 propext, Quot.sound, Classical.choice |
| L2–L6 | 方向余数界、位移安全、慢速否决整除、模余数矛盾、终端时间 | 未开始 |

注：L1 只覆盖 h 整除 x,y 之一时另一余数 c 的处理；x,y 两个都被 h 整除时 c≡0，r=1 平凡。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

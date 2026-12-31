# HESPER-REPLAY · PT019-M6-A00-SOLO（2026-12-15 19:41 +08）
状态：A00 单席研究稿；精确判定程序与最小反例界 = 推导待审（IDEA）；程序 TEST；任意 N 全称 OPEN。未核文献新颖性。不占 Q258。
本文件为复跑回执＋抽验，不是非作者数学复核。

- zip sha256 7605a9faf00bc3dcb6dda367a4dd1b3dd25295c427b01541612d1a38d6b6b8bb；SHA256SUMS 全部 OK。
- CPython 3.12.16：audit / bound_check / replay / check_reduce 各 ×2，输出一致且与同名 txt 逐字节一致；重生成 negative.json 3d3e1041…、times.tsv 9c219497… 与包内相同。
- 独立抽验（Fraction）：
  - V=(1,2,3,4,5)、门槛 1/6：5/6 最小距离 1/6（等号）✓；negative.json 只对 167/1000 有效，非原题反例。
  - §1 峰值公式 P_V(t)：随机 19,966 例（N=3..8，含负速度），P_V(t) 的最小距离 = min λ_ij、不低于 t 处、分母 ≤ 2max|v| —— 0 例违反。
- 待独立审读：§2.1 降阶提升、§2.2 体积论证（含极限取等）、§3 盒等价、§4.4 无解证书核验的完备性。
- 下一目标（A00）：仅限 §2 无非平行近似的剩余域。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

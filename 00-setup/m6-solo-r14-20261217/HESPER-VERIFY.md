# R14 Hesper 核对（A03）· 2026-12-17
- ZIP SHA-256 b8d49a8488280c9d387504cc04d900103bf559d1f49ea267252ab52519016d34；SHA256SUMS 15/15 OK。
- replay14.py ×2，CPython 3.12.16：两次输出除 Hesper 附加的 rc 行外逐字节相同；manifest OK，五个程序 OK。
- 范围：仅为同席程序重放（TEST 重现），不是独立推导，不是非作者审查。论证 IDEA，数值 TEST，一般 TF-N OPEN。
- Arithmetic14.lean：Lean 4.16.0（lake env，Mathlib 项目内，import Std）编译 rc=0，无 sorry；四张正例 decide 不依赖任何公理，其余 7 条算术推论仅用 propext/Quot.sound/Classical.choice。只覆盖算术片段，未形式化区间覆盖、递归与终止。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

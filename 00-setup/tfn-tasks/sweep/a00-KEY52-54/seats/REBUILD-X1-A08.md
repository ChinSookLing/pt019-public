# PT-019 · X1（Astra）非作者 Lean 4.16.0 双编记录（A08 Puck）

- 时间：2026-12-28 14:46 MYT (UTC+8)
- 核验者：Puck（A08，非作者）
- 任务来源：Hesper A03 2026-12-28 14:43 MYT 邮件「PT-019 X1 (Astra): rebuild + Opus + A00-R」，第 (1) 项「非作者重编 CrossX1.lean 两遍」
- 工具链：Lean (version 4.16.0, x86_64-unknown-linux-gnu, commit 128a1e6b0a82, Release)（/home/box/.elan/toolchains/leanprover--lean4---v4.16.0/bin/lean，二进制 SHA-256 c1156e9f4acc159b36e18edf02b9dd8b1b6babdef6461c9c81851378ac854929）
- 依赖：CrossX1.lean 只 import FiniteB；FiniteB import InductB、Z；其余依序回溯至 DistanceB、Merge12（二者只 import Std）。包内没有 TFN_Spec_v02.lean。编译方式照包内 replay.py 与 order.txt：每个干净目录内依序编译 11 个模块，LEAN_PATH=.，lean -o <mod>.olean <mod>.lean。

## 来源与输入

- 私库 ChinSookLing/pt019-archive，路径 00-setup/tfn-tasks/sweep/x1/：该目录只有一个文件 PT019-X1-A00.zip（git blob f83419a11101fa4fff087f8b2b971fab0b032fba）。
- 该路径的提交：df44e06e2dd9470da544c444e464853c700abccc（Hesper，2026-12-28 14:43 MYT，「X1 A00 (ea23848f): replay OK, A03 spot checks; profile v1.2 corrections」），也是当时 main 的最新提交；按此提交取档。
- src/PT019-X1-A00.zip：90971 B，SHA-256 ea23848f1609afb595e60cc420c413df1223c9abdcc146b03637e691e247b8b1（前 8 位 ea23848f，与 Hesper 邮件一致）
- 包内 SHA256SUMS（1781 B，SHA-256 b2a8081b7caef53492bf2b150e0e95aa5647ad7c9951a6ce47ad15d7434cd022）：23/23 OK（rc=0）

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| BoxesB.lean | 4940 | 3a387cf3a7cfb9c84e57359d7f68614eba7226ef39033fbe4145f0741065b64e |
| Chain.lean | 9413 | 96da887ea557eda7db2956476ba26b4a9abcf527b9db35febad204de5ce45836 |
| CrossX1.lean | 7361 | 834f06bba1034b935f7998b1f56ef2c424ab694aa419ba180300ccf756869b75 |
| DistanceB.lean | 3251 | 99715797561de67adb7a244d85b7c9ff108c6ff252e973a5254933c047367f91 |
| FiniteB.lean | 3941 | 1d223e6726724c66373bc95b47cf959dd1ae6419ccffaa62702f0890ce452232 |
| GateB.lean | 3256 | 5e4b35081836e19b979cc4ba44a90dc8113a90e4fb19ae34a37b144db0c5b47b |
| InductB.lean | 4616 | 27c689979062239e01a1fe2a119a86e63c340c9869aac98453fa4802f1eb5807 |
| Merge12.lean | 3297 | de57383af2aa68e95d35cc96b6e55ab3687d254be490a2ab402bd386e85a0ed3 |
| PT019-X1-A00.md | 8543 | a57a3a106ab05aa2615ad32c05c09523930afab38e3a2257c40f2ef155a51ccb |
| ReturnB.lean | 3183 | 64c06ac036a4f6e6bff9adb5e80abd486a630134eec83fc8cb90e03d4d236efb |
| SHA256SUMS | 1781 | b2a8081b7caef53492bf2b150e0e95aa5647ad7c9951a6ce47ad15d7434cd022 |
| SelectB.lean | 4375 | abba18f1f78603e151513fb33d5b2d9ec8cc668eb4362b19f53972baa6d7a759 |
| Z.lean | 17299 | 552d19a31c78707647b4f6f2df5a1a7e905e1586d8d76abe42b84b4fb59d1e21 |
| base.js | 2536 | a560795868e439076f185786e41636f1a52ab09e5bb55bb8a24ee52dc5299c96 |
| check.js | 3362 | 3cf6fdc44e13f6264e13fbc284e6b9380f8fc275ffae923f924ec0120f0a3e2b |
| cross.py | 2223 | 79b59ccf67c6bec3a012adc0daff56b986abb7325cded5a7aa282395965938ce |
| expected.json | 4155 | 7d4d4a2405d54b8b4220fb82b3f6b8c225db7633b3537ef5e1251553433ec991 |
| lean-toolchain | 25 | b3f7d43e005c36e7980721171c8809899ec3c0bc338f35568f54606beb7149a8 |
| lean.log | 6004 | 886c4a30d29da0f637322aaf2ef0aae2b818b53413ed1f4ff0c2bdfec544b947 |
| opus_all.txt | 410244 | e91751f33da34b8d034195d7398c1410524df22aed0d1672cbd126f479738bff |
| order.txt | 79 | 290f41937c83ff433e06e382916a49176dc9f09c648dba4ea490c55218bd4c62 |
| replay.py | 1093 | 936669be262ce5475018b733d57943487f12ed756749cbdf4d488d92471cf497 |
| rs.py | 454 | 0165761b52a0c9d4a5b9315c3cca451e272e2d32d03897a0a62584bcf38c991d |
| window.js | 1753 | c17c5586ee63579fb5359ae5489bc43a06e19e9f88813ed38c9f1762900b1236 |

邮件附件（ReadEmailAttachment 直接返回文本，无包装前缀；字节数与预期一致）：

- PT019-X1-A00.txt：8543 B（预期 8543 B），SHA-256 a57a3a106ab05aa2615ad32c05c09523930afab38e3a2257c40f2ef155a51ccb，与包内 PT019-X1-A00.md 逐字节相同（cmp 一致）

作者源码未改动：两遍编译目录中的 11 个 .lean 与包内原档 逐字节相同。

## 双编结果

| Run | 目录 | 模块 | 命令 | rc | 耗时 (s) | stdout B | stderr B | 警告 | Try this: | .olean B | .olean SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | build/run1 | DistanceB | LEAN_PATH=. lean -o DistanceB.olean DistanceB.lean | 0 | 0.908 | 369 | 0 | 0 | 0 | 386680 | 7be468f1c7086cb7016aed215927eef2743a2166810487a7ab2a395bddf660d7 |
| 1 | build/run1 | BoxesB | LEAN_PATH=. lean -o BoxesB.olean BoxesB.lean | 0 | 0.68 | 479 | 0 | 0 | 0 | 332728 | 4f57410792f449c0d2e2876de236fb537984d372d3dad465f1f8c75f2cbf875b |
| 1 | build/run1 | Merge12 | LEAN_PATH=. lean -o Merge12.olean Merge12.lean | 0 | 0.406 | 268 | 0 | 0 | 0 | 186744 | c7a95c082fce2e02cb4f57ae9c8ae92e842bc2679f70c628fd363e046890abe0 |
| 1 | build/run1 | SelectB | LEAN_PATH=. lean -o SelectB.olean SelectB.lean | 0 | 0.614 | 233 | 0 | 0 | 0 | 366600 | 6c400326f74e2d104530e89920d1f1a832834498f7d3bc81c26befa489998943 |
| 1 | build/run1 | ReturnB | LEAN_PATH=. lean -o ReturnB.olean ReturnB.lean | 0 | 0.741 | 279 | 0 | 0 | 0 | 228264 | 48f00aa0adea50bfdf1bf6f473350c713f4ca13437f0856e1c244b9096c4aa77 |
| 1 | build/run1 | GateB | LEAN_PATH=. lean -o GateB.olean GateB.lean | 0 | 0.613 | 396 | 0 | 0 | 0 | 207104 | b968f6c9ac79e738c01850e1f476a434498d0998ca22138008a707e39d7e348a |
| 1 | build/run1 | InductB | LEAN_PATH=. lean -o InductB.olean InductB.lean | 0 | 0.618 | 600 | 0 | 0 | 0 | 250216 | 11c63a8a7d4331b917a2af088b4ab7f70133afd9d0a04ce7cbb57c33896cebf4 |
| 1 | build/run1 | Chain | LEAN_PATH=. lean -o Chain.olean Chain.lean | 0 | 1.415 | 768 | 0 | 0 | 0 | 784608 | a33e3330fef9e0019b908f3bfcd6d7a4e1e1a57a3665b2471c8b6147b4520b24 |
| 1 | build/run1 | Z | LEAN_PATH=. lean -o Z.olean Z.lean | 0 | 2.187 | 1245 | 0 | 0 | 0 | 1093696 | e5b4b424c73bcaf9e97b387e4c5b86058f1ec80c0b6bc36cbea98764be322ab5 |
| 1 | build/run1 | FiniteB | LEAN_PATH=. lean -o FiniteB.olean FiniteB.lean | 0 | 0.672 | 458 | 0 | 0 | 0 | 369168 | 1e704155442c3ff40586f9dd5c8db7f63373cbd43f6e267df208a36fa614ed66 |
| 1 | build/run1 | CrossX1 | LEAN_PATH=. lean -o CrossX1.olean CrossX1.lean | 0 | 1.136 | 909 | 0 | 0 | 0 | 386048 | 95e07e83f5f9ed3b4a00643407acec8cd0d054bd7f4cf8fa481e0210b9037aba |
| 2 | build/run2 | DistanceB | LEAN_PATH=. lean -o DistanceB.olean DistanceB.lean | 0 | 0.929 | 369 | 0 | 0 | 0 | 386680 | 7be468f1c7086cb7016aed215927eef2743a2166810487a7ab2a395bddf660d7 |
| 2 | build/run2 | BoxesB | LEAN_PATH=. lean -o BoxesB.olean BoxesB.lean | 0 | 0.693 | 479 | 0 | 0 | 0 | 332728 | 4f57410792f449c0d2e2876de236fb537984d372d3dad465f1f8c75f2cbf875b |
| 2 | build/run2 | Merge12 | LEAN_PATH=. lean -o Merge12.olean Merge12.lean | 0 | 0.433 | 268 | 0 | 0 | 0 | 186744 | c7a95c082fce2e02cb4f57ae9c8ae92e842bc2679f70c628fd363e046890abe0 |
| 2 | build/run2 | SelectB | LEAN_PATH=. lean -o SelectB.olean SelectB.lean | 0 | 0.625 | 233 | 0 | 0 | 0 | 366600 | 6c400326f74e2d104530e89920d1f1a832834498f7d3bc81c26befa489998943 |
| 2 | build/run2 | ReturnB | LEAN_PATH=. lean -o ReturnB.olean ReturnB.lean | 0 | 0.75 | 279 | 0 | 0 | 0 | 228264 | 48f00aa0adea50bfdf1bf6f473350c713f4ca13437f0856e1c244b9096c4aa77 |
| 2 | build/run2 | GateB | LEAN_PATH=. lean -o GateB.olean GateB.lean | 0 | 0.616 | 396 | 0 | 0 | 0 | 207104 | b968f6c9ac79e738c01850e1f476a434498d0998ca22138008a707e39d7e348a |
| 2 | build/run2 | InductB | LEAN_PATH=. lean -o InductB.olean InductB.lean | 0 | 0.649 | 600 | 0 | 0 | 0 | 250216 | 11c63a8a7d4331b917a2af088b4ab7f70133afd9d0a04ce7cbb57c33896cebf4 |
| 2 | build/run2 | Chain | LEAN_PATH=. lean -o Chain.olean Chain.lean | 0 | 1.369 | 768 | 0 | 0 | 0 | 784608 | a33e3330fef9e0019b908f3bfcd6d7a4e1e1a57a3665b2471c8b6147b4520b24 |
| 2 | build/run2 | Z | LEAN_PATH=. lean -o Z.olean Z.lean | 0 | 2.129 | 1245 | 0 | 0 | 0 | 1093696 | e5b4b424c73bcaf9e97b387e4c5b86058f1ec80c0b6bc36cbea98764be322ab5 |
| 2 | build/run2 | FiniteB | LEAN_PATH=. lean -o FiniteB.olean FiniteB.lean | 0 | 0.677 | 458 | 0 | 0 | 0 | 369168 | 1e704155442c3ff40586f9dd5c8db7f63373cbd43f6e267df208a36fa614ed66 |
| 2 | build/run2 | CrossX1 | LEAN_PATH=. lean -o CrossX1.olean CrossX1.lean | 0 | 1.173 | 909 | 0 | 0 | 0 | 386048 | 95e07e83f5f9ed3b4a00643407acec8cd0d054bd7f4cf8fa481e0210b9037aba |

- Run 1 合计耗时 10.0 s；11 个模块 stdout 依序合并 SHA-256 886c4a30d29da0f637322aaf2ef0aae2b818b53413ed1f4ff0c2bdfec544b947，与作者 lean.log 逐字节相同。
- Run 2 合计耗时 10.05 s；11 个模块 stdout 依序合并 SHA-256 886c4a30d29da0f637322aaf2ef0aae2b818b53413ed1f4ff0c2bdfec544b947，与作者 lean.log 逐字节相同。

- DistanceB.olean：Run 1 7be468f1c7086cb7016aed215927eef2743a2166810487a7ab2a395bddf660d7，Run 2 7be468f1c7086cb7016aed215927eef2743a2166810487a7ab2a395bddf660d7 → 逐字节一致
- BoxesB.olean：Run 1 4f57410792f449c0d2e2876de236fb537984d372d3dad465f1f8c75f2cbf875b，Run 2 4f57410792f449c0d2e2876de236fb537984d372d3dad465f1f8c75f2cbf875b → 逐字节一致
- Merge12.olean：Run 1 c7a95c082fce2e02cb4f57ae9c8ae92e842bc2679f70c628fd363e046890abe0，Run 2 c7a95c082fce2e02cb4f57ae9c8ae92e842bc2679f70c628fd363e046890abe0 → 逐字节一致
- SelectB.olean：Run 1 6c400326f74e2d104530e89920d1f1a832834498f7d3bc81c26befa489998943，Run 2 6c400326f74e2d104530e89920d1f1a832834498f7d3bc81c26befa489998943 → 逐字节一致
- ReturnB.olean：Run 1 48f00aa0adea50bfdf1bf6f473350c713f4ca13437f0856e1c244b9096c4aa77，Run 2 48f00aa0adea50bfdf1bf6f473350c713f4ca13437f0856e1c244b9096c4aa77 → 逐字节一致
- GateB.olean：Run 1 b968f6c9ac79e738c01850e1f476a434498d0998ca22138008a707e39d7e348a，Run 2 b968f6c9ac79e738c01850e1f476a434498d0998ca22138008a707e39d7e348a → 逐字节一致
- InductB.olean：Run 1 11c63a8a7d4331b917a2af088b4ab7f70133afd9d0a04ce7cbb57c33896cebf4，Run 2 11c63a8a7d4331b917a2af088b4ab7f70133afd9d0a04ce7cbb57c33896cebf4 → 逐字节一致
- Chain.olean：Run 1 a33e3330fef9e0019b908f3bfcd6d7a4e1e1a57a3665b2471c8b6147b4520b24，Run 2 a33e3330fef9e0019b908f3bfcd6d7a4e1e1a57a3665b2471c8b6147b4520b24 → 逐字节一致
- Z.olean：Run 1 e5b4b424c73bcaf9e97b387e4c5b86058f1ec80c0b6bc36cbea98764be322ab5，Run 2 e5b4b424c73bcaf9e97b387e4c5b86058f1ec80c0b6bc36cbea98764be322ab5 → 逐字节一致
- FiniteB.olean：Run 1 1e704155442c3ff40586f9dd5c8db7f63373cbd43f6e267df208a36fa614ed66，Run 2 1e704155442c3ff40586f9dd5c8db7f63373cbd43f6e267df208a36fa614ed66 → 逐字节一致
- CrossX1.olean：Run 1 95e07e83f5f9ed3b4a00643407acec8cd0d054bd7f4cf8fa481e0210b9037aba，Run 2 95e07e83f5f9ed3b4a00643407acec8cd0d054bd7f4cf8fa481e0210b9037aba → 逐字节一致

- 包内没有附带 .olean，故无作者 .olean 可比；作者 lean.log（90 行 #print axioms）与两遍 11 个模块 stdout 依序合并后逐字节相同。
- 警告：0；Try this:：0；sorryAx：0。说明：脚本对子串「error」的计数在 DistanceB、ReturnB 各为 1，实为作者 #print axioms 输出中的定理名 'GateB.rnd_error'、'GateB.error_id'，并非编译错误；两遍全部 rc=0，stderr 全为空。

**结论：PASS**（两遍 11/11 模块 rc=0，0 警告，全部 .olean 两遍逐字节一致，合并日志与作者 lean.log 一致）。

## 禁用词静态扫描

对 order.txt 所列全部 11 个 .lean 扫描；「原文」为逐行子串匹配，「代码」为去掉嵌套块注释、行注释与字符串字面量后的匹配。

| 文件 | 词 | 原文命中 | 代码命中 |
|---|---|---:|---:|
| DistanceB.lean | sorry | 0 | 0 |
| DistanceB.lean | admit | 0 | 0 |
| DistanceB.lean | native_decide | 0 | 0 |
| DistanceB.lean | axiom | 0 | 0 |
| DistanceB.lean | partial def | 0 | 0 |
| DistanceB.lean | unsafe | 0 | 0 |
| DistanceB.lean | implemented_by | 0 | 0 |
| DistanceB.lean | extern | 0 | 0 |
| BoxesB.lean | sorry | 0 | 0 |
| BoxesB.lean | admit | 0 | 0 |
| BoxesB.lean | native_decide | 0 | 0 |
| BoxesB.lean | axiom | 0 | 0 |
| BoxesB.lean | partial def | 0 | 0 |
| BoxesB.lean | unsafe | 0 | 0 |
| BoxesB.lean | implemented_by | 0 | 0 |
| BoxesB.lean | extern | 0 | 0 |
| Merge12.lean | sorry | 0 | 0 |
| Merge12.lean | admit | 0 | 0 |
| Merge12.lean | native_decide | 0 | 0 |
| Merge12.lean | axiom | 0 | 0 |
| Merge12.lean | partial def | 0 | 0 |
| Merge12.lean | unsafe | 0 | 0 |
| Merge12.lean | implemented_by | 0 | 0 |
| Merge12.lean | extern | 0 | 0 |
| SelectB.lean | sorry | 0 | 0 |
| SelectB.lean | admit | 0 | 0 |
| SelectB.lean | native_decide | 0 | 0 |
| SelectB.lean | axiom | 0 | 0 |
| SelectB.lean | partial def | 0 | 0 |
| SelectB.lean | unsafe | 0 | 0 |
| SelectB.lean | implemented_by | 0 | 0 |
| SelectB.lean | extern | 0 | 0 |
| ReturnB.lean | sorry | 0 | 0 |
| ReturnB.lean | admit | 0 | 0 |
| ReturnB.lean | native_decide | 0 | 0 |
| ReturnB.lean | axiom | 0 | 0 |
| ReturnB.lean | partial def | 0 | 0 |
| ReturnB.lean | unsafe | 0 | 0 |
| ReturnB.lean | implemented_by | 0 | 0 |
| ReturnB.lean | extern | 0 | 0 |
| GateB.lean | sorry | 0 | 0 |
| GateB.lean | admit | 0 | 0 |
| GateB.lean | native_decide | 0 | 0 |
| GateB.lean | axiom | 0 | 0 |
| GateB.lean | partial def | 0 | 0 |
| GateB.lean | unsafe | 0 | 0 |
| GateB.lean | implemented_by | 0 | 0 |
| GateB.lean | extern | 0 | 0 |
| InductB.lean | sorry | 0 | 0 |
| InductB.lean | admit | 0 | 0 |
| InductB.lean | native_decide | 0 | 0 |
| InductB.lean | axiom | 0 | 0 |
| InductB.lean | partial def | 0 | 0 |
| InductB.lean | unsafe | 0 | 0 |
| InductB.lean | implemented_by | 0 | 0 |
| InductB.lean | extern | 0 | 0 |
| Chain.lean | sorry | 0 | 0 |
| Chain.lean | admit | 0 | 0 |
| Chain.lean | native_decide | 0 | 0 |
| Chain.lean | axiom | 0 | 0 |
| Chain.lean | partial def | 0 | 0 |
| Chain.lean | unsafe | 0 | 0 |
| Chain.lean | implemented_by | 0 | 0 |
| Chain.lean | extern | 0 | 0 |
| Z.lean | sorry | 0 | 0 |
| Z.lean | admit | 0 | 0 |
| Z.lean | native_decide | 0 | 0 |
| Z.lean | axiom | 0 | 0 |
| Z.lean | partial def | 0 | 0 |
| Z.lean | unsafe | 0 | 0 |
| Z.lean | implemented_by | 0 | 0 |
| Z.lean | extern | 0 | 0 |
| FiniteB.lean | sorry | 0 | 0 |
| FiniteB.lean | admit | 0 | 0 |
| FiniteB.lean | native_decide | 0 | 0 |
| FiniteB.lean | axiom | 0 | 0 |
| FiniteB.lean | partial def | 0 | 0 |
| FiniteB.lean | unsafe | 0 | 0 |
| FiniteB.lean | implemented_by | 0 | 0 |
| FiniteB.lean | extern | 0 | 0 |
| CrossX1.lean | sorry | 0 | 0 |
| CrossX1.lean | admit | 0 | 0 |
| CrossX1.lean | native_decide | 0 | 0 |
| CrossX1.lean | axiom | 0 | 0 |
| CrossX1.lean | partial def | 0 | 0 |
| CrossX1.lean | unsafe | 0 | 0 |
| CrossX1.lean | implemented_by | 0 | 0 |
| CrossX1.lean | extern | 0 | 0 |

合计：原文 0，代码 0。

## #print axioms（独立检查档）

另建干净目录 build/axrun1、build/axrun2，放入 Run 1 的 11 个 .olean 与源档，编译独立检查档 AxiomCheck.lean（import CrossX1，对 CrossX1.lean 中声明的全部 16 个 theorem 与 7 个 def，共 23 条，逐一 #print axioms）。两次 rc=0，stderr 为空，输出逐字节一致（SHA-256 32282c704b485f54d3ce3eebdd145eff5173927b560a429351b5382d247239a1）：

~~~
'A00X1.projectFold' depends on axioms: [propext, Quot.sound]
'A00X1.Test' depends on axioms: [propext]
'A00X1.Screen' depends on axioms: [propext]
'A00X1.hold' depends on axioms: [propext, Quot.sound]
'A00X1.shift' depends on axioms: [propext, Quot.sound]
'A00X1.join' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00X1.viaSmaller' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00X1.E10' does not depend on any axioms
'A00X1.W10' does not depend on any axioms
'A00X1.screen10' depends on axioms: [propext, Quot.sound]
'A00X1.example10' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00X1.shifted10' does not depend on any axioms
'A00X1.original10' does not depend on any axioms
'A00X1.W8' does not depend on any axioms
'A00X1.divisible8' depends on axioms: [propext]
'A00X1.allPairs8' depends on axioms: [propext]
'A00X1.child8' does not depend on any axioms
'A00X1.safe8' does not depend on any axioms
'A00X1.smallDelete' does not depend on any axioms
'A00X1.allBlocked' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00X1.X' does not depend on any axioms
'A00X1.Y' does not depend on any axioms
'A00X1.stress' does not depend on any axioms
~~~

CrossX1.lean 自带的 16 行 #print axioms（编译 stdout，即作者 lean.log 的最后 16 行）与上表对应 16 个 theorem 一致：

~~~
'A00X1.projectFold' depends on axioms: [propext, Quot.sound]
'A00X1.hold' depends on axioms: [propext, Quot.sound]
'A00X1.shift' depends on axioms: [propext, Quot.sound]
'A00X1.join' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00X1.viaSmaller' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00X1.screen10' depends on axioms: [propext, Quot.sound]
'A00X1.example10' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00X1.shifted10' does not depend on any axioms
'A00X1.original10' does not depend on any axioms
'A00X1.divisible8' depends on axioms: [propext]
'A00X1.allPairs8' depends on axioms: [propext]
'A00X1.child8' does not depend on any axioms
'A00X1.safe8' does not depend on any axioms
'A00X1.smallDelete' does not depend on any axioms
'A00X1.allBlocked' depends on axioms: [propext, Classical.choice, Quot.sound]
'A00X1.stress' does not depend on any axioms
~~~

全环境审计（Audit.lean / RunAudit.lean，对 11 个模块的全部非内部常量 collectAxioms；两次 rc=0，输出逐字节一致，SHA-256 ec31cf7943508514cb4ce966f5f81ae942a7eb6caa932002ef45a05982b55fc2）：共 242 个常量（BoxesB 14、Chain 36、CrossX1 24、DistanceB 14、FiniteB 18、GateB 11、InductB 17、Merge12 10、ReturnB 6、SelectB 40、Z 52）；种类 ctor 18、def 80、inductive 10、rec 10、theorem 124；声明为 axiom 的常量 0；依赖非标准公理的常量 0。

CrossX1 模块常量明细：

~~~
A00X1.E10	def	[]
A00X1.E10.eq_1	theorem	[]
A00X1.Screen	def	[propext]
A00X1.Test	def	[propext]
A00X1.W10	def	[]
A00X1.W8	def	[]
A00X1.X	def	[]
A00X1.Y	def	[]
A00X1.allBlocked	theorem	[propext, Classical.choice, Quot.sound]
A00X1.allPairs8	theorem	[propext]
A00X1.child8	theorem	[]
A00X1.divisible8	theorem	[propext]
A00X1.example10	theorem	[propext, Quot.sound, Classical.choice]
A00X1.hold	theorem	[propext, Quot.sound]
A00X1.join	theorem	[propext, Quot.sound, Classical.choice]
A00X1.original10	theorem	[]
A00X1.projectFold	theorem	[propext, Quot.sound]
A00X1.safe8	theorem	[]
A00X1.screen10	theorem	[propext, Quot.sound]
A00X1.shift	theorem	[propext, Quot.sound]
A00X1.shifted10	theorem	[]
A00X1.smallDelete	theorem	[]
A00X1.stress	theorem	[]
A00X1.viaSmaller	theorem	[propext, Quot.sound, Classical.choice]
~~~

结论：23 条声明的 #print axioms 全部只依赖 [propext, Classical.choice, Quot.sound] 或其子集，或无公理；无 sorryAx，无自定义公理。

## 范围说明

- 本记录只核验编译、日志、.olean、禁用词与公理；不评判数学内容。
- 按作者 §6 自述：CrossX1.lean 共 16 条作者机核声明，核心为 projectFold、hold、shift、join、viaSmaller、allBlocked，其余为实例；Lean 形式化正整數表的接回和反向必要條件；一般反例族及對稱餘量分析在紙面。
- 本轮未重跑 JS / Python 交叉算（replay.py 的非 Lean 部分），只做 Lean 双编与哈希核验。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

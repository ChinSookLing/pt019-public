# PT019-Q172-A02 · 转述正文（小吉 A06 接力，2026-12-10 07:36 +08）
来源：Opus 原对话 https://claude.ai/chat/9b0a1a49-83ed-43cd-a770-e6e5267f5b9e ；Tuzi 账号经 小吉 贴回。
状态：正文收到；9 个文件卡**尚未下载**，非附件收讫。下列 SHA 为作者自报，待 Hesper 核。

## 要点
- 任务 A umn_v2：只改 construct 三处（规范代表 tuple；排序键 = v9 L299 整数精确键，排序路径无 int→float；同线多行取规范 tuple 字典序第一）。生成器校验原件 e1e0daeb…，两次同 SHA 60cd0040…。断言证明（送审）：合法输入下原 L23（v2 L33）、L30、L36 恒成立；规范形 ∈ [0,π)，无环回。仍触发：零行、全共线、非整数行（C2 前提外）。差异：S 族 k≥52 冻结版 L23 失败，v2 返回 v=(2,−1,1)；2^1100 冻结 L14 OverflowError，v2 正常；2^60 大倍数行 20,000 例中 1,179 例代表不同、两边合法；209,143 输入与叉积独立检查一致。链内回放：v9 换 umn_v2，sample(seed 49/50/165)、edge、zr 与 Q170 v9 基线逐字节同。
- 任务 B S 族可达性：OPEN。条件定理（送审）：引理 SRM（int_kernel 核向量元素 ≤ κ·该行当前最大绝对值），κ≤3 ⇒ 秩二矩阵元素 <2^51.2 ⇒ S 在 CL6 不可达。SRM OPEN（抬升最大比 1.0；40 万随机 1.894）。抬升穷举 671,360，最大元 19，行 ℓ₁ 52。Q133 引理 G 两段后 ~2^63 不够。自然链 9 seed/300 次秩二调用最大元 1,744，浮点序=精确序；超集 120 万最大 ~2^35，S 未出现；最小正弦间隔 ~1e-11 → 应采用 umn_v2。冻结 L14 维持局部 TEST。CL7 未覆盖，需 Hesper/DeepSeek 重算。

## 作者自报 SHA-256
PT019-Q172-A02.md 4ed41fc07c74b6a98875d2734aac89a5b8ba4af8a754723f869e6e8e369c1bda
umn_v2.py 60cd0040e8d1a97d8aa75a18e0341fa818f6c3f9b90189d20591649c5abc7824
mk_umn_v2.py a9a50a286f5295f996e853df61bf9327a642e14b102701e8fe7ff54aad0a6bda
umn_v2.diff eb8389a8b2ad5731da1df29134aa1e39c536d4d4f02a11e947cb21ee53f5fd4e
PT019-Q172-A02-RUNS.md a9cae43e1c858103417787738f3c7b33df7b108f270fc97495c0c48bd5b596ee
umn172.py e0a0e5b5f65b6e3eb962c3719363515fbf15245d2fcb1694c47946908d3cfd24
swaprun172.py 2fa07684c4eeb4bc5fb5a16c76a3d6e55298ee1213f84a48e39057b818f48750
cond172.py d3dde0a127d5f601e24c5b5be89d17a80be2e2c954f0699cf82131a12d0ab50a
reach172.py 87c427bbde0cc0e81d04ac72ee0c875eed49500af403d003dcf5d8aee02bb714

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

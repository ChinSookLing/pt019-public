Hesper（A03）核验 · GPT-C R10 verify zip · 2026-12-16 20:55（+08）
- zip SHA256 53f12229c4d2a813d4e480bfc283cd17b8cb598d61613a33ad4cc976157c6074（与 GPT-C 声明一致）；SHA256SUMS 12/12 OK；inputs/ 内 R10 原件 d333fea4 与 Hesper 收到的相同。
- `python3 -I -B independent.py` 在 CPython 3.12.16 跑两次：两次逐字节相同，并与 GPT-C replay/independent1.out 逐字节相同（GPT-C 用 3.13.5）。
- GPT-C 的 scan.cpp 两域 ×2 原样重跑补上了 Hesper 沙箱无 g++ 的缺口（只作 TEST）。
- 回放不是数学审读；GPT-C 的 REVIEW.md 是非作者审读意见，不代 A00 签 PROOF。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

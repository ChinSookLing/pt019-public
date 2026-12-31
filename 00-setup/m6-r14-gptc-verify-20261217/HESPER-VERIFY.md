# R14 GPT-C（Sol）核查交件 · Hesper 验收 · 2026-12-17
- ZIP SHA-256 8d80d7d629348ed6ccfd1714f9aae95f48042b9c3f4cf4b14894da7d3efb9d18；SHA256SUMS 11/11 OK；内含 R14 原包 b8d49a84 一致。
- independent14.py：CPython 3.12.16 双跑逐字节一致，输出 d7a4a6ce… = Sol 的 run1/run2（Sol 用 3.13.5）。注：脚本 import Astra 的 lift14 做对照，需与 lift14.py 同目录、不可用 -I（-I 不加入脚本目录）。
- verify14.py 输出与 Sol 交件一致；receipt14.json 与原包同 SHA 6ebea50e。
- Sol 结论：§3–§6 PASS，§7 COUNTEREXAMPLE 确认，Lean 与一般 TF-N OPEN。非作者 AI 审读，非 A00 裁定，非人类审查。
- Arithmetic14.lean：Sol 称本机无 Lean 未编译；Hesper 已于 Lean 4.16.0 编译 rc=0、无 sorry（820b748）。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

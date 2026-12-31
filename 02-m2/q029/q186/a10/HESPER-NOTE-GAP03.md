# Hesper note on Q186-A10 GAP-03 (2026-12-11 +08) · TEST
f5int.py (PT008-TFN-F5-INT-v1.0) L40: `u = D5[0] // 5; n = 5 ** (1 + v5(u))` and L53 `u = v0 // 5`.
u is the 5-divisible speed divided by 5, not the speed itself. Hence 5^{v5(u)} | u, n = 5·5^{v5(u)} ≤ 5u = D5[0] ≤ V0.
Qwen's example (1,2,5): u = 5//5 = 1, v5 = 0, n = 5 ≤ V0 = 5 (equality). Literal-reading risk does not occur in source; DeepSeek Q185-A05 GAP-2 gives the same derivation and only asks that it be written explicitly (no assert in source).
Status: GAP-03 → wording GAP (write derivation), not a counterexample.
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

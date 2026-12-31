# A03 核对 PT019-DENSE-A00-FABLE（2026-12-24 13:58 +08）
- zip SHA 7f61c20e…a459；SUMS OK；replay 2/2 PASS。
- build.sh（Lean 4.16.0 核心）PASS：八条（lowHoleStop、readOne、readTwo、readA1、readA2、earlyA2、missOne、missTwo）仅 propext、Quot.sound；无 sorry、无 native_decide。
- A03 精确抽查：A1 22/45→1/15、32/65→1/5；A2 23/389→2/389、877/4811→25/4811；32 人两行例 72/127→4/127，首个闭安全既约分母 127。
- 小注：§7.2 表两行例「取较小分子」写 55/127；A03 精算 Q=127 上闭安全分子为 50,55,59,68,72,77，最小应为 50/127（不影响结论）。
- 双审卡 PT019-RV-DENSEF-card.txt → Qwen、Kimi。

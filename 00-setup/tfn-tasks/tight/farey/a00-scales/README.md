# PT-019｜A00 SCALES：同一條快行能封多少窗口（2026-12-24 19:53 +08）
- 件 SHA-256 ac5cb9f2a8be303237fb4b9c14ef500d64877a77e3245932c7fdaebaeef4c298；SUMS 全過。
- A00 狀態：A（純未補、s≤N/100、q≥49N/100）、B（缺1、f≤N/6）、C（全圈，2q−N+2≥5s）、D（混合，q≥84N/100 簡式）均紙面 IDEA；§6 例族 TEST；Lean 14 條 TEST。一般 O、TF-N OPEN。
- A03：quick 重放 ×2 一致；Lean Scale.lean 14 條公理與 axioms.txt 相符（twoChoices、threeChoices 含 Classical.choice，三條常數無公理）；無 sorry/native_decide。另核 N=46、y=120 兩擁有者、§5 常數 99/2000>(108/95)(43/1000)、純未補 42/1000、混合 <43/1000、48(6/95)^4<1/1000、B 的 2(u+u³/3)>右界、(24/25)^100>1/64。
- 繞圈檢查：關鍵步為局部保留引理（回看早期安全集），非預選共同分子；剩餘缺口改寫為「超大行在 128N² 倍率內密集（s>N/100）」，是前件「尾行跨 b 重用」的具體化，非同一未證句重複。

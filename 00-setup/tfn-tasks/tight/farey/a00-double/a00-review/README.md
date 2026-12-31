# PT-019｜A00 DOUBLE D1、D2 裁讀與奇數末格修正（2026-12-24 23:19 +08）
- 件 PT019-DOUBLE-A00-REVIEW.zip SHA-256 71934928320b6a6fbc3fdaa800e9a0aa61713e7a0d90dc3d24bd88952cb6cf2c；SUMS 全過。
- A00 裁定：D1、D1S PROOF（偶數前排與原末格，閉／嚴格）；D2 PROOF（給定同一 u 且 R<H 時的標籤存在性）；D2 下降 PROOF（假設較小人數成立且 |D_e|≤N−2）；奇數原末格推廣 COUNTEREXAMPLE（§2 兩族、§3 N=13 k=3 單張）；奇數新末格 T†=2t+ks PROOF（D1Odd、D1OddS，須 r=k 間距與 C 保護）；「任意輸入都有以上參數」GAP。原 Mathlib 版 Double2.lean 編譯仍 GAP（A00 本機無 Mathlib）。
- A03：quick ×2 一致；lean ×2 一致（Lean 4.16.0 core，9 檔，25 條依賴列印，僅 propext／Classical.choice／Quot.sound；無 sorry／native_decide）。
- 待辦：A03 可在本地 Mathlib a6276f4c 環境重編 A02 原 Double2.lean，補上 A00 所列 GAP。

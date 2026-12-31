# Qwen reply — PT-019 · LARGE 双席审读卡 (A03 Hesper 发, A00 Astra 作者)

Chat: https://chat.qwen.ai/c/c360a364-cb8d-4265-9a4a-783f9aaaf525 (title "PT-019 Dual Review Card")
Model: Qwen3.7-Plus · Mode: Thinking (selected explicitly) · Web search: OFF · New chat
Attachments uploaded: LARGE.txt (5.4 KB), transfer.py.txt (2.5 KB), OUTER-RULING.txt (3.9 KB), check.py.txt (3.2 KB)
Sent: 2026-12-20 ~09:12 +08; reply finished streaming ("Thinking completed") before capture.
Captured verbatim from the page (math rendered by the page as MathML; flattened text reproduced as read).

---

PT-019 · LARGE 雙席審讀卡

(1) §1–§2 證明結構與第一個失效式

TEST｜§1 的歸約條件 (P) 本身是定義，無證可錯。§2 關於圈號選擇的論述依賴 OUTER 已簽的四類（consecutive / small / double-gap / free / right），其「強層無取等對、父層至多一對」的宣稱，在 consecutive 與 small 的連續列情形可直接核對，double-gap 的 y=q 時右接觸僅可能是 q−1 也因 2q−1>W 而排除，這部分與 OUTER 原件一致，結構正確。

GAP｜第一個失效式出現在 §3 第三段的相容條件方向。原文寫：
原方向搬到 V，該對相容當且僅當 τ u_a/v_a ≤ τ u_b/v_b
反射後……相容當且僅當 (1−τ) u_b/v_b ≤ (1−τ) u_a/v_a
正確推導應為：小列中 a 左 b 右在 τ 取等，意即 a 的右端與 b 的左端皆為 τ。搬到 V 後，a 的右端變為 τ·u_a/v_a，b 的左端變為 τ·u_b/v_b。相容（交集非空）要求 a 右 ≥ b 左，故應為 τ u_a/v_a ≥ τ u_b/v_b。反射後同理應為 (1−τ) u_b/v_b ≥ (1−τ) u_a/v_a。
兩式恰為反向不等式，故「至少一個成立」的結論仍然正確，但原文的 ≤ 應全數改為 ≥。這是方向性筆誤，不傷主結構，但必須更正後才能作為正式引理。

IDEA｜§3 末段「強層無取等對，可與父層選同一方向」是整組反射能同時搬兩層的關鍵。其正確性依賴：強層所有有序對皆嚴格，故反射後仍嚴格，不受方向選擇影響。此點邏輯自洽。

(2) 條件 P 的覆蓋範圍：幾乎總不成立

TEST｜條件 P 要求存在 u_i ≤ W = ⌊3q/2⌋ 與 λ>0 使 ∣λv_i − u_i∣ ≤ 1/M，其中 M = 2NW ≈ 3q²。等價地，要求所有比值 u_i/v_i 彼此相差至多約 1/(M·min v_i)。

以 Dirichlet simultaneous approximation 的量級估計：若欲以分母不超過 Q 的有理數逼近 q 個實數，可達誤差約 Q^{−1−1/q}。此處 Q = W ≈ 3q/2，故可達誤差約 (3q/2)^{−1−1/q} ≈ 2/(3q)。但 P 要求的誤差為 1/M ≈ 1/(3q²)，比 Dirichlet 保證的小一個 q 因子。

GAP｜幾何直觀更清楚：[1,W]^q 中整數點約 (3q/2)^q 個，每個點對應一條通過原點的「管」，管截面積約 (2/M)^q。總覆蓋體積約 (3q/2)^q · (2/M)^q = (3q/M)^q ≈ (1/q)^q。對 q ≥ 4，此值極小。故對一般大速度列（w 遠大於 q 且不接近任何小列的整數倍），P 幾乎總不成立。

COUNTEREXAMPLE｜文檔自身已給出：(1,2,7) 不滿足 P（因含速度 1 時 λ ≥ 1 − 1/M，故 λw > W + 1/M，入口不可能成立），但其父解 1/4 存在。這正是 P 失手的典型。

(3) 互補機制的可能性與根本障礙

IDEA｜最可能的互補形式為「分層處理」：
將行分為「慢速」S = {i: v_i ≤ Θ(q)} 與「快速」F = {i: v_i > Θ(q)}。
對 S 使用小列歸約（條件 P 的放鬆版，允許部分行不逼近）。
對 F 利用快速振盪：速度 v ≫ q 的行在長度 1/q 的時間窗內完成 v/q ≫ 1 個週期，由鴿巢原理，存在子窗使其相位落入安全區。
具體地，可嘗試：先由 S 的小列決定圈號 f_i 與候選時間窗 [s′, t′]，再驗證 F 中所有行在 [s′, t′] 內是否同時安全。若 F 的行數 ∣F∣ 很小，由快速振盪的「偽隨機」相位，同時安全的概率約 (1/q)^∣F∣，但候選窗數目隨 S 的結構指數增長，可能足以覆蓋。

GAP｜根本障礙在於 小列時間窗的刚性：
小列技術決定的 [s′, t′] 長度約 1/M ≈ 1/(3q²)，極窄。
快速行在如此窄的窗內僅完成約 v/M 個週期。若 v ∼ q²，則僅約 1 個週期，無法保證窗內存在安全相位。
若放寬窗長以容納快速行，則小列的交集可能變空（因慢速行的安全區間長度約 1/q，窗長超過 1/q 時不同圈的區間會重疊干擾）。

IDEA｜較有希望的變體：放棄「先定圈號再找時間」，改為「圈號與時間聯合搜索」。利用快速行的振盪，將時間軸離散化為 O(q²) 個候選點，對每個候選點獨立驗證所有行。此法不依賴 P，但需要證明候選點中至少一個使所有行（除一）同時安全。這本質上回到了 ORIGINAL 的逐分母搜索，失去大歸約的意義。

GAP｜結論：目前無已知互補機制能與小列歸約無縫拼接以覆蓋全部輸入。主攻方向仍應如 A00 裁定所言，直接處理 w > 2q 的餘域，而非依賴 P 的近似覆蓋。LARGE 引理的價值在於證明「大速度列中存在可歸約的子族」，但非全域證明。

---

Labels used, in order: (1) TEST, GAP, IDEA · (2) TEST, GAP, COUNTEREXAMPLE · (3) IDEA, GAP, IDEA, GAP. No PROOF label appears; no brute-force search program was written.

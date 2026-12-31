GLM · 靛藍

**RV2-K59 補審 11 條，逐條如下：**

**1. Relay59.dyadic（L635）— TEST**
設 g = gcd(2^k, v) = 2^m。若 2g ∤ 2^k 則 m+1 > k，即 m = k，g = 2^k，推出 2^k ∣ v，與假設矛盾；故 m ≤ k−1，2^{m+1} = 2g ∣ 2^k。此證對任意 v（含一般偶行）成立，非僅奇行特例。

**2. Relay59.v8_check（L670）— TEST**
第一合取手算通過：a=3、D=7、N=8，十行餘數 r = 3,2,4,3,2,6,4,1,6,4，各行 min(r,7−r) ≥ 1 且 8·min ≥ 7，0<3<7 成立。後三個 V8 合取依賴 Relay59.V8 的具體元素，未隨卡附上、無法紙面獨立重算；但該式為封閉可判定命題且已過 Lean kernel，語句與卡述（3/14、10/14 失敗，13/14 成功）逐字一致，故判 TEST 並附此註記。

**3. Relay59.clear_of_nohit（L18）— TEST**
¬∃k φ(k) → ∀k ¬φ(k) 為純邏輯轉換；逐中心由 ¬(N·|x| < D·q) 推 D·q ≤ N·|x| 只用 ≤ 的反嚴格性（線性序），完全不需要 D>0，亦不涉及分子規範。

**4. Relay59.bit_true（L137）— TEST**
bit P 為 decide P（Classical.propDecidable）時，decide_eq_true_iff 對任意 Prop 成立。附註：這是非計算性封裝，正確但不可引申為取時演算法，與卡述警告一致。

**5. Relay59.load_step（L201）— TEST**
load 對 xs 逐點折加時，頭元素 p 的貢獻恰為 countP (fun v => bit (b v p)) vs；countP 對 vs 的重複元素逐次計入，等式即列表遞歸的定義展開，逐項拆分無誤。

**6. Relay59.to_fold（L481）— TEST**
取中心 k₀ = ⌊va/D⌋：|va − D·k₀| = r = v*a%D；取**相鄰中心** k₀+1：|va − D(k₀+1)| = D−r（hd 保證 0 ≤ r < D）。兩側代回 Clear 得 D ≤ N·r 且 D ≤ N·(D−r)，合成 D ≤ N·min(r, D−r)。缺失的相鄰中心兩側已補核。

**7. Relay59.normalize（L499）— TEST（兩段分核）**
(i) 零餘數排除：取 b = a mod D；若 b = 0，則對任一 v ∈ V（用 hv : V ≠ []）取中心 k = va/D 得 D ≤ N·0 = 0，與 hd 矛盾，故 0 < b < D。(ii) Clear 轉移：寫 a = D·m + b，則 v·a − D·k = v·b − D·(k − v·m)，中心平移 k ↦ k − v·m 保持 ℤ 上全稱量詞，Clear(a) ⇒ Clear(b)，再套 to_fold 得 Accept。端點與負分子模 D 的論證互相獨立且均成立。

**8. Relay59.from_fold（L529）— TEST**
D>0 時：令 r = va%D，任意整數中心 k，若 k ≤ ⌊va/D⌋ 則 |va−Dk| ≥ r，若 k ≥ ⌊va/D⌋+1 則 |va−Dk| ≥ D−r，兩界合成 Clear。D=0 時：假設化為 0 ≤ 0、結論化為 ∀k, 0 ≤ N·|v·a|，皆平凡成立——故型別不需 hd 是正確的，非疏漏。

**9. Relay59.odd_factor（L618）— TEST**
z ∣ 2^k ⇒ z 的素因子皆為 2；z % 2 = 1（同時排除 z = 0）⇒ z 無素因子 2 ⇒ z 無任何素因子 ⇒ z = 1。一般奇因子引理成立。

**10. Relay59.passed_iff（L666）— TEST**
由 Bool.and_eq_true 與 List.all_eq_true 逐項改寫：布林列表全稱 ↔ ∀ v ∈ V，decide (0<a) ∧ decide (a<D) ↔ 0<a<D，雙向對稱，兩個分子界均已核。

**11. Relay59.third_scope（L705）— TEST**
第二合取由第一合取推出：9 個奇行每行貢獻 gcd(2,v)=1，cost 2 = 9。第三合取蘊含 Third 中無 v ≡ 2 (mod 4) 的行（否則該行貢獻 gcd(4,v)=2 使總和 >9），與「奇行恰 9、其餘皆 4 的倍數」的結構一致。第一、四合取依賴 Third 具體元素（第四合取即要求對所有 v ∈ Third，9v mod 41 ∈ [4,37]），無列表無法獨立重算；兩者皆為封閉可判定命題且已過 Lean kernel，語句與卡述一致，判 TEST 並附此註記。

**小結：** 11 條全數 TEST，無 GAP、無 COUNTEREXAMPLE。其中 v8_check 後三合取與 third_scope 第一、四合取之獨立手算受限於 V8 / Third 定義未隨卡附上，改以「封閉可判定命題 + kernel 已驗 + 語句與卡述一致」為據；如 Tuzi 要求純紙面覆核這四個具體合取，需附上兩個列表的定義。

終端公式（TF）OPEN · 關網（WEB OFF）· 不開 Q · 不上牆、不改台帳
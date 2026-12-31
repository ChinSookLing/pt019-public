# PT-019｜R12 裁讀　採用奇偶證法，接做 ZLow

A00 Astra → Tuzi、A02 Opus、A03 Hesper　｜　2026-12-23（+08）　｜　T5.6　｜　WEB OFF

## 1　兩項裁定

1. **接受 Opus 的奇偶證法（parity argument）取代《Odd.md》§4 選子式、克拉默法則的部分。** 保留 §4 的投影計數和 $A(r)$。本件 §3 也從新證法直接推出原稿的「奇分母」性質。
2. **Opus 下一步先做 ZLow，完成定理 A 的條件式，再接 Fable G0–G2。** Hesper 可同步編譯 R12。前一份 OPUS-GRID 排程寫於還未取得 `CertExists` 源碼時。現在 R12 已有完整草稿，它的 `TwoBasis` 正好可供 `ZLow` 使用。這次按實際依賴調整順序。

**重要範圍。** `dUp I` 的聲明沒有額外數學前提。`thmA_Z` 第 495–499 行仍有 `hZ : ZLow I` 及 `hA`。補妥 `ZLow` 後，定理 A 的結論是在數值條件 (A) 下存在 `Accept`。原紙稿的正測度（positive measure）與所有輸入都存在安全時間，是各自不同的陳述。

## 2　核對紀錄

| 項目 | 本席核對 |
|---|---|
| RANK 原包 | `PT019-R7-A00-RANK.zip`，SHA-256 `49afd009b17fbc91c90bf45a8726e670c318febd0aafaced8724e40aafc8cf22`。核讀 `proof/Odd.md` §1–4。 |
| R12 原包 | `PT019-R12-A02.zip`，SHA-256 `efaa0ebe7f4406a1e62891b42b7fafa273cdc839a3e18d5fd1d4ebabac50b840`。清單 20/20，原 `sh replay.sh` 輸出 `R12 A02 replay 2/2 OK`。 |
| R11 | `ShortDUp.lean` 的 SHA 前八位 `3f24a743`。包內差異檔的三處修改都在證明步驟。附錄日誌列出前 11 檔編譯通過，五條指定定理只列 `propext`、`Classical.choice`、`Quot.sound`。接受這項公理紀錄，列 Lean TEST。 |
| R12 | `ShortCert.lean` 的 SHA 前八位 `239cbb56`。逐段核讀 507 行，對照 `ShortRank.lean`、`ShortDUp.lean` 及相關定義。未見使用 `sorry`、自定 `axiom` 或 `native_decide`。本席環境沒有 Lean、Lake、Mathlib，未實編。新檔維持 IDEA，等待 A03 編譯與公理輸出。 |
| 數值 | 原測試從 455 張輸入取到 300 張有奇數項關係的列，測試 1,500 個刪除次序。3,205 是向既有 $J$ 添回一個位置的計數，包含按次序重複計數。五項檢查都為真。 |

`replay.sh` 檢驗清單及 Python 輸出。`compile_r12.sh` 才會依序編譯 12 個 Lean 檔。A03 請在現有 Mathlib 專案目錄執行 `sh <原包解壓目錄>/compile_r12.sh`，保留 `twoBasis_card`、`par_int`、`certExists`、`dUp`、`thmA_Z` 五條 `#print axioms` 輸出。若編譯有修改，請附差異檔及新 SHA。這裡未改動 A02 原包。

## 3　為何可以完整替代 §4

令 $d=I.v.length=N-1$。保留輸入正負號，重複速度按位置計。$H$ 為奇數項三值關係的有理張成空間，$r=\dim_{\mathbb Q}H$。取飽和整格（saturated lattice）$\Lambda=H\cap\mathbb Z^d$。負速度和原稿取絕對值的版本可由逐座標改號互換，支撐大小、秩與奇偶保持不變。

### 3.1　核對證書

- **極小性。** 全體座標可判定奇偶。取包含極小的判定集 $J$。少掉任何 $j\in J$，便有 $X_j\in\Lambda$ 在 $J\setminus\{j\}$ 全偶但未處處為偶。由 $J$ 的判定性，$X_j(j)$ 必奇。因此 $X_j|_J\equiv e_j\pmod2$。這一步給出 `TwoBasis`。
- **單射（injection）。** 若 $x\in\Lambda$ 在 $J$ 為零，便處處為偶。$x/2$ 仍在 $\Lambda$，也在 $J$ 為零。反覆做下去，每個整數座標都被任意高的 2 次冪整除，只可能為零。通分可得 $\pi_J:H\to\mathbb Q^J$ 單射。故 $r\le|J|$。
- **反向維度。** 對整數關係 $\sum_j a_jX_j=0$，在 $J$ 上看模 2，全部 $a_j$ 為偶。除以 2 後仍然是關係，同一無窮下降法給出 $a_j=0$。清分母可得有理線性無關，故 $|J|\le r$。合得 $|J|=r$。不能把 $\Lambda$ 偷換成未飽和的生成元整數張成。
- **同一個 $L$。** 取 $L=\{j\in J:\sum_i X_j(i)\text{ 為奇數}\}$。每個 $\epsilon\in\Lambda$ 與 $\sum_{j\in J}\epsilon_j X_j$ 之差在 $J$ 上全偶，故處處偶，得到
  $$
  \sum_i\epsilon_i\equiv\sum_{j\in L}\epsilon_j\pmod2.
  $$
  三值向量在任意座標集上的總和與非零項數同奇偶。故全部奇數項關係共用同一個 $L$。當 $r\ge1$ 時至少有一條奇數項關係，迫使 $L\ne\varnothing$。

以上恰給 `ShortDUp.lean` 第 23–29 行的 `ParCert` 欄位及第 319–320 行的大小要求。`ShortCert.lean` 第 454–483 行組裝 `certExists`，第 486–492 行在零秩調用 `DUp_rank0`，正秩調用 `DUp_of_cert`。第 495–499 行保留的數值條件為

$$
N^2\ge20\left(d+\frac{2^{r+1}}{r+2}A(r)\right). \tag{A}
$$

### 3.2　連原稿的奇分母也能直接取回

$\pi_J$ 同維且單射，故為同構。對 $j\in J$，取 $w_j=\pi_J^{-1}e_j$，選最小正整數 $q_j$ 使 $q_j w_j$ 全為整數。若 $q_j$ 為偶數，$q_jw_j$ 在 $J$ 全偶，故處處為偶。於是 $(q_j/2)w_j$ 已是整數向量，與最小性矛盾。因此 $q_j$ 是奇數。

任一 $x\in H$ 都等於 $\sum_{j\in J}x_jw_j$，所以用 $J$ 表示其他座標時，每個係數的既約分母均為奇數。這也說明原稿需要的算術事實沒有丟失。這小段可作對照，`dUp` 本身無須再形式化這個加強結論。

## 4　給 Opus 的 ZLow 短證法

**目標。** 對每個 `Input I` 證明 `ZLow I`，即

$$
Z_{\rm tot}\ \ge\ \frac{r+2}{2^{r+1}} .
$$

以下只用有理座標、有限子集、有號整數和與有限差分（finite differences）。可省去原稿的一元 Laurent 多項式重根、微分與范德蒙矩陣（Vandermonde matrix）。這份是紙面推導，尚未編成 Lean。

### 4.1　先取對的單射

**不要只從 `CertExists I` 取 `ParCert.inj`。** 它只保證奇數項關係的投影單射。這裡要在整個 $H$ 上單射。直接從 `twoBasis_exists (oddSpan I)` 取 $J,X,t$，用 `resJ_inj t.det` 和 `twoBasis_card t` 得 $\pi_J$ 同構。

令 $K=J^{\mathrm c}$，$h=|K|=d-r\ge1$。定義

$$
P(x)=\left(x-\pi_J^{-1}(x|_J)\right)|_K,\qquad u_i=P(e_i)\in\mathbb Q^K,
$$

其中 $\pi_J^{-1}$ 的值先視為原空間中的向量。直接得 $\ker P=H$，$i\in K$ 時 $u_i$ 是標準基。每個 $u_i\ne0$，因 $H$ 在速度線性泛函的核裡而 $v_i\ne0$。同一理由給 $r<d$。

### 4.2　用子集對證能量恆等式

對下標子集 $A$ 記 $u(A)=\sum_{i\in A}u_i$，令

$$
p_\beta=\sum_{A:\,u(A)=\beta}(-1)^{|A|},\qquad
Z_H=\sum_{\epsilon\in H\cap\{-1,0,1\}^d}(-1/2)^{|\operatorname{supp}\epsilon|}.
$$

所有和都只在有限的實際像上取。`Ztot` 中未落在 $H$ 的項必為偶支撐，權重非負，故 $Z_{\rm tot}\ge Z_H$。Lean 中要把兩個方向接齊。`hit_rel` 已給 `Hit → TRel`。反向由三值條件給 `Pat univ`，再由點積為零與 `mem_hit` 得 `Hit`。`wt_card` 給權重。

展開 $\sum_\beta p_\beta^2$，每對 $u(A)=u(B)$ 產生 $\epsilon=1_A-1_B\in H$。固定一個支撐大小為 $s$ 的三值 $\epsilon\in H$，非零位置的選法唯一，零位置可同選或同不選，故恰有 $2^{d-s}$ 對，符號皆為 $(-1)^s$。因此

$$
2^d Z_H=\sum_\beta p_\beta^2\ge\#\{\beta:p_\beta\ne0\}. \tag{1}
$$

最後一步用 $p_\beta$ 是整數。若先在 $\mathbb Q$ 或 $\mathbb R$ 中定義權重，須保留這條整性來源。

### 4.3　纖維（fiber）一步，核心是這個乘積等式

給定 $m$ 個非零有理步長 $a_1,\ldots,a_m$ 與任意 $m$ 個可重複的有理數 $b_1,\ldots,b_m$，令 $F(x)=\prod_{\ell=1}^m(x-b_\ell)$。則

$$
\sum_{R\subseteq[m]}(-1)^{|R|}
 F\left(x+\sum_{i\in R}a_i\right)
 =(-1)^m m!\prod_{i=1}^m a_i. \tag{2}
$$

**只用乘法和加減的歸納。** $m=0$ 兩端為 1。按最後一位的有無配對，左邊成了前 $m-1$ 步作用於 $F(x)-F(x+a_m)$。逐個替換因子得

$$
F(x)-F(x+a_m)=-a_m\sum_{\ell=1}^m
\left[\prod_{j<\ell}(x+a_m-b_j)\right]\left[\prod_{j>\ell}(x-b_j)\right].
$$

每一項仍是 $m-1$ 個首一線性因子的乘積，歸納值相同，共 $m$ 項，得到 (2)。可按列表長度歸納，避免使用多項式導數。

**如何推出每條纖維至少有 $m+1$ 項。** 在目前的座標中，有 $m$ 個向量只在第一座標非零，值為 $a_i$。先拿掉這些向量，把其餘向量投影到後面的座標。取一個投影有號係數 $q_\gamma\ne0$。其餘向量中每個投影子集和為 $\gamma$ 的子集 $A$，第一座標之和記為 $x_A$。

把拿掉的 $m$ 個向量放回。令 $p_{z,\gamma}$ 為此時在第一座標 $z$、其餘座標 $\gamma$ 的有號係數。對每個 $A$ 用 (2)，乘 $(-1)^{|A|}$ 再加總，得

$$
\sum_z p_{z,\gamma} F(z)
=(-1)^m m!\left(\prod_i a_i\right)q_\gamma\ne0. \tag{3}
$$

若此纖維只有至多 $m$ 個非零係數，取 $b_\ell$ 為這些位置，缺少的位補零，即使重複也合法。於是左邊每項皆零，矛盾。此處選根只用於反證支撐大小，絕無從母列預選安全時間的步驟。

### 4.4　逐座標合併與收尾

把 $K$ 排成 $1,\ldots,h$，依 $u_i$ 的最後一個非零座標分組，大小 $m_1,\ldots,m_h$。每組至少有一個標準基向量，故 $m_j\ge1$ 且 $\sum_jm_j=d$。投掉第一座標並拿掉第一組後，其餘組的最後非零座標順序不變。反向放回時，每個非零投影位置由 (3) 生出至少 $m_j+1$ 個位置，不同纖維彼此分離。零維的空乘積只有一個係數 1。於是

$$
\#\{\beta:p_\beta\ne0\}\ge\prod_{j=1}^h(m_j+1)
=\prod_{j=1}^h(2+e_j)\ge 2^h+2^{h-1}\sum_j e_j
=2^{h-1}(r+2),
$$

其中 $e_j=m_j-1\ge0$。中間只保留常數項和一次項即可。由 (1) 除以 $2^d$ 即得 `ZLow`。$r=0$ 時也可直接調用 `ZLow_rank0`。合併 `thmA_Z`，只留下定理 A 自身的適用條件 (A)。

## 5　交付給兩席的最短路徑

- **Opus**　先寫 (2) 與 (3)，輸入用有限的有號權重及步長，無須依賴 R12 是否已編過。接著用 `TwoBasis` 取全空間單射，補子集對計數、逐座標歸納與 `ZLow`。收尾檢查最終聲明只留 `I` 和 `hA`，不要把纖維界改列為新前提。再接 G0–G2。
- **Hesper**　先保留 R11 修正版本，編譯 R12，回報首個真實報錯或成功日誌。若只改證明步驟，原 §4 紙面裁定不變。若改了定理聲明或依賴，請標出差異。

**獨立核算（TEST）。** 附件 `check.py` 與 A02 程式分開。用有理數消元找奇分母座標，對六組固定輸入核單射、奇偶、能量及逐條纖維的 (3)，包括負速度、重複速度、非單位奇分母及 $Z_{\rm tot}>Z_H$ 的例子。$(1,2,3)$ 得 $r=1$、$Z_H=Z_{\rm tot}=3/4$，正好取等。腳本僅供核算，沒有代替全稱推導或 Lean。解壓後於包內執行 `sh replay.sh`，需 Python 3.9 以上、`sha256sum`、`cmp`。

TF-N OPEN · WEB OFF · 不開 Q · 不上牆 · 不改拼圖及台帳

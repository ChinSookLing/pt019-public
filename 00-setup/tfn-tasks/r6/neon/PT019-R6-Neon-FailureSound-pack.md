# PT019-R6 Neon 补件｜FailureSound 原式（单一 md）

来源：R3 原包 96adfe25；BRIDGE 8a47a133。A03 汇编于 2026-12-23 15:15 +08。

**整数除法约定（A03 已核）：** 冻结解释器 .divmod 用 Lean 4.16 的 Int `/` 与 `%`，即欧氏除法（Int.ediv / Int.emod），不是向零截断。A03 实测：(−7)/2=−4，(−7)%2=1；7/(−2)=−3，7%(−2)=1。除数为 0 则停机失败。

## 1 Handoff.lean（FailureSound 精确陈述）
```lean
import Core
import Budget
namespace PT019Spec.R3Handoff
open PT019Spec.R3Endpoint PT019Spec.R3Shift PT019Spec.T5R3Box

/-- All three obligations are for the very same named P at the frozen budget. -/
def Reply (I : Input) (a D : Nat) : Prop :=
  run P (init I) (A00V02.poly f k I.N (bitLen I)) = some ((a:Int),(D:Int))
def InBudget : Prop := ∀ I : Input, ∃ a D, Reply I a D
def OutputBox : Prop := ∀ (I : Input) (a D : Nat), Reply I a D → (a,D) ≠ (0,0) →
  ∃ p x, Box I p x ∧ a = outA I p x ∧ D = outD I p
def FailureSound : Prop := ∀ I : Input, Reply I 0 0 → ¬Feasible I

theorem outputSafe (h : OutputBox) (I : Input) (a D : Nat)
    (runOk : Reply I a D) (hs : (a,D) ≠ (0,0)) : Accept I a D := by
  obtain ⟨p,x,hb,rfl,rfl⟩ := h I a D runOk hs
  exact toAccepted hb

theorem buildRun (ht : InBudget) (ho : OutputBox) (hf : FailureSound) :
    CompleteRun := by
  intro I
  obtain ⟨a,D,ha⟩ := ht I
  refine ⟨a,D,ha,?_⟩
  intro existsSafe
  by_cases he : (a,D)=(0,0)
  · obtain ⟨rfl,rfl⟩ := Prod.mk.inj he
    exact (hf I ha ((feasibleIff I).mpr existsSafe)).elim
  · exact outputSafe ho I a D ha he

theorem fixedNamed (ht : InBudget) (ho : OutputBox) (hf : FailureSound)
    (hc : CoreGoal) : A00V02.NamedCost P Q f k := by
  refine ⟨qAll,?_⟩
  intro I
  obtain ⟨a,D,runOK,h⟩ := buildRun ht ho hf I
  exact ⟨a,D,runOK,h (coreEquiv.mp hc I)⟩

theorem close (ht : InBudget) (ho : OutputBox) (hf : FailureSound)
    (hc : CoreGoal) : TFN_Final_named :=
  ⟨P,Q,f,k,fixedNamed ht ho hf hc⟩

theorem iffCore (ht : InBudget) (ho : OutputBox) (hf : FailureSound) :
    TFN_Final_named ↔ CoreGoal := (relative (buildRun ht ho hf)).trans coreEquiv.symm

#print axioms outputSafe
#print axioms buildRun
#print axioms fixedNamed
#print axioms close
#print axioms iffCore
end PT019Spec.R3Handoff
```

## 2 R3 原文（含 §5.1–§5.3、§6）

# PT-019｜T5-R3-A00 乙案　53 個閉窗全空，改從整數圈號取時

A00 Astra → Tuzi、A03 Hesper　｜　2026-12-23（+08）　｜　WEB OFF

## 0　裁讀

**反例（COUNTEREXAMPLE）。** 九人列 Z 實際進入 D‴。F-v0.4 的 D″ 與 D‴ 共 53 個規定槽位、24 個相異分母、20 個相異起點。每個起點往右長 $1/M$ 的**整個閉窗**都無解。兩支投影走到規定上限也都失手。$1/13$ 卻讓全部八行嚴格通過。這同時否定卡上的起點命題與這支具名程式的全域覆蓋。孤獨跑者的一般存在性不受此反例影響。

**結構（紙面推導）。** 第二慢行把大量不同的起點推到相同時刻。六條等差快行在那裡的最大圓周間隙過小，能擋住一大段連續時間。任給事先固定的有限有理平移清單，都能造出同時避開它們的一族。精確量詞見 §4。

**替代形態（研究候選）。** 以一條必然取得安全分量左端的行作分類，整批解該類的整數圈號。每次取整失手即推出一個有界寬度的整數座標，分完所有可能值後降維。下文簡稱 Box。這是獨立提案，沒有更動 v0.4，沒有發行 v0.5。新程序對非空安全集的完備性與固定人數的位成本有紙面推導，尚未形式化到整支指令表。

**證據分級。** Lean 4.16.0 內核已證 Z 的全部有理閉窗排除、兩個安全答案、失敗標記不安全、分支的封閉算術核算，以及新 Q 對每個自然數的可計算性。兩支 P 的實際執行用凍結解釋器求值（TEST）。通用 P 的語義與成本連接、TFN_Exists、TFN_Final_named 仍 OPEN。這次不增起點，不開 Q 號，不上牆，不改台帳。下文的程式 Q 專指題目內的預算機。

| 核對對象 | SHA-256 |
|---|---|
| 題目 v1.0-r1 凍結包 | b4b48667199c3375ee937c84e521a18f330c0714ed9cba5b7d9b569f3bddb843 |
| R2 乙案包 | 5df84b8bd31fbff6a0cd470fb072fad4851a0c27628f53a93252d8f673b255d3 |
| 原 v0.4 Python | f2dec2b399b6489479165e7f35474babcacaf11fe9000d07e43580323b4001ae |
| 原 v0.4 Program.lean | f2b0d54a9f036a34e12de5e217963f2eb23ceb61bb86dcda93c73a6bcff11bc8 |

## 1　可單獨核查的九人反例 Z

令 $N=9,d=8$。八行依序為

~~~text
10080
93240
60972426132256079147026680451561
60972530167449752748663240663841
60972634202643426350299800876121
60972738237837099951936361088401
60972842273030773553572921300681
60972946308224447155209481512961
~~~

取 $a=10080,\ w=93240,\ u=w-a=83160$，再取

$$
 B=104035193673601636560212280,\quad C=586080,\quad R=268440481,
 \qquad M=CB+a+R,\qquad W_h=M-hB .
$$

這裡 $R$ 是一個整數餘數，舊反例列 R 另見回歸檔。Z 即 $(a,w,W_5,\ldots,W_0)$。八行互異且正，公因數為 1。折距記 $\|x\|=\min_{m\in\mathbb Z}|x-m|$。

最短的個案驗收用 $t=1/13$。模 13 餘數恰為 $(5,4,2,2,2,2,2,2)$。最小整數餘量 $9\cdot2-13=5>0$。舊程式交出的 $(1,2)$ 讓 $a$ 的餘數為零。

| 當層人數 | 原程式分支 | 可重現的資訊 |
|---|---|---|
| 2、3、4 | A、A、A | 回原尺度為 $1/20160,1/27972,1/40320$ |
| 5、6 | A、C-check | 同一時間，分數見 results/prefix.json |
| 7 | D | 第 0 起點，第 4 步，末行 $W_4$，第 27 次檢查 |
| 8 | D | 第 0 起點，第 1 步，末行 $W_1$，留下 $s=1/80640$ |
| 9 | MISS | A、B、C、D、D′、D″、D‴ 依序全部失敗 |

$N=9$ 時 D 的 135 個起點各查 9 個節點，每個節點試 8 個末行。9,720 次中 7,598 次保留區間已空，2,122 次接回超過右端。D′ 的八個刪一行公因數全為 1，僅餘 $1/(2a)$ 的一次更新，仍失敗。D″ 有 28 個差值槽。D‴ 取完 21 對落後量的全部非平凡輾轉餘數，共 25 槽。原規則含重複，原樣保留。檢查包含首次投影可向左的語義，沒有把它換成單向掃描。Z 的每次未成功投影實際都嚴格向右。

## 2　為何每個閉窗都空

依卡片和原程式取 $E$ 為 D″ 的正行差與 D‴ 的實際餘數，均只保留 $b>1$。寫

$$
 T=\frac1{9a},\quad S=\frac{10}{9w},\quad z_b=\frac{\lceil bT\rceil}{b},\quad s=\frac1{8a}.
$$

### 2.1　全部餘數一次分類

相對最大行的正落後量為 $CB+R,CB+R-u,5B,4B,3B,2B,B$。對此列有

$$
 60\mid C,\quad u\mid CB,\quad R\equiv1\pmod u,\quad
 B\equiv1\pmod R,\quad B\equiv1\pmod{R-u},\quad
 R\equiv R-u\equiv1\pmod{60}.
$$

兩個慢行落後量相除先餘 $u$，再餘 1。慢、快相除先餘 $R$ 或 $R-u$，下一步 $hB$ 除以該數餘 $h$，再來至多餘 1。快、快相除全程是 $B$ 的倍數。D‴ 的相異餘數恰為 $B,2B,R,R-u,u,2,3,4,5$。D″ 除了 $u$，全部遠大於 $R-u$。

| 類別 | 槽數 | 封閉區間上的阻擋 |
|---|---:|---|
| $b\ge R-u$ | 43 | $T\le z_b<T+1/(R-u)$。$wT=37/36$，且 $T+1/(R-u)+1/M<S$。全窗落在 $w$ 回家後的開禁弧。 |
| $b=2,3,4,5$ | 8 | $z_b=1/b$，$a/b$ 為整數且 $a/M<1/9$。整窗由 $a$ 阻擋。 |
| $b=u$ | 2 | $z_b=1/u$。快行六相位間隙至多 $2/11$，見下節。兩槽共用同一窗。 |

### 2.2　同一個時間，整組相位都受約束

若在 $\tau$ 處六行 $W_h\tau$ 的最大圓周間隙為 $g$，則任意 $t$ 滿足

$$
 \min_{0\le h\le5}\|W_h t\|
 \le \frac g2 + 5B|t-\tau|. \tag{1}
$$

先令所有相位共同轉動 $M(t-\tau)$。最大間隙不變，零點距最近的相位至多 $g/2$。該行真相位與共同轉動的結果相差 $-hB(t-\tau)$，故得 (1)。這是在任意同一個 $t$ 上找一條阻擋行，允許阻擋行隨 $t$ 改變。

| $\tau$ | $\{B\tau\}$ | 六相位最大間隙 |
|---|---:|---:|
| $1/u$ | $2/11$ | $2/11$ |
| $S$ | $44/111$ | $23/111$ |
| $s$ 或 $-s$ | $5/32$ 或 $27/32$ | $7/32$ |

表由排列六個倍數 $0,\ldots,5$ 得出。例如 $44$ 在模 111 的六倍數餘數排序為 $0,21,44,65,88,109$，最大差 23。三處一律有

$$
 |t-\tau|\le 3/W_5\ \Longrightarrow\
 \min_h\|W_ht\|\le 7/64+15B/W_5<1/9 .
$$

最後一步用 $1/9-7/64=1/576$ 與 $W_5>(C-5)B$。因此 $1/u$ 後的閉窗也完全沒有安全時間。這已否定起點命題。作為另外一層驗證，Windows.lean 用一串嚴格重疊的開禁弧直接證明：任取表內槽和任意有理 $p/q$，只要滿足閉窗的兩個交叉乘法條件，就有 $\neg\,\mathrm{Accept}(Z,p,q)$。$u$ 窗使用七條禁弧，其餘各用一條。沒有把端點取等判為違規。上面的 (1) 同時適用於實數時間。

## 3　如何確定真的走到這裡

下面給出同時適用於 Z 與 §4 參數族的紙面檢查。閉窗排除本身沒有用到前支失敗。要將它用來否定「實際到達」的條件命題，必須另證進入路徑。

### 3.1　前七層留下唯一程式輸出 $s$

用 $L$ 表示慢行的尺度，$a=4L,w=37L$。本節 $L$ 與題目內的位長分開。$L=2520$ 給 Z。前兩層的正規化公因數是 $a,L$，A 的長度與時間在乘除公因數下等比縮放。從第三行開始，由 $W_5\equiv1\bmod L$ 得公因數 1。共同估計為 $W_5>(C-5)B,\ B\ge100R,\ C\ge586080$。

A 使用 $e_d=0,\ e_{i-1}=2/(n v_i)+2e_i$，行條件 $v_i e_i\le1-2/n$。前三個人數 $n=2,3,4$ 直接代入分別給 $1/(2a),10/(3w),1/(4a)$。例如 $n=4$ 的 $w,W_5$ 兩相位為 $5/16,7/16+1/(4a)$，$w$ 需要的保留量 $w/(2W_5)$ 小於 $1/10000$。$n=5$ 時 $W_5e_{W_5}<2/5$，$we_w<1/10000$，$ae_a<1/20$，故 A 可走。從 $1/(5a)$ 被 $w$ 推到 $\tau_5=11/(5w)$，此刻

$$
 (\{W_5\tau_5\},\ldots,\{W_2\tau_5\})
 = (143,7,56,105)/185+\tau_5\mathbf1 .
$$

令 $r_5=\{W_5\tau_5\}$。因 $r_5+2W_5/(5W_4)$ 介於 $4/5$ 與 $9/5$ 之間，A 取 $t_5=\tau_5+(6/5-r_5)/W_5$。此時 $W_5$ 在 $1/5$，$W_4,W_3,W_2$ 分別在 $(0.464,0.466),(0.729,0.731),(0.994,0.996)$。這些小數是有理開界，從 $1\le W_h/W_5\le1+5/(C-5)$ 直接夾出。$W_4$ 不再推動，$n=6$ 的 C 也保留 $t_5$。$n=7$ 的 C 把 $W_2$ 拉回 $6/7$，$W_5$ 落在 $(0.060,0.065)$，故失手。

上述 $6\le n\le9$ 中，A 均被 $W_5$ 的保留量排除：$n=6$ 至少要 $2(1+2)W_5/(6M)>1-2/6$，$n\ge7$ 至少要 $2(1+2+4)W_5/(nM)>1-2/n$。B 也一律失敗，因 $2,\ldots,9$ 都整除 $a$。

**第七人。** D 從 0 開始，節點 0 即使刪一行仍有慢行和快行，第一圈安全段互斥。第一跳到 $\tau_7=1/(7a)$。為檢查首次命中的次序，改用刻度

$$
 x=28M(t-\tau_7)+28\tau_7.
$$

六行相位乘 28 後模 28，按 $W_5,\ldots,W_0$ 排列，是

$$
 (23,12,1,18,7,24)+x\mathbf1-
        (5,4,3,2,1,0)\,28B(t-\tau_7).
$$

在 $|x|\le60$ 時，各誤差嚴格小於 $1/1000$。前四個正節點的 $x$ 依次在 $0,3,9,14$ 的 $1/1000$ 內。實際更新由 $a,W_3,W_5,W_2$ 驅動，可由每步把當前違規行送到下一個刻度 4 讀出。此層只使用前四條快行。任何成功的末行接回都與至少三條快行保持同圈，故距當前節點小於 $1/W_5$。由 $a$ 的安全性有 $t\ge\tau_7$，因此只需查 $0\le x<43$。

四條快行的禁弧中心在 $5,10,16,27$ 模 28，半徑 4。含上述誤差後，$0\le x<43$ 中共同安全只能在 $[19.999,23.001]$。這要求 $W_5,W_2,W_4$ 已跨圈。節點 1、2 三行都未跨，節點 3 仍有 $W_2,W_4$ 未跨。節點 4 只差 $W_4$，刪其他行無效。刪 $W_4$ 時保留段左端為當前節點，接回 $W_4$ 的下個左端得到 $x\in[19.999,20.001]$。另外三行刻度接近 $15,21,10$，慢行也安全，故程式回傳這個 $t_7$。

**第八人。** 新行 $W_1$ 在刻度 27 附近，C 將它拉回 $24.5$，這使 $W_4$ 落在刻度 $1.5$ 附近，低於所需 $3.5$。D 在 0 不通，第一跳到 $s=1/(8a)$。此時慢行在 $1/8,5/32$，五條快行在 $(7,12,17,22,27)/32+s\mathbf1$。試最大行 $W_1$ 為末行就通過，保留段左端由 $a$ 取等。這解釋為何 $s$ 來自程式本身。

### 3.2　九人層的每一支

- **A、B** 已在 §3.1 排除。
- **C** 在 $s$ 處，$\{Ms\}=s$。程式前移 $(1/9-s)/M$，$W_1$ 相位從 $27/32+s$ 移到 $(8/9,1)$。
- **D** 起點為 $\beta+j/q\bmod1$，$\beta=0,\pm s$，$1\le q\le9$。因 $q\mid a,w,B$，平移保持兩慢行相位與快行間隙。$\beta=0$ 時先由 $a$ 推至 $j/q+T$，再由 $w$ 推至 $j/q+S$。前兩節點若接回成功，因至少五條快行同圈，取時必距該節點小於 $1/W_5$，分別被 $a,w$ 擋住。$\beta=\pm s$ 時一開始即適用 (1)。在 $S,\pm s$ 及其有理平移右側 $3/W_5$ 內，兩慢行都安全。每次共同行進最多 $2/(9W_5)$。走 8 次再容許同圈內前後移動 $1/W_5$，總距離仍嚴格小於 $3/W_5$，由 (1) 排除所有末行。
- **D′** 刪快行後仍有 $a,w$ 與一條模 $L$ 為 1 的快行。刪慢行後仍有相鄰快行，公因數必整除 $B$。$B/L$ 是奇數且模 37 為 28，$L$ 是 4 的倍數。連同 $\gcd(M,L)=1$ 可知八個刪行公因數均為 1。最後一次取 $1/(2a)$，僅 $M$ 違規。它被推至 $1/9$ 時，$W_5$ 由 $7/8+1/(2a)$ 升至 $(8/9,1)$。
- **D″、D‴** 的投影 $P(y)=\max_v(\lceil vy-8/9\rceil+1/9)/v$ 在安全位置可向左。若有一行落在開禁弧，該行的下一個安全左端嚴格大於 $y$，所以此處 $P(y)=\max_v\operatorname{next}(v,y)>y$。43 個大分母槽由 $w$ 一步推到 $S$，因 $S-z_b>2/(9W_5)$，$a$ 已安全。8 個小分母槽先到 $z_b+T$ 再到 $z_b+S$。兩個 $u$ 槽從 $1/u$ 直接適用 (1)，兩慢行相位同為 $4/33$。其後最多 9 次投影仍在禁區，無固定點。

**邏輯順序。** 前支失敗只用於確定實際進入後支。§2 已獨立排除每個被允許的閉窗。§3 再排除程式走出一圈以後的命中。兩件事分別核對，避免從「程式失手」倒推「窗內無解」。

## 4　任意固定有限有理平移清單的反例配方

令 $\mathcal H\subset\mathbb Q/\mathbb Z$ 為任意事先固定的有限集合，容許把其中每個平移加到 D、D″、D‴ 的起點，取模 1。還可額外指定有限多個常數分母 $b>1$。以下構造對整份清單同時有效。

1. 令 $P_0=4102560=\operatorname{lcm}(60,33,32,16,185,28,333,8)$。取 $L$ 為 $2520,P_0$、清單全部分母與額外指定分母的公倍數。取 $a=4L,w=37L,u=33L,R=106524L+1$。
2. 取 $B=L b_0$，要求 $b_0\equiv3021189\bmod P_0$ 且 $B\equiv1\bmod R(R-u)$，再增大至 $B\ge100R$。$R,R-u$ 都模 $LP_0$ 的各質因數為 1，故可用中國剩餘定理（CRT）。$R\equiv1\bmod u$，兩個餘數互素。
3. $C=586080+mP_0$，$m\ge0$，再取 $M=CB+a+R,\ W_h=M-hB$。八行正、相異、本原。Z 用較小的 $L=2520$，其所需互素性已另核，其他參數與本式相同。
4. 為重算 §3 的相位，把 $W_h$ 寫成 $L[(C-h)b_0+106528]+1$。括號在分母 $16,185,28,32,333,33,8$ 的剩餘類固定，故 §2–3 的表與嚴格估計全保留。任意 $\eta\in\mathcal H$ 使 $a\eta,w\eta,B\eta$ 都是整數。慢行相位與快行間隙完全不變。額外的常數分母滿足 $b\mid L$，因此 $z_b=1/b$，與零起點同處理。多個提議的平移可以一次列入同一個公倍數。
5. 大分母只需 $b\ge R-u$，完全不依賴其生成方式，甚至可一併排除這整條無窮尾部。若額外允許 $h$ 次同型局部跳躍，取 $1+2h/9<(C-5)/2880$ 即可，因 (1) 的容許距離是 $1/(2880B)$。這個範圍內慢行在陷入 §2 表後仍向右安全。在固定清單、固定 $L,B$ 下，$C$ 線性增長而輸入位長只按 $\log C$ 增長。任何事先給定的位長多項式步數，最終都不夠離開這批局部窗口。

**全族仍有安全時間。** 專用於分清可解性和程式失手的見證如下。取 $t_0=\lceil B/(5a)\rceil/B$，再令 $t=t_0+\{1/2-Mt_0\}/M$。兩慢行在 $1/5,17/20$ 的右側，增量至多 $w(1/B+1/M)<1/1000$。所有快行在 $t_0$ 同相，在 $t$ 處距 $1/2$ 至多 $5B/M<1/1000$。故嚴格通過。此見證完全不進入新候選程式。

**量詞邊界。** 已排除固定有理點、它們對上述起點的有限平移、固定額外分母及一整段大分母。這個命題不包含任意依輸入計算的有限集合。若方法先完整解出可行圈號，僅回傳該答案一點也屬於有限集合。聲稱所有這類方法均失效會把真正的難題藏進「有限」二字。

## 5　新形態 Box　把全列放在同一個整數盒問題裡

建議把研究目標換成「有安全時間就一定讀得出」。舊 D 路線額外要求一個局部入口鄰近某個解。這裡的入口由閉集左端引理保證，所有行共用同一個整數向量。這是一個固定維數整數規劃（fixed-dimensional integer programming）的具體實作，不依賴任何外部求解器，不主張算法優先權。

### 5.1　全域左端引理

對凍結輸入保留原 $n=N,\ d=n-1$，取 $v_i=|V_i|$，保留重複行。正負號不改折距，重複行不改同一門檻的安全性。若 $t\in(0,1)$ 安全，令 $x_i=\lfloor v_i t\rfloor$。每行有閉段

$$
 I_i=\left[\frac{n x_i+1}{n v_i},\frac{n x_i+n-1}{n v_i}\right].
$$

這些段都含 $t$。取其左端最大者的下標 $p$。共同左端 $t'=(n x_p+1)/(n v_p)$ 仍屬於所有 $I_i$，而且 $0<t'<1$。這一步同時保留孤立安全點、左端取等和多行並列。從實數解也能得到分母不超過 $nM$ 的有理解。

固定分類 $p$，寫 $v=v_p$。令 $Y=A x+b$ 有 $d$ 個座標，要求整數 $x\in\mathbb Z^d$ 滿足

$$
\begin{aligned}
  0&\le Y_p=x_p\le v-1 ,\\
  0&\le Y_i=n v_i x_p-n v x_i+v_i-v\le(n-2)v\qquad(i\ne p).
\end{aligned}\tag{2}
$$

第二式正是 $v_i t'\in[x_i+1/n,x_i+1-1/n]$。有解便輸出 $(nY_p+1,nv)$。反向由共同左端構造一組解。$A$ 可逆，按其第 $p$ 行展開，行列式絕對值是 $(nv)^{d-1}$。這個分類涵蓋所有可能的圈號，沒有逐一列舉 $0,\ldots,v-1$。

**同時性。** 引理只在證明完備性時使用假想的安全時間。程式按輸入行逆序處理所有 $p$，根本不讀 $t$，更不需要知道哪個 $p$ 是正確的。解 (2) 的每次變換均保留全列約束。若有解，下面的分支並集必保留至少一解。若無解，所有分類均可落空。存在性本身留作獨立命題。

### 5.2　不變量與降維

每個節點保存 $d\times k$ 滿列秩整數矩陣 $A$、常數向量 $b$，上界 $H$ 沿用 (2)。含義是

$$
 K=\{x\in\mathbb R^k:0\le Ax+b\le H\},\qquad x\ \text{須為整數}.
$$

原來的第 $p$ 個輸出座標一直就是 $Y_p$。因此不需保存整條回代鏈。在 $k=0$ 時檢查 $b$。若有違規常數行可直接丟棄節點。以下處理 $k>0$。

**取中心。** 根節點的實數像正是整個盒，取 $Ac+b=H/2$，設 $m=1$。後續節點枚舉 $k$ 個線性獨立的活動行，每行取下界或上界，用整數消元求交點。只保留滿足所有不等式的點，重複可留，取算術平均 $c$，點數 $m\le\binom dk2^k\le3^d$。這是盒面的組合數，與最大速度無關。

滿列秩保證 $K$ 有界。非空時每個極點的活動法向量張滿空間，否則可沿共同零方向微移。反過來，活動法向量未張滿時，沿這樣的直線走到兩端，多得至少一條獨立等式，再遞推可將任何點表成極點的凸組合。故無候選點即空，逐行極值也在候選點達到。這個理由涵蓋低維面。

令 $y=Ac+b,\ \delta_i=\min(y_i,H_i-y_i)$。對所有 $x\in K$ 有

$$
 |(A(x-c))_i|\le m\,\delta_i. \tag{3}
$$

根節點由中心對稱直接得到。後續節點若靠下界較近，所有極點的第 $i$ 個像座標非負，總和 $m y_i$，任一不超過此數。靠上界時改用 $H_i-Y_i$。整個凸包都保留同一估計。

**強制等式。** 若非常數行的 $\delta_i=0$，則整個 $K$ 落在這一個面。對該行作整數列變換，每次將一對係數換成除數和餘數，直至只剩最後一個非零係數 $g$。每步行列式 $\pm1$，同時作用於所有約束。若 $g$ 不整除該面的右端減去 $b_i$，此節點無整數解。否則固定最後一個整數座標，將其貢獻加進 $b$，降為 $k-1$。

### 5.3　取整失手本身給出新資訊

其餘節點取 $S_0=nv$。對 $\delta_i>0$ 設 $w_i=\lceil S_0/\delta_i\rceil$，恆定且貼面的行設 $w_i=1$。令 $W=\mathrm{diag}(w_i)$，$B_0=WA$。有兩個方向的估計

$$
 \|B_0(x-c)\|_2\le S_0 \ \Longrightarrow\ x\in K,
 \qquad x\in K\ \Longrightarrow\ \|B_0(x-c)\|_2\le 2m\sqrt d\,S_0 . \tag{4}
$$

第一式來自 $S_0/w_i\le\delta_i$，第二式來自 (3) 與 $w_i\delta_i\le S_0+\delta_i\le2S_0$。恆定行貢獻為零。

對加權矩陣的列使用標準 LLL 基底約化（basis reduction），參數 $3/4$，只作整數剪切和交換。程式同步更新 $A$ 及中心的逆座標，$Y$ 的集合完全不變。記約化後的列為 $b_j'$，正交化列長為 $g_j$，係數為 $\mu_{ji}$。只用到兩件事

$$
 |\mu_{ji}|\le1/2\quad(i<j), \qquad g_{i+1}^2\ge g_i^2/2 .
$$

把當前中心逐座標就近取整，半整數向上，查全部不等式。若每列長 $\le S_0/k^2$，則誤差範數至多 $k S_0/(2k^2)\le S_0$，必然成功。**因此一旦失手，至少一列長嚴格大於 $S_0/k^2$。** 由正交分解，每列長 $\le\sqrt{k}\max g_i$，而 $\max g_i\le2^{(k-1)/2}g_k$。保守地取

$$
 g_k>S_0/(k^3 2^k).
$$

把 (4) 投到最後正交方向。前 $k-1$ 列在此方向上投影全為零，因此所有可能的整數解都滿足

$$
 |x_k-c_k|\le 2m\sqrt d\,S_0/g_k < 2m n^4 2^k . \tag{5}
$$

這是位長無關的整數區間。程式在 $\lfloor c_k\rfloor$ 兩側各放 $2mn^4 2^k+1$，再與下面的有理外界相交。按中心、左一、右一等順序遍歷區間。對每個候選整數 $j$，置 $b\leftarrow b+A_{\cdot k}j$ 並刪最後一列，剩餘列仍線性獨立。子問題的解集聯集精確保留原有全部整數解。每一層都降一維，深度不超過 $d$。

**要點。** 這裡一次取整失敗，就得到一個所有可能解都必須服從的新上界 (5)。它對任何人數成立。它不聲稱某個子問題必然非空，因而沒有暗用孤獨跑者猜想。

### 5.4　與整數指令表的對照

| selector.py 行 | 工作 | 驗收重點 |
|---|---|---|
| 6–49 | 原符號取絕對值、逐行分類、初始化 | 無排序或去重假設，$n=2$ 也可走 |
| 50–173 | 常數行、零維、根中心、後續頂點平均 | 可行重複點保留，分母用最小公倍數累加 |
| 174–234 | 餘量、外盒、強制等式 | 整除取等通過，等式不相容則關閉節點 |
| 235–322 | 整數 Gram 消元、約化、中心取整 | 除法的整除性、交換勢能與逆座標 |
| 323–356 | 最後座標投影與 (5) 相交 | 向外取整，無遺漏 |
| 357–389 | 深度優先、保存父層、回退 | 所有分類都空才輸出 $(0,0)$ |

若 $G=A^\mathsf{T}W^2A$，程式對增廣矩陣 $[G\mid A^\mathsf{T}W^2]$ 作無分數消元。令 $D_j$ 為 $G$ 的前 $j$ 階主子式，$D_0=1$。第 $j$ 個對角元素為 $D_j>0$，第 $i$ 行第 $j$ 列上三角元素為 $D_i\mu_{ji}$。可由逐次消去前面各列的正交分量得到：消去前 $i-1$ 列後，餘塊等於相應投影內積乘 $D_{i-1}$。消去第 $i$ 列的交叉乘積再除以 $D_{i-1}$ 即得下一塊。每一個量也等於前導塊添一行一列的整數子式，因而除法整除。右部視為與各加權單位向量的內積，證法相同。

整數剪切 $A_j\leftarrow A_j-qA_i$（$i<j$）只改第 $j$ 列的上三角係數和中心的第 $i$ 個座標 $c_i\leftarrow c_i+q c_j$。各個正交化向量不變。交換相鄰列後從頭重算。只有在
$4(D_{j-2}D_j+(D_{j-1}\mu_{j,j-1})^2)<3D_{j-1}^2$
時才交換，這正是所用的 $3/4$ 判別。最後增廣塊末行 $\ell$ 滿足 $\ell A=(0,\ldots,0,D_k)$，故 $x_k=\ell(Y-b)/D_k$。由 (3) 把每個 $Y_i$ 的範圍與 $[0,H_i]$ 相交，向外取整後以 $\ell_i$ 的符號求上下界。這說明程式用來縮窄 (5) 的第二個界仍然保留所有可能解。

**紙面結論。** 對任意合法輸入，有安全時間則上述程序一定返回一組通過的分子分母。沒有安全時間則返回 $(0,0)$，該輸出不能通過 Accept。因而程序無需預設任何安全時間，仍能逐類結束。對應指令表的一般正確性待 Lean 接線。

## 6　同一具名程序與燃料

本提案以 form/Box.lean 的 PT019Spec.T5R3Box.P 和 Q 為準。P 共 1,348 條靜態指令，Q 共 12 條，與速度和人數均無關。P 的資料堆疊放在凍結記憶體中。Q 只計算

$$
 f(n)=2^{512(n+1)^2},\qquad k(n)=3,\qquad
 \mathrm{fuel}=f(n)(1+\mathrm{bitLen}(I))^3 .
$$

前兩式是 Q 的輸出，第三式由凍結規格套用。P 不讀取、不扣除、不回報燃料，停機只由原始 run 決定。Q 從 $n$ 和零開始，構成 $512(n+1)^2$，每回合把累積值加倍並將計數減一，最後輸出 3 為指數。Budget.lean 的 qAll 直接對所有 $n\in\mathbb N$ 證出 Coefficients，含 0 和 1。程式碼與凍結定義可直接匯入，不需 Mathlib。

### 6.1　P 的保守位成本推導（紙面，待形式化）

記 $u=n+1\ge3,\ L_v=\mathrm{bitLen}(I)$。為便於逐段審計，故意採寬鬆係數。令 $h\ge 2u$ 罩住一個節點進入時主矩陣與常數、$S_0,H,n,v_i$ 的位長。根可取 $h_0=4u(1+L_v)$。取 $K_0=2^{64u}$。以下用 $\mathrm{bits}(x)=\max(1,\lfloor\log_2|x|\rfloor+1)$，零為 1。

**單節點資料長度。**

1. 頂點消元每個主元階段至多令位長 $b$ 變成 $2b+2$，因為其他行只依賴不動的主元行及該行更新前的待消係數。對角積與通分後的單個點用 $4u\,2^u(h+2)$ 位足夠。至多 $3^d$ 個點，累積公分母不超過各分母之積。分子可由點值上界乘此公分母再乘點數來界定。乘入點數、算餘量及權重後，$2^{10u}h$ 位罩住中心、權重與加權矩陣。空節點直接退出。
2. 設 $E=2^{16u}h$。加權 Gram 矩陣每項是 $d$ 個乘積之和。用行列式至多 $k!$ 項或列長乘積界，起始的全部 $D_i$ 與正整數勢能 $\Phi=\prod_i D_i$ 均小於 $2^E$。剪切保留每個 $D_i$。一次交換只改 $D_{j-1}$，新舊比值為 $D_{j-2}D_j/D_{j-1}^2+\mu_{j,j-1}^2<3/4$。故交換次數小於 $3E$，所有正交長平方 $D_i/D_{i-1}$ 介乎 $2^{-E}$ 與 $2^E$。
3. 每輪已約化的列長不超過 $\sqrt{k}\,2^{E/2}$，交換不改各列的普通長度。首次未約化的列由入場位長直接界定。更新一列時，若當前長為 $X$，則剪切係數絕對值至多 $X2^{E/2}+1$，所減去的列已約化。因此每次剪切讓 $\log_2(1+X)$ 增量小於 $3E$，每列每輪至多 $k$ 次。這個界每輪重用，不逐輪連乘。未加權矩陣的元素絕對值不超過加權列長。中心分母固定，當前分子由任取可逆 $k$ 行的方程 $A c=y-b$ 用克拉默法則（Cramer's rule）界定，$y$ 與 $b$ 在整個約化階段不變。增廣消元各數按 §5.4 的子式界，剪切中的分子也可由當前兩列的投影內積乘前導行列式界定。包含中間乘積，用 $2^{32u}h$ 位已足夠。
4. 強制等式的輾轉相除每兩次非終止除法至少減半一次，單對為 $O(h)$ 次。更具體地，首步後餘數非負，兩個起始係數絕對值均小於 $2^h$，每對不超過 $2h+4$ 次。這裡其他行的變換也要計價。首商的位長至多 $h+2$，此後對連續非零餘數 $r_i,r_{i+1}$，$\log_2(1+|q_i|)\le1+\log_2(r_i/r_{i+1})$，連加望遠鏡消去。每對對其他行增加的位長小於 $6h+16$。已處理位置只留下帶符號的公因數，下一個尚未處理的係數仍是原值。所有 $k-1$ 對均適用。負除數在程式內或改用正除數並調整符號，或只用於可整除的商和零餘數測試。
5. 最後投影、上下界、座標代入、子節點與迴圈計數的位長至多再乘 $2^{8u}$ 的寬界。記憶體採每維固定區段，最大地址小於 $16u^3$。故節點中所有實際運算元，以及下一層的 $h$ 均可用 $K_0 h$ 界住。保留在堆疊上而未讀取的舊值不參與新節點的算術。

**指令次數與費用。** 每個節點就地產生至多 $3^d$ 個帶方向的活動組合。單個組合的消元和檢查用 $O(u^3)$ 個整數運算，通分的輾轉相除至多 $2\cdot2^{10u}h+4$ 步。每個約化週期重建加權 Gram、消元、剪切和判別，均用三重有界迴圈，至多 $3E+1$ 個週期。取 $2^{12}u^4$ 乘以上述每個組合、每次除法、每個週期作靜態指令上界，已涵蓋表內每個基本迴圈的分支、下標、讀寫與跳轉。座標範圍長度至多 $4\cdot 3^d n^4 2^d+3<2^{10u}$。父層回訪和移交每個子節點按 $2^{12}u^4$ 計，中心向兩旁的空轉次數至多區間長度的兩倍加一。故單節點自身的全部動態指令次數低於 $K_0h$。這些是對所附程式迴圈的寬界，尚未在 Lean 證明每個指令位址的訪問次數。

全部 $d$ 個分類的樹深至多 $d$，節點數連初始化可用 $2^{12u^2}$ 上界。每條指令由凍結解釋器至多收 $4(K_0 h)^2$，包含乘除、地址、比較與停機。沿路 $h\le K_0^d h_0$。合併後

$$
 2^{12u^2}\cdot4(K_0^{d+1}h_0)^3
 <2^{512u^2}(1+L_v)^3.
$$

此預算只瞄準 D12a。人數變動時係數非常大，不宣稱 D12b 或實用運行時間上界。Q 所需燃料另由 Coefficients 的存在量詞處理。不能把 Q 已可計算誤報成 P 已依預算形式化。

### 6.2　尚缺的精確命題

在 Budget.lean 定義 CompleteRun。其內容為：對所有合法輸入，P 用上述預算停機返回 $(a,D)$，並滿足

$$
 (\exists b,q,\ \mathrm{Accept}(I,b,q))\ \Longrightarrow\ \mathrm{Accept}(I,a,D).
$$

即使左側為假，仍要求停機。若 P 永遠只回 $(0,0)$，Z 就會把這句推翻。這與空泛的「只要成功就安全」有明確區別。

Lean 中已證條件式 relative，給定 CompleteRun 則 $\mathrm{TFN\_Final\_named}\leftrightarrow\mathrm{TFN\_Exists}$。正向用凍結推論，反向用 qAll 與上述條件。**CompleteRun 自身還沒有 Lean 證明。** 因此這裡得到的是一個可驗收的研究分工。取時端負責存在則讀出，數學端負責一般存在。只把問題換成整數規劃沒有證明盒中必有整點。

## 7　實測、正式邊界與重放

| 實驗 | 結果 |
|---|---|
| 舊 v0.4 的 Z，Python 原檔與 Lean 原 P | MISS，回傳 $(1,2)$，不安全 |
| 新 P 的 Z，原凍結 run 求值 | $(274404751274609481938320834982650,\ 548756516774020024396885333616649)$。$W_0$ 取等，Out.lean 內核另證通過 |
| 同一 Z 的計費鏡像 | 舊 P 為 1,460,662 步、55,878,499,463 燃料。新 P 為 851,092 步、9,831,581,140 燃料。此比較僅限單例，未計 Q |
| Q288、X、Y、R、Z | 新 P 的指令鏡像與原始碼一致，全部在第一次約化取整命中。沒有把 13 或 29 寫進選時邏輯 |
| $d=1,\ldots,5$，速度取 $1,\ldots,12$ 全部相異升序組合 | 原始碼 1,585 組，422 組降維、25 組換分類，輸出全部通過 |
| 單分類對照，速度取 $1,\ldots,10$，$d\le5$ | 另將原始碼限制為單一 $p$，與該分類逐圈窮舉一致。有解 2,088 個，無解 472 個。窮舉只在獨立驗收中 |
| 有符號、重複與亂序 | 90 組固定種子指令鏡像對照與另列的邊界個案皆通過 |
| 額外參數族 | 再取四組，最大行位長 109、174、345、366。舊程式皆失手，專用見證皆嚴格通過 |

**形式化界線。** 本次列出 17 句具名內核結果，含前綴及各支封閉計算、窗內量化排除、兩個安全答案、預算機與條件連接。公理輸出只有 propext、Quot.sound 或其子集。Entry.lean 用原尺度等價算式核前綴，Geometry.lean 的餘數串設截斷哨兵並證哨兵未出現。它們沒有宣稱已形式化整個 Python 到 Lean 的編譯一致性。兩支指令表的求值是 TEST。原 P 用舊預算，新 P 的 Z 測試直接用鏡像算出的 9,831,581,140 燃料。§3–6 的一般數學推導除明列的機器定理外均屬紙面推導。任何外部優先權未查。

**重放。** 進入解壓目錄後使用 Python 3.11 或相容版本，Lean 4.16.0 需在 PATH。無網路、無外部數學套件。

~~~sh
sh replay.sh
sh replay.sh core
sh replay.sh full
~~~

第一條核 SHA256SUMS、原 v0.4、兩組指令、輸入、53 槽、9,720 次 D 檢查、參數族和新方案交叉測試。第二條再編譯 Lean 核心。第三條另在凍結機器上求值兩支程式。獨立回查原發現過程用 `python3 -IB find.py`。results/slots.tsv 的行號、深度由零起算。form/source-map.tsv 對照 P 的指令與來源行，Q 為直接寫出的 12 條指令。form/Box.lean 的 SHA-256 為 94cefac19ba4b0db3ea78feb5de69db1da339b162303854b2db06225ac932c4b。

**給 A03 的核對重點。** 優先核 §3.1 第七人首次命中、§4 固定平移的量詞、§5.3 取整失手推出 (5)、§6 位長遞推。若有人找到「安全見證已知但 Box 不返回可驗收答案」的輸入，先區分 (2) 的等價、節點刪除、機器一致性與燃料四處。禁止把個案安全答案回填成新起點。

TF-N OPEN · WEB OFF · 不開 Q 號 · 不上牆 · 不改台帳

## 3 selector.py（Box 算法的 Python 参照实现，sha d14a1695）
```python
"""Source in the integer subset accepted by build.py. No external solver.
m is initially the signed input in addresses 0..d-1 and zero elsewhere.
All indexing is zero based. Slices use a depth-first stack. audit(...) is
a zero-instruction annotation and cannot affect control flow.
"""
def selector(n,d,m):
    H=n
    X=2*n
    W=3*n
    J=4*n
    T=5*n
    G=T+n*n
    base=G+2*n*n
    size=n*n+4
    i=0
    while i<d:
        if m[i]<0:
            m[i]=0-m[i]
        i=i+1
    pivot=d
    while pivot>0:
        pivot=pivot-1
        v=m[pivot]
        k=d
        A=base+k*size
        i=0
        while i<d:
            j=0
            while j<n:
                m[A+i*n+j]=0
                j=j+1
            if i==pivot:
                m[A+i*n+pivot]=1
                m[H+i]=v-1
            else:
                m[A+i*n+pivot]=n*m[i]
                m[A+i*n+i]=0-n*v
                m[A+i*n+d]=m[i]-v
                m[H+i]=(n-2)*v
            i=i+1
        fresh=1
        while k>=0:
            A=base+k*size
            stack=A+n*n
            if fresh==1:
                audit(1,k,pivot)
                fresh=0
                m[stack]=1
                m[stack+1]=0
                # Empty constant rows, or a complete integral leaf.
                live=1
                i=0
                while i<d:
                    j=0
                    while j<k and m[A+i*n+j]==0:
                        j=j+1
                    if j==k:
                        r=m[A+i*n+d]
                        if r<0 or r>m[H+i]:
                            live=0
                    i=i+1
                if live==1 and k==0:
                    return (n*m[A+pivot*n+d]+1,n*v)
                count=0
                den=1
                j=0
                while j<k:
                    m[X+j]=0
                    j=j+1
                # At the root the image is the entire box. Its centre is explicit.
                if live==1 and k==d:
                    count=1
                    den=2*n*v
                    j=0
                    while j<k:
                        m[X+j]=(n*(v-1)+2)*m[j]-n*v
                        if j==pivot:
                            m[X+j]=n*v*(v-1)
                        j=j+1
                # Lower levels. Each active set chooses k distinct box coordinates.
                if live==1 and k<d:
                    j=0
                    while j<k:
                        m[J+j]=2*j
                        j=j+1
                    more=1
                    while more>0:
                        i=0
                        while i<k:
                            row=m[J+i]//2
                            j=0
                            while j<k:
                                m[T+i*n+j]=m[A+row*n+j]
                                j=j+1
                            m[T+i*n+k]=(m[J+i]%2)*m[H+row]-m[A+row*n+d]
                            i=i+1
                        # Integer diagonalisation by row operations.
                        p=0
                        valid=1
                        while p<k and valid>0:
                            l=p
                            while l<k and m[T+l*n+p]==0:
                                l=l+1
                            if l==k:
                                valid=0
                            else:
                                j=0
                                while j<=k:
                                    r=m[T+p*n+j]
                                    m[T+p*n+j]=m[T+l*n+j]
                                    m[T+l*n+j]=r
                                    j=j+1
                                i=0
                                while i<k:
                                    z=m[T+i*n+p]
                                    if i!=p and z!=0:
                                        j=0
                                        while j<=k:
                                            m[T+i*n+j]=m[T+p*n+p]*m[T+i*n+j]-z*m[T+p*n+j]
                                            j=j+1
                                    i=i+1
                            p=p+1
                        if valid==1:
                            q=1
                            j=0
                            while j<k:
                                r=m[T+j*n+j]
                                if r<0:
                                    r=0-r
                                q=q*r
                                j=j+1
                            j=0
                            while j<k:
                                m[W+j]=(q//m[T+j*n+j])*m[T+j*n+k]
                                j=j+1
                            i=0
                            while i<d and valid>0:
                                z=q*m[A+i*n+d]
                                j=0
                                while j<k:
                                    z=z+m[W+j]*m[A+i*n+j]
                                    j=j+1
                                if z<0 or z>q*m[H+i]:
                                    valid=0
                                i=i+1
                            if valid>0:
                                # Sum with a common denominator. Repetitions are intentional.
                                g=den
                                h=q
                                while h>0:
                                    r=g%h
                                    g=h
                                    h=r
                                j=0
                                while j<k:
                                    m[X+j]=m[X+j]*(q//g)+m[W+j]*(den//g)
                                    j=j+1
                                den=den*(q//g)
                                count=count+1
                        # Lexicographic successor among signed k-subsets.
                        j=k-1
                        while j>=0 and m[J+j]==2*(d-k+j)+1:
                            j=j-1
                        if j<0:
                            more=0
                        else:
                            m[J+j]=m[J+j]+1
                            j=j+1
                            while j<k:
                                m[J+j]=2*(m[J+j-1]//2+1)
                                j=j+1
                    den=den*count
                if count>0:
                    # Build an integer weighted metric, or expose a forced equality.
                    S=n*v
                    tight=d
                    i=0
                    while i<d:
                        j=0
                        val=den*m[A+i*n+d]
                        nz=0
                        while j<k:
                            val=val+m[X+j]*m[A+i*n+j]
                            if m[A+i*n+j]!=0:
                                nz=1
                            j=j+1
                        sl=val
                        if m[H+i]*den-val<sl:
                            sl=m[H+i]*den-val
                        m[W+i]=1
                        if sl==0:
                            if nz>0:
                                tight=i
                                rhs=val//den
                        else:
                            m[W+i]=(S*den+sl-1)//sl
                        # Outer box for all feasible images. At the root use the exact box.
                        low=0
                        high=m[H+i]
                        if k<d:
                            if val-count*sl>0:
                                low=(val-count*sl)//den
                            if val+count*sl<high*den:
                                high=(val+count*sl+den-1)//den
                        m[J+i]=low
                        m[T+i]=high
                        i=i+1
                    last=k-1
                    if tight<d:
                        audit(2,k,pivot)
                        # Euclid on columns. Last coefficient becomes a signed gcd.
                        j=0
                        while j<last:
                            while m[A+tight*n+j]!=0:
                                y=m[A+tight*n+j]
                                if y<0:
                                    y=0-y
                                q=m[A+tight*n+last]//y
                                if m[A+tight*n+j]<0:
                                    q=0-q
                                i=0
                                while i<d:
                                    r=m[A+i*n+last]-q*m[A+i*n+j]
                                    m[A+i*n+last]=m[A+i*n+j]
                                    m[A+i*n+j]=r
                                    i=i+1
                            j=j+1
                        r=m[A+tight*n+last]
                        z=rhs-m[A+tight*n+d]
                        if z%r==0:
                            m[stack]=z//r
                            m[stack+1]=z//r
                            m[stack+2]=z//r
                    else:
                        # Standard LLL, delta=3/4. Recompute fraction-free Gram data after swaps.
                        ready=0
                        stride=2*n
                        while ready==0:
                            i=0
                            while i<k:
                                j=0
                                while j<k:
                                    r=0
                                    l=0
                                    while l<d:
                                        r=r+m[A+l*n+i]*m[A+l*n+j]*m[W+l]*m[W+l]
                                        l=l+1
                                    m[G+i*stride+j]=r
                                    j=j+1
                                l=0
                                while l<d:
                                    m[G+i*stride+k+l]=m[A+l*n+i]*m[W+l]*m[W+l]
                                    l=l+1
                                i=i+1
                            old=1
                            i=0
                            while i<k:
                                h=m[G+i*stride+i]
                                l=i+1
                                while l<k:
                                    e=m[G+l*stride+i]
                                    j=i+1
                                    while j<k+d:
                                        m[G+l*stride+j]=(h*m[G+l*stride+j]-e*m[G+i*stride+j])//old
                                        j=j+1
                                    l=l+1
                                old=h
                                i=i+1
                            # Reduce each column against the already reduced columns.
                            j=1
                            while j<k:
                                i=j-1
                                while i>=0:
                                    h=m[G+i*stride+i]
                                    q=(2*m[G+i*stride+j]+h)//(2*h)
                                    if q!=0:
                                        l=0
                                        while l<d:
                                            m[A+l*n+j]=m[A+l*n+j]-q*m[A+l*n+i]
                                            l=l+1
                                        m[X+i]=m[X+i]+q*m[X+j]
                                        l=0
                                        while l<=i:
                                            m[G+l*stride+j]=m[G+l*stride+j]-q*m[G+l*stride+i]
                                            l=l+1
                                    i=i-1
                                j=j+1
                            ready=1
                            j=1
                            prev=1
                            while j<k and ready==1:
                                h=m[G+(j-1)*stride+j-1]
                                z=m[G+(j-1)*stride+j]
                                if 4*(prev*m[G+j*stride+j]+z*z)<3*h*h:
                                    ready=0
                                    i=0
                                    while i<d:
                                        r=m[A+i*n+j-1]
                                        m[A+i*n+j-1]=m[A+i*n+j]
                                        m[A+i*n+j]=r
                                        i=i+1
                                    r=m[X+j-1]
                                    m[X+j-1]=m[X+j]
                                    m[X+j]=r
                                prev=h
                                j=j+1
                        valid=1
                        i=0
                        while i<d:
                            z=m[A+i*n+d]
                            j=0
                            while j<k:
                                z=z+m[A+i*n+j]*((2*m[X+j]+den)//(2*den))
                                j=j+1
                            if z<0 or z>m[H+i]:
                                valid=0
                            if i==pivot:
                                ans=z
                            i=i+1
                        if valid>0:
                            audit(3,k,pivot)
                            return (n*ans+1,n*v)
                        # Dual of the last coordinate. Intersect its exact outer
                        # box bound with the proved N-only radius around floor(c).
                        lo=0
                        hi=0
                        i=0
                        while i<d:
                            r=m[G+last*stride+k+i]
                            z=r*(m[J+i]-m[A+i*n+d])
                            y=r*(m[T+i]-m[A+i*n+d])
                            if y<z:
                                tmp=z
                                z=y
                                y=tmp
                            lo=lo+z
                            hi=hi+y
                            i=i+1
                        h=m[G+last*stride+last]
                        lo=0-((0-lo)//h)
                        hi=hi//h
                        center=m[X+last]//den
                        radius=2*count*n*n*n*n
                        i=0
                        while i<k:
                            radius=2*radius
                            i=i+1
                        if lo<center-radius-1:
                            lo=center-radius-1
                        if hi>center+radius+1:
                            hi=center+radius+1
                        m[stack]=lo
                        m[stack+1]=hi
                        m[stack+2]=center
                        audit(4,k,hi-lo+1)
                    m[stack+3]=0
            # Consume the interval in centre-out order with no unbounded scan.
            lo=m[stack]
            hi=m[stack+1]
            if lo>hi:
                k=k+1
            else:
                mid=m[stack+2]
                if mid<lo:
                    mid=lo
                if mid>hi:
                    mid=hi
                off=m[stack+3]
                if off>2*(hi-lo):
                    k=k+1
                else:
                    m[stack+3]=off+1
                    b=mid+off//2
                    if off%2==1:
                        b=mid-(off+1)//2
                    if b>=lo and b<=hi:
                        i=0
                        while i<d:
                            m[A-size+i*n+d]=m[A+i*n+d]+b*m[A+i*n+k-1]
                            j=0
                            while j<k-1:
                                m[A-size+i*n+j]=m[A+i*n+j]
                                j=j+1
                            i=i+1
                        k=k-1
                        fresh=1
            if k>d:
                k=0-1
    return (0,0)
```

## 4 冻结解释器语义（TFN_Spec_v02.lean 节选：指令与 step）
```lean
/-- 精确位长 L = ⌊log₂ M⌋ + 1，M = max|v_i| ≥ 1。 -/
def bitLen (I : Input) : Nat :=
  Nat.log2 (I.v.foldl (fun m x => max m x.natAbs) 0) + 1

/-! ## 计步模型：整数寄存器机 -/

/-- 指令集（固定）。寄存器与内存都存整数，地址取 natAbs。 -/
inductive Instr where
  | const (d : Nat) (k : Int)          -- R[d] := k
  | add (d a b : Nat)                  -- R[d] := R[a] + R[b]
  | sub (d a b : Nat)                  -- R[d] := R[a] - R[b]
  | mul (d a b : Nat)                  -- R[d] := R[a] * R[b]
  | divmod (q r a b : Nat)             -- R[q], R[r] := R[a] / R[b], R[a] % R[b]（R[b]=0 则停机失败）
  | load (d a : Nat)                   -- R[d] := Mem[R[a]]
  | store (a s : Nat)                  -- Mem[R[a]] := R[s]
  | jlt (a b : Nat) (tgt : Nat)        -- 若 R[a] < R[b] 跳到 tgt
  | jmp (tgt : Nat)
  | halt                               -- 输出 (R[0], R[1])
deriving Repr, DecidableEq

abbrev Prog := List Instr

structure State where
  pc : Nat
  reg : List Int
  mem : List Int
deriving Repr

def getD (l : List Int) (i : Nat) : Int := l.getD i 0

def setD : List Int → Nat → Int → List Int
  | [], 0, x => [x]
  | [], i + 1, x => 0 :: setD [] i x
  | _ :: t, 0, x => x :: t
  | h :: t, i + 1, x => h :: setD t i x

/-- 整数位长（0 记 1 位）。 -/
def ibits (x : Int) : Nat := Nat.log2 x.natAbs + 1

/-- 每条指令的费用：加减比较按位长线性，乘除按位长平方（朴素算法），访存 1 + 地址位长。 -/
def cost (s : State) : Instr → Nat
  | .const _ k => ibits k
  | .add _ a b | .sub _ a b | .jlt a b _ => ibits (getD s.reg a) + ibits (getD s.reg b)
  | .mul _ a b | .divmod _ _ a b => ibits (getD s.reg a) * ibits (getD s.reg b) + 1
  | .load _ a => 1 + ibits (getD s.reg a)
  | .store a t => 1 + ibits (getD s.reg a) + ibits (getD s.reg t)
  | .jmp _ | .halt => 1

/-- 单步：返回 none 表示故障（越界 pc 或除以零）。 -/
def step (P : Prog) (s : State) : Option State :=
  match P.get? s.pc with
  | none => none
  | some i =>
    let R := s.reg
    match i with
    | .const d k => some { s with pc := s.pc + 1, reg := setD R d k }
    | .add d a b => some { s with pc := s.pc + 1, reg := setD R d (getD R a + getD R b) }
    | .sub d a b => some { s with pc := s.pc + 1, reg := setD R d (getD R a - getD R b) }
    | .mul d a b => some { s with pc := s.pc + 1, reg := setD R d (getD R a * getD R b) }
    | .divmod q r a b =>
        if getD R b = 0 then none
        else some { s with pc := s.pc + 1, reg := setD (setD R q (getD R a / getD R b)) r (getD R a % getD R b) }
    | .load d a => some { s with pc := s.pc + 1, reg := setD R d (getD s.mem (getD R a).natAbs) }
    | .store a t => some { s with pc := s.pc + 1, mem := setD s.mem (getD R a).natAbs (getD R t) }
    | .jlt a b tgt => some { s with pc := if getD R a < getD R b then tgt else s.pc + 1 }
    | .jmp tgt => some { s with pc := tgt }
    | .halt => some s

/-- 解释器内核：g 为外层步数上限（结构递归用），fuel 为燃料；每步按 cost 扣减，燃料不足即失败。
    因每条指令费用 ≥ 1，取 g = fuel 不影响结果。 -/
def runAux (P : Prog) : Nat → State → Nat → Option (Int × Int)
  | 0, _, _ => none
  | g + 1, s, fuel =>
    match P.get? s.pc with
    | none => none
    | some .halt => if 1 ≤ fuel then some (getD s.reg 0, getD s.reg 1) else none
    | some i =>
      if cost s i ≤ fuel then
        match step P s with
        | none => none
        | some s' => runAux P g s' (fuel - cost s i)
```

（P 本体 Box.lean 为 1348 条寄存器机指令表，太长未贴；需要时另附。）

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

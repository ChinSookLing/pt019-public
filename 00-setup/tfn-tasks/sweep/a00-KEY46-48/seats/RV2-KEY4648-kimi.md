Kimi · 梅玫色

# PT-019 · RV2-KEY46-48 補審回件 · A04 Kimi · 2026-12-28（+08）

## 1　KEY-46 §5（`solLeft`、`solRight`、`solTree`、`sol`，4 條）——本席不覆蓋，轉另一席

依 A00-R 分工此項屬另一席按 3360 格核葉、兩子樹及根的半週期取等；非作者 Lean 重建不計分，A03 執行、A08 重編、A00-R 補測均不折算雙審。本席僅附紙面一致性核（不計分）：$s=\min(3/8,3/8,(60\cdot3/8+3\cdot3/8-180/40)/63)=17/56>1/5$ ✓；$r_A+r_B=1/42+1/840=1/40=1/(2\ell)$ 取等 ✓；$D=3360$ 格上 $1260/3360=3/8$、$1020/3360=17/56$、半徑 $80$ 與 $4$、和 $84=168/2$ ✓。數字自洽，但正式 TEST 留另一席。

## 2　KEY-47 §1（7 條）——TEST ×7

1. **比值選取 `attain`**：非空列表取 $\arg\min s(v)/(b+v)$，跨元傳遞由 `ratioTrans`（$0<u,v,w$，$va\le ub$，$wb\le vc\Rightarrow wa\le uc$，先乘 $w,u$ 再消 $v$）給出；消去只用正性，参照方向正確。TEST。
2. **整數投影 `project`**：由 $qR\le D(wy-jq)\le q(D-R)$ 推出 $0<wy-jq<q$（取模邊界兩側分別由 $l$、$u$ 放縮，非假設），再化 $(w(y\bmod q))\bmod q=wy-jq$，兩個 Fits 分量各消 $R>0$ 用 $NR=D$。TEST。
3. **換格 `tick`**：$Dy=qx+r\Rightarrow D(wy-jq)=q(wx-jD)+wr$，恆等式展開無誤，是把新分子殘數轉回舊格量的關鍵一步。TEST。
4. **指定行左取等 `touch`（行 $b$）**：上界 $qR+b\cdot s(c)\le q(D-R)$ 化為 $c(D-2R)\ge0$，用 $s(c)\le D-2R$（由 `stay` 右界）與 $N\ge2$；下界用 $s(c)\ge0$。$h=0$（$s(c)=0$）時證明仍閉合，與 §1 聲明一致。TEST。
5. **其他行界 `touch`（$v\in F$）**：上界化為 $(b+c)s(v)-v\,s(c)\ge b\,s(c)\ge0$，正是 `attain` 的 $(b+v)s(c)\le(b+c)s(v)$；参照是最小 slack 行，方向正確。TEST。
6. **右取等 `reflected`**：$x\mapsto D-x$、$k\mapsto b-k-1$、$j_v\mapsto v-j_v-1$ 回代入 `touch`，$bx-kD=D-R$ 變 $R$，$[R,D-R]$ 區間保持。TEST。
7. **端點分子與重複速度按行標**：$0<a$ 由 `positive_residue`（Fits 排零零殘數）給出，$a<b+c$ 由 `Int.emod_lt_of_pos`；`attain` 取的是列表行（行標）而非速度值，`stay` 在 $[R,D-R]$ 內殘數唯一，重複速度 slack 相同、不影響結論。TEST。

## 3　KEY-47 §3（8 條）——TEST ×8

1. **`clear`**：`blocked` 為假即兩個嚴格小於皆不成立，得 Fits 的兩個 $\ge$；嚴格小於只在禁區側，與「禁區必用嚴格小於」一致。TEST。
2. **`coverCount`**：逐元分情形；`imp`（$P\subseteq W\Rightarrow$ unionBad $P$ → unionBad $W$）保證参照只朝早行；僅被 $w$ 擋且不被任何早参照擋的分子才計入 `charge`，聯集上界方向正確。TEST。
3. **`ledgerBound`**：對 `Ledger` 歸納接 `coverCount`，得 $|\bigcup F_i|\le\sum C_i$；`Ledger.put` 的 `sub : P ⊆ W` 在歸納每一步強制参照為早行。TEST。
4. **`gap`**：$\text{count}\,T\,p<|T|$ 由反證得存在未擋分子；Classical 僅用於存在性，無 decidability 泄漏。TEST。
5. **`ledgerExit`**：嚴格小於 $s<|T|$ 退出；`blocked w a = true` 與 `unionBad W a = false` 直接矛盾，另一支由 `clear` 收斂。TEST。
6. **`chain`**：$P=W.\mathrm{take}\,1$（緊鄰前一行），`List.take_subset` 給子集；路徑是森林特例，與 §3 費用定義逐字相符。TEST。
7. **`bill_sound`**：`refs w` 過濾到早行尾部；濾掉晚行只放大 `charge`（$P$ 越小 `!unionBad P` 越易真），上界方向安全。TEST。
8. **`paidExit`**：`range` 給 $0<a<D$、`lt` 給嚴格小於；`units d` 生成 $\{1\le a\le d/2:\gcd(a,d)=1\}$（$d$ 偶時 $a=d/2$ 由 gcd 過濾排除，$d=2$ 時 $K_d=1$，與 §2 一致）。TEST。

## 4　KEY-47 §4–6（13 條）——TEST ×13

**64 格五條**（本席手工重算，非僅核 decide）：
- `cost64`：$K$ 序 $[48,56,72,13,11,45,1]$。禁集 $F_{48}=F_{56}=F_{72}=\varnothing$（最小折距分別恆為 $16,8,8$，不滿足 $<8$），$F_{13}=\{5,15,25,29\}$，$F_{11}=\{11,17,23,29\}$，$F_{45}=\{3,7,17,27\}$，$F_1=\{1,3,5,7\}$（各 4，與 §2 公式 $\#\{1\le r<8:\gcd(r,64)=1\}=4$ 一致）。鏈費 $0+0+0+3+3+2+4=12$ ✓。TEST。
- `kimi`：$12<16=|U|$ 嚴格小於 ✓，legal 區間 $U\subset[1,31]\subset(0,64)$ ✓。TEST。
- `pass_sound`：`all !blocked` 逐行由 `clear` 轉 Fits，方向正確。TEST。
- `nine`：聯集 11 元 $=\{1,3,5,7,11,15,17,23,25,27,29\}$，$a=9$ 在幸存集 $\{9,13,19,21,31\}$ 內 ✓。TEST。
- `equality64`：$72\cdot9-640=8$，$56\cdot9-448=56$，兩側 fold 均為 $8$，取等 ✓（$9/64$ 孤立取等點成立）。TEST。

**五張局部證書**：
- `local1`（全案手核）：$d=33$，$T_{33}$ 十元。$F_{21}=\{8,14\}$，$F_{16}=\{2,4,8\}$，$F_{15}=\{2,13\}$，$F_{14}=\{5,7,14\}$，$F_{13}=\{5,10,13\}$，$F_{12}=\{8,14\}$，$F_1=\{1,2,4\}$。`bill` 自尾起 $2+2+1+2+1+0+1=9<10$ ✓；幸存 $\{16\}$ 與紙面 $16/33$ 一致 ✓；`refs1` 全部指向早行 ✓。TEST。
- `local2`–`local5`：機制同 `local1`（`paidExit`＋refs 過濾後全指早行，本席逐表核對参照方向 ✓；`refs5` 的 $w=6\mapsto[23,9]$ 為兩参照，與 §5「森林不足、兩参照可證」分類一致）；容量 $\varphi/2=14,14,21,18$ 對費用 $13,12,20,16$ 的嚴格小於由 `decide` 核，數值本席未逐格重算，以 decide 證書為準。TEST。

**七人表三條**：
- `empty_sound`：`List.range D.toNat` 覆蓋全部分子（含可約分者與 $a=0$），OK 給 $0<a<D$ 與逐行 Fits → `pass = true` 矛盾，方向無誤。TEST。
- `star_fails`：$D=11+v\in\{12,15,16,17,18\}$ 五層逐層 `decide`，全格窮盡 ✓。TEST。
- `star_escape`：$4/13$（$13=6+7$）手核殘數 $4,3,7,11,2$（另 $11\cdot4\equiv5$）全部 $\ge2=\lceil13/7\rceil$ ✓。TEST。

附記：§6 十二人壓力表的下界 $B=\sum l_i+s-\max l_i$ 機制（首集合付全量 $s$、其餘各付 $\ge l_i$、早参照放縮到全體對仍為下界）紙面成立，$B>K_d$ 只反駁兩参照界充分性、不反駁存在性；$l_i$ 數值屬程式 TEST，不在本次 13 條內。

## 5　KEY-47 E 表漏解處（攻）

證書齊、漏解成立，無反例。`star_fails` 對 $M=11$ 的全部五個 $M+v$ 層做全分子窮盡（含可約分子），配合定理 47.1（$b=11$）的逆否：E 的任何安全時間上行 11 均不取等；而 `star_escape` 給出解 $4/13$，分母來自兩個非 $M$ 行 $6+7$。短關係 $11=5+6$ 不補救 $M+v$ 族。結論：「只試最快行之和」在 E 表由證書固定漏解；$M+v$ 候選族不完備屬實，此缺口在 WHY/OPEN（一般存在性），非本卡 GAP。

## 6　KEY-48 §2 `sign_priority`（1 條）——紙面 TEST（源碼未隨卡）

核了相位接合的嚴格差界：折相到 $[0,1/2]$ 後四個距離 $|a-b|$、$a+b$、$1-a-b$、$1-|a-b|$ 的最小值為 $|a-b|$（$a+b\ge|a-b|$；$1-a-b\ge|a-b|\Leftrightarrow\max(a,b)\le1/2$ ✓），故 iff 條件 $\big|\|\ell x\|-\|\ell y\|\big|\le\ell(r_A+r_B)=\rho/2$ 成立，取等合法 ✓。「勿擴為方向唯一」的告誡成立：$a=b$ 或 $\max=1/2$（此時 $a+b=1-a-b$）時兩個移動方向同時實現接合，嚴格差界只承諾絕對差不超過 $\rho/2$，不承諾符號唯一。相對週期格 $\ell^{-1}\mathbb Z$ 由 $1/g_A$、$1/g_B$ 生成 $\gcd/(g_Ag_B)=1/\mathrm{lcm}$ ✓。Lean 源碼未隨本卡，源碼級維持保留，請按源碼雜湊重判。

## 7　KEY-48 §5.1（5 條）——紙面 TEST ×5（源碼未隨卡）

1. **`box_cover` / 分格取模**：反射後 $mt=a+z$，$0\le z<\theta$；由 $2m$ 合格得 $2z\ge\theta$（$2z<2\theta\le1/4<1/2$，min 取 $2z$ 側，邊界正確）✓。
2. **整除分格（`gcd` 補行）**：若 $g=\gcd(a,m)>1$，則 $g\mid a$，行 $m/g\le m/2$ 的折距 $=z/g<\theta$ 矛盾（$m/g\in\{1,\dots,m-1\}$ 確在表中）✓，故 $\gcd(a,m)=1$。
3. **`distinct_cells` / `prefix_hits`（壓縮 $v\le4$）**：取 $va\equiv-1\bmod m$；$v<m$、$z<\theta$ 給 $vz<m\theta<1$（嚴格放縮，非假設），故 $d_v=(1-vz)/m\ge\theta\Rightarrow vz\le1-m\theta=2\theta$；配合 $z\ge\theta/2$ 得 $v\le4$；$\gcd(v,m)=1$ 且 $6\mid m$ 排除 $2,3,4$，故 $v=1$ ✓。
4. **同餘複製到 $m+1$**：$(m+1)a\equiv a\equiv-1\bmod m$，$(m+1)z<(m+1)\theta<1$（邊界同法）→ 重做得 $(m+1)z\le2\theta$ → $m+1\le4$，與 $m\ge6$ 矛盾 ✓，行 $m$ 必安全。
5. **`last_box` / 等距收尾**：圓上 $0,t,\dots,(N-1)t$ 兩兩距離 $d_{|i-j|}(t)\ge1/N$（含剛補回的行 $m$），周長 1 故每格恰 $1/N$（無空隙，取等合法）→ $t=a/N$ 且 $\gcd(a,N)=1$；反向：$w\le N-3$ 與 $w=N-1$ 時 $wa\not\equiv0$ ✓，$2m\equiv-4\bmod N$ 需 $N\nmid4$，$N=6k+2\ge8$ ✓。

五條的 Lean 源碼未隨本卡，以上為紙面逐步核對（整數取模、整除分格、邊界三處均已覆蓋）；源碼級維持保留，請按源碼雜湊重判。

## 8　G2（末項）——無繞圈

KEY-47 分母候選 $M+v$ **沒有**把「安全分母存在」放進前提。三點：（i）定理 47.1 是條件式——前提是「存在安全時間且指定行取等」，候選表 $D=M+v$ 由輸入直接列出，命中後由 D3/OK 驗證，健全性不依賴任何存在性；（ii）其用法一為逆否排除（$M+v$ 全層失手 ⟹ $M$ 無處取等，E 表證書在案），用法二為存在性等價判定，而文本明說等價判定須把 $b$ 放寬到任意行並遍歷所有 $u+v$——$M+v$ 一族不夠，這正是 E 表漏解處，已用證書固定而非隱藏；（iii）反繞圈檢查：定理中的 $c$ 由 `attain` 按輸入取 argmin，不是「一個預先固定的選擇對所有行同時成立」。警戒線：若未來出現「$M+v$ 各層必留一個安全分子」或「每張表必有某行取等的安全時間」的加強，即屬把存在性放回前提——當前文本三處明確否認（§1 限制、§6、KEY-48 §1「分界本身沒有保證某層必留空位」）。判定：無繞圈；缺口留在 WHY/OPEN。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
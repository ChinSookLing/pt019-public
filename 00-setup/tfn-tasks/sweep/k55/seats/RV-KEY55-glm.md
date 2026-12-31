GLM · 靛藍

## 第 1 項｜非作者 Lean 重建（不計分）

未執行。本席無終端，不聲稱重編；以下全部為紙面逐條核算與源碼靜態核讀，Lean 編譯狀態以 A03 replay（0 sorry）為據，本席不代簽。

## 第 2 項｜§1 式 (2) 奇偶下界 — TEST

推導核對：$vx-uy=v(us-k)-u(vs-l)=usv-vk-usv+ul=ul-vk$。$u,l$ 皆奇 → $ul$ 奇；$v$ 奇、$k$ 偶 → $vk$ 偶；故 $ul-vk$ 為奇數，必非零。又 $g=\gcd(u,v)$ 整除 $u$ 與 $v$，故 $g\mid ul-vk$，非零倍數給 $|ul-vk|\ge g$。Lean `det` 路徑一致：奇偶用 `%2` 邏輯推出非零，再用 `Nat.le_of_dvd` 取絕對值下界。注意主稿明示「兩個阻擋必須出現在同一個 $s$」——`collision` 的輸入確實是同一組 $(a,d)$ 下的 $k,l$，沒有跨子解拼接。TEST。

## 第 3 項｜判準 I — TEST

由 (1)：$|vx-uy|\le v|x|+u|y|<2(u+v)/N$。與 (2) 得 $g\le|vx-uy|<2(u+v)/N$，故 $Ng<2(u+v)$，與 I 的 $2(u+v)\le Ng$ 矛盾。取等方向正確：I 允許等號，因為另一側是嚴格不等式。$u=v$ 時 $g=u$，I 化為 $4u\le Nu$，$N\ge4$ 自動成立，與主稿「$u=v$ 由 I 自動通過」相符（Rule 的 III 支在 $u=v$ 時因 $u-v=0\notin C$（`quad` 內推出 $0\notin C$）確實不可用，故此補救必要）。Lean 對應：`scaleBudget` 取 $z=0$ 得 $2m(u+v)d\le nmgd$，預算不等式精確匹配。TEST。

## 第 4 項｜判準 II — TEST（含變號與兩支）

**變號合法性**：$(x,y,k,l)\mapsto(-x,-y,-k,-l)$ 保持 $k$ 偶、$l$ 奇、$|x|,|y|<2/N$，且 $vx-uy\mapsto-(vx-uy)$、$x+y\mapsto-(x+y)$。故可設 $vx-uy\ge g$（`det` 的析取式給出兩向，`collision` 的 `gap` 正是此析取乘 $T\ge0$）；$x+y$ 的正負由兩支完全覆蓋，無遺漏。

**和行的門檻**：$S=u+v\in C$，子表安全給 $\mathrm{dist}(Ss,\mathbb Z)\ge1/m$；$x+y=Ss-(k+l)$，$k+l$ 整數，故 $|x+y|\ge1/m$。

**第一支** $x+y\ge1/m$：$(vx-uy)+u(x+y)=x(u+v)=Sx$，故 $Sx\ge g+u/m$；阻塞條件給 $Sx\le S|x|<2S/N$。合併得 $2Sm>N(mg+u)$，與 Lean Rule II 第一條 $2mS\le nmg+nu$ 矛盾。

**第二支** $x+y\le-1/m$：$(vx-uy)-v(x+y)=-Sy\ge g+v/m$；$-Sy\le S|y|<2S/N$，得 $2Sm>N(mg+v)$，與第二條矛盾。等號（$|x+y|=1/m$）兩支皆可容納，未被刪去。`guard` 取 $r=k+l$ 的用法與此一致。TEST。

## 第 5 項｜判準 III — TEST（門檻 $1/m\le|x|,|y|<2/m$）

$u,v\in C$ 給 $|x|,|y|\ge1/m$；母表阻塞在放大座標（`widen`）給 $n(mr)$ 於 $\pm2md$ 內，即 $|x|,|y|<2/N\le2/m$（用 $m\le N$）。故 $1/m\le|x|,|y|<2/m$，於是 $\big||x|-|y|\big|<2/m-1/m=1/m$（上界嚴格，等號情形 $|x|=2/m$ 不可能，故無邊界遺漏）。同號時 $|x-y|=\big||x|-|y|\big|<1/m$，但 $x-y=(u-v)s-(k-l)$ 與差行 $\ge1/m$ 矛盾；異號時 $|x+y|<1/m$ 與和行矛盾。`quad` 的兩個 `rcases`（$v\le u$ 取 $k-l$、$u\le v$ 取 $l-k$）正是此兩向，$0\notin C$ 保證差的正確取向。TEST。

## 第 6 項｜descend / chain 歸納接線 — TEST

- `descend`：以 `Smaller n`（對一切 $|C|+1<n$ 的合法 $C$ 給解）為歸納假設，搭配 `Split n W C` 得 `Hit n W`。這是強歸納的正確形狀：人數經 $m<N$ 嚴降，`transfer` 內部對任意子解 $s$ 全稱量化，無循環。
- `chain`/`Tree`：`node` 要求 `C.length < W.length`，歸納於樹高，葉節點必須交 `Safe` 證書；`transfer (by omega)` 補上 $|C|+1\le|W|+1=n$。無未解子題被偷設為真。TEST。
- 接線缺口（非本件缺陷，主稿已標）：`descend` 需要**存在** $C$ 使 `Split n W C`，此存在性即 WHY OPEN；`noSplit` 僅給最小反例的必要條件，主稿如實聲明「沒有證明這些對必然不存在」。此為已知 OPEN，非新 GAP。

## 第 7 項｜§4 無限族 $W_k$ — TEST

逐項核算（$k\ge0$ 全程成立）：

- $M_0=621090550080=116\cdot5354228880$，而 $5354228880=\mathrm{lcm}(1,\dots,24)=2^4\cdot3^2\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23$，故 $M_0=2^6\cdot29\cdot3^2\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23$，$\nu_2(M)=6$（$1+210k$ 奇）✓；$M\equiv30\pmod{50}$（$30\cdot210k\equiv0\pmod{50}$）✓；$1+210k$ 與 $2,3,5,7$ 互素 ✓。
- I 取等：$2(19+57)=152=8\cdot19=gN$，$g=19$ ✓；本原性：$10920\bmod19=14$，$\gcd(19,10920)=1$ ✓。
- 子表 $s=11/25$、$m=6$，需 $6\cdot\mathrm{fold}\ge25$ 即 $\mathrm{fold}\ge5$：$5460\cdot11\equiv10$；$M/2\equiv15$，$\cdot11\equiv15$→fold 10；$5M\equiv0\pmod{25}$，三尾行 $\equiv3,13,8$，$\cdot11\equiv8,18,13$→fold $8,7,12$。得 $10,10,8,7,12$，最小 $7$，$6\cdot7=42\ge25$ ✓。
- 母表 $t=11/50$，需 $8\cdot\mathrm{fold}\ge50$ 即 $\mathrm{fold}\ge7$：$209\equiv9$；$627\equiv27$→23；$120120\equiv20$；$11M\equiv330\equiv30$→20；$10M\equiv0\pmod{50}$，三尾行 $616,836,1276\equiv16,36,26$→fold $16,14,24$。得 $9,23,20,20,16,14,24$，最小 $14$，$8\cdot14=112\ge50$ ✓。
- 失手四項：$d\le24$ 被 $M$ 行封死（$Ma/d\in\mathbb Z$）✓；$q\mid M$ 且 $8b\mid M$ 對 $b\in\{19,57,10920\}$（$\nu_2\ge6$、$3,5,7,13\mid M_0$）✓；$10M\equiv0\pmod{128}$，尾行 $\equiv56,76,116\pmod{128}$，`dyadicMiss` 為 decide 核算，待非作者重編；$P$ 序列 $64,9,64,5,576,7,64$ 與 $M_0$ 因子分解逐項相符 ✓，$8\cdot19\cdot576=87552<2M$ ✓。主稿明示只否定指定選法，範圍誠實。TEST（`dyadicMiss` 的機核部分懸置於重編）。

## 第 8 項｜§5 反例與 G2 繞圈檢查

**算術**：$s=3/7$、$E_8$ 各行 fold $\ge2$（$3\bmod7,2,3,3,2$），$6\cdot2\ge7$ ✓；$7\nmid w$ 時 $3w\not\equiv0$，七人門檻 fold $\ge1$ 過 ✓。$w=7k$：$ws=3k+1/7$ 取等（$7k\equiv$ 餘 $7k$，fold $=49k/7$）✓；$|9s-4|=|9-7k|/(49k)\le1/7$、$|7s-3|=1/(7k)\le1/7$，皆 $<1/4=2/8$，兩抬回點被 9、7 分別阻擋 ✓。`stillWins`：$4v\bmod11$ 得 fold $3,2,5,3,4,2,3$，$8\cdot2=16\ge11$ ✓。

**G2 回答**：接回沒有偷挑子解。`lift`/`transfer` 對任意 `s : Safe m C a d` 全稱量化，析取發生在**母表時間** $t_0/t_1$ 之間，不在子解之間；`Rule` 是純速度可判定條件，且逐對可選不同判準，沒有回到「一個預先固定的選擇對所有行同時成立」的未證命題。`noUniversalGuard` 反向精確否定的是「每個子解都接得回」的全稱要求，主稿 §5、§7 已把「至少有一個好子解」與之區分，並明言不得當前提。無繞圈。TEST。

## 第 9 項｜其餘核算與 GAP 彙總

- §3 四例複核全部通過：十一人 $9/32$ 最小 fold $4\ge3$ ✓；十人 $9/16$ 最小 fold $2\ge2$ ✓，$1/16$ 在 $v=1$ 行失手 ✓；八人 $1/8$ ✓；II 係數 $120\le121$、I $8\le10$ ✓。Q8：III 所需 $1,13,14,12$ 由添 1 齊備 ✓，$4/18$ 在 13 行 fold $=2<3$ 失手、$13/18$ 最小 fold $4\ge3$ ✓。R11：$114=19+95$，$2280\le2299$ ✓，子表 $5/18$、母表 $5/36$（最小 fold $7\ge4$）✓。
- §6 表格自洽：四欄 $435+361+232+135=1163$，加「其餘」$1762$ 得 $2925$；三列合計 $621+787+869+772=3049$，$3049+11377=14426$；純算術 $462$ 與末欄 $130$ 各自獨立，與「不能與四欄相加」的聲明一致 ✓。
- GAP（非新發現，確認主稿標注準確）： 一般存在性——對任意輸入是否存在 $C$ 使 `Split` 成立，仍 OPEN； 有限搜尋器與舊規則失手推導未全進 Lean，主稿已申報； `Split` 在 $n<4$ 時對相等奇行對為空真不成立，但全鏈使用均設 $N\ge4$，不構成缺陷。
- COUNTEREXAMPLE：未尋得；上述所有可算項均與主稿數值一致。

終端公式（TF）OPEN · 關網（WEB OFF）· 不開 Q · 不上牆、不改台帳
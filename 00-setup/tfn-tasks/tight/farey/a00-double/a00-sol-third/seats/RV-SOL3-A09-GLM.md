GLM · 靛藍

# RV-SOL3 審讀回件（A00《Sol 回件裁讀與第三行限制》）

## 1. §1 命題 (S1) — TEST

- **A、D 上下界**：由 $x-t_-=(\theta+\eta)/B$、$t_+-x=(\theta-\eta)/B$，得 $A=v(x-t_-)+(vt_--a)<\frac vB(\theta+\eta)+\theta$；$D=w(t_+-x)+(b-wt_+)<\frac wB(\theta-\eta)+\theta$，均嚴格，核對無誤。下界：若 $A\le-\beta$，則 $vt_--a=A-v(x-t_-)<A\le-\beta$，與 $|vt_--a|<\theta<\beta$ 矛盾，故 $A\ge\beta$；$D$ 同理對稱成立。
- **(S1) 推導**：$A-D-\eta<\theta-\beta+\frac vB(\theta+\eta)-\eta\le 2\theta-\beta$（用 $v\le B$、$\theta+\eta>0$）；$D-A+\eta<\theta-\beta+\frac wB(\theta-\eta)+\eta\le2\theta-\beta$（用 $\theta-\eta>0$）。又 $(v+w-B)x-(a+b-k)=A+(wx-k-\eta)-b=A-D-\eta$，故 $\|(v+w-B)x\|<2\theta-\beta=\frac{2(N-1)-N}{N(N-1)}=\frac{N-2}{N(N-1)}<\theta$。恆等式與嚴格性均成立。
- **共用同一 η**：合法。η 由 $Bx=k+\eta$ 唯一確定，是同一個數；兩條不等式分別只用 A 的上界配 D 的下界、D 的上界配 A 的下界，不存在兩個不同 η 被混用的問題。
- **θ 代替 β 的版本**：若保留行在 x 只達 $\theta$，則 $A,D\ge\theta$，同法得 $A-D-\eta<\frac vB(\theta+\eta)-\eta\le\theta$，且因 A 的上界嚴格，整體嚴格小於 $\theta$。成立。

## 2. §2 (S2) 與 H 條件 — TEST（附兩點補注）

- **(S2) 來源**：左端失守給 $Nvk-v-NBa\in(-B,B)$，故 $M_1=B-v(Nk-1)+NBa\ge1$；右端同法給 $M_2=B+w(Nk+1)-NBb\ge1$，均為正整數。計算 $vM_2+wM_1=B(v+w)+2vw-NBc\ge v+w$，整理即 (S2)。核對無誤。$c=vb-wa=wA+vD$、$g\mid c$、$mc\ge v+w$ 亦均成立。
- **v=w 矛盾**：$v=w$ 時 $v\mid c$、$c\ge v$，代入 (S2) 得 $B\le\frac{2(v-1)}{N-2}<v\le B$（$2(v-1)<v(N-2)$ 對 $N\ge5$ 成立），矛盾。
- **$B<\frac{2mvw}{v+w}<2m\min(v,w)$**：由 $Nc-v-w\ge\frac{v+w}{m}$ 與 (S2) 得左式；調和平均不等式得右式。
- **H 條件給出接回**：成立。邏輯鏈：兩端同失守 $\Rightarrow$ (S2) $\Rightarrow$ 兩行皆在 H $\Rightarrow$ 假設給 $|B-v-w|\in C$（$v+w=B$ 時值為 0 不在 C，已被假設排除）$\Rightarrow$ 與 $x\in X$（$\ge\beta$）及 (S1)（$<\theta<\beta$）矛盾。故至少一端安全，交出 $t_\pm$（B 恰達 $\theta$，取等合法）。
- **補注一（文件未明寫，可補救）**：未討論 $t_-<0$（即 $k=0$）的邊界。此時 $t_\pm=\pm\theta/B$，各行折距相同，一端失守即兩端同失守，落入 v=w 情形得矛盾；故兩端必安全，交 $t_+>0$。結論不受影響，但建議 A00 補一句。
- **補注二（措辭）**：「最小反例的額外必要條件」標題略鬆——內文實際只用「較少人數成立（給 $X\ne\emptyset$）且本列無解」，未用到跨 N 的最小性；且文件已明言「這對可隨 x 改變」「未證明所有輸入都違反」。內容正確、邊界誠實，僅標題宜改為「較少人數成立而本列無解的額外必要條件」。

## 3. (S3)、(S4) 與相位分類 — TEST

- **(S3)**：由 $|vt_--a|<\theta$ 展開得 $k-\frac{Bs}{g}<\frac{B(a_0+\theta)}v+\theta=u$；由 $|wt_+-b|<\theta$ 得 $k-\frac{Bs}{g}>\frac{B(b_0-\theta)}w-\theta=\ell$。核對無誤。
- **$z\in\frac hg\mathbb Z$**：$k=z+\frac{Bs}{g}\in\mathbb Z$ 要求 $gz\in\mathbb Z$ 且 $g\mid gz+Bs$，可解當且僅當 $h\mid gz$，即 $z\in(h/g)\mathbb Z$；解 $s_i=s_0+\frac gh i$、$k_i=k_0+\frac Bh i$，$0\le i<h$。左右圈號 $a_i,b_i$ 由同一 $s_i$ 決定，故「兩個圈號須共用 i」正確。
- **(S4)**：$h\mid f$ 時 $\frac{fk_i}{B}\equiv\frac{fk_0}{B}\pmod 1$（差為 $\frac{fh}{h}\cdot\frac ih$ 型整數倍 $\frac{fi}{h}\in\mathbb Z$）；又 $|Bx-k_i|<\frac1N$ 嚴格，故 $\|fx\|<\|fk_0/B\|+\frac{f}{NB}\le\beta$，**等號亦給嚴格小於 β**，排除成立。
- **$h\nmid f$ 相位分類**：$\frac{fi}{h}\bmod 1$ 取值於 $\gcd(f,h)/h$ 的倍數，共 $h/\gcd(f,h)$ 個相位類，各類內 $\|fk_i/B\|$ 相同，逐類檢查即可。分類正確。

## 4. 八人例數值 — TEST

- **(28,84)**：$g=28$，$7c\ge112\Rightarrow c\ge28$；(S2) 給 $114(8c-112)\le4704-112=4592$，$c=28$ 時需 $B\le41<114$，排除 ✓。
- **(28,105)**：$g=7,h=1$；(S2) 限 $c=21$，$(a_0,b_0)=(3,12)$：$28\cdot12-105\cdot3=21$ ✓。$7\ell=715/8=89.375$、$7u=1439/16=89.9375$，區間內無整數 ✓。
- **(84,105)**：$g=21,h=3$；$c=42$，$(2,3)$：$252-210=42$ ✓。$7\ell=839/40=20.975$、$7u=337/16=21.0625$，唯 $7z=21$，$z=3$；解得 $s_0=0$、$k_i=3+38i=\{3,41,79\}$ ✓。Sol 剔除 $k=41$：$i=1\Rightarrow s=7\Rightarrow a=30$，$d=3$、$v/d=28\in C$，$mc=294<wd+ve=399$，剔除 ✓。$f=3$：三個 $k$ 皆有 $\frac{3k}{114}\equiv\frac9{114}\pmod 1$，$\frac{3}{38}+\frac{3}{912}=\frac{25}{304}<\frac17$（$175<304$）✓，三圈號整條開帶排除 ✓。
- **$x=3/19$**：六行折距 $3/19,6/19,9/19,8/19,5/19,8/19$，最小 $3/19>1/7$（$21>19$），$x\in X$；$Bx=18$、$\eta=0$，$t_\pm=143/912,145/912$，B 恰達 $1/8$，最緊的 $v=1$ 給 $143/912\approx0.157>1/8$，兩端皆通過 ✓。

## 5. §4 族 — TEST

- **結構**：$|C|=N-2$、加 B 共 $N-1$ 行；$1\le\cdots\le N-5<h<v<w<B=Ph$（$4r+4<8r+3$），互異且含 1 故本原 ✓。$D\le2N\Rightarrow D\mid h\Rightarrow hx\in\mathbb Z$，低分母格全失 ✓。
- **P>2m**：$2(N-1)\le4r+6<8r+3=P$，含速度 $\le h$ 的對被 $B<2m\min(v,w)\le2mh<B$ 排除；僅餘 $(v,w)$，$v+w-B=(8r+4-8r-3)h=h\in C$，(S1) 排除 ✓。
- **試點 $x'$**：$\|vx'\|=\|wx'\|=1/d$、$Bx'=-2+\frac1{2d}$ 核對無誤；兩端距離 $\frac{3N-4r}{NP}$、$\frac{5N-4(r+1)}{NP}$，分子在 $(0,P)$：第二個上界用 $N\le2r+4$ 得 $6r+16<8r+3\iff r\ge7$ ✓。$\|hx'\|=1/(2d)<1/N$，$x'\notin X$，「只顯示局部相容」的定位誠實 ✓。
- **子題答案**：$j$ 取奇數使 $4rj/P\equiv\frac12-\frac{3y}2$、$4(r+1)j/P\equiv\frac{5y}2-\frac12\pmod 1$（差分別為 $\frac{j-1}2$、$\frac{j+1}2$，皆整數），三行折距 $y,\ \frac12-\frac{3y}2,\ \frac12-\frac{5y}2$，用 $1/9<y<1/7$ 皆 $>\beta$ ✓（$r=7,N=17$ 實算 $w$ 行：$224/59$ 折距 $12/59=\frac12-\frac{35}{118}$ 吻合）。小速度行 $\ge\frac1{N-4}-\frac{N-5}{7h}>\frac1{N-1}$（$h\ge N^3$ 時 $\frac{N-5}{7h}<\frac1{7N^2}<\frac{3}{(N-4)(N-1)}$）✓。$Bx\in\mathbb Z$ 故確需接回，接回交出原門檻證書 ✓。

## 6. §5 A — TEST（附依賴說明）

- **(S5) 論證**：內部自洽。$f(T_{r',j'}-T_{r,j})\bmod1$ 等於擴張速度 $\frac{(p^{r'}-p^r)f}{q}\in D_e$ 乘 $u$（$q\mid f$ 保證整數），該行在 $u$ 受 $1/n'$ 保護，故兩格圓周距離 $\ge\frac1{n'f}$；而 (S5) 的 $V>(1-\frac2m)n'f$ 恰好等價於 $\frac{1-2/m}{V}<\frac1{n'f}$，即大於同分量最長可能長度，跨層兩格必在不同分量。$p=2,e=1$ 時 $(1-\frac2m)(m-1)=m-3+\frac2m<m-2$，故 $V\ge(m-2)f$ 即夠 ✓。
- **K≥H−R**：在「每對層皆有 f」與同層原論證成立的條件下成立；文件明言「每對可用不同 f，但 u 全程相同」——u 的全列同時有效性來自 $D_e$ 子題假設的保證，屬條件式引用而非未證的預設，標示恰當。
- **H−R=4 解讀**：$m=12,q=4$ 例中 6 格、$1/3$ 被 3 擋、五格分屬五分量，兩單層實際成功數 3、2（合計 5）；H−R=4 是事前下界，針對總分量數，不能橫向比到第一層標籤數。A00 的警告正確。
- **依賴說明**：分量長度上界 $(1-2/m)/V$ 與同層論證沿用原卡，本文件未重推；此依賴已在 §6「須固定同一次刪行、同一 X、同一種分量」中被點名，無隱藏缺口。

## 7. §5 C — TEST；GAP 標注準確

- **單位格阻擋**：$ut_-=\frac{uj}{m}-\frac{u}{NB}$。$m\nmid u$（且 $j$ 為單位）排除 $uj\equiv0$；餘數 $c\ge2$ 者折距 $\ge2/m$ 不夠近；僅 $uj\equiv1\pmod m$ 且 $\frac1m-\frac{u}{NB}<\frac1N\iff u>\frac Bm=t$ 能擋左端，右端對稱為 $\equiv-1$。核對無誤。
- **(S1) 自動相容**：兩端皆擋 $\Rightarrow(v+w)j\equiv0\pmod m\Rightarrow m\mid v+w$，又 $m\mid B$，故 $v+w-B$ 為零或 m 倍數；C 中各行不被 m 整除，必不在 C，(S1) 的刪對機制在此永不觸發，需另一機制——推理正確。
- **GAP 標注**：$m=p^a$ 時「不可充當高單位代表之行至少 $p^{a-1}$ 條」僅為計數用的充分條件，存在性未證；A00 標「未證一定有這麼多條」「留待另一個機制」為 GAP，準確。

## 8. 繞圈檢查與 §6 完整性 — 未發現違規；兩點小補

- **繞圈**：§1–§2 的 $t_\pm$ 只由 x 與 B 決定，失守行 $(v,w)$ 是事後存在性選取、可隨 x 改變，文件亦明言；§3–§4 的 f 逐對選取；§5A 的 u 全程固定，但其全列同時安全性由 $D_e$ 子題假設供給，屬合法的條件式，且 A00 已在 §6 要求比較時固定同一次刪行、同一 X、同一種分量。未發現暗中預設「一個固定選擇對所有行同時成立」的未證步驟。
- **§6 完整性小補**：(a) $t_-\le0$（$k=0$）邊界未見於文字，可如第 2 條補注一補救，不構成阻斷；(b) 接回方案的整體形狀是對 TF-$(N-1)$ 的歸納，$X\ne\emptyset$ 的一般情形即下一層的同一問題，§2 已承認、§6 未將其單列為 OPEN 條目，建議補記；其餘 OPEN/GAP（全列迫合擋之剩餘列、A/B 比較的一致性、C 單位格、任意 N 存在性、TFN_Final_named）羅列完整。Lean 未編譯、以 Python 重放作指定算術驗證，IDEA/TEST 的標注恰當。

終端公式（TF）OPEN · 關網（WEB OFF）· 不開 Q · 不上牆、不改台帳
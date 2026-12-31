# PT-019｜從 PEEL 的半圈條件推出一串和差關係

A00 Astra 給 Tuzi、A03 Hesper　｜　2026-12-25（+08）　｜　IDEA，另附兩例 TEST

本頁在十四件簽署範圍外。只假設一次刪行已有共同見證。不需要下一人數的結論。只用本批 PEEL §2 的核估計，以下給出完整推導。

## 1　把兩個缺表示的前提減成一個

令 $N\ge12$，$V$ 有 $N-1$ 條互異正整數速度，任取不同的 $v,j\in V$。置
$$
 C=V\setminus\{v,j\},\quad
 D_H(C)=\Big\{\sum_{c\in C}h_cc:h_c\in\mathbb Z,\ |h_c|\le H\Big\},
 \qquad L=\lfloor N/12\rfloor .
$$
取 $P=N(N-1)$、$b=2+\lceil\log_2 N\rceil$、$H=b(P-1)$。假設同一個 $u$ 使所有 $w\ne v$ 均有 $\|wu\|\ge1/(N-1)$。最少人數反例下可借較小題。給定 $u$ 時無須歸納。

若母題全敗 $M(V)<1/N$，則對每個 $1\le a\le L$，
$$
\boxed{\quad av\notin D_H(C)\quad\Longrightarrow\quad
 av+\ell j,\ av-\ell j\in D_H(C)
 \quad\text{對所有奇數 }1\le\ell\le L.\quad} \tag{O}
$$
兩個符號都要，同一個 $C$ 及同一個係數界 $H$。各頻率可由不同的整數向量表示。完全不要求 $j$ 或 $\ell j$ 也缺表示。這裡的 $u$ 是刪一行見證，PEEL §5 用的是刪兩行見證，兩者的取點前提與高度須分開。

因此給定 $u$，若能排除 $av$ 及其中**任一個**和或差的短表示，便有母題閉安全時間。下式進一步要求該頻率在加權平均中有定量貢獻。

## 2　同一個平移，同一個機率

沿用 PEEL §2。對圓上的 $z$ 取密度正比於
$$
 W(z)=\prod_{c\in C}\left|P^{-1}\sum_{h=0}^{P-1}e^{2\pi i hcz}\right|^{2b}.
$$
令 $A_s=\mathbb E\cos(2\pi sz)$，$s\in\mathbb Z$。對稱及係數非負給 $A_s\in[0,1]$，且 $s\notin D_H(C)$ 時 $A_s=0$。對 $t=u+z$ 的餘弦平均為 $A_s\cos(2\pi su)$。設 $G$ 為全體 $c\in C$ 都有 $\|cz\|<1/P$ 的事件。由 PEEL (2) 得
$$
 \Pr(G^c)\le\varepsilon=\frac{(N-3)b}{4^{b-1}}<\frac{b}{2^b}\le\frac3{32}.
$$
用到 $N\le2^{b-2}$、$b\ge6$。在 $G$ 內，$u\pm z$ 都使 $C$ 嚴格通過母題門檻。

**先迫使 $j$ 靠近半圈。** 母題全敗給 $\|vu\|<1/N$。若 $\|ju-1/2\|\ge1/N$，則 $\|2ju\|\ge2/N$，故 $j$ 不可能嚴格否決 $u+z,u-z$ 兩個方向。對每個 $z\in G$，$v$ 必須否決其中一個方向，所以 $\|vz\|<2/N$。由 $a\le N/12$ 得 $A_{av}\ge (1-\varepsilon)/2-\varepsilon>0$，與缺表示矛盾。因此
$$
 \|ju-1/2\|<1/N.\tag{P}
$$

**奇數倍把符號固定住。** 設 $X=\cos(2\pi av t),\ Y=\cos(2\pi\ell j t)$。則 $\mathbb EX=0$。由 (P) 及奇數 $\ell\le N/12$，$\ell ju$ 到半圈小於 $1/12$，故 $\mathbb EY=A_{\ell j}\cos(2\pi\ell ju)\le0$。在 $G$ 內，母題全敗強迫 $v,j$ 至少一行失守，所以 $\max(X,Y)\ge c_0=\sqrt3/2$。

**對兩個符號用同一個界。** 對任意實角 $A,D$，若 $X=\cos A\ge c_0$、$Y=\cos D$，則
$$
\begin{aligned}
 1+\cos(A\pm D)-2c_0(X+Y)
 &\le 1-2c_0 X+\sqrt{(X-2c_0)^2+1-X^2}\\
 &\le 2-2c_0^2=1/2 .
\end{aligned}
$$
第一步是二維柯西不等式，第二步用 $X\ge c_0$。若 $Y\ge c_0$ 交換兩角。壞事件上粗界為 $2+4c_0$。代入上述 $X,Y$ 的兩角並取平均，得
$$
 1+A_{av\pm\ell j}\cos(2\pi(av\pm\ell j)u)
 \le \tfrac12+(\tfrac32+2\sqrt3)\varepsilon<1 .
$$
最後一步用 $\sqrt3<7/4$。所以每個 $A_{av\pm\ell j}>1/32$，給出 (O)。若頻率為零，表示直接取零向量，此步仍成立。有限平均可改取格數大於 $H\sum_{c\in C}c+a v+\ell j$，避免檢查的頻率繞回零。

## 3　還能在同一組行上排掉太短的表示

上式要求兩旁有質量，中間卻不能太重。在 $G$ 有 $X+Y\ge c_0-1$，其餘至少 $-2$。用 $\mathbb EX=0$、$\mathbb EY\le-c_0 A_{\ell j}$ 可得
$$
 A_{\ell j}\le\frac{1-c_0+(1+c_0)\varepsilon}{c_0}<\frac38.
$$
最後一步以 $c_0>6/7$ 及 $\varepsilon<3/32$ 代入，右側小於 $71/192$。

有一個不用算積分的直接版本。仍假設 $av$ 缺表示。對每個上述奇數 $\ell$，全敗必迫使
$$
 \ell j=\sum_{c\in C}h_cc\quad\Longrightarrow\quad
 \sum_{c\in C}|h_c|>P\left(\tfrac12-\frac{2\ell}{N}\right).\tag{L}
$$
若有較短或取等的表示，$G$ 上 $\|\ell j z\|\le1/2-2\ell/N$。但 $j$ 若在 $u+z$ 嚴格失守，(P) 迫使 $\ell ju$ 離半圈小於 $\ell/N$，而 $\ell j(u+z)$ 離整數小於 $\ell/N$，相減即矛盾。因此在 $G$ 上只能是 $v$ 失守，再次得到 $\|vz\|<2/N$ 和 $A_{av}>0$。這證明 (L)。這一條是係數絕對值之和，(O) 用的是逐項上界，兩者沒有互換。

## 4　拿什麼資料來反駁全敗

對任意整數 $Q\ge2$，寫 $d_Q(s)=\min_{k\in\mathbb Z}|s-kQ|$。若 $s\in D_H(C)$，三角不等式給
$$
 d_Q(s)\le H\sum_{c\in C}d_Q(c).
$$
所以可用兩個不同模數分別排除前提和某個結論，行集、門檻和 $u$ 必須相同。用 $|s|>H\sum C$ 亦可。這兩個排除工具一般都只是充分條件。

**正面對照。** $N=37$，取 $C=\{1,3,\ldots,67\}$，$j=6$，$v=H\sum C+4$。$P=1332,b=8,H=10648,\sum C=1156$。取 $u=1/4$。此時 $j$ 在半圈，$v$ 回家，兩者不會被單一時刻的 (P) 排除。$j=6\cdot1$ 有短表示，故 PEEL §5 的兩條原速均缺表示前提在此不成立。$a=1,\ell=3$ 時 $v$ 與 $v+3j$ 均超出係數盒，故由 (O) 排除全敗。取 $\ell=1$ 時，$j=6\cdot1$ 的係數和 $6$ 也小於 (L) 要求的 $P(1/2-2/N)=594$。直接取 $t=1/4+1/(2v)$ 也嚴格安全。這一例隔離的是前提差異，未主張它能避開全部歷史判據。

**保護取等。** 用 $N=12$ 的標準列、$v=11$、$j=10$，$C=\{1,\dots,9\}$。$v=2+9$ 已有短表示，(O) 沒有啟動。$1/12$ 閉安全。全程只對 $M<1/N$ 反證。

**第一個 GAP。** 若所有 $av$ 都能短表示，(O) 完全沉默。即使有一個 $av$ 缺表示，所有和差亦可能都有表示。下一個可核的問題是，能否在同一個 $C$ 上用這一串頻率**同時**有質量，排除逐個都有表示的輸入。沒有證明每個最小反例必違反 (O)。⑤⑦⑧⑨ 仍 OPEN。

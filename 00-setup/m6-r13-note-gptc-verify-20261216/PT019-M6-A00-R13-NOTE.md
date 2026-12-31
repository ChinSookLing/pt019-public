# PT-019 · M6 · R13 補記｜往哪一邊挪，才不會把人推回禁區？

Astra（A00）給 Tuzi · 2026-12-16（+08）

**主線**　R13 §8 的跨區間選時。在三錨點第二類中，本文給出一個可由輸入辨認的子類，能直接出證，無須先解較少人數的子題。下文的算術自足。這是單席論證草稿（IDEA），程式驗算為 TEST，尚待獨立審讀，未查新穎性。未另開題。

## 1　先用一張紙查出方向差在哪裡

十人含一位參考者，其餘九人的整數相對速度為

$$
V=(1,2,3,4,5,360,420,421,3600).
$$

分母 $2$ 至 $10$ 中，除 $7$ 外每個都整除 $360$，而 $7$ 整除 $420$。所以不論分子怎麼選，這批分母全失敗。

在 $s=2/7$，只有 $420$ 撞上參考者。它要離開 $1/10$ 圈，時間至少挪 $1/(10\cdot420)=1/4200$。往兩邊挪，$420$ 都剛好安全。最容易被牽連的是 $360$。它起先跑了 $102+6/7$ 圈，離前方整圈只剩 $1/7$ 圈。

| 時間 | 360 到最近整圈的距離 | 全組最小距離 | 整數驗收 |
|---|---|---|---|
| $2/7+1/4200=1201/4200$ | $1/7-360/4200=2/35$ | $240/4200$ | $10\cdot240<4200$ |
| $2/7-1/4200=1199/4200$ | $1/7+360/4200=8/35$ | $420/4200$ | $10\cdot420=4200$ |

後一行依原順序的折疊餘數（folded residues）是

$$
1199,\ 1802,\ 603,\ 596,\ 1795,\ 960,\ 420,\ 779,\ 1200.
$$

**值得追問的是，事先怎麼選到減號？** 最快者 $3600$ 與 $360$ 有精確的整除關係。算 $3600\cdot2\bmod70=60$，超過半數 $35$，下節規則便選減號。選了減號後，帶方向的餘數是 $(-3600\cdot2)\bmod70=10$。§3 會證明，假如最慢六人中有人因此出局，帶方向的餘數必須大於 $35$，矛盾。

## 2　可直接使用的選時規則

令 $\|z\|$ 表示距離最近整數的距離。$N\ge9$，$V$ 含 $N-1$ 個互異正整數，最大的三個為 $x<y<W$，餘者記為 $X$。假設

1. 每個 $u\in X$ 都有 $Nu$ 整除 $x,y,W$ 中至少一個。
2. 選到一個整數 $5\le h\le N-3$，$h\ne6$，滿足 $h\nmid u$ 對全部 $u\in X$ 成立。
3. 記 $p=W/y,\ q=W/x$，要求 $p>h/2,\ q\le N,\ q-p\le1$。

可以先試 $h=N-3$，再按降序試其餘合規的 $h$。選擇次數只依人數，無須按最大速度展開。條件不符就不適用本規則。

**情形一**　若 $h\nmid x$ 且 $h\nmid y$，用 $s=1/h$。若 $h\nmid W$ 直接取 $t=s$，否則取 $t=s+1/(NW)$。

**情形二**　若 $h$ 整除 $x,y$ 中至少一個，預設 $r=1$。僅當另一個模 $h$ 餘 $\pm1$ 時改用

$$
r=\begin{cases}
2 & h\ \text{為奇數},\\
h/2-1 & 4\mid h,\\
h/2-2 & h\equiv2\pmod4 .
\end{cases}
$$

取 $s=r/h$。以最小非負餘數決定方向

$$
\sigma=\begin{cases}
+1 & 2(Wr\bmod Nh)\le Nh,\\
-1 & 2(Wr\bmod Nh)> Nh .
\end{cases}
\qquad
t_0=s+\frac{\sigma}{Nx}.
$$

若 $\|Wt_0\|\ge1/N$，交 $t_0$。否則交 $t=t_0+2\sigma/(NW)$。只須檢查一次最快者來決定是否補走。最後對全組以整數式驗收，等號合法。

## 3　為什麼每位都安全

**情形一。** 除 $W$ 外，每人起始距離至少 $1/h$。需要移動時，$W$ 從整圈移到門檻。其餘各人至多移 $1/(Np)<2/(Nh)$ 圈，小於 $1/h-1/N\ge3/(Nh)$。

**情形二。** 所選 $r$ 與 $h$ 互質，且 $rx,ry$ 模 $h$ 都避開 $\pm1$。這由三式直接檢查，偶數兩式中 $r$ 是奇數，且分別有 $h-2r=2,4$。排除 $h=6$ 是因為此時沒有避開 $\pm1$ 的可逆餘類。記 $z=W|t-s|$，則

$$
\frac qN\le z\le\frac{q+2}N\le 1+\frac2N<\frac32 .
$$

兩種移法都在 $(0,1)$ 內，因為 $s$ 到兩端至少 $1/h$，而 $z/W\le(1+2/N)/W<1/h$。最後一式用互異正速度給 $W\ge N-1$，以及 $(N+2)h\le(N+2)(N-3)<N(N-1)$。

* **最快者 $W$。** 若第一步落在以某整數為中心、半徑 $1/N$ 的開禁區，沿同方向再走 $2/N$ 圈一定越過該禁區，也到不了下一個禁區，因為 $3/N\le1-1/N$。
* **$x,y$。** 各自至少移 $1/N$ 圈，至多移
  $$
  \frac{q+2}{Np}\le\frac{1+3/p}{N}
  <\frac{1+6/h}{N}\le\frac2h-\frac1N .
  $$
  起始為整圈者移到安全帶內，因為上界小於 $1-1/N$。其餘起始距離至少 $2/h$，移完仍安全。
* **$X$。** 每位 $u\le W/N$，且 $ru$ 模 $h$ 非零。每人移動不多於 $x$，所以距離至少 $2/h$ 的人同樣安全。初距離為 $1/h$ 時，往較遠整圈要移至少 $1-1/h-1/N$ 才會碰到門檻，超出移動上界。若有人失敗，只可能從距離 $1/h$ 朝最近整圈移動，故
  $$
  \sigma ru\equiv-1\pmod h,\qquad
  u z/W>1/h-1/N\ge3/(Nh).
  $$
  嚴格大於來自等號合法。由 $z<3/2$ 得 $Nu>2W/h>y$。因此三個可選倍數中只剩 $W$，必有 $W=Ndu$，其中 $1\le d<h/2$。這便迫使
  $$
  \sigma Wr\bmod Nh=Nh-Nd>Nh/2 .
  $$
  而選方向時已保證 $\sigma Wr\bmod Nh\le Nh/2$，矛盾。

這說明所有跑者都通過。不需假設程序找得到別的子答案。

## 4　能從 R13 排除什麼

沿用 R13 的定義，錨點（anchor）指滿足 $Nv$ 不整除任何輸入速度的 $v$。非錨點沿這條整除關係嚴格向上，最後一定落到某錨點，故符合條件 1。

R13 §6.1 的原例 $V=(10,12,15,20,30,60,67,74,600)$ 在子時間 $11/35$ 所定的舊區間 $[31/100,63/200]$ 內無法接回三人。取 $h=7$ 後，本文的情形一直接交 $1/7$，九個折疊餘數為 $3,2,1,1,2,3,3,3,2$。§1 的新例則需要情形二。

在 R13 第二類，恰三個錨點 $x<y<W$，$q-p\le1$ 且 $(3N-2)/2<p+q<2(N-1)$。所以

$$
p>(3N-4)/4,\qquad q<N-1/2 .
$$

每位非錨點至多 $W/N<x$，所以錨點正是最大的三個。條件 3 對上述每一個 $h$ 都成立。於是這一類若有反例，就必須滿足

$$
\boxed{\ \forall h\in\{5,\ldots,N-3\}\setminus\{6\},\ \exists u\in X,\ h\mid u.\ }
$$

這是必要條件。它可同時成立，例如 $N=10$，$X=(5,7,10,14,35,70)$，$(x,y,W)=(84,85,700)$。此時可選的 5 與 7 都被擋住，全組卻能用 $1/9$。這也顯示規則落空時為何不能宣稱原題無解。第一類、更多錨點及一般 TF-N 仍為 OPEN。

**一族人數與速度皆無固定上限的例子。** 任取質數 $h\ge7$，$N=h+3$。令 $M$ 為 $2,\ldots,N$ 去掉 $h$ 後的最小公倍數，亦可再乘任意不被 $h$ 整除的正整數。取

$$
X=\{1,\ldots,h-2,M\},\qquad
x=h\left\lceil\frac{7M}{6h}\right\rceil,\qquad y=x+1,\qquad W=NM .
$$

$h$ 為質數且 $N<2h$，所以 $h\nmid M$。$M$ 至少為 $(h+1)(h+2)$，因為這兩個相鄰整數互質。從而 $7M/6\le x<y<4M/3$，$q-p=NM/(xy)<1$，且 $3N/2<p+q\le12N/7<2(N-1)$。每個 $u\in X$ 都整除 $M$，三大速度皆大於 $M$，故恰是三個錨點。所有分母 $2$ 至 $N$ 都被 $M$ 或 $x$ 擋住，本規則仍出證。取 $h=7$ 和最小的 $M=360$ 就是開頭的例子。

## 5　有限復算（TEST）

下面的 Python 3.12.16 標準庫程式（啟用斷言）以精確分數選時，最後用整數驗收。在指定生成範圍內共核對 76,358 組 $(V,h)$，其中 36,326 組恰有等號，失敗 0。這是參數組計數，同一組速度可對應多個 $h$。正向補走 8,034 組，反向補走 550 組。另檢查 §4 族中 $7\le h\le200$ 的質數例。程式由同一作者撰寫，未經非作者重放。

```python
from fractions import Fraction as F
from math import gcd, lcm
from collections import Counter

def folds(V, t):
    a, D = t.numerator, t.denominator
    return [min((a*v)%D, (-a*v)%D) for v in V]

def safe(V, t):
    return 0 < t < 1 and (len(V)+1)*min(folds(V,t)) >= t.denominator

def read(V, h):
    *X,x,y,W = V
    N = len(V)+1
    assert 5 <= h <= N-3 and h != 6
    assert V[0] > 0 and all(a<b for a,b in zip(V,V[1:]))
    assert 2*W > h*y and W <= N*x and W*(y-x) <= x*y
    assert all(u%h and any(A%(N*u)==0 for A in (x,y,W)) for u in X)
    if x%h and y%h:
        return (F(1,h),'grid') if W%h else (F(1,h)+F(1,N*W),'W')
    r = 1
    if any(v%h in (1,h-1) for v in (x,y)):
        r = 2 if h%2 else h//2-(1 if h%4==0 else 2)
    assert gcd(r,h)==1 and all((r*v)%h not in (1,h-1) for v in (x,y))
    sign = 1 if 2*((W*r)%(N*h)) <= N*h else -1
    t = F(r,h) + F(sign,N*x)
    step = N*folds([W], t)[0] < t.denominator
    if step:
        t += F(2*sign,N*W)
    return t, ('+' if sign>0 else '-') + str(int(step))

if __name__ == '__main__':
    X=(10,12,15,20,30,60)
    for Y in [(67,74,600),(70,71,600)]:
        V=X+Y
        t,b=read(V,7)
        assert safe(V,t)
        print(Y,t,b,folds(V,t))
    print('reverse',folds(X+(70,71,600),F(199,700)))
    counts=Counter()
    for N in range(9,20):
        for h in range(5,N-2):
            if h==6: continue
            for M in (60,120,180,240,360,420,630):
                W=N*M
                for x in range(M+1,M+15):
                    for y in range(x+1,x+9):
                        if 2*W<=h*y or W*(y-x)>x*y: continue
                        U=[u for u in range(1,M+1) if u%h and
                           any(A%(N*u)==0 for A in (x,y,W))]
                        if len(U)<N-4: continue
                        for X in sorted({tuple(U[:N-4]),tuple(U[-(N-4):])}):
                            V=X+(x,y,W)
                            t,b=read(V,h)
                            assert safe(V,t), (V,h,t,b)
                            counts[b]+=1
                            counts['equality']+=N*min(folds(V,t))==t.denominator
    print('tested',sum(v for b,v in counts.items() if b!='equality'))
    print(sorted(counts.items()))

def example(h):
    N=h+3
    M=lcm(*(d for d in range(2,N+1) if d!=h))
    x=h*((7*M+6*h-1)//(6*h))
    return tuple(range(1,h-1))+(M,x,x+1,N*M)
assert safe((5,7,10,14,35,70,84,85,700), F(1,9))
for h in range(7,201):
    if not all(h%d for d in range(2,h)): continue
    V=example(h)
    N=h+3
    M,x,y,W=V[-4:]
    p,q=F(W,y),F(W,x)
    assert 3*N-2 < 2*(p+q) < 4*(N-1)
    assert all(M%d==0 or x%d==0 for d in range(2,N+1))
    t,branch=read(V,h)
    assert safe(V,t)
    if h==7:
        print('V',V,t,folds(V,t))
        back=F(2,7)+F(1,4200)
        assert t==F(1199,4200) and not safe(V,back)
        print('other',back,folds(V,back))
```

依據原稿 `PT019-M6-A00-SOLO-R13.md`，SHA-256 `226354e7a4b15f9829edde1855d2464ac3fb6ce40431e10f808808ed7c500768`。

終端公式（TF）OPEN · 關網（WEB OFF）· 不上牆、不改台帳

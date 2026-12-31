from fractions import Fraction as F
from d3 import d3
G=[4,11,13,17,30]; C=[4,11,13,17]
def show(lbl,V,t,N=None):
    ok,m=d3(V,t,N); print(f'{lbl:40s} t={t} D3={ok} N*min-d={m}')
for lbl,t in [('card 1/21',F(1,21)),('card/all 1/24',F(1,24)),('card/all 5/102',F(5,102)),('Kimi interior 9/200',F(9,200)),('Hesper 37/180',F(37,180)),('Hesper 7/66',F(7,66)),('Hesper 5/24',F(5,24)),('Neon 21/65',F(21,65))]:
    show(lbl,G,t)
show('Neon 21/65 child C at 1/5 (N=5)',C,F(21,65),5)
show('Kimi 9/200 child C at 1/5 (N=5)',C,F(9,200),5)
for t in [F(1,60),F(11,60),F(7,20),F(31,60),F(41,60),F(17,20)]: show('Neon grid x=1/10 (claims FAIL)',G,t)
# best 5-threshold margin on [1/24,5/102] (card 19427/102000 claim): margin = min dist over C
def dist(x): x=x%1; return min(x,1-x)
import itertools
# breakpoints: candidates where two linear pieces cross: dist(v t)=dist(u t)
cand=set([F(1,24),F(5,102)])
for u,v in itertools.combinations(C,2):
    for k in range(-40,40):
        for s in (1,-1):
            if u+s*v!=0:
                t=F(k,u+s*v)
                if F(1,24)<=t<=F(5,102): cand.add(t)
best=max(cand,key=lambda t:min(dist(v*t) for v in C)); print('best child margin on comp',best,min(dist(v*best) for v in C), 'vs claim',F(19427,102000))
print('relations 13+17',13+17,'4+13',4+13,'4+17',4+17,'11+13',11+13, '[1/24,5/102] in (1/30,1/15):',F(1,30)<F(1,24) and F(5,102)<F(1,15), 'len',F(5,102)-F(1,24),'2/(6*30)',F(2,180))

"""§3.2 与基准 1–10、12：我自写实现重算需／容、实际被封段数、最快两删合计。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from k5 import *
def D3(V,N,t): return 0<t<1 and all(fd(v*t)>=F(1,N) for v in V)
B=[(6,(1,3,4,5,9)),(7,(1,4,5,6,7,11)),(8,(1,2,3,4,5,7,12)),(8,(1,3,4,5,7,11,12)),(8,(1,3,4,5,7,11,18)),(8,(1,4,5,6,7,11,13)),(8,(2,6,7,8,10,13,14)),
   (5,(1,2,3,4)),(7,(2,7,10,12,13,16)),(7,(2,6,8,10,13,280)),None,(5,(3,5,12,16)),None,(7,(11,14,15,16,17,18))]
for k,e in enumerate(B,1):
    if e is None: continue
    N,V=e; rec=analyse(list(V),N); info={}
    for b,C,X,Y,P,rows in rec:
        info[b]=(len(X),kappa(P),sum(s for _,_,s,_ in rows),len(P),P)
    top=max(V); top2=sorted(V)[-2]
    j=kappa(info[top][4]|info[top2][4])
    tag='§3.2' if k==14 else f'基准 {k}'
    print(f'{tag} N={N} V={V}：最快 {top} 需/容 {info[top][0]}/{info[top][1]}（实封 {info[top][2]}）；最快两删合计 {info[top][0]+info[top2][0]}/{j}；'
          +'各删法 需/容/实封/候选数 '+'，'.join(f'{b}:{a}/{c}/{s}/{p}' for b,(a,c,s,p,_) in info.items()))
N=7; V=(11,14,15,16,17,18)
print('§3.2 合并 H={11,14}：需',info[11][0]+info[14][0] if False else '', end='')
rec=analyse(list(V),N); P={b:Pb for b,C,X,Y,Pb,rows in rec}; Dd={b:len(X) for b,C,X,Y,Pb,rows in rec}
print(f' {Dd[11]+Dd[14]}／容 {kappa(P[11]|P[14])}；x=1/84 在 X_11 {all(fd(w*F(1,84))>=F(1,6) for w in (14,15,16,17,18))}；t=1/77 D3 {D3(V,N,F(1,77))}')
for t,V,N in ((F(5,6),(1,3,4,5,9),6),(F(15,49),(1,4,5,6,7,11),7),(F(7,8),(1,2,3,4,5,7,12),8),(F(1,16),(2,6,7,8,10,13,14),8),(F(1,5),(1,2,3,4),5),(F(99,112),(2,7,10,12,13,16),7),(F(1121,1960),(2,6,8,10,13,280),7),(F(9,20),(3,5,12,16),5),(F(325999,1629942),(1,27720,55440,271657,271703),6)):
    print(f'   末栏全表时间 {t} 对 {V} D3 {D3(V,N,t)}')

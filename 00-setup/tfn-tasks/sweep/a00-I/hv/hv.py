from fractions import Fraction as F
from math import floor, gcd
def A3(v): return (v+1)//3
def check1(V,c,d,u,t,b,N):
    m=N-1; th=F(1,N); be=F(1,m); A=[A3(v) for v in V]; W=[c*v+d*a for v,a in zip(V,A)]
    if min(W)<=0: return 'W nonpos',W
    out=[]
    for v,a,w in zip(V,A,W):
        n=floor(w*u); f=w*u-n; g=v*t+a*b-n
        out.append(be<=f<=1-be and th<=g<=1-th)
    return all(out),W
# §4.4 seven rows
rows=[((1,3,4,5,9),1,-2,F(2,5),0,F(1,6)),((1,4,5,6,7,11),1,-1,F(13,24),-1,F(29,42)),((1,2,3,4,5,7,12),1,-1,F(1,7),0,F(1,8)),
((1,3,4,5,7,11,12),1,-1,F(8,49),0,F(1,8)),((1,3,4,5,7,11,18),1,-2,F(4,7),-1,F(17,32)),((1,4,5,6,7,11,13),1,-1,F(8,49),0,F(1,8)),((2,6,7,8,10,13,14),-1,4,F(1,7),0,F(1,16))]
for V,c,d,u,b,t in rows: print('row',V,check1(V,c,d,u,t,b,len(V)+1))
# §5 class-2 N=32 h=30 B=90 and B=60 ; W=V-A,u=3/(2N+2),t=1/N,b=0
for N,h,Bs in [(32,30,[60,90]),(62,60,[120,180]),(212,210,[420,630,840,1050]),(8,6,[12])]:
    for B in Bs:
        V=[i for i in range(1,N) if i!=h]+[B]
        print('cls2',N,h,B,check1(V,1,-1,F(3,2*N+2),F(1,N),0,N)[0], 'u1/22',check1(V,1,-1,F(1,22),F(1,N),0,N)[0] if N==32 else '')
# §5.1 exception N=6 V=(1,3,4,5,9), W=V-A u=1/5
print('exc',check1((1,3,4,5,9),1,-1,F(1,5),F(1,6),0,6))
# parent safe points brute for exception and N=32,B=90: grid denominators
def safe(V,N,den):
    th=F(1,N); return [F(k,den) for k in range(den+1) if all(min((v*F(k,den))%1,1-(v*F(k,den))%1)>=th for v in V)]
print('exc safe',safe((1,3,4,5,9),6,720))
# P_B fail check: B line at every retained-safe point? check theta-safe points of C at beta level union laps... brute: full V safe only at units j/N
V=[i for i in range(1,32) if i!=30]+[90]
S=safe(V,32,32*90*29*31//1 if False else 32*90*7)
print('N32 B90 safe set', S[:6], len(S))
# §3.1 two-turn family
for N in range(5,12):
    m=N-1; C=list(range(1,N-2))+[3*m]; B=3*N-1
    p=[0]*(N-3)+[2]
    l=max(F(pi,1)/v + F(1,N)/v for pi,v in zip(p,C)); l=max((pi+F(1,N))/v for pi,v in zip(p,C)); r=min((pi+1-F(1,N))/v for pi,v in zip(p,C))
    lb=max((pi+F(1,m))/v for pi,v in zip(p,C)); rb=min((pi+1-F(1,m))/v for pi,v in zip(p,C))
    P=-(-(B*l-1+F(1,N))//1); Q=(B*r-F(1,N))//1
    print('3.1',N,l,r,'new' if lb>rb else 'old',P,Q)

from itertools import combinations
from math import lcm,gcd
def intervals(X,N):
    d=N*lcm(*X)
    S=[(0,d)]
    for x in X:
        u=d//x
        h=u//N
        A=[]
        for a,b in S:
            for k in range(a//u,b//u+1):
                l=max(a,u*k+h);r=min(b,u*(k+1)-h)
                if l<=r:A.append((l,r))
        S=A
    return d,S
def plus(S,T,d):
    L=[]
    for a,b in S:
        for x,y in T:
            s=a+x; t=b+y
            if s>=d:s-=d;t-=d
            if t>=d:L.extend([(s,d),(0,t-d)])
            else:L.append((s,t))
    U=[]
    for a,b in sorted(L):
        if U and a<=U[-1][1]:
            if b>U[-1][1]:U[-1]=(U[-1][0],b)
        else:U.append((a,b))
    return U
def miss(X,N):
    d,S=intervals(X,N)
    T=S
    for r in range(2,N//2+1):
        T=plus(T,S,d)
        if r%2==1 and T[0][0]==0:return False
    return True
if __name__=='__main__':
    from fractions import Fraction as F
    for N,B in [(6,60),(7,45),(8,26),(9,23),(10,22),(11,21),(12,22),(13,22),(14,22),(15,22),(16,24)]:
        num=0
        for X in combinations(range(1,B+1),N-3):
            if gcd(*X)!=1 or any(all(x%q for x in X) for q in range(3,N+1,2)):continue
            if miss(X,N):
                d,S=intervals(X,N)
                print('miss',N,X,len(S),[(str(F(l,d)),str(F(r,d))) for l,r in S[:10]])
                num+=1
                if num>=2:break
        print('N B',N,B,'found',num)

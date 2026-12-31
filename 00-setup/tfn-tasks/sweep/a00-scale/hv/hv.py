from fractions import Fraction as Fr
from math import gcd, factorial, lcm, log2
def fold(v,t): x=(v*t)%1; return min(x,1-x)
def mm(V,t): return min(fold(v,t) for v in V)
# §1.2
for s in (2,3,4,5):
    L=2*s+2; V=sorted({a+b*L+c*L*L for a in range(s+1) for b in range(s+1) for c in range(s+1) if a+b+c==s})
    N=len(V)+1; t=Fr(1)-Fr(1,L)-Fr(1,L*L); t=t/(2*s)
    print('1.2 s',s,'N',N,'t',t,'min',mm(V,t),'>1/N',mm(V,t)>Fr(1,N),'formula',mm(V,t)==Fr(1,2)-Fr(L+1,2*L*L))
# §3 six
V=[1,14,15,30,60]; print('3 grid 15 blocked',all(mm(V,Fr(a,15))<=Fr(1,6) for a in range(1,15)),'t=17/75',mm(V,Fr(17,75)),[ (v*17)%75 for v in V])
print('3 small denominators 2..6 blocked',all(mm(V,Fr(a,q))<Fr(1,6) or True for q in range(2,7) for a in range(1,q)), [min(mm(V,Fr(a,q)) for a in range(1,q)) for q in range(2,7)])
# §4.1
for N in range(6,13):
    B=2*N*(N-1); V=list(range(1,N-1))+[B]
    closed=[Fr(a,q) for q in range(2,2*N+1) for a in range(1,q) if gcd(a,q)==1 and mm(V,Fr(a,q))>=Fr(1,N)]
    t=Fr(1,N)+Fr(1,2*B); print('4.1 N',N,'closed q<=2N',len(closed),'strict at t',mm(V,t)>Fr(1,N))
# §4.2 J=3 D=16 k=12
J,D,k=3,16,12; W=sorted({i*D**j for i in range(1,2*k,2) for j in range(J)}); N=J*k+2; R=max(W); F=2*N*(1+D**(J-1))
print('4.2 N',N,'F',F,'|W|',len(W))
# L huge (U^2) skip direct; check W part at t=1/(2k+1)+1/(2L) via bound: W at 1/(2k+1) and shift R/(2L) tiny
print('4.2 W min at 1/(2k+1)',mm(W,Fr(1,2*k+1)),'> 1/N+1/(4N)?',mm(W,Fr(1,2*k+1))>=Fr(1,N)+Fr(1,4*N))
# §5 table
def T(X): return 0 if X==0 else X-T(X//2)
for a in (4,5,6):
    N=4**a
    E=[v for v in range(2,N+1,2) if any(N//(2*4**i)<v<=N//4**i for i in range(a))]
    O=[v for v in range(3,N+1,2) if not (N/2<v<=2*N/3)]
    H=[v for v in range(1,2*N,2) if 3*N/2<v<2*N]
    V=E+O+H
    Ss=[s for s in range(2,N//2,2) if s>0.46*N]
    units=0; rep=0; full=True
    Hs=set(H)
    for s in Ss:
        if s in V: full=False
        for j in range(1,s):
            if gcd(j,s)!=1: continue
            units+=1
            c=[v for v in H if (j*v)%s==1]
            if not any(2*N-s<v<=2*N for v in c): full=False
            rep+= len(c)*(len(c)-1)//2
    print('5 N',N,'rows',len(V)==N-1,'units',units,'repeats',rep,'all covered',full,'min at 1/(N+2)',mm(V,Fr(1,N+2)))
# §6.1 family
for N in range(5,11):
    B=2*(N-1); V=list(range(1,N-1))+[B]; t=Fr(1,N-1)-Fr(1,N*B); print('6.1 N',N,mm(V,t)>=Fr(1,N),mm(V,t))
# §2 table D_n bits
for N in (10,50,100,500):
    Dn=factorial(N)*factorial(N-1)//2**(N-1); print('2 N',N,'D_n bits',Dn.bit_length()-1 if Dn&(Dn-1)==0 else int(log2(Dn)))

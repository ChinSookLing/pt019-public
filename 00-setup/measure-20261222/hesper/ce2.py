from fractions import Fraction as F
exec(open('sq.py').read().split('def crit')[0])
def primes(a,b): return [p for p in range(a,b+1) if p>1 and all(p%d for d in range(2,int(p**.5)+1))]
PR=primes(2,3000)
for N in range(20,41):
    best=None
    for i in range(len(PR)):
        P=PR[i:i+N-2]
        if len(P)<N-2: break
        S=sum(F(1,p) for p in P); lowc=(2+2*S)/(N*N); hic=F(1,2*max(P))
        if lowc<hic: best=(P[0],max(P),float(lowc),float(hic)); break
    if best: print("N",N,best); break
# exact check N=40 c=1/640
P=PR[PR.index(101):PR.index(101)+38]; V=[1]+P; N=40; c=F(1,640)
a=A(V,c); S=sum(F(1,p) for p in P); closed=1-2*(N-1)*c+2*c*S; r=(1-N*c)**2
print(P[0],P[-1],len(P),"A==closed",a==closed,"A",float(a),"RHS",float(r),"diff",float(a-r))
